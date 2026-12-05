<div align="center">

# 🦆 ddg-mcp

### Kostenloser Metasearch-MCP-Server — 15 Engines, keine API-Keys

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ddg-mcp)

**Web, Bilder, News & Video direkt vom KI-Assistenten suchen. Keine API-Keys. Kein Tracking. Keine externe Abhängigkeit.**

**🌍 In deiner Sprache lesen:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md)

</div>

---

## ✨ Funktionen

- 🆓 **100% kostenlos** — keine API-Keys, keine Registrierung, keine Quoten
- 📦 **Eigenständig** — Suchbibliothek im Repo integriert, null `ddgs`-PyPI-Abhängigkeit
- 🔍 **15 aktive Engines** — bing, brave, duckduckgo, grokipedia, mojeek, startpage, wikipedia, yahoo, yandex (Text) + Bilder/News/Video
- 🎬 **YouTube-Fallback** — Videosuche wechselt automatisch zu direktem YouTube via `yt-dlp` bei DDG-Limits
- 🔒 **Privatbereit** — Proxy (URL/Teile/Auth), Tor und Env-Variablen in jedem Tool
- ⚡ **Schnell** — Thread-sicherer TTL-Cache (0.4s → 0.0s bei Wiederholung) + Verwaltungstools
- 🛠️ **3 Schnittstellen** — MCP-Server, CLI und REST-API aus einem Code

## 🛠️ Tools

| Icon | Tool | Beschreibung |
|------|------|-------------|
| 📝 | `ddg_text_search` | Websuche — 9 Backends, Region/Sicherheit/Zeit/Seite-Filter |
| 🖼️ | `ddg_image_search` | Bildersuche — Größe/Farbe/Typ/Layout/Lizenz-Filter |
| 🎬 | `ddg_video_search` | Videosuche — DDG + Auto-YouTube-Fallback (`source`) |
| 📰 | `ddg_news_search` | Newssuche — Zeitfilter (T/W/M) |
| 🔗 | `ddg_extract` | Sauberen Inhalt von beliebiger URL extrahieren (5 Formate) |
| 📊 | `ddg_cache_stats` | Cache-Statistiken |
| 🧹 | `ddg_cache_clear` | Gesamten Cache leeren |

Jede Suche akzeptiert: `proxy`, `proxy_host/port/user/pass/scheme`, `use_tor`, `timeout`, `use_cache`.

## 📦 Installation

```bash
git clone https://github.com/maegy2011/ddg-mcp.git
cd ddg-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ MCP-Setup

**Claude Desktop** (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "ddg-mcp": {
      "command": "/path/to/ddg-mcp/.venv/bin/python",
      "args": ["/path/to/ddg-mcp/server.py"]
    }
  }
}
```

## 💻 CLI

```bash
source .venv/bin/activate

ddgs version
ddgs text -q "Berlin" -m 5
ddgs images -q "Brandenburger Tor" -m 3
ddgs news -q "Deutschland" -m 5
ddgs extract -u "https://example.com"

# CSV/JSON speichern
ddgs text -q "Berlin" -m 5 -o results.json

# mit Proxy
ddgs text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 API-Server

```bash
source .venv/bin/activate

python run_api.py          # Vordergrund
python run_api.py -d       # Hintergrund
python run_api.py -s       # Hintergrund stoppen
```

| Methode | Pfad | Beschreibung |
|--------|----------|-------------|
| GET | `/health` | Gesundheit |
| POST/GET | `/search/text` | Websuche |
| POST/GET | `/search/images` | Bildersuche |
| POST/GET | `/search/news` | Newssuche |
| POST/GET | `/search/videos` | Videosuche |
| POST/GET | `/extract` | URL-Extraktion |

Vollständige Swagger-UI unter `/docs`.

## 🔒 Proxy & Privatsphäre

```python
# 1. Vollständige URL
ddg_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. Aus Teilen (Passwort aus Env)
ddg_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # liest DDG_PROXY_PASS

# 3. Tor
ddg_text_search("query", use_tor=True)  # oder proxy="tb"

# 4. Umgebungsvariablen
export DDGS_PROXY="socks5h://127.0.0.1:9150"
export DDG_PROXY_HOST="myserver.com"
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"
export DDG_USE_TOR="1"
```

Priorität: explizite URL → Teile → Tor → Env → direkt.

## ⚡ Cache

```python
ddg_text_search("query")                    # 1h Cache Standard
ddg_text_search("query", use_cache=False)   # frisch
ddg_cache_stats()
ddg_cache_clear()
```

```bash
export DDG_CACHE_TTL="1800"
export DDG_CACHE_MAX="1000"
export DDG_CACHE_TTL="0"      # deaktivieren
```

## 📄 Lizenz

MIT — siehe [LICENSE](LICENSE). Integriertes `ddgs` © deedy5 (MIT) — siehe [LICENSE-ddgs.md](LICENSE-ddgs.md).

---

<div align="center">

**🦆🔍 Mit ❤️ für private Suche gemacht**

</div>
