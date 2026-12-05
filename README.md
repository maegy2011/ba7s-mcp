<div align="center">

<img src="https://duckduckgo.com/assets/logo_header.v108.svg" alt="DuckDuckGo" width="200"/>

# 🦆 ddg-mcp (fixed)

### Free DuckDuckGo Search MCP Server — 100% Free, No API Keys 🔑❌

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MCP](https://img.shields.io/badge/MCP-2.x-purple?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2Zz48L3N2Zz4=)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25%20FREE-brightgreen?style=for-the-badge)](https://github.com/maegy2011/ddg-mcp)

**🔍 Search the web privately through DuckDuckGo — right from your AI assistant!**

[English](#-english) • [العربية](#-العربية) • [Español](#-español) • [Français](#-français) • [Deutsch](#-deutsch) • [中文](#-中文) • [日本語](#-日本語) • [Português](#-português) • [Русский](#-русский) • [Türkçe](#-türkçe)

</div>

---

## 🛠️ Tools

| Icon | Tool | Description |
|------|------|-------------|
| 📝 | `ddg_text_search` | 🌐 Web/text search (9 backends + proxy/timeout) |
| 🖼️ | `ddg_image_search` | 🖼️ Image search (filters + proxy/timeout) |
| 🎬 | `ddg_video_search` | 🎥 Video search (DDG + YouTube fallback, filters + proxy/timeout) |
| 📰 | `ddg_news_search` | 📢 News search (proxy/timeout) |
| 🔗 | `ddg_extract` | 📄 Extract content from any URL |

---

## 🇬🇧 English

The original [`ddg-mcp`](https://mcp.so/servers/ddg-mcp) PyPI package (v0.1.x) is **broken** with modern `mcp` library versions (`Server has no attribute list_tools`). This is a clean rewrite using `mcp>=2.x` + [`ddgs`](https://pypi.org/project/ddgs/).

### ✨ Features
- 🆓 100% free — no API keys, no sign-up
- 🔒 Private — powered by DuckDuckGo, no tracking
- ⚡ Fast — lightweight, single-file server
- 🛠️ 6 search tools out of the box

### 📦 Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

### 💻 CLI Usage

```bash
source .venv/bin/activate
pip install -r requirements.txt  # includes yt-dlp for video fallback

ddgs version
ddgs text -q "Cairo" -m 5
ddgs images -q "pyramids" -m 3
ddgs videos -q "documentary" -m 3
ddgs news -q "Egypt" -m 5
ddgs extract -u "https://example.com"

# save to CSV/JSON
ddgs text -q "Cairo" -m 5 -o results.json
ddgs news -q "Egypt" -m 5 -o results.csv

# with proxy
ddgs text -q "test" -pr socks5h://127.0.0.1:9150
```

### 🌐 API Server

```bash
source .venv/bin/activate

# foreground
python run_api.py

# background
python run_api.py -d

# custom host/port
python run_api.py --host 127.0.0.1 --port 9000
```

Endpoints (`/docs` for Swagger UI):

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| POST/GET | `/search/text` | Web search |
| POST/GET | `/search/images` | Image search |
| POST/GET | `/search/news` | News search |
| POST/GET | `/search/videos` | Video search |
| POST/GET | `/extract` | URL content extraction |

### ⚙️ Configuration

**OpenClaw** (`openclaw.json`):
```json
{
  "mcpServers": {
    "ddg-mcp": {
      "command": "python3",
      "args": ["/path/to/server.py"]
    }
  }
}
```

**Claude Desktop** (`claude_desktop_config.json`): same format ☝️

---

## 🇪🇬 العربية

حزمة `ddg-mcp` الأصلية **مكسورة** مع مكتبة `mcp` الحديثة. دي نسخة مُعاد كتابتها بالكامل باستخدام `mcp>=2.x` + `ddgs`.

### ✨ المميزات
- 🆓 مجاني 100% — بدون API keys
- 🔒 خصوصية — مدعوم من DuckDuckGo بدون تتبع
- ⚡ سريع — سيرفر خفيف في ملف واحد
- 🛠️ 4 أدوات بحث جاهزة

### 📦 التثبيت

```bash
pip install ddgs "mcp>=2"
```

---

## 🇪🇸 Español

El paquete original `ddg-mcp` está **roto** con las versiones modernas de `mcp`. Esta es una reescritura limpia.

### ✨ Características
- 🆓 100% gratis — sin claves API
- 🔒 Privado — con DuckDuckGo, sin rastreo
- ⚡ Rápido — servidor ligero de un solo archivo
- 🛠️ 4 herramientas de búsqueda

### 📦 Instalación

```bash
pip install ddgs "mcp>=2"
```

---

## 🇫🇷 Français

Le package original `ddg-mcp` est **cassé** avec les versions modernes de `mcp`. Réécriture propre ici.

### ✨ Fonctionnalités
- 🆓 100% gratuit — sans clés API
- 🔒 Privé — via DuckDuckGo, sans suivi
- ⚡ Rapide — serveur léger en un seul fichier
- 🛠️ 4 outils de recherche

### 📦 Installation

```bash
pip install ddgs "mcp>=2"
```

---

## 🇩🇪 Deutsch

Das ursprüngliche `ddg-mcp`-Paket ist mit modernen `mcp`-Versionen **kaputt**. Saubere Neuimplementierung.

### ✨ Funktionen
- 🆓 100% kostenlos — keine API-Schlüssel
- 🔒 Privat — über DuckDuckGo, ohne Tracking
- ⚡ Schnell — leichtgewichtiger Server in einer Datei
- 🛠️ 4 Suchwerkzeuge

### 📦 Installation

```bash
pip install ddgs "mcp>=2"
```

---

## 🇨🇳 中文

原始的 `ddg-mcp` 包与现代 `mcp` 库**不兼容**。这是使用 `mcp>=2.x` + `ddgs` 的干净重写版。

### ✨ 特性
- 🆓 100% 免费 — 无需 API 密钥
- 🔒 隐私 — 由 DuckDuckGo 驱动，无追踪
- ⚡ 快速 — 轻量级单文件服务器
- 🛠️ 开箱即用 4 种搜索工具

### 📦 安装

```bash
pip install ddgs "mcp>=2"
```

---

## 🇯🇵 日本語

オリジナルの `ddg-mcp` パッケージは最新の `mcp` ライブラリでは**動作しません**。`mcp>=2.x` + `ddgs` によるクリーンな書き直し版です。

### ✨ 機能
- 🆓 100%無料 — APIキー不要
- 🔒 プライベート — DuckDuckGo搭載、追跡なし
- ⚡ 高速 — 軽量シングルファイルサーバー
- 🛠️ 4つの検索ツール

### 📦 インストール

```bash
pip install ddgs "mcp>=2"
```

---

## 🇧🇷 Português

O pacote original `ddg-mcp` está **quebrado** com versões modernas do `mcp`. Reescrita limpa aqui.

### ✨ Recursos
- 🆓 100% grátis — sem chaves de API
- 🔒 Privado — via DuckDuckGo, sem rastreamento
- ⚡ Rápido — servidor leve em arquivo único
- 🛠️ 4 ferramentas de busca

### 📦 Instalação

```bash
pip install ddgs "mcp>=2"
```

---

## 🇷🇺 Русский

Оригинальный пакет `ddg-mcp` **сломан** с современными версиями `mcp`. Чистая переписанная версия.

### ✨ Возможности
- 🆓 100% бесплатно — без API-ключей
- 🔒 Приватно — на DuckDuckGo, без слежки
- ⚡ Быстро — лёгкий сервер в одном файле
- 🛠️ 4 поисковых инструмента

### 📦 Установка

```bash
pip install ddgs "mcp>=2"
```

---

## 🇹🇷 Türkçe

Orijinal `ddg-mcp` paketi modern `mcp` sürümleriyle **bozuk**. Temiz yeniden yazım.

### ✨ Özellikler
- 🆓 %100 ücretsiz — API anahtarı yok
- 🔒 Gizli — DuckDuckGo destekli, izleme yok
- ⚡ Hızlı — tek dosyalık hafif sunucu
- 🛠️ 4 arama aracı

### 📦 Kurulum

```bash
pip install ddgs "mcp>=2"
```

---

<div align="center">

### 🦆🔍 Made with ❤️ for private search

<img src="https://duckduckgo.com/assets/logo_header.v108.svg" alt="DuckDuckGo" width="120"/>

**MIT License** 📄

</div>
