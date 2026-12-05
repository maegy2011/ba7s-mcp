# Contributing to ba7s-mcp 🦆

Thanks for your interest! All contributions are welcome — code, docs, translations, bug reports.

## Quick Start

```bash
git clone https://github.com/maegy2011/ba7s-mcp.git
cd ba7s-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## What to Contribute

| Area | Examples |
|------|----------|
| 🔧 Engines | New search backends in `vendor/ddgs/engines/` |
| 🌍 Translations | New `README.<lang>.md` or fixes to existing ones |
| 📝 Docs | API examples, use cases, troubleshooting |
| 🐛 Bugs | Open an issue with repro steps + expected vs actual |
| ⚡ Performance | Cache improvements, faster fallbacks |

## Pull Request Process

1. **Fork** → **branch** (`feat/your-thing` or `fix/your-bug`)
2. **Test** your change — every tool must still work:
   ```bash
   source .venv/bin/activate
   python -c "
   import sys, os
   sys.path.insert(0, os.path.join(os.getcwd(), 'vendor'))
   import server
   print(server.ba7s_text_search('test', max_results=1)[:100])
   "
   ```
3. **Commit** with a clear message (English preferred)
4. **Open PR** against `master` — describe what + why + test results

## Code Style

- Python 3.10+, type hints on new functions
- No new PyPI dependencies for core search (keep it self-contained)
- `yt-dlp` stays optional (video fallback only)
- Keep `vendor/` clean — only deliberate upstream syncs

## Questions?

Open a [Discussion](https://github.com/maegy2011/ba7s-mcp/discussions) or an Issue. No question is too small. ☕
