# Installing Propilot MCP Server (Agent Setup Guide)

This guide is designed for AI coding agents (Cline, Claude Code, Codex CLI, Cursor, Windsurf, OpenClaw) to configure the Propilot remote MCP server automatically with zero API keys or environment variables required.

## Connection Details

- **Transport:** Streamable HTTP (`remote`)
- **Endpoint URL:** `https://propilot.ai/mcp`
- **Authentication:** None required for public reads (up to 1,000 requests/day anonymous, `max_credits: 0`; optional OAuth 2.1 for 5,000 requests/day).
- **Discovery card:** `https://propilot.ai/.well-known/mcp/server-card.json`
- **Human docs:** `https://propilot.ai/devs`

## Configuration JSON (Streamable HTTP native clients)

Add to your MCP settings (`mcp.json`, Cline MCP settings, or Cursor):

```json
{
  "mcpServers": {
    "rielx": {
      "type": "http",
      "url": "https://propilot.ai/mcp"
    }
  }
}
```

## Configuration JSON (stdio-only clients via `mcp-remote`)

```json
{
  "mcpServers": {
    "rielx": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://propilot.ai/mcp", "--transport", "http-only"]
    }
  }
}
```

## Verification Call

After adding the server, verify connectivity by calling `catalog_search` with `{"query":"bencina","country":"CL"}` and then `execute` with `{"tool":"search_fuels","params":{"comuna":"nunoa","fuel":"93","limit":3},"max_credits":0}`.
