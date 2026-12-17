#!/usr/bin/env python3
"""PreToolUse hook: block edits to secrets and block obviously destructive shell commands.

Claude Code sends the event as JSON on stdin. Exit code 2 blocks the tool call and
feeds stderr back to Claude. Exit 0 allows it.
"""
import json
import re
import sys

PROTECTED = re.compile(r"(^|/)(\.env(\..+)?|id_rsa|id_ed25519|.*\.pem|.*credentials.*\.json)$")
DANGEROUS = re.compile(r"\brm\s+-[a-zA-Z]*r[a-zA-Z]*f?\s+(/|~|\$HOME)(\s|$)|\bgit\s+push\b.*--force(?!-with-lease)|\bmkfs\b|:\(\)\s*\{")

try:
    event = json.load(sys.stdin)
except json.JSONDecodeError:
    sys.exit(0)  # never break the session on malformed input

tool = event.get("tool_name", "")
args = event.get("tool_input", {}) or {}

if tool in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
    path = args.get("file_path", "")
    if PROTECTED.search(path):
        print(f"Blocked: {path} looks like a secret file. Ask the user to edit it manually.", file=sys.stderr)
        sys.exit(2)

if tool == "Bash":
    cmd = args.get("command", "")
    if DANGEROUS.search(cmd):
        print(f"Blocked destructive command: {cmd!r}. Propose a safer alternative.", file=sys.stderr)
        sys.exit(2)

sys.exit(0)
