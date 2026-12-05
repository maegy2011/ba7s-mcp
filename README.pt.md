<div align="center">

# 🦆 ba7s-mcp

### Servidor MCP de metabusca gratuito — 15 motores, zero chaves API

*"ba7s" (بحث) significa "busca" em árabe egípcio 🇪🇬*

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ba7s-mcp)

**Busque web, imagens, notícias e vídeo do seu assistente IA. Sem chaves API. Sem rastreamento. Sem dependência externa.**

**🌍 Leia no seu idioma:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md) • [🇹🇷 Türkçe](README.tr.md) • [🇰🇷 한국어](README.ko.md) • [🇮🇩 Indonesia](README.id.md) • [🇧🇩 বাংলা](README.bn.md) • [🇮🇹 Italiano](README.it.md)

</div>

---

## ✨ Recursos

- 🆓 **100% grátis** — sem chaves API, sem cadastro, sem cotas
- 📦 **Autocontido** — biblioteca embutida no repo, zero dependência PyPI `ddgs`
- 🔍 **15 motores ativos** — bing, brave, duckduckgo, grokipedia, mojeek, startpage, wikipedia, yahoo, yandex (texto) + imagens/notícias/vídeo
- 🎬 **Fallback YouTube** — busca de vídeo alterna auto para YouTube direto via `yt-dlp` se DDG limitar
- 🔒 **Privacidade pronta** — proxy (URL/partes/auth), Tor e env vars em cada ferramenta
- ⚡ **Rápido** — cache TTL thread-safe (0.4s → 0.0s em repetidas) + ferramentas de gestão
- 🛠️ **3 interfaces** — servidor MCP, CLI e API REST do mesmo código

## 🛠️ Ferramentas

| Ícone | Ferramenta | Descrição |
|------|------|-------------|
| 📝 | `ba7s_text_search` | Busca web — 9 backends, filtros região/segurança/data/página |
| 🖼️ | `ba7s_image_search` | Busca imagens — filtros tamanho/cor/tipo/layout/licença |
| 🎬 | `ba7s_video_search` | Busca vídeo — DDG + fallback YouTube (`source`) |
| 📰 | `ba7s_news_search` | Busca notícias — filtro data (d/s/m) |
| 🔗 | `ba7s_extract` | Extrai conteúdo limpo de qualquer URL (5 formatos) |
| 📊 | `ba7s_cache_stats` | Estatísticas do cache |
| 🧹 | `ba7s_cache_clear` | Limpa todo o cache |

Cada busca aceita: `proxy`, `proxy_host/port/user/pass/scheme`, `use_tor`, `timeout`, `use_cache`.

## 📦 Instalação

```bash
git clone https://github.com/maegy2011/ba7s-mcp.git
cd ba7s-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ Config MCP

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
ba7s text -q "São Paulo" -m 5
ba7s images -q "Cristo Redentor" -m 3
ba7s news -q "Brasil" -m 5
ba7s extract -u "https://example.com"

# salvar CSV/JSON
ba7s text -q "São Paulo" -m 5 -o results.json

# com proxy
ba7s text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 Servidor API

```bash
source .venv/bin/activate

python run_api.py          # frente
python run_api.py -d       # fundo
python run_api.py -s       # parar fundo
```

| Método | Rota | Descrição |
|--------|----------|-------------|
| GET | `/health` | Saúde |
| POST/GET | `/search/text` | Busca web |
| POST/GET | `/search/images` | Busca imagens |
| POST/GET | `/search/news` | Busca notícias |
| POST/GET | `/search/videos` | Busca vídeo |
| POST/GET | `/extract` | Extração URL |

Swagger UI completo em `/docs`.

## 🔒 Proxy e privacidade

```python
# 1. URL completa
ba7s_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. Por partes (senha do env)
ba7s_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # lê DDG_PROXY_PASS

# 3. Tor
ba7s_text_search("query", use_tor=True)  # ou proxy="tb"

# 4. Variáveis de ambiente
export DDGS_PROXY="socks5h://127.0.0.1:9150"
export DDG_PROXY_HOST="myserver.com"
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"
export DDG_USE_TOR="1"
```

Prioridade: URL explícita → partes → Tor → env → direto.

## ⚡ Cache

```python
ba7s_text_search("query")                    # cache 1h padrão
ba7s_text_search("query", use_cache=False)   # fresco
ba7s_cache_stats()
ba7s_cache_clear()
```

```bash
export DDG_CACHE_TTL="1800"
export DDG_CACHE_MAX="1000"
export DDG_CACHE_TTL="0"      # desativar
```

## 📄 Licença

MIT — ver [LICENSE](LICENSE). `ddgs` embutido © deedy5 (MIT) — ver [LICENSE-ddgs.md](LICENSE-ddgs.md).

---

<div align="center">

**🦆🔍 Feito com ❤️ para busca privada**

</div>
