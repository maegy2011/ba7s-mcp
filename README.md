<div align="center">

# 🦆 ba7s-mcp

### Free Metasearch MCP Server — 15 Engines, Zero API Keys

*"ba7s" (بحث) is Egyptian Arabic for "search"*

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ba7s-mcp)

**Search the web, images, news & video — right from your AI assistant. No API keys. No tracking. No external search dependency.**

[Features](#-features) • [Tools](#️-tools) • [Install](#-installation) • [MCP](#️-mcp-setup) • [CLI](#-cli) • [API](#-api-server) • [Proxy](#-proxy--privacy) • [Cache](#-cache)

**🌍 Read in your language:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md) • [🇹🇷 Türkçe](README.tr.md) • [🇰🇷 한국어](README.ko.md) • [🇮🇩 Indonesia](README.id.md) • [🇧🇩 বাংলা](README.bn.md) • [🇮🇹 Italiano](README.it.md)

</div>

---

## ✨ Features

- 🆓 **100% free** — no API keys, no sign-up, no quotas
- 📦 **Self-contained** — search library vendored in-repo, zero `ddgs` PyPI dependency
- 🔍 **15 live engines** — bing, brave, duckduckgo, grokipedia, mojeek, startpage, wikipedia, yahoo, yandex (text) + images/news/videos
- 🎬 **YouTube fallback** — video search auto-falls back to direct YouTube via `yt-dlp` when DDG rate-limits
- 🔒 **Privacy-ready** — proxy (URL/parts/auth), Tor, and env-var config on every tool
- ⚡ **Fast** — thread-safe TTL cache (0.4s → 0.0s on repeat queries) + cache management tools
- 🛠️ **3 interfaces** — MCP server, CLI, and REST API from one codebase

## 🛠️ Tools

| Icon | Tool | Description |
|------|------|-------------|
| 📝 | `ba7s_text_search` | Web search — 9 backends, region/safesearch/timelimit/page/backend filters |
| 🖼️ | `ba7s_image_search` | Image search — size/color/type/layout/license filters |
| 🎬 | `ba7s_video_search` | Video search — DDG + auto YouTube fallback (`source` param) |
| 📰 | `ba7s_news_search` | News search — timelimit (d/w/m) for recency |
| 🔗 | `ba7s_extract` | Extract clean content from any URL (5 formats) |
| 📊 | `ba7s_cache_stats` | Cache entries, TTL, max size |
| 🧹 | `ba7s_cache_clear` | Clear all cached results |

Every search tool accepts: `proxy`, `proxy_host/port/user/pass/scheme`, `use_tor`, `timeout`, `use_cache`.

## 📦 Installation

```bash
git clone https://github.com/maegy2011/ba7s-mcp.git
cd ba7s-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ MCP Setup

**Claude Desktop** (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "ba7s-mcp": {
      "command": "/path/to/ba7s-mcp/.venv/bin/python",
      "args": ["/path/to/ba7s-mcp/server.py"]
    }
  }
}
```

**OpenClaw** (`openclaw.json`): same format ☝️

## 💻 CLI

```bash
source .venv/bin/activate

ba7s version
ba7s text -q "Cairo" -m 5
ba7s images -q "pyramids" -m 3
ba7s videos -q "documentary" -m 3
ba7s news -q "Egypt" -m 5
ba7s extract -u "https://example.com"

# save to CSV/JSON
ba7s text -q "Cairo" -m 5 -o results.json

# with proxy
ba7s text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 API Server

```bash
source .venv/bin/activate

python run_api.py          # foreground
python run_api.py -d       # background
python run_api.py -s       # stop background
python run_api.py --host 127.0.0.1 --port 9000
```

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| POST/GET | `/search/text` | Web search |
| POST/GET | `/search/images` | Image search |
| POST/GET | `/search/news` | News search |
| POST/GET | `/search/videos` | Video search (DDG + YouTube fallback) |
| POST/GET | `/extract` | URL content extraction |

Full Swagger UI at `/docs` when running.

## 🔒 Proxy & Privacy

Every search tool supports four proxy modes:

```python
# 1. Full URL (any tool)
ba7s_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. Parts (keeps credentials out of call logs)
ba7s_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # reads DDG_PROXY_PASS

# 3. Tor
ba7s_text_search("query", use_tor=True)  # or proxy="tb"

# 4. Environment (zero per-call config)
export DDGS_PROXY="socks5h://127.0.0.1:9150"       # full URL
# or
export DDG_PROXY_HOST="myserver.com"                 # parts
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"                       # API-key style
export DDG_USE_TOR="1"                               # Tor for everything
```

Priority: explicit URL → parts → Tor flag → env vars → direct.

## ⚡ Cache

Thread-safe in-memory TTL cache on all tools:

```python
ba7s_text_search("query")                    # cached 1h by default
ba7s_text_search("query", use_cache=False)   # fresh, bypass cache
ba7s_cache_stats()                           # entries, TTL, max
ba7s_cache_clear()                           # wipe cache
```

```bash
export DDG_CACHE_TTL="1800"   # 30 min (default 3600)
export DDG_CACHE_MAX="1000"   # entries (default 500)
export DDG_CACHE_TTL="0"      # disable globally
```

Cache keys are SHA256-hashed — credentials never stored in plaintext.

## 🏗️ Architecture

```
ddg-mcp/
├── server.py          # MCP server (7 tools, cache, proxy, YouTube fallback)
├── run_api.py         # REST API launcher (foreground/background)
├── ddgs_cli.py        # CLI entry point
├── vendor/ddgs/       # Vendored search library (MIT, self-contained)
├── requirements.txt   # mcp, primp, lxml, click, fastapi, uvicorn, yt-dlp
└── pyproject.toml     # pip-installable (ddgs command)
```

No `ddgs` PyPI dependency — the library lives in `vendor/` with full attribution in [LICENSE-ddgs.md](LICENSE-ddgs.md).

## 📄 License

MIT — see [LICENSE](LICENSE). Vendored `ddgs` © deedy5 (MIT) — see [LICENSE-ddgs.md](LICENSE-ddgs.md).

## 🤝 Contributing

We welcome all contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

- 🐛 [Report a bug](https://github.com/maegy2011/ba7s-mcp/issues/new/choose)
- 💡 [Request a feature](https://github.com/maegy2011/ba7s-mcp/issues/new/choose)
- 💬 [Ask a question](https://github.com/maegy2011/ba7s-mcp/discussions)
- 🔒 [Report a vulnerability](https://github.com/maegy2011/ba7s-mcp/security/advisories/new) (private)

## ⭐ Star History

If you find this useful, give it a star — it helps others discover the project!

[![Star History Chart](https://api.star-history.com/svg?repos=maegy2011/ba7s-mcp&type=date&legend=top-left)](https://www.star-history.com/#maegy2011/ba7s-mcp&type=date&legend=top-left)

---

<div align="center">

**🦆🔍 Made with ❤️ for private search**

</div>
