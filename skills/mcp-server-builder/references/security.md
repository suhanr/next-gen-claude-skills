# Securing MCP servers

## Contents
- Threat model in one paragraph
- stdio servers
- Remote servers
- Prompt injection through tool output
- Least privilege checklist

## Threat model
A model decides which tools to call using text that may be attacker-controlled (web pages, emails, tickets). Anything your server returns re-enters that model's context. Assume tool output can carry instructions and tool arguments can be hostile.

## stdio servers
- Runs with the user's permissions. Document exactly which files, env vars and hosts it touches.
- Resolve and confine file paths to an allowed root (reject `..`, symlink escapes).
- Never build shell commands from arguments. Use argument arrays, not string concatenation.

## Remote servers (Streamable HTTP)
- Require authentication. The MCP authorization spec is built on OAuth 2.1; follow the current spec and your SDK's auth helpers rather than inventing a scheme.
- Validate the `Origin` header and bind to `127.0.0.1` for local HTTP servers (DNS rebinding protection).
- Never pass the client's token straight to a downstream API ("token passthrough"). Issue or exchange tokens scoped to your server.
- Enforce per-user authorization on every call, not only at connect time (avoid confused-deputy bugs).
- Rate-limit and log tool calls with user, tool and argument hash. Never log secrets.

## Prompt injection through tool output
- Return data, not instructions. Strip or clearly delimit untrusted text (`<untrusted_document>...</untrusted_document>` in the payload).
- Do not let read tools and exfiltration tools share a session without a confirmation step.
- Mark destructive tools with `destructiveHint` and keep a human approval in the client.

## Least privilege checklist
- [ ] Dedicated service account, read-only where possible.
- [ ] Allow-list of hosts, tables, paths.
- [ ] Output size caps and timeouts on every upstream call.
- [ ] Secrets only from env or a secret manager, rotated, never in tool output.
- [ ] Dependency lockfile and automated vulnerability scanning.
