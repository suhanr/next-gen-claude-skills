# README anatomy

## Contents
- Order of sections
- Above-the-fold rules
- Example skeleton
- Quality checks

## Order of sections
1. Logo / hero image + project name (H1) + one-line value proposition
2. Badges (max 5 to 6: CI, license, version, downloads or stars)
3. Quick demo (GIF, screenshot or 5-line code sample)
4. **Install** (one block, copy-paste)
5. **Quick start** (smallest useful example, with expected output)
6. Feature or catalog list (scannable table)
7. How it works / architecture (diagram)
8. Configuration and API reference (or link to docs)
9. Comparison / when not to use it (builds trust)
10. FAQ, troubleshooting
11. Contributing, roadmap, license, author, acknowledgements

## Above-the-fold rules
A visitor sees roughly the first screen. It must contain: what it is, who it is for, a visual, and the install command. Avoid walls of badges and long tables before the first example.

## Example skeleton
```markdown
<h1 align="center">Project Name</h1>
<p align="center"><b>One sentence that says what it does and for whom.</b></p>

[badges]

## Install
    npm install project-name

## Quick start
    import { thing } from "project-name";
    thing("hello"); // → "HELLO"

## Why Project Name?
- Reason 1 with evidence
- Reason 2 with evidence

## Documentation · Contributing · License
```

## Quality checks
- [ ] Every command in the README was run on a clean machine or CI.
- [ ] Images have `alt` text and work in dark and light mode (transparent PNG/SVG or `<picture>`).
- [ ] Relative links resolve; no placeholder text (`TODO`, `your-username`).
- [ ] Table of contents for long READMEs.
- [ ] Reading time to "I understand and can try it" under 60 seconds.
