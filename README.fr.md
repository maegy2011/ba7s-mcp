<div align="center">

# 🦆 ba7s-mcp

### Serveur MCP de métarecherche gratuit — 15 moteurs, zéro clé API

*"ba7s" (بحث) signifie "recherche" en arabe égyptien 🇪🇬*

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ba7s-mcp)

**Cherchez web, images, actus et vidéo depuis votre assistant IA. Sans clé API. Sans pistage. Sans dépendance externe.**

**🌍 Lire dans votre langue :** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md) • [🇹🇷 Türkçe](README.tr.md) • [🇰🇷 한국어](README.ko.md) • [🇮🇩 Indonesia](README.id.md) • [🇧🇩 বাংলা](README.bn.md) • [🇮🇹 Italiano](README.it.md)

</div>

---

## ✨ Fonctionnalités

- 🆓 **100% gratuit** — sans clé API, sans inscription, sans quotas
- 📦 **Autonome** — bibliothèque intégrée au repo, zéro dépendance PyPI `ddgs`
- 🔍 **15 moteurs actifs** — bing, brave, duckduckgo, grokipedia, mojeek, startpage, wikipedia, yahoo, yandex (texte) + images/actus/vidéo
- 🎬 **Repli YouTube** — la recherche vidéo bascule auto vers YouTube direct via `yt-dlp` si DDG limite
- 🔒 **Prêt confidentialité** — proxy (URL/parties/auth), Tor et variables d'env sur chaque outil
- ⚡ **Rapide** — cache TTL thread-safe (0.4s → 0.0s en répétition) + outils de gestion
- 🛠️ **3 interfaces** — serveur MCP, CLI et API REST du même code

## 🛠️ Outils

| Icône | Outil | Description |
|------|------|-------------|
| 📝 | `ba7s_text_search` | Recherche web — 9 backends, filtres région/sécurité/date/page |
| 🖼️ | `ba7s_image_search` | Recherche images — filtres taille/couleur/type/mise en page/licence |
| 🎬 | `ba7s_video_search` | Recherche vidéo — DDG + repli YouTube auto (`source`) |
| 📰 | `ba7s_news_search` | Recherche actus — filtre date (j/s/m) |
| 🔗 | `ba7s_extract` | Extrait contenu propre de toute URL (5 formats) |
| 📊 | `ba7s_cache_stats` | Statistiques du cache |
| 🧹 | `ba7s_cache_clear` | Vide tout le cache |

Chaque recherche accepte : `proxy`, `proxy_host/port/user/pass/scheme`, `use_tor`, `timeout`, `use_cache`.

## 📦 Installation

```bash
git clone https://github.com/maegy2011/ba7s-mcp.git
cd ba7s-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ Config MCP

**Claude Desktop** (`claude_desktop_config.json`) :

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
ba7s text -q "Paris" -m 5
ba7s images -q "Tour Eiffel" -m 3
ba7s news -q "France" -m 5
ba7s extract -u "https://example.com"

# sauver CSV/JSON
ba7s text -q "Paris" -m 5 -o results.json

# avec proxy
ba7s text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 Serveur API

```bash
source .venv/bin/activate

python run_api.py          # avant-plan
python run_api.py -d       # arrière-plan
python run_api.py -s       # arrêter
```

| Méthode | Point | Description |
|--------|----------|-------------|
| GET | `/health` | Santé |
| POST/GET | `/search/text` | Recherche web |
| POST/GET | `/search/images` | Recherche images |
| POST/GET | `/search/news` | Recherche actus |
| POST/GET | `/search/videos` | Recherche vidéo |
| POST/GET | `/extract` | Extraction URL |

Swagger UI complet sur `/docs`.

## 🔒 Proxy et confidentialité

```python
# 1. URL complète
ba7s_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. Par parties (mot de passe depuis env)
ba7s_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # lit DDG_PROXY_PASS

# 3. Tor
ba7s_text_search("query", use_tor=True)  # ou proxy="tb"

# 4. Variables d'environnement
export DDGS_PROXY="socks5h://127.0.0.1:9150"
export DDG_PROXY_HOST="myserver.com"
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"
export DDG_USE_TOR="1"
```

Priorité : URL explicite → parties → Tor → env → direct.

## ⚡ Cache

```python
ba7s_text_search("query")                    # cache 1h par défaut
ba7s_text_search("query", use_cache=False)   # frais
ba7s_cache_stats()
ba7s_cache_clear()
```

```bash
export DDG_CACHE_TTL="1800"
export DDG_CACHE_MAX="1000"
export DDG_CACHE_TTL="0"      # désactiver
```

## 📄 Licence

MIT — voir [LICENSE](LICENSE). `ddgs` intégré © deedy5 (MIT) — voir [LICENSE-ddgs.md](LICENSE-ddgs.md).

---

<div align="center">

**🦆🔍 Fait avec ❤️ pour la recherche privée**

</div>
