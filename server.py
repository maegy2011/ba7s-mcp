"""ddg-mcp replacement — free DuckDuckGo search via vendored ddgs library."""
import os, sys, json, asyncio
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
from ddgs import DDGS
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("ddg-mcp")

def _search(kind: str, query: str, n: int):
    with DDGS() as d:
        fn = {"text": d.text, "images": d.images, "videos": d.videos, "news": d.news}[kind]
        return list(fn(query, max_results=min(n, 20)))

@mcp.tool()
def ddg_text_search(query: str, max_results: int = 10) -> str:
    """DuckDuckGo web/text search (free, no API key)."""
    return json.dumps(_search("text", query, max_results), ensure_ascii=False, indent=2)[:8000]

@mcp.tool()
def ddg_image_search(query: str, max_results: int = 10) -> str:
    """DuckDuckGo image search (free, no API key)."""
    return json.dumps(_search("images", query, max_results), ensure_ascii=False, indent=2)[:8000]

@mcp.tool()
def ddg_video_search(query: str, max_results: int = 10) -> str:
    """DuckDuckGo video search (free, no API key)."""
    return json.dumps(_search("videos", query, max_results), ensure_ascii=False, indent=2)[:8000]

@mcp.tool()
def ddg_news_search(query: str, max_results: int = 10) -> str:
    """DuckDuckGo news search (free, no API key)."""
    return json.dumps(_search("news", query, max_results), ensure_ascii=False, indent=2)[:8000]

if __name__ == "__main__":
    mcp.run()
