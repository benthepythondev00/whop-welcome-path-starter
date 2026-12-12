// TypeScript example for the Welcome Path remote MCP server (no key needed).
// Endpoint: https://whop-member-onboarding.listingrail.com/api/mcp
const ENDPOINT = "https://whop-member-onboarding.listingrail.com/api/mcp";

async function callTool(name: string, args: Record<string, unknown> = {}) {
  const res = await fetch(ENDPOINT, {
    method: "POST",
    headers: { "Content-Type": "application/json", Accept: "application/json" },
    body: JSON.stringify({
      jsonrpc: "2.0",
      id: 1,
      method: "tools/call",
      params: { name, arguments: args },
    }),
  });
  const json = (await res.json()) as { result: { structuredContent: unknown } };
  return json.result.structuredContent;
}

console.log(await callTool("compare_whop_onboarding_apps", { include_pricing: true }));
console.log(await callTool("troubleshoot_private_tab"));
