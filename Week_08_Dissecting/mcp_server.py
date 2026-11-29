from mcp.server import MCPServer

mcp = MCPServer("word-counter")


@mcp.tool()
def count_words(text: str) -> int:
    """Count whitespace-separated words in text."""
    return len(text.split())


if __name__ == "__main__":
    mcp.run()
