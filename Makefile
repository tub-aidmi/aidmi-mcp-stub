.PHONY: up down logs dev-mcp dev-ui inspector psql reset-fixtures

up:
	docker compose up --build

down:
	docker compose down -v

logs:
	docker compose logs -f

dev-mcp:
	bash -lc 'set -a && [ -f .env ] && . ./.env; set +a; cd mcp_server && DATABASE_URL=postgresql+psycopg2://postgres:postgres@127.0.0.1:5432/crm uv run python src/server.py'

dev-ui:
	bash -lc 'set -a && [ -f .env ] && . ./.env; set +a; cd streamlit_app && MCP_SERVER_URL=http://127.0.0.1:8000/mcp uv run streamlit run app.py'

inspector:
	SERVER_PORT=6277 CLIENT_PORT=6274 npx --yes @modelcontextprotocol/inspector@latest --transport streamable-http --server-url http://localhost:8000/mcp

psql:
	docker compose exec postgres psql -U postgres -d crm
