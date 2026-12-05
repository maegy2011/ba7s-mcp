<div align="center">

# 🦆 ba7s-mcp

### বিনামূল্যে মেটাসার্চ MCP সার্ভার — ১৫ ইঞ্জিন, শূন্য API কী

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ba7s-mcp)

**আপনার AI সহকারী থেকে সরাসরি ওয়েব, ছবি, খবর ও ভিডিও খুঁজুন। কোন API কী নেই। কোন ট্র্যাকিং নেই। কোন বাহ্যিক নির্ভরতা নেই।**

*"ba7s" (بحث) মিশরীয় আরবিতে "অনুসন্ধান" অর্থ* 🇪🇬

**🌍 আপনার ভাষায় পড়ুন:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md) • [🇹🇷 Türkçe](README.tr.md) • [🇰🇷 한국어](README.ko.md) • [🇮🇩 Indonesia](README.id.md) • [🇧🇩 বাংলা](README.bn.md) • [🇮🇹 Italiano](README.it.md)

</div>

---

## ✨ বৈশিষ্ট্য

- 🆓 **১০০% বিনামূল্যে** — কোন API কী, নিবন্ধন বা কোটা নেই
- 📦 **স্বয়ংসম্পূর্ণ** — সার্চ লাইব্রেরি রেপোতে অন্তর্নির্মিত, `ddgs` PyPI-এর উপর শূন্য নির্ভরতা
- 🔍 **১৫টি লাইভ ইঞ্জিন** — bing, brave, duckduckgo, grokipedia, mojeek, startpage, wikipedia, yahoo, yandex (টেক্সট) + ছবি/খবর/ভিডিও
- 🎬 **YouTube ফলব্যাক** — DDG সীমিত হলে ভিডিও সার্চ স্বয়ংক্রিয়ভাবে সরাসরি YouTube-এ যায় (`yt-dlp` দ্বারা)
- 🔒 **গোপনীয়তা-প্রস্তুত** — প্রতিটি টুলে প্রক্সি (URL/অংশ/auth), Tor এবং env ভেরিয়েবল
- ⚡ **দ্রুত** — থ্রেড-নিরাপদ TTL ক্যাশ (পুনরাবৃত্তিতে ০.৪সে → ০.০সে) + ব্যবস্থাপনা টুল
- 🛠️ **৩টি ইন্টারফেস** — একই কোড থেকে MCP সার্ভার, CLI এবং REST API

## 🛠️ টুলসমূহ

| আইকন | টুল | বিবরণ |
|------|------|-------------|
| 📝 | `ba7s_text_search` | ওয়েব সার্চ — ৯ ব্যাকএন্ড, অঞ্চল/নিরাপত্তা/সময়/পৃষ্ঠা ফিল্টার |
| 🖼️ | `ba7s_image_search` | ছবি সার্চ — আকার/রঙ/ধরন/লেআউট/লাইসেন্স ফিল্টার |
| 🎬 | `ba7s_video_search` | ভিডিও সার্চ — DDG + স্বয়ংক্রিয় YouTube ফলব্যাক (`source`) |
| 📰 | `ba7s_news_search` | খবর সার্চ — সময় ফিল্টার (দিন/সপ্তাহ/মাস) |
| 🔗 | `ba7s_extract` | যেকোনো URL থেকে পরিষ্কার কন্টেন্ট (৫ ফরম্যাট) |
| 📊 | `ba7s_cache_stats` | ক্যাশ পরিসংখ্যান |
| 🧹 | `ba7s_cache_clear` | সম্পূর্ণ ক্যাশ মুছুন |

প্রতিটি সার্চ সমর্থন করে: `proxy`, `proxy_host/port/user/pass/scheme`, `use_tor`, `timeout`, `use_cache`।

## 📦 ইনস্টলেশন

```bash
git clone https://github.com/maegy2011/ba7s-mcp.git
cd ba7s-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ MCP সেটআপ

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
ba7s text -q "ঢাকা" -m 5
ba7s images -q "লালবাগ" -m 3
ba7s news -q "বাংলাদেশ" -m 5
ba7s extract -u "https://example.com"

# CSV/JSON সংরক্ষণ
ba7s text -q "ঢাকা" -m 5 -o results.json

# প্রক্সি সহ
ba7s text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 API সার্ভার

```bash
source .venv/bin/activate

python run_api.py          # সামনে
python run_api.py -d       # পেছনে
python run_api.py -s       # পেছন বন্ধ করুন
```

| পদ্ধতি | এন্ডপয়েন্ট | বিবরণ |
|--------|----------|-------------|
| GET | `/health` | স্বাস্থ্য |
| POST/GET | `/search/text` | ওয়েব সার্চ |
| POST/GET | `/search/images` | ছবি সার্চ |
| POST/GET | `/search/news` | খবর সার্চ |
| POST/GET | `/search/videos` | ভিডিও সার্চ |
| POST/GET | `/extract` | URL নিষ্কাশন |

চলাকালীন `/docs`-এ সম্পূর্ণ Swagger UI।

## 🔒 প্রক্সি ও গোপনীয়তা

```python
# 1. পূর্ণ URL
ba7s_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. অংশ থেকে (পাসওয়ার্ড env থেকে)
ba7s_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # DDG_PROXY_PASS পড়ে

# 3. Tor
ba7s_text_search("query", use_tor=True)  # বা proxy="tb"

# 4. পরিবেশ ভেরিয়েবল
export DDGS_PROXY="socks5h://127.0.0.1:9150"
export DDG_PROXY_HOST="myserver.com"
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"
export DDG_USE_TOR="1"
```

অগ্রাধিকার: স্পষ্ট URL → অংশ → Tor → env → সরাসরি।

## ⚡ ক্যাশ

```python
ba7s_text_search("query")                    # ডিফল্ট ১ঘণ্টা ক্যাশ
ba7s_text_search("query", use_cache=False)   # তাজা
ba7s_cache_stats()
ba7s_cache_clear()
```

```bash
export DDG_CACHE_TTL="1800"
export DDG_CACHE_MAX="1000"
export DDG_CACHE_TTL="0"      # নিষ্ক্রিয়
```

## 📄 লাইসেন্স

MIT — দেখুন [LICENSE](LICENSE)। অন্তর্নির্মিত `ddgs` © deedy5 (MIT) — দেখুন [LICENSE-ddgs.md](LICENSE-ddgs.md)।

---

<div align="center">

**🦆🔍 ব্যক্তিগত অনুসন্ধানের জন্য ❤️ দিয়ে তৈরি**

</div>
