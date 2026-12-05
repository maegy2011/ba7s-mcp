"""ddg-mcp — free metasearch MCP server (vendored ddgs, zero external search dependency)."""
import os, sys, json, time, hashlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
from ddgs import DDGS
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("ddg-mcp")

# --- Simple TTL cache (in-memory) ---
_CACHE: dict[str, tuple[float, str]] = {}
CACHE_TTL = int(os.environ.get("DDG_CACHE_TTL", "3600"))  # 1h default
CACHE_MAX = int(os.environ.get("DDG_CACHE_MAX", "500"))

def _cache_key(category: str, query: str, params: dict) -> str:
    raw = json.dumps({"c": category, "q": query, **params}, sort_keys=True)
    return hashlib.sha256(raw.encode()).hexdigest()[:16]

def _cache_get(key: str) -> str | None:
    if key in _CACHE:
        ts, val = _CACHE[key]
        if time.time() - ts < CACHE_TTL:
            return val
        del _CACHE[key]
    return None

def _cache_put(key: str, val: str) -> None:
    if len(_CACHE) >= CACHE_MAX:
        oldest = min(_CACHE, key=lambda k: _CACHE[k][0])
        del _CACHE[oldest]
    _CACHE[key] = (time.time(), val)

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

def _cached(category: str, query: str, max_results: int,
            use_cache: bool = True,
            proxy: str | None = None, timeout: int = 10,
            **kwargs) -> str:
    """Run with optional TTL cache + proxy pool. Returns JSON string."""
    params = {k: v for k, v in dict(kwargs, max_results=max_results,
              proxy=proxy, timeout=timeout).items() if v is not None}
    key = _cache_key(category, query, params) if use_cache else None
    if key:
        if hit := _cache_get(key):
            return hit
    result = _out(_run(category, query, max_results, proxy=proxy,
                       timeout=timeout, **kwargs))
    if key:
        _cache_put(key, result)
    return result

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
    proxy: str | None = None, timeout: int = 10,
    use_cache: bool = True) -> str:
    """Web/text search across 9 backends. proxy: explicit URL or tb alias. use_cache: TTL cache (1h default)."""
    return _cached("text", query, max_results, use_cache=use_cache,
        proxy=proxy, timeout=timeout,
        region=region, safesearch=safesearch, timelimit=timelimit,
        page=page, backend=backend)

@mcp.tool()
def ddg_image_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto", size: str | None = None,
    color: str | None = None, type_image: str | None = None,
    layout: str | None = None, license_image: str | None = None,
    proxy: str | None = None, timeout: int = 10,
    use_cache: bool = True) -> str:
    """Image search (bing, duckduckgo). Filters: size/color/type_image/layout/license_image."""
    return _cached("images", query, max_results, use_cache=use_cache,
        proxy=proxy, timeout=timeout,
        region=region, safesearch=safesearch, timelimit=timelimit,
        page=page, backend=backend, size=size, color=color,
        type_image=type_image, layout=layout, license_image=license_image)

@mcp.tool()
def ddg_video_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto", resolution: str | None = None,
    duration: str | None = None, license_videos: str | None = None,
    proxy: str | None = None, timeout: int = 10,
    source: str = "auto",
    use_cache: bool = True) -> str:
    """Video search. source: auto (DDG->YouTube) | ddg | youtube."""
    params = dict(region=region, safesearch=safesearch, timelimit=timelimit,
        page=page, backend=backend, resolution=resolution,
        duration=duration, license_videos=license_videos,
        source=source, max_results=max_results, proxy=proxy, timeout=timeout)
    params = {k: v for k, v in params.items() if v is not None}
    key = _cache_key("videos", query, params) if use_cache else None
    if key:
        if hit := _cache_get(key):
            return hit
    eff_proxy = proxy
    if source == "youtube":
        result = _out(_yt_fallback(query, max_results, proxy=eff_proxy, timeout=timeout))
    else:
        try:
            result = _out(_run("videos", query, max_results, proxy=eff_proxy, timeout=timeout,
                region=region, safesearch=safesearch, timelimit=timelimit,
                page=page, backend=backend, resolution=resolution,
                duration=duration, license_videos=license_videos))
        except Exception:
            if source == "ddg":
                raise
            result = _out(_yt_fallback(query, max_results, proxy=eff_proxy, timeout=timeout))
    if key:
        _cache_put(key, result)
    return result

@mcp.tool()
def ddg_news_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto",
    proxy: str | None = None, timeout: int = 10,
    use_cache: bool = True) -> str:
    """News search across bing, duckduckgo, yahoo. timelimit: d/w/m for recency."""
    return _cached("news", query, max_results, use_cache=use_cache,
        proxy=proxy, timeout=timeout,
        region=region, safesearch=safesearch, timelimit=timelimit,
        page=page, backend=backend)

@mcp.tool()
def ddg_extract(url: str, fmt: str = "text_markdown",
    proxy: str | None = None, timeout: int = 10,
    use_cache: bool = True) -> str:
    """Extract content from any URL. fmt: text_markdown/text_plain/text_rich/text/content."""
    key = _cache_key("extract", url, {"fmt": fmt}) if use_cache else None
    if key:
        if hit := _cache_get(key):
            return hit
    with _ddgs(proxy, timeout) as d:
        result = _out(d.extract(url, fmt=fmt))
    if key:
        _cache_put(key, result)
    return result

if __name__ == "__main__":
    mcp.run()
