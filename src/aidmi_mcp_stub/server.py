from mcp.server.fastmcp import FastMCP

try:
    from . import tools
except ImportError:
    import tools

server = FastMCP("aidmi-mcp-stub")


@server.tool()
def get_mock_metadata(system_object: str) -> str:
    """Simulates retrieving the schema for a given CRM object."""
    return tools.get_mock_metadata(system_object)


@server.tool()
def validate_mock_mapping(mapping_json: str) -> str:
    """Simulates validating a JSON mapping between a source and target system."""
    return tools.validate_mock_mapping(mapping_json)


def main() -> None:
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
