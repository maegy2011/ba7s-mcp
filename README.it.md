<div align="center">

# 🦆 ba7s-mcp

### Server MCP di metaricerca gratuito — 15 motori, zero chiavi API

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ba7s-mcp)

**Cerca web, immagini, notizie e video dal tuo assistente AI. Senza chiavi API. Senza tracciamento. Senza dipendenze esterne.**

*"ba7s" (بحث) significa "ricerca" in arabo egiziano* 🇪🇬

**🌍 Leggi nella tua lingua:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md) • [🇹🇷 Türkçe](README.tr.md) • [🇰🇷 한국어](README.ko.md) • [🇮🇩 Indonesia](README.id.md) • [🇧🇩 বাংলা](README.bn.md) • [🇮🇹 Italiano](README.it.md)

</div>

---

## ✨ Funzionalità

- 🆓 **100% gratis** — senza chiavi API, registrazione o quote
- 📦 **Autonomo** — libreria integrata nel repo, zero dipendenza PyPI `ddgs`
- 🔍 **15 motori attivi** — bing, brave, duckduckgo, grokipedia, mojeek, startpage, wikipedia, yahoo, yandex (testo) + immagini/notizie/video
- 🎬 **Fallback YouTube** — la ricerca video passa auto a YouTube diretto via `yt-dlp` se DDG limita
- 🔒 **Pronto privacy** — proxy (URL/parti/auth), Tor e env var in ogni tool
- ⚡ **Veloce** — cache TTL thread-safe (0.4s → 0.0s su ripetute) + tool gestione
- 🛠️ **3 interfacce** — server MCP, CLI e REST API dallo stesso codice

## 🛠️ Strumenti

| Icona | Strumento | Descrizione |
|------|------|-------------|
| 📝 | `ba7s_text_search` | Ricerca web — 9 backend, filtri regione/sicurezza/data/pagina |
| 🖼️ | `ba7s_image_search` | Ricerca immagini — filtri dimensione/colore/tipo/layout/licenza |
| 🎬 | `ba7s_video_search` | Ricerca video — DDG + fallback YouTube auto (`source`) |
| 📰 | `ba7s_news_search` | Ricerca notizie — filtro data (g/s/m) |
| 🔗 | `ba7s_extract` | Estrae contenuto pulito da qualsiasi URL (5 formati) |
| 📊 | `ba7s_cache_stats` | Statistiche cache |
| 🧹 | `ba7s_cache_clear` | Svuota tutta la cache |

Ogni ricerca accetta: `proxy`, `proxy_host/port/user/pass/scheme`, `use_tor`, `timeout`, `use_cache`.

## 📦 Installazione

```bash
git clone https://github.com/maegy2011/ba7s-mcp.git
cd ba7s-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ Setup MCP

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

## 💻 CLI

```bash
source .venv/bin/activate

ba7s version
ba7s text -q "Roma" -m 5
ba7s images -q "Colosseo" -m 3
ba7s news -q "Italia" -m 5
ba7s extract -u "https://example.com"

# salva CSV/JSON
ba7s text -q "Roma" -m 5 -o results.json

# con proxy
ba7s text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 Server API

```bash
source .venv/bin/activate

python run_api.py          # primo piano
python run_api.py -d       # sfondo
python run_api.py -s       # ferma sfondo
```

| Metodo | Endpoint | Descrizione |
|--------|----------|-------------|
| GET | `/health` | Salute |
| POST/GET | `/search/text` | Ricerca web |
| POST/GET | `/search/images` | Ricerca immagini |
| POST/GET | `/search/news` | Ricerca notizie |
| POST/GET | `/search/videos` | Ricerca video |
| POST/GET | `/extract` | Estrazione URL |

Swagger UI completa su `/docs` durante esecuzione.

## 🔒 Proxy e privacy

```python
# 1. URL completa
ba7s_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. Da parti (password da env)
ba7s_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # legge DDG_PROXY_PASS

# 3. Tor
ba7s_text_search("query", use_tor=True)  # o proxy="tb"

# 4. Variabili ambiente
export DDGS_PROXY="socks5h://127.0.0.1:9150"
export DDG_PROXY_HOST="myserver.com"
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"
export DDG_USE_TOR="1"
```

Priorità: URL esplicita → parti → Tor → env → diretto.

## ⚡ Cache

```python
ba7s_text_search("query")                    # cache 1h default
ba7s_text_search("query", use_cache=False)   # fresco
ba7s_cache_stats()
ba7s_cache_clear()
```

```bash
export DDG_CACHE_TTL="1800"
export DDG_CACHE_MAX="1000"
export DDG_CACHE_TTL="0"      # disabilita
```

## 📄 Licenza

MIT — vedi [LICENSE](LICENSE). `ddgs` integrato © deedy5 (MIT) — vedi [LICENSE-ddgs.md](LICENSE-ddgs.md).

---

<div align="center">

**🦆🔍 Fatto con ❤️ per la ricerca privata**

</div>
