# ddg-mcp (fixed)

Free DuckDuckGo search MCP server — 100% free, no API keys.

The original [`ddg-mcp`](https://mcp.so/servers/ddg-mcp) PyPI package (v0.1.x) is broken with modern `mcp` library versions (`Server has no attribute list_tools`). This is a clean rewrite using `mcp>=2.x` + [`ddgs`](https://pypi.org/project/ddgs/).

## Tools

| Tool | Description |
|------|-------------|
| `ddg_text_search` | DuckDuckGo web/text search |
| `ddg_image_search` | DuckDuckGo image search |
| `ddg_video_search` | DuckDuckGo video search |
| `ddg_news_search` | DuckDuckGo news search |

## Install

```bash
pip install ddgs "mcp>=2"
```

## OpenClaw / Claude Desktop config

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

## License

MIT
