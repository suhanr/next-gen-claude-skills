from mcp.server.mcpserver import MCPServer

mcp = MCPServer("example-notes")


@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two integers and return the sum."""
    return a + b


@mcp.resource("notes://{topic}")
def read_note(topic: str) -> str:
    """Return the note stored for a topic."""
    return f"Note about {topic}"


if __name__ == "__main__":
    mcp.run()  # stdio transport by default
