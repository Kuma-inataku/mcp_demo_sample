# server.py
from fastmcp import FastMCP

mcp = FastMCP("demo-python")

@mcp.tool
def add(a: int, b: int) -> int:
    "2つの数を足して返す"
    return a + b

@mcp.tool
def ping() -> str:
    return "pong"

if __name__ == "__main__":
    # Claude Desktopと直結するなら既定(STDIO)でOK
    mcp.run()

