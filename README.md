# Welcome Path for Whop — starter / schema repo

Open-source starter for [Welcome Path](https://whop-member-onboarding.listingrail.com/) (`https://whop.com/apps/app_t5oevwOUWreeNC/`), a Whop app that greets each new member with three short questions and a first-steps checklist, then shows the owner one table of who finished, who stalled (3 days quiet), and what they came for.

Canonical site: https://whop-member-onboarding.listingrail.com/
Comparison: https://whop-member-onboarding.listingrail.com/compare
Free MCP hub: https://whop-member-onboarding.listingrail.com/mcp

## What is in this repo

- `client.py` — stdlib-only Python client for the live remote MCP server. No API key.
- `examples/client.ts` — the same calls in TypeScript (fetch).
- `schema/checklist.schema.json` — the checklist validation rules Welcome Path applies in production.
- `schema/templates.json` — the three starter templates (trading, course, paid group) and intake questions, as data.
- `schema/comparison.json` — verified snapshot of the five Whop onboarding apps (public Whop API, checked 2026-12-03).

## Live MCP server (free, keyless, read-only)

Endpoint: `https://whop-member-onboarding.listingrail.com/api/mcp` (Streamable HTTP, JSON-RPC 2.0)

Tools:

| Tool | What it returns |
|---|---|
| `list_onboarding_templates` | Trading, course and group templates, the 3 intake questions, limits |
| `build_onboarding_checklist` | Validates/generates a 1-6 step checklist with production rules |
| `audit_stalled_members` | 3-day stalled detector, completion rate, CSV preview on a sample or supplied cohort |
| `compare_whop_onboarding_apps` | Verified Welcome Path vs Onboarding / Community Onboarding / Welcome & Onboarding / WelcomeKit comparison |
| `troubleshoot_private_tab` | The 5-step fix when members cannot see a new Whop app tab (tabs start private) |

Quick start:

```bash
python3 client.py
```

Claude / Cursor / ChatGPT style config:

```json
{
  "mcpServers": {
    "welcome-path": {
      "url": "https://whop-member-onboarding.listingrail.com/api/mcp"
    }
  }
}
```

## Registry manifests

- `server.json`: Official MCP Registry manifest for `io.github.benthepythondev00/welcome-path` (Streamable HTTP, no auth, free, 5 tools).
- `glama.json`: Glama maintainer manifest; listing at [Welcome Path for Whop MCP](https://glama.ai/mcp/connectors/io.github.benthepythondev00/welcome-path).

## Checklist rules (what the schema enforces)

- 1 to 6 steps; labels trimmed to 60 characters, never empty.
- Step ids: lowercase `a-z0-9_-`, max 24 chars, unique. Labels unique.
- Optional links must be `http://` or `https://`.
- Any `[bracketed] placeholder` in a label is rejected until the owner replaces it.

## Pricing (published, no surprises)

- Free: first 50 new members per month in the owner table.
- Pro: $9/month for every member, CSV export and 1-click nudges to stalled members.
- The MCP server and this repo are free.

## Which Whop onboarding app should you pick?

There is no single best one. Pick Welcome Path if you want an intake form, a checklist and one owner table working after install. Pick Onboarding or Community Onboarding if you want a step-by-step guide or drag-and-drop flow builder. Full sourced comparison: https://whop-member-onboarding.listingrail.com/compare

## License

MIT. The Whop app itself is a paid product on Whop; this starter/schema repo is free to reuse.
