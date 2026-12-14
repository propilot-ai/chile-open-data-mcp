#!/usr/bin/env node
/**
 * Minimal zero-dependency Streamable HTTP MCP client example against https://rielx.ai/mcp
 * Usage: node examples/mcp_client_example.mjs
 */

const MCP_URL = "https://rielx.ai/mcp";

async function rpc(method, params = {}, id = 1) {
  const res = await fetch(MCP_URL, {
    method: "POST",
    headers: {
      "content-type": "application/json",
      accept: "application/json, text/event-stream",
    },
    body: JSON.stringify({ jsonrpc: "2.0", id, method, params }),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  const ct = res.headers.get("content-type") || "";
  if (ct.includes("application/json")) return res.json();
  const text = await res.text();
  const dataLine = text.split("\n").find((l) => l.startsWith("data: "));
  return dataLine ? JSON.parse(dataLine.slice(6)) : { raw: text };
}

async function main() {
  const init = await rpc("initialize", {
    protocolVersion: "2025-03-26",
    capabilities: {},
    clientInfo: { name: "rielx-example", version: "1.0.0" },
  }, 1);
  console.log("Server:", init.result?.serverInfo);

  const tools = await rpc("tools/list", {}, 2);
  console.log("Meta-tools:", (tools.result?.tools || []).map((t) => t.name));

  const call = await rpc("tools/call", {
    name: "execute",
    arguments: {
      tool: "search_fuels",
      params: { comuna: "nunoa", fuel: "93", limit: 3 },
      max_credits: 0,
    },
  }, 3);
  const rows = call.result?.structuredContent?.data?.rows || [];
  console.log("Top 3 Gasolina 93 in Ñuñoa:", rows.map((r) => `${r.brand} (${r.price_clp} CLP/L)`));
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
