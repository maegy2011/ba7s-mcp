"""ba7s-mcp — free metasearch MCP server ("ba7s" = بحث = search) (vendored ddgs, zero external search dependency)."""
import os, sys, json, time, hashlib, threading
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
from ddgs import DDGS
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("ba7s-mcp")

# --- Simple TTL cache (in-memory) ---
_CACHE: dict[str, tuple[float, str]] = {}
_CACHE_LOCK = threading.Lock()
CACHE_TTL = int(os.environ.get("DDG_CACHE_TTL", "3600"))  # 1h default
CACHE_MAX = int(os.environ.get("DDG_CACHE_MAX", "500"))
# Set DDG_CACHE_TTL=0 or DDG_CACHE_MAX=0 to disable cache globally

def _cache_key(category: str, query: str, params: dict) -> str:
    raw = json.dumps({"c": category, "q": query, **params}, sort_keys=True)
    return hashlib.sha256(raw.encode()).hexdigest()[:16]

def _cache_get(key: str) -> str | None:
    if CACHE_MAX <= 0 or CACHE_TTL <= 0:
        return None
    with _CACHE_LOCK:
        if key in _CACHE:
            ts, val = _CACHE[key]
            if time.time() - ts < CACHE_TTL:
                return val
            del _CACHE[key]
    return None

def _cache_put(key: str, val: str) -> None:
    if CACHE_MAX <= 0 or CACHE_TTL <= 0:
        return
    with _CACHE_LOCK:
        if len(_CACHE) >= CACHE_MAX:
            oldest = min(_CACHE, key=lambda k: _CACHE[k][0])
            del _CACHE[oldest]
        _CACHE[key] = (time.time(), val)

def _cache_stats() -> dict:
    with _CACHE_LOCK:
        return {"entries": len(_CACHE), "max": CACHE_MAX, "ttl": CACHE_TTL}

def _out(results) -> str:
    return json.dumps(results, ensure_ascii=False, indent=2, default=str)[:12000]

# --- Proxy builder: URL parts + Tor + env ---
def _build_proxy(proxy: str | None = None,
                 proxy_host: str | None = None,
                 proxy_port: int | None = None,
                 proxy_user: str | None = None,
                 proxy_pass: str | None = None,
                 proxy_scheme: str = "http",
                 use_tor: bool = False) -> str | None:
    """Resolve proxy from explicit parts, Tor flag, full URL, or env vars.

    Priority: full proxy URL > host/port parts > use_tor > DDGS_PROXY env.
    Returns None if nothing configured.
    """
    if proxy:
        # 'tb' alias = local Tor
        if proxy == "tb":
            return "socks5h://127.0.0.1:9150"
        return proxy
    if proxy_host and proxy_port:
        auth = f"{proxy_user}:{proxy_pass}@" if proxy_user else ""
        # proxy_pass may come from DDG_PROXY_PASS env (API key style)
        return f"{proxy_scheme}://{auth}{proxy_host}:{proxy_port}"
    if use_tor or os.environ.get("DDG_USE_TOR", "").lower() in ("1", "true", "yes"):
        tor_host = os.environ.get("DDG_TOR_HOST", "127.0.0.1")
        tor_port = os.environ.get("DDG_TOR_PORT", "9150")
        return f"socks5h://{tor_host}:{tor_port}"
    # env fallbacks: full URL, or parts
    if env_url := os.environ.get("DDGS_PROXY") or os.environ.get("DDG_PROXY"):
        return env_url
    env_host = os.environ.get("DDG_PROXY_HOST")
    env_port = os.environ.get("DDG_PROXY_PORT")
    if env_host and env_port:
        env_user = os.environ.get("DDG_PROXY_USER", "")
        env_pass = os.environ.get("DDG_PROXY_PASS", "")
        auth = f"{env_user}:{env_pass}@" if env_user else ""
        scheme = os.environ.get("DDG_PROXY_SCHEME", "http")
        return f"{scheme}://{auth}{env_host}:{env_port}"
    return None

def _resolve_proxy(proxy: str | None, proxy_host: str | None,
                   proxy_port: int | None, proxy_user: str | None,
                   proxy_pass: str | None, proxy_scheme: str,
                   use_tor: bool) -> str | None:
    if proxy_pass == "env":
        proxy_pass = os.environ.get("DDG_PROXY_PASS")
    return _build_proxy(proxy, proxy_host, proxy_port,
                        proxy_user, proxy_pass, proxy_scheme, use_tor)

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
    """Run with optional TTL cache. Returns JSON string."""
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
def ba7s_text_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto",
    proxy: str | None = None,     timeout: int = 10,
    proxy_host: str | None = None, proxy_port: int | None = None,
    proxy_user: str | None = None, proxy_pass: str | None = None,
    proxy_scheme: str = "http", use_tor: bool = False,
    use_cache: bool = True) -> str:
    """Web/text search across 9 backends. proxy: explicit URL or tb alias. use_cache: TTL cache (1h default)."""
    proxy = _resolve_proxy(proxy, proxy_host, proxy_port, proxy_user, proxy_pass, proxy_scheme, use_tor)
    return _cached("text", query, max_results, use_cache=use_cache,
        proxy=proxy, timeout=timeout,
        region=region, safesearch=safesearch, timelimit=timelimit,
        page=page, backend=backend)

