<div align="center">

# 🦆 ddg-mcp

### मुफ्त मेटासर्च MCP सर्वर — 15 इंजन, शून्य API कुंजी

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ddg-mcp)

**अपने AI सहायक से वेब, चित्र, समाचार और वीडियो खोजें। कोई API कुंजी नहीं। कोई ट्रैकिंग नहीं। कोई बाहरी निर्भरता नहीं।**

**🌍 अपनी भाषा में पढ़ें:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md)

</div>

---

## ✨ विशेषताएं

- 🆓 **100% मुफ्त** — कोई API कुंजी, पंजीकरण या कोटा नहीं
- 📦 **स्व-निहित** — खोज लाइब्रेरी रेपो में अंतर्निहित, `ddgs` PyPI पर शून्य निर्भरता
- 🔍 **15 लाइव इंजन** — bing, brave, duckduckgo, grokipedia, mojeek, startpage, wikipedia, yahoo, yandex (टेक्स्ट) + चित्र/समाचार/वीडियो
- 🎬 **YouTube फॉलबैक** — DDG सीमित होने पर वीडियो खोज स्वतः सीधे YouTube पर (`yt-dlp` द्वारा)
- 🔒 **गोपनीयता-तैयार** — प्रत्येक टूल पर प्रॉक्सी (URL/भाग/प्रमाणीकरण), Tor और env चर
- ⚡ **तेज़** — थ्रेड-सुरक्षित TTL कैश (दोहराए गए प्रश्नों पर 0.4s → 0.0s) + प्रबंधन टूल
- 🛠️ **3 इंटरफेस** — एक ही कोड से MCP सर्वर, CLI और REST API

## 🛠️ टूल

| आइकन | टूल | विवरण |
|------|------|-------------|
| 📝 | `ddg_text_search` | वेब खोज — 9 बैकएंड, क्षेत्र/सुरक्षा/समय/पृष्ठ फ़िल्टर |
| 🖼️ | `ddg_image_search` | चित्र खोज — आकार/रंग/प्रकार/लेआउट/लाइसेंस फ़िल्टर |
| 🎬 | `ddg_video_search` | वीडियो खोज — DDG + स्वतः YouTube फॉलबैक (`source`) |
| 📰 | `ddg_news_search` | समाचार खोज — समय फ़िल्टर (दिन/सप्ताह/माह) |
| 🔗 | `ddg_extract` | किसी भी URL से स्वच्छ सामग्री (5 प्रारूप) |
| 📊 | `ddg_cache_stats` | कैश आंकड़े |
| 🧹 | `ddg_cache_clear` | पूरा कैश साफ़ करें |

प्रत्येक खोज स्वीकार करता है: `proxy`, `proxy_host/port/user/pass/scheme`, `use_tor`, `timeout`, `use_cache`।

## 📦 स्थापना

```bash
git clone https://github.com/maegy2011/ddg-mcp.git
cd ddg-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ MCP सेटअप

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
ddgs text -q "दिल्ली" -m 5
ddgs images -q "ताजमहल" -m 3
ddgs news -q "भारत" -m 5
ddgs extract -u "https://example.com"

# CSV/JSON में सहेजें
ddgs text -q "दिल्ली" -m 5 -o results.json

# प्रॉक्सी के साथ
ddgs text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 API सर्वर

```bash
source .venv/bin/activate

python run_api.py          # अग्रभूमि
python run_api.py -d       # पृष्ठभूमि
python run_api.py -s       # पृष्ठभूमि रोकें
```

| विधि | एंडपॉइंट | विवरण |
|--------|----------|-------------|
| GET | `/health` | स्वास्थ्य जांच |
| POST/GET | `/search/text` | वेब खोज |
| POST/GET | `/search/images` | चित्र खोज |
| POST/GET | `/search/news` | समाचार खोज |
| POST/GET | `/search/videos` | वीडियो खोज |
| POST/GET | `/extract` | URL सामग्री निष्कर्षण |

चलने पर `/docs` पर पूर्ण Swagger UI।

## 🔒 प्रॉक्सी और गोपनीयता

```python
# 1. पूर्ण URL
ddg_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. भागों से (पासवर्ड env से)
ddg_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # DDG_PROXY_PASS पढ़ता है

# 3. Tor
ddg_text_search("query", use_tor=True)  # या proxy="tb"

# 4. पर्यावरण चर
export DDGS_PROXY="socks5h://127.0.0.1:9150"
export DDG_PROXY_HOST="myserver.com"
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"
export DDG_USE_TOR="1"
```

प्राथमिकता: स्पष्ट URL → भाग → Tor → env → सीधा।

## ⚡ कैश

```python
ddg_text_search("query")                    # डिफ़ॉल्ट 1 घंटे कैश
ddg_text_search("query", use_cache=False)   # ताज़ा
ddg_cache_stats()
ddg_cache_clear()
```

```bash
export DDG_CACHE_TTL="1800"
export DDG_CACHE_MAX="1000"
export DDG_CACHE_TTL="0"      # अक्षम करें
```

## 📄 लाइसेंस

MIT — देखें [LICENSE](LICENSE)। अंतर्निहित `ddgs` © deedy5 (MIT) — देखें [LICENSE-ddgs.md](LICENSE-ddgs.md)।

---

<div align="center">

**🦆🔍 निजी खोज के लिए ❤️ से बनाया गया**

</div>
