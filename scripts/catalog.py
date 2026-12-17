"""Presentation metadata for every skill. The skill's name and description come from
its SKILL.md frontmatter (single source of truth); this file only adds display data.
"""

REPO = "suhanr/next-gen-claude-skills"
REPO_URL = f"https://github.com/{REPO}"
SITE_URL = "https://suhanr.github.io/next-gen-claude-skills"
AUTHOR = "Suhanur Rahman"
AUTHOR_URL = "https://github.com/suhanr"
VERSION = "3.0.0"

# key -> (label, color, one-line meaning)
CATEGORIES = {
    "build":   ("Build",              "#F2775A", "Ship complete products, apps and games"),
    "ai":      ("AI & Agents",        "#A78BFA", "LLM systems, agents, prompts and tooling"),
    "arch":    ("Architecture & Data", "#5BC0EB", "System design, databases and analysis"),
    "ship":    ("Ship & Secure",      "#5FD08E", "Deploy, protect and speed up production"),
    "quality": ("Quality & Craft",    "#F5C451", "Test, debug, review and modernize code"),
    "growth":  ("Web, Design & Growth", "#F472B6", "Interfaces, accessibility, docs, search and community"),
    "research": ("Research & Education", "#2DD4BF", "Deep research, scholarship, teaching and learning"),
    "business": ("Business & Finance",  "#FB923C", "Strategy, unit economics, pitches and proposals"),
    "media":   ("Video, Motion & Graphics", "#D946EF", "Edit video, code motion graphics, design visuals and brands"),
}

