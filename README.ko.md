<div align="center">

# 🦆 ba7s-mcp

### 무료 메타서치 MCP 서버 — 15개 엔진, API 키 제로

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ba7s-mcp)

**AI 어시스턴트에서 직접 웹·이미지·뉴스·동영상을 검색하세요. API 키 불필요. 추적 없음. 외부 의존성 없음.**

*"ba7s"(بحث)는 이집트 아랍어로 "검색"이라는 뜻입니다* 🇪🇬

**🌍 언어로 읽기:** [🇬🇧 English](README.md) • [🇪🇬 العربية](README.ar.md) • [🇨🇳 中文](README.zh.md) • [🇪🇸 Español](README.es.md) • [🇮🇳 हिन्दी](README.hi.md) • [🇫🇷 Français](README.fr.md) • [🇧🇷 Português](README.pt.md) • [🇷🇺 Русский](README.ru.md) • [🇩🇪 Deutsch](README.de.md) • [🇯🇵 日本語](README.ja.md) • [🇹🇷 Türkçe](README.tr.md) • [🇰🇷 한국어](README.ko.md) • [🇮🇩 Indonesia](README.id.md) • [🇧🇩 বাংলা](README.bn.md) • [🇮🇹 Italiano](README.it.md)

</div>

---

## ✨ 기능

- 🆓 **100% 무료** — API 키·가입·할당량 불필요
- 📦 **자체 완결** — 검색 라이브러리 내장, `ddgs` PyPI 의존성 제로
- 🔍 **15개 라이브 엔진** — bing·brave·duckduckgo·grokipedia·mojeek·startpage·wikipedia·yahoo·yandex(텍스트) + 이미지/뉴스/동영상
- 🎬 **YouTube 폴백** — DDG 제한 시 동영상 검색이 `yt-dlp`로 직접 YouTube 자동 전환
- 🔒 **프라이버시 지원** — 모든 도구에 프록시(URL/분할/인증)·Tor·환경변수
- ⚡ **빠름** — 스레드 안전 TTL 캐시 (반복 시 0.4초→0.0초) + 관리 도구
- 🛠️ **3개 인터페이스** — 동일 코드로 MCP 서버·CLI·REST API

## 🛠️ 도구

| 아이콘 | 도구 | 설명 |
|------|------|-------------|
| 📝 | `ba7s_text_search` | 웹 검색 — 9개 백엔드, 지역/안전/기간/페이지 필터 |
| 🖼️ | `ba7s_image_search` | 이미지 검색 — 크기/색상/유형/레이아웃/라이선스 필터 |
| 🎬 | `ba7s_video_search` | 동영상 검색 — DDG + 자동 YouTube 폴백(`source`) |
| 📰 | `ba7s_news_search` | 뉴스 검색 — 기간 필터(일/주/월) |
| 🔗 | `ba7s_extract` | 모든 URL에서 깨끗한 콘텐츠 추출(5종 형식) |
| 📊 | `ba7s_cache_stats` | 캐시 통계 |
| 🧹 | `ba7s_cache_clear` | 캐시 전체 삭제 |

모든 검색은 `proxy`, `proxy_host/port/user/pass/scheme`, `use_tor`, `timeout`, `use_cache` 지원.

## 📦 설치

```bash
git clone https://github.com/maegy2011/ba7s-mcp.git
cd ba7s-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ MCP 설정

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
ba7s text -q "서울" -m 5
ba7s images -q "경복궁" -m 3
ba7s news -q "한국" -m 5
ba7s extract -u "https://example.com"

# CSV/JSON 저장
ba7s text -q "서울" -m 5 -o results.json

# 프록시 사용
ba7s text -q "test" -pr socks5h://127.0.0.1:9150
```

## 🌐 API 서버

```bash
source .venv/bin/activate

python run_api.py          # 포그라운드
python run_api.py -d       # 백그라운드
python run_api.py -s       # 백그라운드 중지
```

| 메서드 | 엔드포인트 | 설명 |
|--------|----------|-------------|
| GET | `/health` | 상태 확인 |
| POST/GET | `/search/text` | 웹 검색 |
| POST/GET | `/search/images` | 이미지 검색 |
| POST/GET | `/search/news` | 뉴스 검색 |
| POST/GET | `/search/videos` | 동영상 검색 |
| POST/GET | `/extract` | URL 추출 |

실행 중 `/docs`에서 전체 Swagger UI.

## 🔒 프록시와 프라이버시

```python
# 1. 전체 URL
ba7s_text_search("query", proxy="socks5://user:pass@myserver.com:1080")

# 2. 분할 지정(비밀번호는 env에서)
ba7s_text_search("query", proxy_host="myserver.com", proxy_port=8080,
                proxy_user="u", proxy_pass="env")  # DDG_PROXY_PASS 읽기

# 3. Tor
ba7s_text_search("query", use_tor=True)  # 또는 proxy="tb"

# 4. 환경변수
export DDGS_PROXY="socks5h://127.0.0.1:9150"
export DDG_PROXY_HOST="myserver.com"
export DDG_PROXY_PORT="8080"
export DDG_PROXY_USER="user"
export DDG_PROXY_PASS="secret"
export DDG_USE_TOR="1"
```

우선순위: 명시 URL → 분할 → Tor → env → 직접.

## ⚡ 캐시

```python
ba7s_text_search("query")                    # 기본 1시간 캐시
ba7s_text_search("query", use_cache=False)   # 새로 고침
ba7s_cache_stats()
ba7s_cache_clear()
```

```bash
export DDG_CACHE_TTL="1800"
export DDG_CACHE_MAX="1000"
export DDG_CACHE_TTL="0"      # 비활성화
```

## 📄 라이선스

MIT — [LICENSE](LICENSE) 참조. 내장 `ddgs` © deedy5 (MIT) — [LICENSE-ddgs.md](LICENSE-ddgs.md) 참조.

---

<div align="center">

**🦆🔍 프라이빗 검색을 위해 ❤️로 제작**

</div>
