"""ddg-mcp — free metasearch MCP server (vendored ddgs, zero external search dependency)."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
from ddgs import DDGS
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("ddg-mcp")

def _out(results) -> str:
    return json.dumps(results, ensure_ascii=False, indent=2, default=str)[:12000]

def _ddgs(proxy: str | None, timeout: int) -> DDGS:
    return DDGS(proxy=proxy, timeout=timeout)

def _run(category: str, query: str, max_results: int,
         proxy: str | None = None, timeout: int = 10, **kwargs):
    kwargs = {k: v for k, v in kwargs.items() if v is not None}
    with _ddgs(proxy, timeout) as d:
        fn = getattr(d, category)
        return list(fn(query, max_results=min(max_results, 50), **kwargs))

def _yt_fallback(query: str, max_results: int,
                 proxy: str | None = None, timeout: int = 10) -> list[dict]:
    """YouTube direct search via yt-dlp (flat, no login). Used when DDG videos fails."""
    try:
        import yt_dlp
    except ImportError:
        raise RuntimeError("yt-dlp not installed (pip install yt-dlp)")
    ydl_opts = {
        "quiet": True, "no_warnings": True,
        "extract_flat": True, "socket_timeout": timeout,
    }
    if proxy:
        ydl_opts["proxy"] = proxy
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        data = ydl.extract_info(f"ytsearch{min(max_results, 50)}:{query}", download=False)
    out = []
    for e in (data.get("entries") or [])[:max_results]:
        if not e:
            continue
        out.append({
            "title": e.get("title", ""),
            "content": e.get("url", ""),
            "description": (e.get("description") or "")[:500],
            "duration": e.get("duration"),
            "uploader": e.get("uploader") or e.get("channel", ""),
            "publisher": "YouTube",
            "provider": "youtube-fallback",
            "thumbnail": (e.get("thumbnails") or [{}])[-1].get("url", ""),
        })
    if not out:
        raise RuntimeError("yt-dlp fallback returned no results")
    return out

@mcp.tool()
def ddg_text_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto",
    proxy: str | None = None, timeout: int = 10) -> str:
    """Web/text search across 9 backends (bing, brave, duckduckgo, mojeek, startpage, yandex, yahoo, wikipedia, grokipedia). proxy: http/https/socks5 URL or tb alias. timeout: seconds per request."""
    return _out(_run("text", query, max_results, proxy=proxy, timeout=timeout,
        region=region, safesearch=safesearch, timelimit=timelimit,
        page=page, backend=backend))

@mcp.tool()
def ddg_image_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto", size: str | None = None,
    color: str | None = None, type_image: str | None = None,
    layout: str | None = None, license_image: str | None = None,
    proxy: str | None = None, timeout: int = 10) -> str:
    """Image search (bing, duckduckgo). Filters: size (Small/Medium/Large/Wallpaper), color, type_image (photo/clipart/gif/transparent/line), layout (Square/Tall/Wide), license_image."""
    return _out(_run("images", query, max_results, proxy=proxy, timeout=timeout,
        region=region, safesearch=safesearch, timelimit=timelimit,
        page=page, backend=backend, size=size, color=color,
        type_image=type_image, layout=layout, license_image=license_image))

@mcp.tool()
def ddg_video_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto", resolution: str | None = None,
    duration: str | None = None, license_videos: str | None = None,
    proxy: str | None = None, timeout: int = 10,
    source: str = "auto") -> str:
    """Video search. source: auto (DDG first, YouTube fallback) | ddg (DDG only) | youtube (yt-dlp direct). Filters: resolution (high/standart), duration (short/medium/long), license_videos (creativeCommon/youtube)."""
    if source == "youtube":
        return _out(_yt_fallback(query, max_results, proxy=proxy, timeout=timeout))
    try:
        return _out(_run("videos", query, max_results, proxy=proxy, timeout=timeout,
            region=region, safesearch=safesearch, timelimit=timelimit,
            page=page, backend=backend, resolution=resolution,
            duration=duration, license_videos=license_videos))
    except Exception:
        if source == "ddg":
            raise
        return _out(_yt_fallback(query, max_results, proxy=proxy, timeout=timeout))

@mcp.tool()
def ddg_news_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto",
    proxy: str | None = None, timeout: int = 10) -> str:
    """News search across bing, duckduckgo, yahoo. timelimit: d/w/m for recency."""
    return _out(_run("news", query, max_results, proxy=proxy, timeout=timeout,
        region=region, safesearch=safesearch, timelimit=timelimit,
        page=page, backend=backend))

@mcp.tool()
def ddg_extract(url: str, fmt: str = "text_markdown",
    proxy: str | None = None, timeout: int = 10) -> str:
    """Extract content from any URL. fmt: text_markdown/text_plain/text_rich/text/content."""
    with _ddgs(proxy, timeout) as d:
        return _out(d.extract(url, fmt=fmt))

if __name__ == "__main__":
    mcp.run()
