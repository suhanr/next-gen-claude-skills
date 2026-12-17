# Templates

Both templates expose one tool (`add_numbers`) and were smoke-tested against a real SDK client.

## Python
```bash
python3 -m venv .venv && . .venv/bin/activate
pip install mcp            # v2: MCPServer. For v1 use `pip install "mcp<2"` and FastMCP (see below)
python smoke_test.py       # prints tools and a result
```
Using SDK v1? Replace the import and class:
```python
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("example-notes")
```

## TypeScript
```bash
npm install
npm run smoke              # starts server.ts over stdio and calls the tool
npm run build && npm start
```