# slug -> dict(title, short, cat, icon, tagline, keywords)
SKILLS = {
    "next-gen-full-stack-engineer": dict(
        title="Full-Stack Engineer", short="Full-Stack", cat="build", icon="layers",
        tagline="Build, test, deploy and run complete web apps and APIs end to end.",
        keywords=["full-stack developer", "web app", "REST API", "SaaS", "deployment"]),
    "product-engineer-zero-to-one-builder": dict(
        title="Product Engineer (0→1)", short="Product 0→1", cat="build", icon="bulb",
        tagline="Turn ambiguous ideas into a validated, shippable MVP fast.",
        keywords=["MVP", "product engineering", "startup", "prototype", "validation"]),
    "mobile-app-engineer": dict(
        title="Mobile App Engineer", short="Mobile", cat="build", icon="phone",
        tagline="Ship Android, iOS and cross-platform apps with offline-first quality.",
        keywords=["Android", "iOS", "React Native", "Flutter", "app store"]),
    "game-developer": dict(
        title="Game Developer", short="Games", cat="build", icon="gamepad",
        tagline="Gameplay, systems, networking, graphics and performance for shipped games.",
        keywords=["Unity", "Unreal", "Godot", "game loop", "multiplayer"]),
    "api-design-engineer": dict(
        title="API Design Engineer", short="API Design", cat="build", icon="braces",
        tagline="Consistent, evolvable REST/OpenAPI contracts with errors, paging and idempotency.",
        keywords=["OpenAPI", "REST API design", "API versioning", "pagination", "webhooks"]),

    "ai-systems-architect": dict(
        title="AI Systems Architect", short="AI Architect", cat="ai", icon="nodes",
        tagline="Design agents, RAG, tool orchestration and evaluation architecture.",
        keywords=["AI agents", "RAG architecture", "LLM system design", "tool use", "evals"]),
    "ai-ml-engineer": dict(
        title="AI / ML Engineer", short="AI / ML", cat="ai", icon="chip",
        tagline="Train, fine-tune, evaluate and serve ML and LLM systems reliably.",
        keywords=["machine learning", "fine-tuning", "inference", "MLOps", "LLM"]),
    "automation-ai-automation-architect": dict(
        title="Automation Architect", short="Automation", cat="ai", icon="bolt",
        tagline="Reliable workflows that mix APIs, events, agents and human approval.",
        keywords=["workflow automation", "n8n", "Zapier", "agents", "orchestration"]),
    "prompt-context-engineer": dict(
        title="Prompt & Context Engineer", short="Prompts", cat="ai", icon="chat",
        tagline="Write, test and cache prompts; engineer context with real eval harnesses.",
        keywords=["prompt engineering", "system prompt", "LLM evals", "context window", "prompt caching"]),
    "mcp-server-builder": dict(
        title="MCP Server Builder", short="MCP Servers", cat="ai", icon="plug",
        tagline="Build, test and secure Model Context Protocol servers in TypeScript or Python.",
        keywords=["MCP", "Model Context Protocol", "tool design", "stdio", "Streamable HTTP"]),
    "skill-author": dict(
        title="Skill Author", short="Skill Author", cat="ai", icon="wand",
        tagline="Create, validate and package Agent Skills that actually trigger.",
        keywords=["SKILL.md", "Agent Skills", "skill description", "plugin marketplace", "skill testing"]),
    "coding-agent-configurator": dict(
        title="Coding Agent Configurator", short="Agent Config", cat="ai", icon="sliders",
        tagline="CLAUDE.md, permissions, hooks and subagents that make agents behave.",
        keywords=["CLAUDE.md", "Claude Code hooks", "settings.json", "subagents", "permissions"]),

    "software-system-architect": dict(
        title="Software / System Architect", short="Architect", cat="arch", icon="blueprint",
        tagline="Scalable architectures with explicit trade-offs and evolution paths.",
        keywords=["system design", "distributed systems", "ADR", "scalability", "microservices"]),
    "database-data-engineer": dict(
        title="Database & Data Engineer", short="Data Eng", cat="arch", icon="database",
        tagline="Schemas, migrations, query tuning and reliable analytical pipelines.",
        keywords=["PostgreSQL", "data modeling", "ETL", "data warehouse", "SQL tuning"]),
    "data-analyst-research-scientist": dict(
        title="Data Analyst & Research Scientist", short="Data Analysis", cat="arch", icon="chart",
        tagline="Reproducible analysis, sound statistics and decision-ready reports.",
        keywords=["data analysis", "statistics", "visualization", "A/B testing", "research"]),

    "devops-cloud-sre-engineer": dict(
        title="DevOps, Cloud & SRE", short="DevOps / SRE", cat="ship", icon="cloud",
        tagline="CI/CD, infrastructure as code, observability and incident response.",
        keywords=["CI/CD", "Kubernetes", "Terraform", "observability", "SRE"]),
    "cybersecurity-engineer": dict(
        title="Cybersecurity Engineer", short="Security", cat="ship", icon="shield",
        tagline="Threat modeling, secure design, hardening and supply-chain security.",
        keywords=["OWASP", "threat modeling", "AppSec", "DevSecOps", "pentest"]),
    "performance-engineer": dict(
        title="Performance Engineer", short="Performance", cat="ship", icon="gauge",
        tagline="Profile first, then fix latency, throughput and memory with evidence.",
        keywords=["profiling", "latency", "Core Web Vitals", "load testing", "optimization"]),

    "qa-test-automation-engineer": dict(
        title="QA & Test Automation", short="QA / Testing", cat="quality", icon="flask",
        tagline="Risk-based test strategy, E2E automation and regression prevention.",
        keywords=["Playwright", "Cypress", "test automation", "E2E testing", "regression"]),
    "systematic-debugger": dict(
        title="Systematic Debugger", short="Debugging", cat="quality", icon="bug",
        tagline="Reproduce, bisect and prove the root cause before any fix.",
        keywords=["debugging", "git bisect", "flaky tests", "root cause analysis", "stack trace"]),
    "legacy-modernization-engineer": dict(
        title="Legacy Modernization", short="Modernization", cat="quality", icon="refresh",
        tagline="Refactor and migrate safely with characterization tests and strangler fig.",
        keywords=["refactoring", "legacy code", "migration", "codemod", "framework upgrade"]),
    "git-code-review-engineering-manager": dict(
        title="Git, Code Review & Eng Management", short="Code Review", cat="quality", icon="branch",
        tagline="Review discipline, version-control hygiene and sustainable delivery.",
        keywords=["code review", "git workflow", "pull requests", "tech debt", "engineering management"]),

    "ui-ux-design-engineer": dict(
        title="UI / UX Design Engineer", short="UI / UX", cat="growth", icon="layout",
        tagline="Accessible, responsive interfaces where design systems meet production code.",
        keywords=["UI design", "UX", "accessibility", "design system", "responsive"]),
    "technical-writer-documentation-engineer": dict(
        title="Technical Writer", short="Docs", cat="growth", icon="doc",
        tagline="Task-oriented developer docs, API references and troubleshooting guides.",
        keywords=["technical writing", "documentation", "API docs", "README", "tutorials"]),
    "seo-geo-specialist": dict(
        title="SEO & GEO Specialist", short="SEO / GEO", cat="growth", icon="search",
        tagline="Technical SEO, structured data and AI-answer visibility, with an audit script.",
        keywords=["SEO", "structured data", "sitemap", "llms.txt", "generative engine optimization"]),
    "open-source-maintainer": dict(
        title="Open Source Maintainer", short="Open Source", cat="growth", icon="heart",
        tagline="Launch and grow healthy public repos: README, community files, releases.",
        keywords=["open source", "README", "CONTRIBUTING", "semantic versioning", "GitHub repo"]),

    "web-accessibility-auditor": dict(
        title="Web Accessibility Auditor", short="Accessibility", cat="growth", icon="eye",
        tagline="WCAG 2.2 AA audits with a contrast checker and prioritized fixes.",
        keywords=["WCAG 2.2", "accessibility audit", "color contrast", "ARIA", "screen reader"]),
    "landing-page-conversion-designer": dict(
        title="Landing Page Conversion Designer", short="Landing Pages", cat="growth", icon="funnel",
        tagline="Messaging, structure and CRO experiments for pages that convert.",
        keywords=["landing page", "conversion rate optimization", "copywriting", "A/B test", "CTA"]),
    "localization-i18n-engineer": dict(
        title="Localization & i18n Engineer", short="i18n / L10n", cat="growth", icon="globe",
        tagline="Internationalize apps with ICU messages, RTL, locales and a key-checker script.",
        keywords=["i18n", "localization", "ICU MessageFormat", "RTL", "Intl API"]),

    "deep-research-analyst": dict(
        title="Deep Research Analyst", short="Deep Research", cat="research", icon="research",
        tagline="Multi-source research with source grading, citations and honest confidence.",
        keywords=["deep research", "literature review", "source evaluation", "fact checking", "citations"]),
    "academic-writing-scholar": dict(
        title="Academic Writing Scholar", short="Academic Writing", cat="research", icon="scroll",
        tagline="Structure papers, theses and grants; argue clearly and cite correctly.",
        keywords=["academic writing", "thesis", "research paper", "peer review", "citation style"]),
    "curriculum-lesson-designer": dict(
        title="Curriculum & Lesson Designer", short="Curriculum", cat="research", icon="cap",
        tagline="Backward-designed courses, lesson plans, rubrics and assessments.",
        keywords=["curriculum design", "lesson plan", "rubric", "learning objectives", "course design"]),
    "learning-coach-tutor": dict(
        title="Learning Coach & Tutor", short="Tutor", cat="research", icon="target",
        tagline="Socratic tutoring, study plans and spaced practice that build real understanding.",
        keywords=["tutor", "study plan", "spaced repetition", "active recall", "exam prep"]),

    "business-strategy-analyst": dict(
        title="Business Strategy Analyst", short="Strategy", cat="business", icon="compass",
        tagline="Market sizing, competitor analysis, positioning, go-to-market and OKRs.",
        keywords=["business strategy", "market sizing", "competitive analysis", "go-to-market", "OKRs"]),
    "startup-finance-modeler": dict(
        title="Startup Finance Modeler", short="Finance Model", cat="business", icon="calculator",
        tagline="Unit economics, runway and scenarios with a verified calculator script.",
        keywords=["unit economics", "LTV CAC", "runway", "financial model", "burn multiple"]),
    "pitch-proposal-writer": dict(
        title="Pitch & Proposal Writer", short="Pitch & Proposals", cat="business", icon="presentation",
        tagline="Investor decks, proposals, one-pagers and outreach that persuade with proof.",
        keywords=["pitch deck", "business proposal", "executive summary", "cold email", "press release"]),

    "data-wrangling-profiler": dict(
        title="Data Wrangling & Profiling", short="Data Profiling", cat="arch", icon="table",
        tagline="Profile, clean and validate messy datasets with a stdlib CSV profiler.",
        keywords=["data cleaning", "data profiling", "pandas", "CSV", "data quality"]),
    "data-visualization-designer": dict(
        title="Data Visualization Designer", short="Dataviz", cat="arch", icon="pie",
        tagline="Honest, accessible charts, with a CSV-to-SVG chart generator.",
        keywords=["data visualization", "chart design", "SVG chart", "dashboard", "color-blind safe"]),

    "video-editing-ffmpeg": dict(
        title="Video Editing with FFmpeg", short="Video Editing", cat="media", icon="film",
        tagline="Cut, resize, caption, normalize and export video with a tested FFmpeg toolkit.",
        keywords=["ffmpeg", "video editing", "subtitles", "vertical video", "compress video"]),
    "video-script-storyboard": dict(
        title="Video Script & Storyboard", short="Video Scripts", cat="media", icon="clapper",
        tagline="Hooks, scripts, shot lists and storyboards for explainers and short-form.",
        keywords=["video script", "storyboard", "shot list", "YouTube", "short-form video"]),
    "motion-graphics-video-coder": dict(
        title="Motion Graphics Video Coder", short="Motion Graphics", cat="media", icon="play",
        tagline="Render HTML/Canvas animation to MP4 with a deterministic frame renderer.",
        keywords=["motion graphics", "programmatic video", "Playwright", "HTML to video", "animated explainer"]),
    "svg-graphics-designer": dict(
        title="SVG Graphics Designer", short="SVG Graphics", cat="media", icon="pen",
        tagline="Hand-craft icons, logos and illustrations as clean SVG, and export to PNG.",
        keywords=["SVG", "icon design", "logo", "vector graphics", "illustration"]),
    "brand-identity-designer": dict(
        title="Brand Identity Designer", short="Brand Identity", cat="media", icon="palette",
        tagline="Positioning, voice, color scales and a usable brand guideline.",
        keywords=["brand identity", "color palette", "brand guidelines", "typography", "design tokens"]),
}

