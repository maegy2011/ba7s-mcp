<div align="center">

# 🦆 ba7s-mcp

### Бесплатный MCP-сервер метапоиска — 15 движков, ноль API-ключей

*"ba7s" (بحث) означает "поиск" на египетском арабском 🇪🇬*

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ba7s-mcp)

**Ищите веб, картинки, новости и видео прямо из AI-ассистента. Без API-ключей. Без слежки. Без внешних зависимостей.**

**🌍 Читать на вашем языке:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md) • [🇹🇷 Türkçe](README.tr.md) • [🇰🇷 한국어](README.ko.md) • [🇮🇩 Indonesia](README.id.md) • [🇧🇩 বাংলা](README.bn.md) • [🇮🇹 Italiano](README.it.md)

</div>

---

## ✨ Возможности

- 🆓 **100% бесплатно** — без API-ключей, регистрации и квот
- 📦 **Автономный** — поисковая библиотека встроена в репо, ноль зависимости от `ddgs` в PyPI
- 🔍 **15 живых движков** — bing, brave, duckduckgo, grokipedia, mojeek, startpage, wikipedia, yahoo, yandex (текст) + картинки/новости/видео
- 🎬 **Запасной YouTube** — видеопоиск автоматически переключается на прямой YouTube через `yt-dlp` при лимитах DDG
- 🔒 **Готов к приватности** — прокси (URL/части/авторизация), Tor и env-переменные в каждом инструменте
- ⚡ **Быстрый** — потокобезопасный TTL-кэш (0.4с → 0.0с на повторах) + инструменты управления
- 🛠️ **3 интерфейса** — MCP-сервер, CLI и REST API из одного кода

## 🛠️ Инструменты

| Значок | Инструмент | Описание |
|------|------|-------------|
| 📝 | `ba7s_text_search` | Веб-поиск — 9 бэкендов, фильтры региона/безопасности/даты/страницы |
| 🖼️ | `ba7s_image_search` | Поиск картинок — фильтры размера/цвета/типа/раскладки/лицензии |
| 🎬 | `ba7s_video_search` | Видеопоиск — DDG + автозапасной YouTube (`source`) |
| 📰 | `ba7s_news_search` | Поиск новостей — фильтр даты (д/н/м) |
| 🔗 | `ba7s_extract` | Извлечение чистого контента с любого URL (5 форматов) |
| 📊 | `ba7s_cache_stats` | Статистика кэша |
| 🧹 | `ba7s_cache_clear` | Очистка всего кэша |

Каждый поиск принимает: `proxy`, `proxy_host/port/user/pass/scheme`, `use_tor`, `timeout`, `use_cache`.

## 📦 Установка

```bash
git clone https://github.com/maegy2011/ba7s-mcp.git
cd ba7s-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ Настройка MCP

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
ba7s text -q "Москва" -m 5
ba7s images -q "Кремль" -m 3
ba7s news -q "Россия" -m 5
ba7s extract -u "https://example.com"

# сохранить CSV/JSON
ba7s text -q "Москва" -m 5 -o results.json

# с прокси
ba7s text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 API-сервер

```bash
source .venv/bin/activate

python run_api.py          # foreground
python run_api.py -d       # фон
python run_api.py -s       # остановить фон
```

| Метод | Путь | Описание |
|--------|----------|-------------|
| GET | `/health` | Проверка |
| POST/GET | `/search/text` | Веб-поиск |
| POST/GET | `/search/images` | Поиск картинок |
| POST/GET | `/search/news` | Поиск новостей |
| POST/GET | `/search/videos` | Видеопоиск |
| POST/GET | `/extract` | Извлечение URL |

Полный Swagger UI на `/docs`.

## 🔒 Прокси и приватность

```python
# 1. Полный URL
ba7s_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. По частям (пароль из env)
ba7s_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # читает DDG_PROXY_PASS

# 3. Tor
ba7s_text_search("query", use_tor=True)  # или proxy="tb"

# 4. Переменные окружения
export DDGS_PROXY="socks5h://127.0.0.1:9150"
export DDG_PROXY_HOST="myserver.com"
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"
export DDG_USE_TOR="1"
```

Приоритет: явный URL → части → Tor → env → напрямую.

## ⚡ Кэш

```python
ba7s_text_search("query")                    # кэш 1ч по умолчанию
ba7s_text_search("query", use_cache=False)   # свежий
ba7s_cache_stats()
ba7s_cache_clear()
```

```bash
export DDG_CACHE_TTL="1800"
export DDG_CACHE_MAX="1000"
export DDG_CACHE_TTL="0"      # отключить
```

## 📄 Лицензия

MIT — см. [LICENSE](LICENSE). Встроенный `ddgs` © deedy5 (MIT) — см. [LICENSE-ddgs.md](LICENSE-ddgs.md).

---

<div align="center">

**🦆🔍 Сделано с ❤️ для приватного поиска**

</div>
