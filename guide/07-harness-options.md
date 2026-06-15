# Chapter 07: Harness Options — Choosing Your AI Coding Environment

A "harness" is the tool or environment that wraps an LLM and gives it context about your work — your code, your files, your terminal. Choosing the right harness dramatically affects your productivity.

---

## The Landscape

```
High Integration
       ▲
       │  Claude Code    Cursor / Windsurf
       │  (CLI agent)    (IDE fork)
       │
       │  GitHub Copilot  Continue.dev
       │  (IDE plugin)    (IDE plugin)
       │
       │  Aider
       │  (CLI)
       ▼
Low Integration
       Low Autonomy ←──────────────────→ High Autonomy
```

---

## Claude Code

**Type:** CLI-based AI coding agent
**Provider:** Anthropic
**URL:** claude.ai/code (or `npm install -g @anthropic-ai/claude-code`)

The most capable agentic coding tool available. Claude Code runs in your terminal and can:
- Read and edit files across your entire project
- Run shell commands, tests, and scripts
- Use MCP servers to connect to external tools
- Work autonomously on multi-step tasks ("Fix all the failing tests")
- Submit pull requests, manage git

**Key strengths:**
- Best-in-class for complex, multi-file tasks
- Deep context awareness — it can read your whole codebase
- Supports all languages and frameworks
- Runs in your existing terminal/IDE setup

**Key considerations:**
- CLI interface (not a GUI editor)
- Requires Claude subscription or API key
- Uses tokens (can be expensive for very large projects)

**When to use:** Complex multi-step engineering, refactoring, automated coding workflows, when you want an AI that can "just do it"

---

## Cursor

**Type:** IDE (VS Code fork with AI built in)
**URL:** cursor.com

Cursor is a fork of VS Code with deep AI integration. It feels like VS Code but has AI features that native Copilot can't match.

**Key features:**
- **Composer** — multi-file edit mode: describe a change and it rewrites multiple files at once
- **Tab** — next-level autocomplete that can make contextual multi-line suggestions
- **Chat** — ask about your codebase, get answers with code references
- **@ symbols** — reference specific files, docs, or web URLs in chat (`@file.py`, `@docs`)
- **Background agents** — run Claude Code-style tasks in the background

**Key strengths:**
- Familiar VS Code interface — easy migration
- Excellent for AI-first workflows
- Supports Claude, GPT-4o, and Gemini models

**Key considerations:**
- Subscription cost on top of any model costs ($20–40/month)
- Some users prefer not to use a fork (prefer staying in native VS Code)

**When to use:** Daily driver for developers who want AI-first coding in a GUI editor

---

## Windsurf (by Codeium)

**Type:** IDE (VS Code fork with AI built in)
**URL:** windsurf.ai

Windsurf is Cursor's main competitor. Its standout feature is **Cascade** — a "flow" mode that can plan and execute multi-step changes while showing you what it's thinking.

**Key features:**
- **Cascade** — agentic mode that chains actions (read files → run tests → fix errors → repeat)
- Inline suggestions
- Context-aware chat
- Free tier available (more generous than Cursor)

**Key strengths:**
- Free tier is competitive
- Cascade's agentic flow is excellent for complex tasks
- Good extension compatibility

**When to use:** Alternative to Cursor, especially if you want a strong free tier

---

## GitHub Copilot

**Type:** IDE plugin (works in VS Code, JetBrains, Visual Studio, Vim, Neovim)
**URL:** github.com/features/copilot

The original AI coding assistant, now significantly improved.

**Key features:**
- Inline autocomplete (the classic feature)
- Copilot Chat (sidebar assistant)
- `/fix`, `/explain`, `/tests` slash commands
- PR summaries
- Workspace context (understands your full repo with `@workspace`)
- CLI assistance (`gh copilot suggest <what you want to do>`)

**Key strengths:**
- Works inside your existing editor — no fork
- Tightest GitHub integration
- Available in more editors than any other tool
- Free tier for verified students and open-source maintainers

**Key considerations:**
- Less capable at multi-file agentic tasks vs. Cursor/Claude Code
- Individual autocomplete suggestions are excellent; complex tasks less so

**When to use:** Developer who wants to stay in their current editor and wants great autocomplete + chat

---

## Aider

**Type:** CLI-based AI pair programmer
**URL:** aider.chat

An open-source alternative to Claude Code. Runs in your terminal and uses git to make commits as it goes.

**Key features:**
- Works with any LLM (Claude, GPT-4o, Gemini, local Ollama models)
- Makes atomic git commits for every change — full audit trail
- Good at refactoring and feature additions
- Voice input support

**Key strengths:**
- Open source and free (only pay for API)
- Works with local/offline models
- Git integration is excellent

**When to use:** Open-source preference, wanting API flexibility, tight budget

---

## Continue.dev

**Type:** IDE plugin (VS Code and JetBrains)
**URL:** continue.dev

Open-source, fully configurable AI coding assistant. Connect to any model — Claude, OpenAI, Ollama, local models.

**Key features:**
- Bring your own model (no vendor lock-in)
- Works with local models (privacy)
- Custom commands and context providers
- Open source — you can inspect and modify the code

**When to use:** Privacy-conscious users, air-gapped environments, or those who want full control over which model is used

---

## open-claw

**Type:** Open-source Claude Code wrapper/alternative
**Notes:** Community project providing alternative interfaces to Claude-based coding. Explore on GitHub.

---

## hermes-agent

**Type:** Open-source AI agent framework
**Notes:** Community framework for building and running AI agents. Supports multiple models and tool integrations. Check GitHub for the latest version and features.

---

## Comparison Summary

| Tool | Type | Best For | Cost | Autonomy |
|------|------|----------|------|---------|
| Claude Code | CLI Agent | Complex multi-step tasks | API cost | Highest |
| Cursor | IDE fork | Daily AI-first coding | $20-40/mo + API | High |
| Windsurf | IDE fork | AI coding with free tier | Free / $10-20/mo | High |
| GitHub Copilot | Plugin | Staying in current editor | $10-19/mo | Medium |
| Aider | CLI | Open source, flexibility | API cost only | Medium-High |
| Continue.dev | Plugin | Privacy, local models | Free | Medium |

---

## Recommendation for Newbies

1. Start with **GitHub Copilot** (free tier) to get a feel for AI autocomplete
2. After a week, try **Claude Code** for a complex task — experience the difference
3. If you want a GUI: try **Cursor** or **Windsurf** 30-day trial
4. For privacy requirements: **Continue.dev + Ollama** (see Chapter 04)

---

*Next: [Chapter 08 — Security Best Practices](08-security-best-practices.md)*