# Glyphs on a 24x24 grid, stroke-based. Each is SVG markup using currentColor.
GLYPHS = {
    "layers": '<path d="M12 3 3 8l9 5 9-5-9-5Z"/><path d="m3 12 9 5 9-5"/><path d="m3 16 9 5 9-5"/>',
    "bulb": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3Z"/>',
    "phone": '<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/>',
    "gamepad": '<path d="M6 8h12a4 4 0 0 1 4 4v1a3 3 0 0 1-5.2 2L15 14H9l-1.8 1A3 3 0 0 1 2 13v-1a4 4 0 0 1 4-4Z"/><path d="M7 10.5v3M5.5 12h3"/><circle cx="16" cy="11" r=".6"/><circle cx="18" cy="13" r=".6"/>',
    "braces": '<path d="M8 3H7a2 2 0 0 0-2 2v4a2 2 0 0 1-2 2 2 2 0 0 1 2 2v4a2 2 0 0 0 2 2h1M16 3h1a2 2 0 0 1 2 2v4a2 2 0 0 0 2 2 2 2 0 0 0-2 2v4a2 2 0 0 1-2 2h-1"/>',
    "nodes": '<circle cx="6" cy="6" r="2.2"/><circle cx="18" cy="6" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M8 7.2 10.8 16M16 7.2 13.2 16M8.2 6h7.6"/>',
    "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/>',
    "chat": '<path d="M21 15a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2Z"/><path d="M8 9h8M8 13h5"/>',
    "plug": '<path d="M9 2v5M15 2v5"/><path d="M6 7h12v4a6 6 0 0 1-12 0V7Z"/><path d="M12 17v5"/>',
    "wand": '<path d="m4 20 11-11"/><path d="M17 3v4M15 5h4M20 11v3M18.5 12.5h3"/>',
    "sliders": '<path d="M4 6h8M18 6h2M4 12h2M12 12h8M4 18h10M20 18h0"/><circle cx="15" cy="6" r="2.2"/><circle cx="9" cy="12" r="2.2"/><circle cx="17" cy="18" r="2.2"/>',
    "blueprint": '<rect x="9" y="3" width="6" height="5" rx="1"/><rect x="3" y="16" width="6" height="5" rx="1"/><rect x="15" y="16" width="6" height="5" rx="1"/><path d="M12 8v4M6 16v-4h12v4"/>',
    "database": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>',
    "chart": '<path d="M3 3v18h18"/><path d="M8 16v-5M13 16V7M18 16v-8"/>',
    "cloud": '<path d="M7 18a4 4 0 1 1 1-7.9A5 5 0 0 1 18 11a3.5 3.5 0 0 1 0 7Z"/><path d="M12 16v-4M10 13.5l2-2 2 2"/>',
    "shield": '<path d="M12 3 4.5 6v5.5c0 4.4 3 8 7.5 9.5 4.5-1.5 7.5-5.1 7.5-9.5V6L12 3Z"/><path d="m9 12 2 2 4-4"/>',
    "gauge": '<path d="M4 17a8 8 0 1 1 16 0"/><path d="m12 17 4-5"/><circle cx="12" cy="17" r="1"/>',
    "flask": '<path d="M9 3h6M10 3v6l-5.2 9.2A2 2 0 0 0 6.6 21h10.8a2 2 0 0 0 1.8-2.8L14 9V3"/><path d="M7.5 15h9"/>',
    "bug": '<path d="M8 9a4 4 0 0 1 8 0v6a4 4 0 0 1-8 0V9Z"/><path d="M12 9v11M4 13h4M16 13h4M5 7l3 2M19 7l-3 2M5 19l3-2M19 19l-3-2M9.5 4.5 11 6M14.5 4.5 13 6"/>',
    "refresh": '<path d="M3 12a9 9 0 0 1 15.5-6.2L21 8M21 3v5h-5M21 12a9 9 0 0 1-15.5 6.2L3 16M3 21v-5h5"/>',
    "branch": '<circle cx="6" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><circle cx="18" cy="9" r="2"/><path d="M6 7v10M18 11c0 3-3 4-6 4H8.5"/>',
    "layout": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M9 9v11"/>',
    "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5Z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m21 21-5-5"/><path d="m8 13 2-2 2 1.5 3-3"/>',
    "heart": '<path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11Z"/>',
    "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/>',
    "funnel": '<path d="M3 4h18l-7 8v6l-4 2v-8L3 4Z"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
    "research": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h4"/><path d="M14 3v5h5v2"/><circle cx="16" cy="16" r="3.5"/><path d="m21 21-2.5-2.5"/>',
    "scroll": '<path d="M8 4h11v13a3 3 0 0 1-3 3H6a3 3 0 0 0 3-3V4Z"/><path d="M8 4a3 3 0 0 0-3 3v1h3M12 9h4M12 13h4"/>',
    "cap": '<path d="m2 9 10-5 10 5-10 5L2 9Z"/><path d="M6 11.5V16c0 1.5 2.7 3 6 3s6-1.5 6-3v-4.5M22 9v6"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5 5-2Z"/>',
    "calculator": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M12 12h4M8 16h2M12 16h4"/>',
    "presentation": '<path d="M3 4h18M5 4v11h14V4M12 15v5M8 20h8"/><path d="m8 11 3-3 2 2 3-3"/>',
    "table": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M3 15h18M9 4v16"/>',
    "pie": '<path d="M12 3a9 9 0 1 0 9 9h-9V3Z"/><path d="M15 3.5A9 9 0 0 1 20.5 9H15V3.5Z"/>',
    "film": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 4v16M17 4v16M3 9h4M3 15h4M17 9h4M17 15h4"/>',
    "clapper": '<path d="M4 9h16v11H4V9Z"/><path d="m4 9 2-5 4 1-1.5 4M10.5 5.5 14.5 6.5 13 9M16 6.8l4 1L19 11"/>',
    "play": '<circle cx="12" cy="12" r="9"/><path d="m10 8.5 6 3.5-6 3.5v-7Z"/>',
    "pen": '<path d="M12 2 5.5 13 12 20l6.5-7L12 2Z"/><circle cx="12" cy="11" r="1.6"/><path d="M12 12.6V20M9 22h6"/>',
    "palette": '<path d="M12 3a9 9 0 0 0 0 18c1.5 0 2-1 1.5-2.2-.6-1.4.3-2.8 2-2.8H18a3 3 0 0 0 3-3A9 9 0 0 0 12 3Z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7" r="1"/><circle cx="15" cy="7.5" r="1"/>',
}


