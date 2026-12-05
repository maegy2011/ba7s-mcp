"""ddg-mcp — free metasearch MCP server (vendored ddgs, zero external search dependency)."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
from ddgs import DDGS
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("ddg-mcp")

def _out(results) -> str:
    return json.dumps(results, ensure_ascii=False, indent=2, default=str)[:12000]

def _run(category: str, query: str, max_results: int, **kwargs):
    kwargs = {k: v for k, v in kwargs.items() if v is not None}
    with DDGS() as d:
        fn = getattr(d, category)
        return list(fn(query, max_results=min(max_results, 50), **kwargs))

@mcp.tool()
def ddg_text_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto") -> str:
    """Web/text search across 10 backends (bing, brave, duckduckgo, google, mojeek, startpage, yandex, yahoo, wikipedia, grokipedia)."""
    return _out(_run("text", query, max_results, region=region,
        safesearch=safesearch, timelimit=timelimit, page=page, backend=backend))

@mcp.tool()
def ddg_image_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto", size: str | None = None,
    color: str | None = None, type_image: str | None = None,
    layout: str | None = None, license_image: str | None = None) -> str:
    """Image search (bing, duckduckgo). Filters: size (Small/Medium/Large/Wallpaper), color, type_image (photo/clipart/gif/transparent/line), layout (Square/Tall/Wide), license_image."""
    return _out(_run("images", query, max_results, region=region,
        safesearch=safesearch, timelimit=timelimit, page=page, backend=backend,
        size=size, color=color, type_image=type_image, layout=layout,
        license_image=license_image))

@mcp.tool()
def ddg_video_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto", resolution: str | None = None,
    duration: str | None = None,
    license_videos: str | None = None) -> str:
    """Video search. Filters: resolution (high/standart), duration (short/medium/long), license_videos (creativeCommon/youtube)."""
    return _out(_run("videos", query, max_results, region=region,
        safesearch=safesearch, timelimit=timelimit, page=page, backend=backend,
        resolution=resolution, duration=duration, license_videos=license_videos))

@mcp.tool()
def ddg_news_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto") -> str:
    """News search across bing, duckduckgo, yahoo. timelimit: d/w/m for recency."""
    return _out(_run("news", query, max_results, region=region,
        safesearch=safesearch, timelimit=timelimit, page=page, backend=backend))

@mcp.tool()
def ddg_book_search(query: str, max_results: int = 10) -> str:
    """Book search via Anna's Archive."""
    return _out(_run("books", query, max_results))

@mcp.tool()
def ddg_extract(url: str, fmt: str = "text_markdown") -> str:
    """Extract content from any URL. fmt: text_markdown/text_plain/text_rich/text/content."""
    with DDGS() as d:
        return _out(d.extract(url, fmt=fmt))

if __name__ == "__main__":
    mcp.run()
