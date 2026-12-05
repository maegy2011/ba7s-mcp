<div align="center">

# 🦆 ba7s-mcp

### Servidor MCP de metabúsqueda gratuito — 15 motores, cero claves API

*"ba7s" (بحث) significa "búsqueda" en árabe egipcio 🇪🇬*

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ba7s-mcp)

**Busca web, imágenes, noticias y video desde tu asistente IA. Sin claves API. Sin rastreo. Sin dependencia externa.**

**🌍 Lee en tu idioma:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md) • [🇹🇷 Türkçe](README.tr.md) • [🇰🇷 한국어](README.ko.md) • [🇮🇩 Indonesia](README.id.md) • [🇧🇩 বাংলা](README.bn.md) • [🇮🇹 Italiano](README.it.md)

</div>

---

## ✨ Características

- 🆓 **100% gratis** — sin claves API, sin registro, sin cuotas
- 📦 **Autocontenido** — biblioteca de búsqueda integrada, cero dependencia PyPI de `ddgs`
- 🔍 **15 motores activos** — bing, brave, duckduckgo, grokipedia, mojeek, startpage, wikipedia, yahoo, yandex (texto) + imágenes/noticias/video
- 🎬 **Respaldo YouTube** — la búsqueda de video cambia automáticamente a YouTube directo vía `yt-dlp` si DDG limita
- 🔒 **Privacidad lista** — proxy (URL/partes/auth), Tor y variables de entorno en cada herramienta
- ⚡ **Rápido** — caché TTL segura para hilos (0.4s → 0.0s en repetidas) + herramientas de gestión
- 🛠️ **3 interfaces** — servidor MCP, CLI y API REST del mismo código

## 🛠️ Herramientas

| Icono | Herramienta | Descripción |
|------|------|-------------|
| 📝 | `ba7s_text_search` | Búsqueda web — 9 backends, filtros región/seguridad/fecha/página |
| 🖼️ | `ba7s_image_search` | Búsqueda imágenes — filtros tamaño/color/tipo/diseño/licencia |
| 🎬 | `ba7s_video_search` | Búsqueda video — DDG + respaldo YouTube (`source`) |
| 📰 | `ba7s_news_search` | Búsqueda noticias — filtro fecha (d/s/m) |
| 🔗 | `ba7s_extract` | Extrae contenido limpio de cualquier URL (5 formatos) |
| 📊 | `ba7s_cache_stats` | Estadísticas de caché |
| 🧹 | `ba7s_cache_clear` | Limpia todo el caché |

Cada búsqueda acepta: `proxy`, `proxy_host/port/user/pass/scheme`, `use_tor`, `timeout`, `use_cache`.

## 📦 Instalación

```bash
git clone https://github.com/maegy2011/ba7s-mcp.git
cd ba7s-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ Configuración MCP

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
ba7s text -q "Madrid" -m 5
ba7s images -q "Sagrada Familia" -m 3
ba7s news -q "España" -m 5
ba7s extract -u "https://example.com"

# guardar CSV/JSON
ba7s text -q "Madrid" -m 5 -o results.json

# con proxy
ba7s text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 Servidor API

```bash
source .venv/bin/activate

python run_api.py          # primer plano
python run_api.py -d       # fondo
python run_api.py -s       # detener fondo
```

| Método | Ruta | Descripción |
|--------|----------|-------------|
| GET | `/health` | Salud |
| POST/GET | `/search/text` | Búsqueda web |
| POST/GET | `/search/images` | Búsqueda imágenes |
| POST/GET | `/search/news` | Búsqueda noticias |
| POST/GET | `/search/videos` | Búsqueda video |
| POST/GET | `/extract` | Extracción URL |

Swagger UI completo en `/docs`.

## 🔒 Proxy y privacidad

```python
# 1. URL completa
ba7s_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. Por partes (contraseña desde variable de entorno)
ba7s_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # lee DDG_PROXY_PASS

# 3. Tor
ba7s_text_search("query", use_tor=True)  # o proxy="tb"

# 4. Variables de entorno
export DDGS_PROXY="socks5h://127.0.0.1:9150"
export DDG_PROXY_HOST="myserver.com"
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"
export DDG_USE_TOR="1"
```

Prioridad: URL explícita → partes → Tor → variables → directo.

## ⚡ Caché

```python
ba7s_text_search("query")                    # caché 1h por defecto
ba7s_text_search("query", use_cache=False)   # fresco
ba7s_cache_stats()
ba7s_cache_clear()
```

```bash
export DDG_CACHE_TTL="1800"
export DDG_CACHE_MAX="1000"
export DDG_CACHE_TTL="0"      # desactivar
```

## 📄 Licencia

MIT — ver [LICENSE](LICENSE). `ddgs` integrado © deedy5 (MIT) — ver [LICENSE-ddgs.md](LICENSE-ddgs.md).

---

<div align="center">

**🦆🔍 Hecho con ❤️ para la búsqueda privada**

</div>
