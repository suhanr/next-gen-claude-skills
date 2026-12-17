# Hooks and settings reference

## Contents
- Hook events
- Configuration shape
- Input and exit codes
- Recipes
- Debugging

## Hook events
| Event | Fires | Typical use |
|---|---|---|
| `SessionStart` | session begins or resumes | load context, set env |
| `UserPromptSubmit` | user sends a prompt | add context, validate |
| `PreToolUse` | before a tool runs | block or modify risky calls |
| `PostToolUse` | after a tool succeeds | format, lint, run tests |
| `Notification` | agent needs attention | desktop or chat ping |
| `Stop` / `SubagentStop` | agent finishes | final checks, notifications |
| `PreCompact` | before context compaction | save key notes |

Check the current docs for the full, up-to-date event list.

## Configuration shape
```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit",
        "hooks": [
          { "type": "command", "command": "npx prettier --write \"$(jq -r '.tool_input.file_path')\"", "timeout": 30 }
        ]
      }
    ]
  }
}
```
`matcher` is a tool-name pattern (regex-like, `|` for alternatives). Events without tools (like `Stop`) take no matcher.

## Input and exit codes
- The event arrives as **JSON on stdin**: `session_id`, `cwd`, `hook_event_name`, and for tool events `tool_name` and `tool_input` (for example `file_path`, `command`).
- Exit `0`: success (stdout may be shown or added as context depending on event).
- Exit `2`: **blocking error**. For `PreToolUse` the tool call is cancelled and **stderr is returned to Claude** so it can adjust.
- Other non-zero: non-blocking error, shown to the user.
- `$CLAUDE_PROJECT_DIR` points to the project root; use it for script paths.

## Recipes
**Format after every edit** (PostToolUse, matcher `Edit|Write|MultiEdit`): run the project formatter on the touched file.

**Block secrets and destructive commands**: [../templates/hooks/protect_files.py](../templates/hooks/protect_files.py) (tested with piped JSON).

**Run fast tests when the agent stops** (`Stop`): run the quick suite; on failure exit 2 with a short summary so Claude keeps working.

**Notify when input is needed** (`Notification`): call `notify-send`, `osascript` or a webhook.

## Debugging
1. Test the script alone: `echo '{"tool_name":"Edit","tool_input":{"file_path":".env"}}' | ./hook.py; echo $?`.
2. Use `/hooks` inside Claude Code to confirm registration and `claude --debug` to see execution.
3. Hooks snapshot at session start. Restart the session after editing settings.
4. Permission rule syntax examples: `Bash(npm run test:*)` (prefix match), `Read(./.env)`, `Edit(src/**)`. Verify against the current docs.
