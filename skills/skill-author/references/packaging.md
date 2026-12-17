# Packaging skills

## Contents
- Claude Code plugin
- Marketplace
- Zip for Claude.ai or the API
- Versioning

## Claude Code plugin
```text
my-plugin/
├── .claude-plugin/
│   └── plugin.json
└── skills/
    └── my-skill/
        └── SKILL.md
```
`plugin.json` minimum:
```json
{ "name": "my-plugin", "description": "What the bundle gives Claude.", "version": "1.0.0" }
```
Skills in `skills/` are discovered automatically. Test locally with `claude --plugin-dir ./my-plugin`.

## Marketplace
A repo becomes installable with `.claude-plugin/marketplace.json`:
```json
{
  "name": "my-marketplace",
  "owner": { "name": "Your Name" },
  "plugins": [
    { "name": "my-plugin", "source": "./", "description": "…", "version": "1.0.0" }
  ]
}
```
Users run `/plugin marketplace add owner/repo` then `/plugin install my-plugin@my-marketplace`.

## Zip for Claude.ai or the API
The folder must be the zip root:
```bash
cd skills && zip -r my-skill.zip my-skill -x "*/.DS_Store"
```
Upload via Settings → Capabilities → Skills, or the Skills API. Name and description limits are enforced at upload time, which is why the validator checks them first.

## Versioning
Tag releases (`v1.2.0`), keep a CHANGELOG, and bump the plugin version whenever a skill's behavior changes, because installed plugins update by version.
