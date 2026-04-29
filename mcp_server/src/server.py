import json
import os
from pathlib import Path

from dotenv import load_dotenv
from fastmcp import FastMCP
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

_REPO_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(_REPO_ROOT / ".env")

mcp = FastMCP("crm-migration")


def _engine() -> Engine:
    url = os.environ.get("DATABASE_URL")
    if not url:
        raise RuntimeError("DATABASE_URL is not set")
    return create_engine(url)


@mcp.tool()
def list_tables() -> str:
    engine = _engine()
    q = text(
        """
        SELECT table_name, column_name, data_type
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name, ordinal_position
        """
    )
    with engine.connect() as conn:
        rows = conn.execute(q).fetchall()
    grouped: dict[str, list[dict[str, str]]] = {}
    for table_name, column_name, data_type in rows:
        grouped.setdefault(str(table_name), []).append(
            {"column": str(column_name), "type": str(data_type)}
        )
    return json.dumps(grouped, indent=2)


def main() -> None:
    host = os.environ.get("MCP_HOST", "0.0.0.0")
    port = int(os.environ.get("MCP_PORT", "8000"))
    mcp.run(transport="streamable-http", host=host, port=port, path="/mcp")


if __name__ == "__main__":
    main()
