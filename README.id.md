<div align="center">

# 🦆 ba7s-mcp

### Server MCP Metasearch Gratis — 15 Engine, Nol Kunci API

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ba7s-mcp)

**Cari web, gambar, berita & video langsung dari asisten AI. Tanpa kunci API. Tanpa pelacakan. Tanpa dependensi eksternal.**

*"ba7s" (بحث) berarti "pencarian" dalam bahasa Arab Mesir* 🇪🇬

**🌍 Baca dalam bahasamu:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md) • [🇹🇷 Türkçe](README.tr.md) • [🇰🇷 한국어](README.ko.md) • [🇮🇩 Indonesia](README.id.md) • [🇧🇩 বাংলা](README.bn.md) • [🇮🇹 Italiano](README.it.md)

</div>

---

## ✨ Fitur

- 🆓 **100% gratis** — tanpa kunci API, pendaftaran, atau kuota
- 📦 **Mandiri** — library pencarian tertanam di repo, nol dependensi PyPI `ddgs`
- 🔍 **15 engine aktif** — bing, brave, duckduckgo, grokipedia, mojeek, startpage, wikipedia, yahoo, yandex (teks) + gambar/berita/video
- 🎬 **Fallback YouTube** — pencarian video otomatis beralih ke YouTube langsung via `yt-dlp` saat DDG dibatasi
- 🔒 **Siap privasi** — proxy (URL/bagian/auth), Tor, dan env var di setiap tool
- ⚡ **Cepat** — cache TTL thread-safe (0.4dtk → 0.0dtk untuk query berulang) + tool manajemen
- 🛠️ **3 antarmuka** — server MCP, CLI, dan REST API dari kode yang sama

## 🛠️ Tools

| Ikon | Tool | Deskripsi |
|------|------|-------------|
| 📝 | `ba7s_text_search` | Cari web — 9 backend, filter wilayah/keamanan/waktu/halaman |
| 🖼️ | `ba7s_image_search` | Cari gambar — filter ukuran/warna/tipe/tata letak/lisensi |
| 🎬 | `ba7s_video_search` | Cari video — DDG + fallback YouTube otomatis (`source`) |
| 📰 | `ba7s_news_search` | Cari berita — filter waktu (h/m/b) |
| 🔗 | `ba7s_extract` | Ekstrak konten bersih dari URL apapun (5 format) |
| 📊 | `ba7s_cache_stats` | Statistik cache |
| 🧹 | `ba7s_cache_clear` | Hapus semua cache |

Setiap pencarian mendukung: `proxy`, `proxy_host/port/user/pass/scheme`, `use_tor`, `timeout`, `use_cache`.

## 📦 Instalasi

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
ba7s text -q "Jakarta" -m 5
ba7s images -q "Borobudur" -m 3
ba7s news -q "Indonesia" -m 5
ba7s extract -u "https://example.com"

# simpan CSV/JSON
ba7s text -q "Jakarta" -m 5 -o results.json

# dengan proxy
ba7s text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 Server API

```bash
source .venv/bin/activate

python run_api.py          # depan
python run_api.py -d       # belakang
python run_api.py -s       # hentikan belakang
```

| Metode | Endpoint | Deskripsi |
|--------|----------|-------------|
| GET | `/health` | Kesehatan |
| POST/GET | `/search/text` | Cari web |
| POST/GET | `/search/images` | Cari gambar |
| POST/GET | `/search/news` | Cari berita |
| POST/GET | `/search/videos` | Cari video |
| POST/GET | `/extract` | Ekstrak URL |

Swagger UI lengkap di `/docs` saat berjalan.

## 🔒 Proxy & Privasi

```python
# 1. URL penuh
ba7s_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. Dari bagian (password dari env)
ba7s_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # baca DDG_PROXY_PASS

# 3. Tor
ba7s_text_search("query", use_tor=True)  # atau proxy="tb"

# 4. Environment variables
export DDGS_PROXY="socks5h://127.0.0.1:9150"
export DDG_PROXY_HOST="myserver.com"
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"
export DDG_USE_TOR="1"
```

Prioritas: URL eksplisit → bagian → Tor → env → langsung.

## ⚡ Cache

```python
ba7s_text_search("query")                    # cache 1 jam default
ba7s_text_search("query", use_cache=False)   # segar
ba7s_cache_stats()
ba7s_cache_clear()
```

```bash
export DDG_CACHE_TTL="1800"
export DDG_CACHE_MAX="1000"
export DDG_CACHE_TTL="0"      # nonaktifkan
```

## 📄 Lisensi

MIT — lihat [LICENSE](LICENSE). `ddgs` tertanam © deedy5 (MIT) — lihat [LICENSE-ddgs.md](LICENSE-ddgs.md).

---

<div align="center">

**🦆🔍 Dibuat dengan ❤️ untuk pencarian privat**

</div>
