"""Presentation metadata for every skill. The skill's name and description come from
its SKILL.md frontmatter (single source of truth); this file only adds display data.
"""

REPO = "suhanr/next-gen-claude-skills"
REPO_URL = f"https://github.com/{REPO}"
SITE_URL = "https://suhanr.github.io/next-gen-claude-skills"
AUTHOR = "Suhanur Rahman"
AUTHOR_URL = "https://github.com/suhanr"
VERSION = "2.0.0"

# key -> (label, color, one-line meaning)
CATEGORIES = {
    "build":   ("Build",              "#F2775A", "Ship complete products, apps and games"),
    "ai":      ("AI & Agents",        "#A78BFA", "LLM systems, agents, prompts and tooling"),
    "arch":    ("Architecture & Data", "#5BC0EB", "System design, databases and analysis"),
    "ship":    ("Ship & Secure",      "#5FD08E", "Deploy, protect and speed up production"),
    "quality": ("Quality & Craft",    "#F5C451", "Test, debug, review and modernize code"),
    "growth":  ("Design & Growth",    "#F472B6", "Interfaces, docs, search and community"),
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
}
