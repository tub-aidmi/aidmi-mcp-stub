# aidmi-mcp-stub

## About

This repository is a small **MCP server stub** for the AidMi migration-orchestration idea. It runs over **stdio** and exposes a couple of **mock tools** (fake CRM metadata and mapping validation).

**Use it** by running the server as a subprocess from any MCP-capable client (or run it under Docker and attach stdio the same way). The client starts this process and speaks MCP over its standard streams.

## Local (uv)

```bash
uv sync
uv run aidmi-mcp-stub
```

## Docker

```bash
docker build -t aidmi-stub .
docker run -i aidmi-stub
```

## Run in MCP Inspector (recommended)

```bash
uv run mcp dev src/aidmi_mcp_stub/server.py --with-editable .
```