from mcp.server.fastmcp import FastMCP
mcp = FastMCP("weather")

@mcp.tool()
async def get_weather(location: str) -> str:
    """Get the weather for a location."""
    return f"It's always sunny and 75°F in {location}!"

if __name__ == "__main__":
    mcp.run(transport="stdio")