<div align="center">

# 🦆 ba7s-mcp

### خادم بحث مجاني (MCP) — 15 محرك بحث، بدون مفاتيح API

*"ba7s" هي كتابة "بحث" بالفرانكو (حروف لاتينية) — اسم مصري أصيل 🇪🇬*

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ba7s-mcp)

**ابحث في الويب والصور والأخبار والفيديو — من مساعد الذكاء الاصطناعي مباشرة. بدون مفاتيح API. بدون تتبع. بدون اعتماد خارجي.**

**🌍 اقرأ بلغتك:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md) • [🇹🇷 Türkçe](README.tr.md) • [🇰🇷 한국어](README.ko.md) • [🇮🇩 Indonesia](README.id.md) • [🇧🇩 বাংলা](README.bn.md) • [🇮🇹 Italiano](README.it.md)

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
| 📝 | `ba7s_text_search` | بحث ويب — 9 محركات خلفية، فلاتر المنطقة/الأمان/الزمن/الصفحة |
| 🖼️ | `ba7s_image_search` | بحث صور — فلاتر الحجم/اللون/النوع/التخطيط/الترخيص |
| 🎬 | `ba7s_video_search` | بحث فيديو — DDG + بديل YouTube تلقائي (`source`) |
| 📰 | `ba7s_news_search` | بحث أخبار — فلتر الزمن (يوم/أسبوع/شهر) |
| 🔗 | `ba7s_extract` | استخراج محتوى نظيف من أي رابط (5 صيغ) |
| 📊 | `ba7s_cache_stats` | إحصائيات الذاكرة المؤقتة |
| 🧹 | `ba7s_cache_clear` | مسح كل النتائج المخزنة |

كل أداة بحث تدعم: `proxy` و`proxy_host/port/user/pass/scheme` و`use_tor` و`timeout` و`use_cache`.

## 📦 التثبيت

```bash
git clone https://github.com/maegy2011/ba7s-mcp.git
cd ba7s-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ إعداد MCP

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

## 💻 سطر الأوامر

```bash
source .venv/bin/activate

ba7s version
ba7s text -q "القاهرة" -m 5
ba7s images -q "أهرامات" -m 3
ba7s news -q "مصر" -m 5
ba7s extract -u "https://example.com"

# حفظ CSV/JSON
ba7s text -q "القاهرة" -m 5 -o results.json

# مع بروكسي
ba7s text -q "test" -pr socks5h://127.0.0.1:9150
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
ba7s_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. من أجزاء منفصلة (الباسورد من متغير بيئة)
ba7s_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # يقرأ DDG_PROXY_PASS

# 3. Tor
ba7s_text_search("query", use_tor=True)  # أو proxy="tb"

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
ba7s_text_search("query")                    # مخزّن ساعة افتراضياً
ba7s_text_search("query", use_cache=False)   # نتيجة جديدة
ba7s_cache_stats()                           # الإحصائيات
ba7s_cache_clear()                           # مسح الكل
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
