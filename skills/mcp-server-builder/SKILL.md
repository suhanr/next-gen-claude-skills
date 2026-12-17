---
name: mcp-server-builder
description: Designs, builds, tests and ships Model Context Protocol (MCP) servers that give Claude and other AI clients safe access to APIs, databases, files and internal tools, using the official TypeScript or Python SDK. Use when the user asks to build or debug an MCP server, expose an API or database as MCP tools, add resources or prompts, choose stdio vs Streamable HTTP, configure .mcp.json or claude mcp add, fix tool schemas the model misuses, or secure an MCP integration.
---

# MCP Server Builder

Build MCP servers that models use correctly on the first try. The protocol part is easy. The hard part is **tool design**: names, schemas, descriptions and error messages are the entire UX, and the user of your server is a language model.

## Workflow

1. **Define the jobs, not the endpoints.** List 3 to 8 user goals ("find overdue invoices", "create a ticket"). Do not mirror a 200-endpoint REST API one-to-one. Many small overlapping tools cause wrong picks.
2. **Choose primitives.**
   - *Tool*: the model decides to call it (actions, queries).
   - *Resource*: app or user attaches read-only context by URI.
   - *Prompt*: reusable user-invoked template.
   Default to tools. Add resources only for stable, addressable content.
3. **Choose transport.** `stdio` for local servers launched by the client (simple, no auth surface). **Streamable HTTP** for remote or shared servers (needs auth, see [references/security.md](references/security.md)). Treat the old HTTP+SSE transport as legacy.
4. **Pick the SDK**, then scaffold from `templates/`:
   - TypeScript: `@modelcontextprotocol/sdk` + `zod` ([templates/typescript](templates/typescript)).
   - Python: `mcp` package ([templates/python](templates/python)).
   **Check the installed version first.** Python `mcp` v2 renamed `FastMCP` to `MCPServer` (`from mcp.server.mcpserver import MCPServer`). v1 uses `from mcp.server.fastmcp import FastMCP`. Pin the major version in your project and verify against the current SDK docs before copying snippets.
5. **Design each tool** with [references/tool-design.md](references/tool-design.md).
6. **Implement**, returning concise structured text. Mark read-only tools with `readOnlyHint`, destructive ones with `destructiveHint`.
7. **Smoke test** with the bundled client script, then with the MCP Inspector (`npx @modelcontextprotocol/inspector`), then in Claude Code.
8. **Register** with the client (below), write a README with install and config snippets.

## Tool design rules (the 80% that matters)

- **Name**: verb_noun, snake_case, specific (`search_invoices`, not `search`).
- **Description**: what it does, when to use it *and when not to*, what it returns. This text is the prompt.
- **Inputs**: few, typed, constrained (enums, min/max, regex). Describe each parameter with an example. Prefer IDs the model has already seen over free-form text.
- **Outputs**: return what the model needs for the next step, not the raw 5,000-line payload. Add `limit` + `cursor` pagination and a "truncated, N more" hint.
- **Errors**: return an actionable message the model can recover from ("Invoice 4012 not found. Use search_invoices to list valid IDs"). Use `isError: true` for tool failures rather than crashing the server.
- **Idempotency**: write tools accept an idempotency key or are safe to retry.

## Stdio rule that breaks most first servers

On stdio, **stdout is the protocol channel**. Never `print()` or `console.log()` to stdout. Log to **stderr**. One stray line corrupts the stream and the client reports a vague connection error.

## Register with a client

Claude Code (local stdio):

```bash
claude mcp add my-server -- node /abs/path/dist/server.js
claude mcp add --transport http my-remote https://example.com/mcp
claude mcp list
```

Project-shared config, committed as `.mcp.json`:

```json
{
  "mcpServers": {
    "my-server": {
      "command": "node",
      "args": ["./dist/server.js"],
      "env": { "API_BASE_URL": "https://api.example.com" }
    }
  }
}
```

Never commit secrets: reference environment variables and document them.

## Test checklist

- [ ] Server starts and `tools/list` returns every tool with a non-empty description.
- [ ] Each tool: happy path, invalid input, upstream failure, empty result, large result.
- [ ] Nothing writes to stdout except protocol frames.
- [ ] A fresh model, given only the tool list, picks the right tool for 5 realistic requests (write them down, run them).
- [ ] Secrets come from env vars; none appear in logs or tool output.

## Output to give the user

Server source, a README (what it exposes, install, config, env vars), the smoke-test command with its real output, and a short note listing tools with their read-only or destructive classification.

## Pitfalls

- Wrapping every REST endpoint as a tool: the model drowns in choices.
- Returning huge JSON: context explodes. Summarize and paginate.
- Trusting tool arguments: validate and authorize server-side, always. See [references/security.md](references/security.md).
- Assuming the client supports resources, prompts or sampling: tools are universal, the rest vary.
- Copying SDK snippets from memory: APIs move. Check the current official docs and the installed package version.

## References

- [references/tool-design.md](references/tool-design.md): schema, naming, description and error patterns with before/after examples.
- [references/security.md](references/security.md): auth for remote servers, prompt-injection and confused-deputy risks, least privilege.
