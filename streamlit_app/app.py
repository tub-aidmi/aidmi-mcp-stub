import asyncio
import json
import os
from pathlib import Path
from typing import Any

import httpx
import streamlit as st
from dotenv import load_dotenv
from mcp.client.session import ClientSession
from mcp.client.streamable_http import streamable_http_client
from mcp.types import CallToolResult, TextContent, Tool
from openai import OpenAI

_REPO_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(_REPO_ROOT / ".env")


def _ollama_base() -> str:
    return os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")


def _mcp_url() -> str:
    return os.environ.get("MCP_SERVER_URL", "http://localhost:8000/mcp")


def _model() -> str:
    return os.environ.get("LLM_MODEL", "batiai/qwen3.6-35b:q4")


def _openai_client() -> OpenAI:
    return OpenAI(
        base_url=f"{_ollama_base()}/v1",
        api_key="ollama",
        http_client=httpx.Client(timeout=600.0),
    )


def _tool_result_text(result: CallToolResult) -> str:
    parts: list[str] = []
    for block in result.content:
        if isinstance(block, TextContent):
            parts.append(block.text)
    return "\n".join(parts) if parts else json.dumps(result.model_dump(), default=str)


def _mcp_tools_to_openai(tools: list[Tool]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for t in tools:
        schema = dict(t.inputSchema)
        if "type" not in schema:
            schema = {"type": "object", **schema}
        out.append(
            {
                "type": "function",
                "function": {
                    "name": t.name,
                    "description": t.description or "",
                    "parameters": schema,
                },
            }
        )
    return out


_MAX_TOOL_ROUNDS = 16


async def _list_mcp_tools() -> list[dict[str, Any]]:
    url = _mcp_url()
    async with streamable_http_client(url) as (read, write, _get_id):
        async with ClientSession(read, write) as session:
            await session.initialize()
            listed = await session.list_tools()
            return _mcp_tools_to_openai(listed.tools)


async def _call_mcp_tools(
    tool_calls: list[dict[str, Any]],
) -> list[tuple[str, str, str]]:
    url = _mcp_url()
    out: list[tuple[str, str, str]] = []
    async with streamable_http_client(url) as (read, write, _get_id):
        async with ClientSession(read, write) as session:
            await session.initialize()
            for tc in tool_calls:
                tc_id = tc["id"]
                fn = tc["function"]
                name = fn["name"]
                raw = fn["arguments"] or "{}"
                try:
                    args = json.loads(raw)
                except json.JSONDecodeError:
                    args = {}
                tr = await session.call_tool(name, args)
                body = _tool_result_text(tr)
                out.append((tc_id, name, body))
    return out


def reply_stream(messages: list[dict[str, Any]], openai_tools: list[dict[str, Any]] | None):
    oai = _openai_client()
    model = _model()
    working = list(messages)
    rounds = 0

    while rounds < _MAX_TOOL_ROUNDS:
        rounds += 1
        kwargs: dict[str, Any] = {
            "model": model,
            "messages": working,
            "stream": True,
        }
        if openai_tools:
            kwargs["tools"] = openai_tools
            kwargs["tool_choice"] = "auto"

        stream = oai.chat.completions.create(**kwargs)

        assistant_content = ""
        by_idx: dict[int, dict[str, Any]] = {}

        for chunk in stream:
            if not chunk.choices:
                continue
            ch = chunk.choices[0]
            delta = ch.delta

            if delta.content:
                assistant_content += delta.content
                yield delta.content

            if delta.tool_calls:
                for p in delta.tool_calls:
                    idx = p.index
                    if idx not in by_idx:
                        by_idx[idx] = {
                            "id": "",
                            "type": "function",
                            "function": {"name": "", "arguments": ""},
                        }
                    slot = by_idx[idx]
                    if p.id:
                        slot["id"] = p.id
                    if p.function:
                        if p.function.name:
                            slot["function"]["name"] = p.function.name
                        if p.function.arguments:
                            slot["function"]["arguments"] += p.function.arguments

        if not by_idx:
            return

        tcs = [by_idx[i] for i in sorted(by_idx)]
        assistant_msg: dict[str, Any] = {
            "role": "assistant",
            "content": assistant_content or None,
            "tool_calls": tcs,
        }
        working.append(assistant_msg)

        results = asyncio.run(_call_mcp_tools(tcs))
        for tc_id, name, body in results:
            working.append(
                {
                    "role": "tool",
                    "tool_call_id": tc_id,
                    "content": body,
                }
            )


def main() -> None:
    st.set_page_config(page_title="Chat", layout="centered")

    openai_tools: list[dict[str, Any]] | None = None
    try:
        openai_tools = asyncio.run(_list_mcp_tools()) or None
    except Exception:
        openai_tools = None

    if "messages" not in st.session_state:
        st.session_state.messages = [{"role": "system", "content": "You are a helpful assistant."}]

    if prompt := st.chat_input():
        st.session_state.messages.append({"role": "user", "content": prompt})

    for m in st.session_state.messages:
        if m["role"] == "system":
            continue
        with st.chat_message(m["role"]):
            st.markdown(m["content"])

    if prompt:
        msgs = list(st.session_state.messages)
        with st.chat_message("assistant"):
            try:
                answer = st.write_stream(reply_stream(msgs, openai_tools)) or ""
            except Exception as e:
                st.exception(e)
                answer = f"[Error: {e}]"
            st.session_state.messages.append({"role": "assistant", "content": answer})


if __name__ == "__main__":
    main()