@mcp.tool()
def ba7s_image_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto", size: str | None = None,
    color: str | None = None, type_image: str | None = None,
    layout: str | None = None, license_image: str | None = None,
    proxy: str | None = None,     timeout: int = 10,
    proxy_host: str | None = None, proxy_port: int | None = None,
    proxy_user: str | None = None, proxy_pass: str | None = None,
    proxy_scheme: str = "http", use_tor: bool = False,
    use_cache: bool = True) -> str:
    """Image search (bing, duckduckgo). Filters: size/color/type_image/layout/license_image."""
    proxy = _resolve_proxy(proxy, proxy_host, proxy_port, proxy_user, proxy_pass, proxy_scheme, use_tor)
    return _cached("images", query, max_results, use_cache=use_cache,
        proxy=proxy, timeout=timeout,
        region=region, safesearch=safesearch, timelimit=timelimit,
        page=page, backend=backend, size=size, color=color,
        type_image=type_image, layout=layout, license_image=license_image)

@mcp.tool()
def ba7s_video_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto", resolution: str | None = None,
    duration: str | None = None, license_videos: str | None = None,
    proxy: str | None = None,     timeout: int = 10,
    proxy_host: str | None = None, proxy_port: int | None = None,
    proxy_user: str | None = None, proxy_pass: str | None = None,
    proxy_scheme: str = "http", use_tor: bool = False,
    source: str = "auto",
    use_cache: bool = True) -> str:
    """Video search. source: auto (DDG->YouTube) | ddg | youtube."""
    eff_proxy = _resolve_proxy(proxy, proxy_host, proxy_port, proxy_user, proxy_pass, proxy_scheme, use_tor)
    params = dict(region=region, safesearch=safesearch, timelimit=timelimit,
        page=page, backend=backend, resolution=resolution,
        duration=duration, license_videos=license_videos,
        source=source, max_results=max_results, proxy=eff_proxy, timeout=timeout)
    params = {k: v for k, v in params.items() if v is not None}
    key = _cache_key("videos", query, params) if use_cache else None
    if key:
        if hit := _cache_get(key):
            return hit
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
def ba7s_news_search(query: str, max_results: int = 10, region: str = "us-en",
    safesearch: str = "moderate", timelimit: str | None = None,
    page: int = 1, backend: str = "auto",
    proxy: str | None = None,     timeout: int = 10,
    proxy_host: str | None = None, proxy_port: int | None = None,
    proxy_user: str | None = None, proxy_pass: str | None = None,
    proxy_scheme: str = "http", use_tor: bool = False,
    use_cache: bool = True) -> str:
    """News search across bing, duckduckgo, yahoo. timelimit: d/w/m for recency."""
    proxy = _resolve_proxy(proxy, proxy_host, proxy_port, proxy_user, proxy_pass, proxy_scheme, use_tor)
    return _cached("news", query, max_results, use_cache=use_cache,
        proxy=proxy, timeout=timeout,
        region=region, safesearch=safesearch, timelimit=timelimit,
        page=page, backend=backend)

@mcp.tool()
def ba7s_extract(url: str, fmt: str = "text_markdown",
    proxy: str | None = None,     timeout: int = 10,
    proxy_host: str | None = None, proxy_port: int | None = None,
    proxy_user: str | None = None, proxy_pass: str | None = None,
    proxy_scheme: str = "http", use_tor: bool = False,
    use_cache: bool = True) -> str:
    """Extract content from any URL. fmt: text_markdown/text_plain/text_rich/text/content."""
    proxy = _resolve_proxy(proxy, proxy_host, proxy_port, proxy_user, proxy_pass, proxy_scheme, use_tor)
    key = _cache_key("extract", url, {"fmt": fmt, "proxy": proxy}) if use_cache else None
    if key:
        if hit := _cache_get(key):
            return hit
    with _ddgs(proxy, timeout) as d:
        result = _out(d.extract(url, fmt=fmt))
    if key:
        _cache_put(key, result)
    return result

@mcp.tool()
def ba7s_cache_stats() -> str:
    """Show cache entries/TTL/max. No params."""
    return _out(_cache_stats())

@mcp.tool()
def ba7s_cache_clear() -> str:
    """Clear all cached results. No params."""
    with _CACHE_LOCK:
        n = len(_CACHE)
        _CACHE.clear()
    return _out({"cleared": n})

if __name__ == "__main__":
    mcp.run()
