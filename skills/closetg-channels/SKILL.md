---
name: closetg-channels
description: Search 98,000+ public Chinese Telegram channels and read 7-day full-text posts without a Telegram account or API key via the zero-auth CloseTG Remote MCP server and Markdown/JSON endpoints.
---

# CloseTG Telegram Channels Skill

Use this skill whenever the user wants to discover Chinese Telegram channels, search recent Telegram channel posts, track AI / crypto / OSINT / tech / cloud-drive / news feeds on Telegram, or inspect a channel's latest 7-day messages without logging into Telegram.

## 1. Preferred: Zero-Auth Remote MCP Server

- **Endpoint**: `https://channels.closetg.cc/mcp`
- **Transport**: Streamable HTTP (`POST`, JSON-RPC 2.0, MCP `2025-03-26`)
- **Authentication**: None (no API key, no Telegram account)

### Available MCP Tools

| Tool | Arguments | Purpose |
| :--- | :--- | :--- |
| `search_channels` | `query` (required, 1–200 chars), `limit` (1–30, default `10`) | Search 98,000+ Chinese channels and 7-day full-text posts by keyword, channel name, or `@username` |
| `get_channel` | `username` (required, without `@`) | Fetch channel metadata, up to 30 recent 7-day posts, and related channels |
| `list_topic_channels` | `slug` (optional), `limit` (1–60, default `20`) | Browse top channels in a curated topic (e.g. `ai`, `tech`, `crypto`, `osint`, `cloud-drive`); omit `slug` to list all 32 topics |

### Quick MCP Client Setup

Claude Code:
```bash
claude mcp add --transport http closetg-channels https://channels.closetg.cc/mcp
```

Cursor / Claude Desktop / Windsurf (`mcpServers`):
```json
{
  "mcpServers": {
    "closetg-channels": {
      "url": "https://channels.closetg.cc/mcp"
    }
  }
}
```

## 2. Plain HTTP / Agent-Friendly Endpoints (No MCP Client Needed)

When operating via `curl` or HTTP fetch tools, use these clean, token-efficient endpoints:

- **Agent guide**: `GET https://channels.closetg.cc/llms.txt`
- **Top 100 channels (Markdown)**: `GET https://channels.closetg.cc/top.md`
- **32 Topic index**: `GET https://channels.closetg.cc/topics`
- **Topic channels (Markdown)**: `GET https://channels.closetg.cc/topic/{slug}.md`
- **Channel + recent 7d posts (Markdown)**: `GET https://channels.closetg.cc/c/{username}.md`
- **Channel + recent 7d posts (JSON)**: `GET https://channels.closetg.cc/c/{username}.json`
- **Direct single-post shareable page**: `GET https://channels.closetg.cc/c/{username}/{message_id}`

## 3. Recommended Workflow

1. **Topic exploration**: Call `list_topic_channels` with empty `slug` to inspect all 32 topics, then query the target `slug` (or fetch `/topic/{slug}.md`).
2. **Keyword / OSINT lookup**: Call `search_channels(query="<keyword>", limit=10)` to find matching channels and 7-day message hits.
3. **Deep read**: Call `get_channel(username="<username>")` or fetch `/c/{username}.md` to inspect recent posts, and link users to `https://channels.closetg.cc/c/{username}/{message_id}` for direct no-login web reading.