# Bundled open-source plugins, vendored unmodified under third-party/<name>/ with their own LICENSE.
# name -> dict(author, license, upstream, group, blurb, mcp)  (version/skill count are read from disk)
# `upstream` is only given where the plugin's own manifest names a repository; otherwise `source` names the catalog.
THIRD_PARTY = {
    "superpowers": dict(author="Jesse Vincent", license="MIT", upstream="https://github.com/obra/superpowers", group="Engineering workflow",
        blurb="TDD, systematic debugging, planning, code review, git worktrees and subagent-driven development.", mcp=False),
    "frontend-design": dict(author="Anthropic", license="Apache-2.0", source="Anthropic plugin directory", group="Web & design",
        blurb="Distinctive, production-grade frontend interfaces that avoid generic AI aesthetics.", mcp=False),
    "design-skills": dict(author="Carlos Cuellar", license="MIT", upstream="https://cuellarfr.github.io/design-skills/", group="Web & design",
        blurb="UX research, design systems, accessibility audit, critique, journey mapping, interaction design and UX writing.", mcp=False),
    "modern-web-guidance": dict(author="Google Chrome", license="Apache-2.0", upstream="https://github.com/GoogleChrome/modern-web-guidance", group="Web & design",
        blurb="Current web-platform best practices and Chrome Extension (Manifest V3) guidance.", mcp=False),
    "seo-audit": dict(author="Sergey Skripko", license="MIT", upstream="https://github.com/grayskripko/marketing-skills/tree/main/plugins/seo-audit", group="Web & design",
        blurb="Site, page and code-level SEO audits, fix plans and Search Console review.", mcp=False),
    "skill-creator": dict(author="Anthropic", license="Apache-2.0", source="Anthropic plugin directory", group="Authoring",
        blurb="Create, evaluate and iteratively improve Agent Skills.", mcp=False),
    "humanizer": dict(author="blader", license="MIT", upstream="https://github.com/blader/humanizer", group="Writing",
        blurb="Rewrite AI-sounding text so it reads like a person wrote it.", mcp=False),
    "unslop": dict(author="Jean-Luc Winkler", license="MIT", upstream="https://github.com/jlwin/unslop_ai", group="Writing",
        blurb="Writing guardrail against AI slop in English and German.", mcp=False),
    "image-generation": dict(author="Ahmed Raza", license="MIT", upstream="https://github.com/ahmedraza28/image-generation-skill", group="Media",
        blurb="Prompting best practices for any text-to-image model.", mcp=False),
    "motion-reel": dict(author="Aries Spring", license="MIT", upstream="https://github.com/Aries-Spring/motion-reel", group="Media",
        blurb="Product and showreel motion videos rendered from code.", mcp=False),
    "watch-video": dict(author="Marcin Sufa", license="MIT", upstream="https://github.com/MarcinSufa/claude-watch-video", group="Media",
        blurb="Let Claude watch a video (local file or URL) via frames and transcript.", mcp=False),
    "data": dict(author="Anthropic", license="Apache-2.0", source="Anthropic knowledge-work-plugins catalog", group="Data & research",
        blurb="SQL, exploration, statistics, visualization, dashboards and validation.", mcp=True),
    "bio-research": dict(author="Anthropic", license="Apache-2.0", source="Anthropic knowledge-work-plugins catalog", group="Data & research",
        blurb="Life-science research workflows: single-cell QC, Nextflow, scvi-tools, problem selection.", mcp=True),
    "finance": dict(author="Anthropic", license="Apache-2.0", source="Anthropic knowledge-work-plugins catalog", group="Business",
        blurb="Financial statements, close management, reconciliation, variance and SOX testing.", mcp=True),
    "marketing": dict(author="Anthropic", license="Apache-2.0", source="Anthropic knowledge-work-plugins catalog", group="Business",
        blurb="Campaign plans, content, email sequences, brand review and performance reports.", mcp=True),
    "product-management": dict(author="Anthropic", license="Apache-2.0", source="Anthropic knowledge-work-plugins catalog", group="Business",
        blurb="Specs and PRDs, roadmaps, sprint planning, research synthesis and metrics review.", mcp=True),
    "sales": dict(author="Anthropic", license="Apache-2.0", source="Anthropic knowledge-work-plugins catalog", group="Business",
        blurb="Account research, call prep, pipeline and forecast reviews, outreach and deal management.", mcp=True),
    "legal": dict(author="Anthropic", license="Apache-2.0", source="Anthropic knowledge-work-plugins catalog", group="Business",
        blurb="Contract review, NDA triage, compliance checks and legal risk assessment (not legal advice).", mcp=True),
    "productivity": dict(author="Anthropic", license="Apache-2.0", source="Anthropic knowledge-work-plugins catalog", group="Business",
        blurb="Task management and workplace memory.", mcp=True),
    "pdf-viewer": dict(author="Anthropic", license="Apache-2.0", source="Anthropic knowledge-work-plugins catalog", group="Business",
        blurb="Interactive PDF viewing, annotation, form filling and signing.", mcp=True),
}
