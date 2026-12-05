<div align="center">

# 🦆 ba7s-mcp

### 免费元搜索 MCP 服务器 — 15 个引擎，零 API 密钥

*"ba7s"（بحث）是埃及阿拉伯语中"搜索"的意思 🇪🇬*

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ba7s-mcp)

**直接从 AI 助手搜索网页、图片、新闻和视频。无需 API 密钥。无追踪。无外部搜索依赖。**

**🌍 选择语言:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md) • [🇹🇷 Türkçe](README.tr.md) • [🇰🇷 한국어](README.ko.md) • [🇮🇩 Indonesia](README.id.md) • [🇧🇩 বাংলা](README.bn.md) • [🇮🇹 Italiano](README.it.md)

</div>

---

## ✨ 特性

- 🆓 **100% 免费** — 无 API 密钥，无注册，无配额
- 📦 **自包含** — 搜索库内置于仓库，零 `ddgs` PyPI 依赖
- 🔍 **15 个活跃引擎** — bing、brave、duckduckgo、grokipedia、mojeek、startpage、wikipedia、yahoo、yandex（文本）+ 图片/新闻/视频
- 🎬 **YouTube 自动回退** — DDG 被限流时，视频搜索自动切换到直接 YouTube（经 `yt-dlp`）
- 🔒 **隐私就绪** — 每个工具支持代理（URL/分段/认证）、Tor 和环境变量
- ⚡ **快速** — 线程安全 TTL 缓存（重复查询 0.4s → 0.0s）+ 缓存管理工具
- 🛠️ **3 种接口** — 同一套代码提供 MCP 服务器、CLI 和 REST API

## 🛠️ 工具

| 图标 | 工具 | 描述 |
|------|------|-------------|
| 📝 | `ba7s_text_search` | 网页搜索 — 9 个后端，地区/安全/时间/分页过滤 |
| 🖼️ | `ba7s_image_search` | 图片搜索 — 尺寸/颜色/类型/布局/许可过滤 |
| 🎬 | `ba7s_video_search` | 视频搜索 — DDG + 自动 YouTube 回退（`source` 参数） |
| 📰 | `ba7s_news_search` | 新闻搜索 — 时间过滤（天/周/月） |
| 🔗 | `ba7s_extract` | 从任意 URL 提取干净内容（5 种格式） |
| 📊 | `ba7s_cache_stats` | 缓存统计 |
| 🧹 | `ba7s_cache_clear` | 清空所有缓存 |

每个搜索工具支持：`proxy`、`proxy_host/port/user/pass/scheme`、`use_tor`、`timeout`、`use_cache`。

## 📦 安装

```bash
git clone https://github.com/maegy2011/ba7s-mcp.git
cd ba7s-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ MCP 配置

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

## 💻 命令行

```bash
source .venv/bin/activate

ba7s version
ba7s text -q "北京" -m 5
ba7s images -q "长城" -m 3
ba7s news -q "中国" -m 5
ba7s extract -u "https://example.com"

# 保存 CSV/JSON
ba7s text -q "北京" -m 5 -o results.json

# 使用代理
ba7s text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 API 服务器

```bash
source .venv/bin/activate

python run_api.py          # 前台
python run_api.py -d       # 后台
python run_api.py -s       # 停止后台
```

| 方法 | 端点 | 描述 |
|--------|----------|-------------|
| GET | `/health` | 健康检查 |
| POST/GET | `/search/text` | 网页搜索 |
| POST/GET | `/search/images` | 图片搜索 |
| POST/GET | `/search/news` | 新闻搜索 |
| POST/GET | `/search/videos` | 视频搜索 |
| POST/GET | `/extract` | URL 内容提取 |

运行时 `/docs` 提供完整 Swagger UI。

## 🔒 代理与隐私

```python
# 1. 完整 URL
ba7s_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. 分段构建（密码从环境变量读取）
ba7s_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # 读取 DDG_PROXY_PASS

# 3. Tor
ba7s_text_search("query", use_tor=True)  # 或 proxy="tb"

# 4. 环境变量（零调用配置）
export DDGS_PROXY="socks5h://127.0.0.1:9150"
export DDG_PROXY_HOST="myserver.com"
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"
export DDG_USE_TOR="1"
```

优先级：显式 URL → 分段 → Tor → 环境变量 → 直连。

## ⚡ 缓存

```python
ba7s_text_search("query")                    # 默认缓存 1 小时
ba7s_text_search("query", use_cache=False)   # 新鲜结果
ba7s_cache_stats()                           # 统计
ba7s_cache_clear()                           # 清空
```

```bash
export DDG_CACHE_TTL="1800"   # 30 分钟（默认 3600）
export DDG_CACHE_MAX="1000"   # 条目数（默认 500）
export DDG_CACHE_TTL="0"      # 全局禁用
```

## 📄 许可证

MIT — 见 [LICENSE](LICENSE)。内置 `ddgs` © deedy5 (MIT) — 见 [LICENSE-ddgs.md](LICENSE-ddgs.md)。

---

<div align="center">

**🦆🔍 用 ❤️ 为隐私搜索而造**

</div>
