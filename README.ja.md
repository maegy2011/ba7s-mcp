<div align="center">

# 🦆 ba7s-mcp

### 無料メタサーチMCPサーバー — 15エンジン、APIキー不要

*"ba7s"（بحث）はエジプトアラビア語で「検索」の意味 🇪🇬*

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ba7s-mcp)

**AIアシスタントから直接ウェブ・画像・ニュース・動画を検索。APIキー不要。トラッキングなし。外部依存なし。**

**🌍 言語を選択:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md) • [🇹🇷 Türkçe](README.tr.md) • [🇰🇷 한국어](README.ko.md) • [🇮🇩 Indonesia](README.id.md) • [🇧🇩 বাংলা](README.bn.md) • [🇮🇹 Italiano](README.it.md)

</div>

---

## ✨ 機能

- 🆓 **100%無料** — APIキー・登録・ quota不要
- 📦 **自己完結** — 検索ライブラリをリポジトリに内蔵、`ddgs` PyPI依存ゼロ
- 🔍 **15のライブエンジン** — bing、brave、duckduckgo、grokipedia、mojeek、startpage、wikipedia、yahoo、yandex（テキスト）+ 画像/ニュース/動画
- 🎬 **YouTubeフォールバック** — DDG制限時に動画検索が自動で直接YouTubeに切替（`yt-dlp`経由）
- 🔒 **プライバシー対応** — 全ツールでプロキシ（URL/分割/認証）・Tor・環境変数
- ⚡ **高速** — スレッドセーフTTLキャッシュ（繰返し 0.4秒→0.0秒）+ 管理ツール
- 🛠️ **3インターフェース** — 同一コードからMCPサーバー・CLI・REST API

## 🛠️ ツール

| アイコン | ツール | 説明 |
|------|------|-------------|
| 📝 | `ba7s_text_search` | ウェブ検索 — 9バックエンド、地域/安全/期間/ページフィルタ |
| 🖼️ | `ba7s_image_search` | 画像検索 — サイズ/色/種類/レイアウト/ライセンスフィルタ |
| 🎬 | `ba7s_video_search` | 動画検索 — DDG + 自動YouTubeフォールバック（`source`） |
| 📰 | `ba7s_news_search` | ニュース検索 — 期間フィルタ（日/週/月） |
| 🔗 | `ba7s_extract` | 任意URLからクリーンコンテンツ抽出（5形式） |
| 📊 | `ba7s_cache_stats` | キャッシュ統計 |
| 🧹 | `ba7s_cache_clear` | キャッシュ全消去 |

各検索は `proxy`、`proxy_host/port/user/pass/scheme`、`use_tor`、`timeout`、`use_cache` 対応。

## 📦 インストール

```bash
git clone https://github.com/maegy2011/ba7s-mcp.git
cd ba7s-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ MCP設定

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
ba7s text -q "東京" -m 5
ba7s images -q "富士山" -m 3
ba7s news -q "日本" -m 5
ba7s extract -u "https://example.com"

# CSV/JSON保存
ba7s text -q "東京" -m 5 -o results.json

# プロキシ使用
ba7s text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 APIサーバー

```bash
source .venv/bin/activate

python run_api.py          # フォアグラウンド
python run_api.py -d       # バックグラウンド
python run_api.py -s       # バックグラウンド停止
```

| メソッド | エンドポイント | 説明 |
|--------|----------|-------------|
| GET | `/health` | ヘルスチェック |
| POST/GET | `/search/text` | ウェブ検索 |
| POST/GET | `/search/images` | 画像検索 |
| POST/GET | `/search/news` | ニュース検索 |
| POST/GET | `/search/videos` | 動画検索 |
| POST/GET | `/extract` | URL抽出 |

実行中は `/docs` で完全なSwagger UI。

## 🔒 プロキシとプライバシー

```python
# 1. 完全URL
ba7s_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. 分割指定（パスワードは環境変数から）
ba7s_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # DDG_PROXY_PASSを読む

# 3. Tor
ba7s_text_search("query", use_tor=True)  # または proxy="tb"

# 4. 環境変数
export DDGS_PROXY="socks5h://127.0.0.1:9150"
export DDG_PROXY_HOST="myserver.com"
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"
export DDG_USE_TOR="1"
```

優先度：明示URL → 分割 → Tor → 環境変数 → 直接。

## ⚡ キャッシュ

```python
ba7s_text_search("query")                    # デフォルト1時間キャッシュ
ba7s_text_search("query", use_cache=False)   # 最新取得
ba7s_cache_stats()
ba7s_cache_clear()
```

```bash
export DDG_CACHE_TTL="1800"
export DDG_CACHE_MAX="1000"
export DDG_CACHE_TTL="0"      # 無効化
```

## 📄 ライセンス

MIT — [LICENSE](LICENSE)参照。内蔵`ddgs` © deedy5 (MIT) — [LICENSE-ddgs.md](LICENSE-ddgs.md)参照。

---

<div align="center">

**🦆🔍 プライベート検索のために❤️を込めて**

</div>
