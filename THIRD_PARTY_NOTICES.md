# Third-party notices

The `third-party/` folder redistributes the open-source plugins below **unmodified**, each with its own `LICENSE` file, so that you can get a broad skill set from one repository. They are copyrighted by their respective authors, are **not** written by or affiliated with Suhanur Rahman, and are **not** covered by this repository's MIT license: each plugin stays under the license named here. To remove one, delete its folder and its entry in `.claude-plugin/marketplace.json`.

| Plugin | Version | License | Author | Source |
|---|---|---|---|---|
| `superpowers` | 7.1.0 | MIT | Jesse Vincent | https://github.com/obra/superpowers |
| `frontend-design` | 1.1.1 | Apache-2.0 | Anthropic | Anthropic plugin directory |
| `design-skills` | 1.0.0 | MIT | Carlos Cuellar | https://cuellarfr.github.io/design-skills/ |
| `modern-web-guidance` | 0.0.194 | Apache-2.0 | Google Chrome | https://github.com/GoogleChrome/modern-web-guidance |
| `seo-audit` | 0.1.30 | MIT | Sergey Skripko | https://github.com/grayskripko/marketing-skills/tree/main/plugins/seo-audit |
| `skill-creator` | n/a | Apache-2.0 | Anthropic | Anthropic plugin directory |
| `humanizer` | 3.1.0 | MIT | blader | https://github.com/blader/humanizer |
| `unslop` | 1.8.4 | MIT | Jean-Luc Winkler | https://github.com/jlwin/unslop_ai |
| `image-generation` | 1.0.0 | MIT | Ahmed Raza | https://github.com/ahmedraza28/image-generation-skill |
| `motion-reel` | 1.3.0 | MIT | Aries Spring | https://github.com/Aries-Spring/motion-reel |
| `watch-video` | 1.0.0 | MIT | Marcin Sufa | https://github.com/MarcinSufa/claude-watch-video |
| `data` | 1.1.0 | Apache-2.0 | Anthropic | Anthropic knowledge-work-plugins catalog |
| `bio-research` | 1.2.0 | Apache-2.0 | Anthropic | Anthropic knowledge-work-plugins catalog |
| `finance` | 1.3.0 | Apache-2.0 | Anthropic | Anthropic knowledge-work-plugins catalog |
| `marketing` | 1.2.0 | Apache-2.0 | Anthropic | Anthropic knowledge-work-plugins catalog |
| `product-management` | 1.2.0 | Apache-2.0 | Anthropic | Anthropic knowledge-work-plugins catalog |
| `sales` | 2.1.0 | Apache-2.0 | Anthropic | Anthropic knowledge-work-plugins catalog |
| `legal` | 1.3.0 | Apache-2.0 | Anthropic | Anthropic knowledge-work-plugins catalog |
| `productivity` | 1.3.1 | Apache-2.0 | Anthropic | Anthropic knowledge-work-plugins catalog |
| `pdf-viewer` | 0.2.0 | Apache-2.0 | Anthropic | Anthropic knowledge-work-plugins catalog |

Plugins marked *needs connectors* in the README ship a `.mcp.json` that points at external MCP services (for example a CRM, data warehouse or e-signature provider). They install and their skills load without those services, but features that read or write external data work only after you connect and authorize the service yourself.

## Deliberately not bundled

- **AGPL-licensed plugins** (e.g. Postiz): bundling would impose AGPL on this whole repository.
- **Plugins with no license file**, or whose license could not be verified: no permission to redistribute.
- **Anthropic's document skills** (docx, pdf, pptx, xlsx): source-available, not open source. Get them from Anthropic's official skills repository instead.
- **Private or organization-specific plugins.**

## Trademarks

"Claude" and "Anthropic" are trademarks of Anthropic, PBC. This project is community-made and is not affiliated with or endorsed by Anthropic.
