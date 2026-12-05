<div align="center">

# 🦆 ddg-mcp

### خادم بحث مجاني (MCP) — 15 محرك بحث، بدون مفاتيح API

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ddg-mcp)

**ابحث في الويب والصور والأخبار والفيديو — من مساعد الذكاء الاصطناعي مباشرة. بدون مفاتيح API. بدون تتبع. بدون اعتماد خارجي.**

**🌍 اقرأ بلغتك:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md)

</div>

---

## ✨ المميزات

- 🆓 **مجاني 100%** — بدون مفاتيح API، بدون تسجيل، بدون حصص
- 📦 **مكتفٍ ذاتياً** — مكتبة البحث مدمجة داخل الريبو، صفر اعتماد على حزمة `ddgs`
- 🔍 **15 محرك بحث حي** — bing وbrave وduckduckgo وgrokipedia وmojeek وstartpage وwikipedia وyahoo وyandex (نص) + صور/أخبار/فيديو
- 🎬 **بديل YouTube تلقائي** — البحث عن الفيديو يتحول تلقائياً لـ YouTube مباشرة عبر `yt-dlp` عند حظر DDG
- 🔒 **جاهز للخصوصية** — بروكسي (رابط/أجزاء/مصادقة) وTor ومتغيرات بيئة في كل أداة
- ⚡ **سريع** — ذاكرة تخزين مؤقت آمنة للخيوط (0.4 ثانية ← 0.0 ثانية للاستعلامات المتكررة) + أدوات إدارة
- 🛠️ **3 واجهات** — خادم MCP وسطر أوامر و REST API من نفس الكود

## 🛠️ الأدوات

| الأيقونة | الأداة | الوصف |
|------|------|-------------|
| 📝 | `ddg_text_search` | بحث ويب — 9 محركات خلفية، فلاتر المنطقة/الأمان/الزمن/الصفحة |
| 🖼️ | `ddg_image_search` | بحث صور — فلاتر الحجم/اللون/النوع/التخطيط/الترخيص |
| 🎬 | `ddg_video_search` | بحث فيديو — DDG + بديل YouTube تلقائي (`source`) |
| 📰 | `ddg_news_search` | بحث أخبار — فلتر الزمن (يوم/أسبوع/شهر) |
| 🔗 | `ddg_extract` | استخراج محتوى نظيف من أي رابط (5 صيغ) |
| 📊 | `ddg_cache_stats` | إحصائيات الذاكرة المؤقتة |
| 🧹 | `ddg_cache_clear` | مسح كل النتائج المخزنة |

كل أداة بحث تدعم: `proxy` و`proxy_host/port/user/pass/scheme` و`use_tor` و`timeout` و`use_cache`.

## 📦 التثبيت

```bash
git clone https://github.com/maegy2011/ddg-mcp.git
cd ddg-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ إعداد MCP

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

## 💻 سطر الأوامر

```bash
source .venv/bin/activate

ddgs version
ddgs text -q "القاهرة" -m 5
ddgs images -q "أهرامات" -m 3
ddgs news -q "مصر" -m 5
ddgs extract -u "https://example.com"

# حفظ CSV/JSON
ddgs text -q "القاهرة" -m 5 -o results.json

# مع بروكسي
ddgs text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 خادم API

```bash
source .venv/bin/activate

python run_api.py          # أمامي
python run_api.py -d       # خلفية
python run_api.py -s       # إيقاف الخلفية
```

| الطريقة | المسار | الوصف |
|--------|----------|-------------|
| GET | `/health` | فحص الصحة |
| POST/GET | `/search/text` | بحث ويب |
| POST/GET | `/search/images` | بحث صور |
| POST/GET | `/search/news` | بحث أخبار |
| POST/GET | `/search/videos` | بحث فيديو |
| POST/GET | `/extract` | استخراج محتوى رابط |

واجهة Swagger كاملة على `/docs` أثناء التشغيل.

## 🔒 البروكسي والخصوصية

```python
# 1. رابط كامل مباشر
ddg_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. من أجزاء منفصلة (الباسورد من متغير بيئة)
ddg_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # يقرأ DDG_PROXY_PASS

# 3. Tor
ddg_text_search("query", use_tor=True)  # أو proxy="tb"

# 4. متغيرات بيئة (بدون إعداد في كل استدعاء)
export DDGS_PROXY="socks5h://127.0.0.1:9150"
export DDG_PROXY_HOST="myserver.com"
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"
export DDG_USE_TOR="1"
```

الأولوية: رابط مباشر ← أجزاء ← Tor ← متغيرات بيئة ← مباشر.

## ⚡ الذاكرة المؤقتة

```python
ddg_text_search("query")                    # مخزّن ساعة افتراضياً
ddg_text_search("query", use_cache=False)   # نتيجة جديدة
ddg_cache_stats()                           # الإحصائيات
ddg_cache_clear()                           # مسح الكل
```

```bash
export DDG_CACHE_TTL="1800"   # 30 دقيقة (افتراضي 3600)
export DDG_CACHE_MAX="1000"   # عدد الإدخالات (افتراضي 500)
export DDG_CACHE_TTL="0"      # تعطيل شامل
```

## 📄 الترخيص

MIT — انظر [LICENSE](LICENSE). مكتبة `ddgs` المدمجة © deedy5 (MIT) — انظر [LICENSE-ddgs.md](LICENSE-ddgs.md).

---

<div align="center">

**🦆🔍 صُنع بـ ❤️ للبحث الخاص**

</div>
