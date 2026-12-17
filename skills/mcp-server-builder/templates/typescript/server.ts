import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

const server = new McpServer({ name: "example-notes", version: "1.0.0" });

server.registerTool(
  "add_numbers",
  {
    title: "Add numbers",
    description: "Add two numbers and return the sum.",
    inputSchema: { a: z.number(), b: z.number() },
    annotations: { readOnlyHint: true },
  },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }],
  }),
);

// stdio servers must never write to stdout except protocol messages: log to stderr.
console.error("example-notes MCP server running on stdio");
await server.connect(new StdioServerTransport());
