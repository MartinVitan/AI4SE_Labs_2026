from mcp.server import MCPServer
from pathlib import Path


mcp = MCPServer("task7")
@mcp.tool()
def task7_assignment():
    """Na základe zadania Task 7 z week 8 mi popíš aký výstup má daná úloha mať."""
    file = Path(__file__).with_name("Task_7.md")
    return file.read_text(encoding = "utf-8")

if __name__ == "__main__":
    mcp.run(transport = "stdio")