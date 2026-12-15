# Chile & LatAm Open Data MCP (`propilot-ai/chile-open-data-mcp`)

> **Live Streamable HTTP MCP Server:** `https://propilot.ai/mcp` (5 meta-tools · 445 tokens · **no login required**, up to 1,000 free requests/day)  
> **Human Web Search & Docs:** [propilot.ai](https://propilot.ai) · [propilot.ai/devs](https://propilot.ai/devs) · [OpenAPI 3.1](https://propilot.ai/openapi.json)

Official open-source documentation, portable agent skill (`skills/rielx/SKILL.md`), Official MCP Registry manifest (`server.json`), Cursor plugin manifest (`.cursor-plugin/`), runnable Python/Node examples, and verified public data benchmark samples for **[Propilot](https://propilot.ai)**.

## What Data Is Accessible (Verified Primary Sources)

Every API and MCP response returns raw structured records with official publisher, cutoff date, units, and export links:

- **Companies & Procurement (Chile):** 3.4M Chilean companies (SII/RES), 2-hop Diario Oficial ownership graphs, labor/insolvency compliance stamps (DT, Superir, CMF), and ChileCompra / Compra Ágil benchmarks.
- **Financial & Open Insurance Comparators (Chile):** Credit cards, UF mortgages, consumer loans, term deposits, and open insurance (SOAP, auto, travel) from CMF, SERNAC, and BCCh schedules.
- **Household & Public Markets (Chile — Independent Sample in `data/sample_benchmark.json`):** Live CNE Bencina en Línea fuel prices (`380` Gasolina 93 sample rows in `12` communes: `1,437`–`1,670 CLP/L`), MINEDUC MiFuturo career wages (`582` sample programs across `12` careers: median `1,861,829 CLP/mo` Y5; separated tuition currencies: `500` CLP rows `>= $10,000` median **`$5,442,500 CLP/yr`**, `18` CLP zero rows, `64` UF rows `144`–`314 UF` median **`212 UF`**), all `99` FONASA Bonos PAD fixed copays (`25,550`–`15,842,290 CLP`), ODEPA food prices, and SIMCE schools.
- **Latin America Macro & Registries (`CL, MX, CO, BR, PE, AR`):** 6-country central bank macro comparison (BCCh, Banxico/DOF, SuperFinanciera CO, BCB, BCRP, BCRA), Mexico DENUE/SAT 69-B, Colombia SECOP II, and Brazil CNPJ lookups.

## Quick Connect (`< 10 seconds`, Zero API Key)

### Claude Code
```bash
claude mcp add --transport http rielx https://propilot.ai/mcp
```

### Codex CLI
```bash
codex mcp add rielx --url https://propilot.ai/mcp
```

### Cursor / Windsurf / Cline (`mcp.json`)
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

### Claude Desktop (`claude_desktop_config.json`)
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

### Portable Agent Skill (`skills.sh` / OpenClaw / ClawHub)
```bash
npx skills add propilot-ai/chile-open-data-mcp --skill rielx
```

See [`llms-install.md`](llms-install.md) for autonomous agent installation instructions.

## 5 Meta-Tools (`445` tokens `o200k_base`)

| Meta-tool | Purpose | Example |
|---|---|---|
| `catalog_search` | Discover datasets/capabilities by topic and country | `{"query":"bencina","country":"CL"}` |
| `catalog_describe` | Inspect exact schema, sources, periods, and examples | `{"tool":"search_fuels"}` |
| `execute` | Execute any dataset query (`max_credits: 0` = free) | `{"tool":"search_fuels","params":{"comuna":"nunoa","fuel":"93"},"max_credits":0}` |
| `wallet_status` | Check daily quota and account tier | `{}` |
| `job_status` | Poll asynchronous jobs (current datasets are synchronous) | `{"job_id":"..."}` |

## Runnable Examples

```bash
# Python REST API quickstart (zero dependencies, Python 3.10+)
python3 examples/python_api_quickstart.py

# Node.js Streamable HTTP MCP client (zero dependencies, Node 18+)
node examples/mcp_client_example.mjs
```

## Licensing Scope & Source Provenance Matrix

- **Propilot original code, examples, manifests, and skill files (`examples/`, `server.json`, `.cursor-plugin/`, `skills/`):** **MIT License** (see `LICENSE`).
- **Propilot documentation and compilation structure (`README.md`, `llms-install.md`, schema metadata):** **CC-BY-4.0** only where compatible with upstream public-agency terms.
- **Upstream public records in `data/sample_benchmark.json`:** Remain governed by each issuing public agency's original terms (no blanket CC-BY-4.0 relicensing claimed over third-party records; founders D12 review applies prior to public release):

| `source_id` | Primary Agency | Version | Source URL | Upstream License / Status |
|---|---|---|---|---|
| `cl_cne_fuels` | CNE — Bencina en Línea | `cl_cne_fuels@2026-12-12` | https://bencinaenlinea.cl/ | Datos públicos sin SPDX explícito en API |
| `cl_mineduc_mifuturo` | MINEDUC — MiFuturo.cl | `cl_mineduc_mifuturo@2026-12-12` | https://www.mifuturo.cl/ | Datos públicos sin SPDX explícito en API; CLP y UF separados |
| `cl_fonasa_bonos_pad` | FONASA Chile | `cl_salud_pad_clinicas@2026-12` | https://www.fonasa.gob.cl/bonos-pad/ | `license_spdx: null` — sin SPDX explícito |
| `latam_central_banks` | BCCh, Banxico/DOF, SuperFinanciera CO, BCB, BCRP, BCRA | `2026-12-10..2026-12-12` | https://propilot.ai/devs | Series oficiales bajo términos de cada banco central |

- **Academic citation:** See [`CITATION.cff`](CITATION.cff).
