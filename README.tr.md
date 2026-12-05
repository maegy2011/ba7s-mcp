<div align="center">

# 🦆 ba7s-mcp

### Ücretsiz Metasearch MCP Sunucusu — 15 Motor, Sıfır API Anahtarı

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ba7s-mcp)

**Yapay zeka asistanınızdan web, görsel, haber ve video arayın. API anahtarı yok. Takip yok. Harici bağımlılık yok.**

*"ba7s" (بحث) Mısır Arapçasında "arama" demektir* 🇪🇬

**🌍 Dilinizde okuyun:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md) • [🇹🇷 Türkçe](README.tr.md) • [🇰🇷 한국어](README.ko.md) • [🇮🇩 Indonesia](README.id.md) • [🇧🇩 বাংলা](README.bn.md) • [🇮🇹 Italiano](README.it.md)

</div>

---

## ✨ Özellikler

- 🆓 **%100 ücretsiz** — API anahtarı, kayıt, kota yok
- 📦 **Kendine yeterli** — arama kütüphanesi repoda gömülü, `ddgs` PyPI bağımlılığı sıfır
- 🔍 **15 canlı motor** — bing, brave, duckduckgo, grokipedia, mojeek, startpage, wikipedia, yahoo, yandex (metin) + görsel/haber/video
- 🎬 **YouTube yedeği** — DDG kısıtlarsa video araması otomatik olarak `yt-dlp` ile doğrudan YouTube'a geçer
- 🔒 **Gizlilik hazır** — her araçta proxy (URL/parça/auth), Tor ve ortam değişkenleri
- ⚡ **Hızlı** — iş parçacığı güvenli TTL önbelleği (tekrarda 0.4sn → 0.0sn) + yönetim araçları
- 🛠️ **3 arayüz** — aynı koddan MCP sunucusu, CLI ve REST API

## 🛠️ Araçlar

| Simge | Araç | Açıklama |
|------|------|-------------|
| 📝 | `ba7s_text_search` | Web araması — 9 arka uç, bölge/güvenlik/zaman/sayfa filtreleri |
| 🖼️ | `ba7s_image_search` | Görsel arama — boyut/renk/tür/düzen/lisans filtreleri |
| 🎬 | `ba7s_video_search` | Video arama — DDG + otomatik YouTube yedeği (`source`) |
| 📰 | `ba7s_news_search` | Haber araması — zaman filtresi (g/h/a) |
| 🔗 | `ba7s_extract` | Herhangi bir URL'den temiz içerik (5 format) |
| 📊 | `ba7s_cache_stats` | Önbellek istatistikleri |
| 🧹 | `ba7s_cache_clear` | Tüm önbelleği temizle |

Her arama kabul eder: `proxy`, `proxy_host/port/user/pass/scheme`, `use_tor`, `timeout`, `use_cache`.

## 📦 Kurulum

```bash
git clone https://github.com/maegy2011/ba7s-mcp.git
cd ba7s-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ MCP Kurulumu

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
ba7s text -q "İstanbul" -m 5
ba7s images -q "Ayasofya" -m 3
ba7s news -q "Türkiye" -m 5
ba7s extract -u "https://example.com"

# CSV/JSON kaydet
ba7s text -q "İstanbul" -m 5 -o results.json

# proxy ile
ba7s text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 API Sunucusu

```bash
source .venv/bin/activate

python run_api.py          # ön plan
python run_api.py -d       # arka plan
python run_api.py -s       # arka planı durdur
```

| Yöntem | Uç | Açıklama |
|--------|----------|-------------|
| GET | `/health` | Sağlık |
| POST/GET | `/search/text` | Web araması |
| POST/GET | `/search/images` | Görsel arama |
| POST/GET | `/search/news` | Haber araması |
| POST/GET | `/search/videos` | Video araması |
| POST/GET | `/extract` | URL çıkarma |

Çalışırken `/docs` adresinde tam Swagger UI.

## 🔒 Proxy ve Gizlilik

```python
# 1. Tam URL
ba7s_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. Parçalardan (şifre env'den)
ba7s_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # DDG_PROXY_PASS okur

# 3. Tor
ba7s_text_search("query", use_tor=True)  # veya proxy="tb"

# 4. Ortam değişkenleri
export DDGS_PROXY="socks5h://127.0.0.1:9150"
export DDG_PROXY_HOST="myserver.com"
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"
export DDG_USE_TOR="1"
```

Öncelik: açık URL → parçalar → Tor → env → doğrudan.

## ⚡ Önbellek

```python
ba7s_text_search("query")                    # varsayılan 1sa önbellek
ba7s_text_search("query", use_cache=False)   # taze
ba7s_cache_stats()
ba7s_cache_clear()
```

```bash
export DDG_CACHE_TTL="1800"
export DDG_CACHE_MAX="1000"
export DDG_CACHE_TTL="0"      # devre dışı
```

## 📄 Lisans

MIT — bkz. [LICENSE](LICENSE). Gömülü `ddgs` © deedy5 (MIT) — bkz. [LICENSE-ddgs.md](LICENSE-ddgs.md).

---

<div align="center">

**🦆🔍 Özel arama için ❤️ ile yapıldı**

</div>
