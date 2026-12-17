import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";
const t = new StdioClientTransport({ command: "npx", args: ["tsx", "server.ts"] });
const c = new Client({ name: "t", version: "1" });
await c.connect(t);
console.log("tools:", (await c.listTools()).tools.map((x) => x.name));
const r: any = await c.callTool({ name: "add_numbers", arguments: { a: 2, b: 3 } });
console.log("result:", r.content[0].text);
await c.close();
