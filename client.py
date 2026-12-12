"""Minimal stdlib client for the Welcome Path remote MCP server.

Endpoint: https://whop-member-onboarding.listingrail.com/api/mcp
Transport: Streamable HTTP, JSON-RPC 2.0. No API key, no dependencies.
Run: python3 client.py
"""
import json
import urllib.request

ENDPOINT = "https://whop-member-onboarding.listingrail.com/api/mcp"


def call(tool: str, arguments: dict | None = None):
    body = json.dumps({
        "jsonrpc": "2.0", "id": 1, "method": "tools/call",
        "params": {"name": tool, "arguments": arguments or {}},
    }).encode()
    req = urllib.request.Request(ENDPOINT, data=body, headers={
        "Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())["result"]["structuredContent"]


if __name__ == "__main__":
    print(json.dumps(call("list_onboarding_templates", {"niche": "trading"}), indent=2)[:800])
    audit = call("audit_stalled_members", {"niche": "trading", "plan": "pro"})
    print("stalled:", audit["stalled_count"], "completion %:", audit["completion_rate_pct"])
    ok = call("build_onboarding_checklist", {"custom_steps": [{"id": "intro", "label": "Say hi in chat"}]})
    print("checklist valid:", ok["valid"], "steps:", ok["step_count"])
    bad = call("build_onboarding_checklist", {"custom_steps": [{"id": "x", "label": "Read this [add your link]"}]})
    print("placeholder rejected:", bad.get("valid") is False)
