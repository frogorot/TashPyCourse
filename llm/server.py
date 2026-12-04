from fastmcp import FastMCP

mcp = FastMCP(name="MyServer")

@mcp.tool
def hello(name: str) -> str:
    "Выводит приветствие"
    return f"Hello, {name}!"

@mcp.tool()
def add(a: int, b: int) -> int:
    """Adds two integer numbers together."""
    return a + b

@mcp.tool()
def weather(city: str) -> str:
    """Возвращает погоду в городе"""
    return f"Сей час в {city} 12 градусов"
    
if __name__ == "__main__":
    mcp.run()