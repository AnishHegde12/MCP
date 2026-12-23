from mcp.server.fastmcp import FastMCP
mcp= FastMCP("Demo_http_server", port=8000, stateless_http=True, streamable_http_path="/mcp", host="127.0.0.1")

@mcp.tool()
async def hello(name:str= "World"):
    """Say hello to someone."""
    return f"Hello, {name}!"

@mcp.tool()
async def add(a:int, b:int):
    """Add two integer numbers and return the result."""
    return a+b

def main():
    """Entry point for direct execution server."""
    mcp.run(transport="streamable-http")

if __name__=="__main__":
    main()