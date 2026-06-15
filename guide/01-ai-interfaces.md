# Chapter 01: AI Interfaces — How You Can Talk to AI

There is no single "right" way to use AI. Depending on your role and task, you might use a browser, a terminal, an IDE plugin, or a custom API. This chapter explains each interface type and when to choose it.

---

## 1. Browser / Web Interface

**Examples:** ChatGPT (chat.openai.com), Claude (claude.ai), Gemini (gemini.google.com), Perplexity

The easiest entry point. Open a tab, type a question, get an answer. No setup required.

**Best for:**
- One-off questions and research
- Drafting documents, emails, and reports
- Exploring what AI can do without commitment
- Non-technical users

**Limitations:**
- Hard to integrate into existing workflows
- Sessions often don't persist across conversations
- You have to copy/paste between AI and your work

---

## 2. Desktop Applications

**Examples:** Claude Desktop, ChatGPT Desktop, Jan, LM Studio, Msty

Installed applications that run on your computer. Often include features like system-level file access, persistent conversation history, and integration with local AI models.

**Best for:**
- Users who want a dedicated AI workspace
- Running local (offline) models (see Chapter 04)
- Persistent context across sessions
- Better privacy than browser-based tools

**Key feature:** Some desktop apps support **MCP (Model Context Protocol)**, allowing the AI to access your local files, databases, and tools directly.

---

## 3. IDE Integration

**Examples:** GitHub Copilot (VS Code, JetBrains), Cursor, Windsurf, Continue.dev, Cline

AI built directly into your code editor. The AI can see your entire codebase and suggest completions, refactors, explanations, and fixes inline.

**Best for:**
- Software developers
- Writing, reviewing, and explaining code
- Autocomplete on steroids
- Staying in flow — no switching windows

**Copilot vs Cursor vs Windsurf:** Copilot is a plugin; Cursor and Windsurf are full IDE forks with deeper AI integration. See Chapter 07 for a full comparison.

---

## 4. Command Line Interface (CLI)

**Examples:** Claude Code (`claude`), Aider, Gemini CLI, OpenAI CLI

Run AI directly from your terminal. You can pipe files, scripts, and command output into the AI and get structured responses back.

**Best for:**
- Developers and power users
- Automating AI-assisted tasks
- Scripting AI into CI/CD pipelines
- Working on remote servers (SSH)

**Example:**
```bash
# Ask Claude Code to explain a file
claude "explain what this script does" < my_script.py

# Generate a commit message from git diff
git diff | claude "write a commit message for these changes"
```

---

## 5. API (Application Programming Interface)

**Examples:** Anthropic API, OpenAI API, Google Gemini API, Mistral API

Call AI models programmatically from your own application. You send a request (usually JSON over HTTPS) and receive a response. You pay per token consumed.

**Best for:**
- Building AI-powered products and features
- Processing large volumes of data
- Fine control over model behaviour (system prompts, temperature, etc.)
- Integrating AI into existing software

**Example (Python):**
```python
import anthropic

client = anthropic.Anthropic()
message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Summarise this document: ..."}]
)
print(message.content[0].text)
```

See Chapter 06 for pricing context.

---

## 6. MCP — Model Context Protocol

**What it is:** An open standard (created by Anthropic, now widely adopted) that lets AI models connect to external tools and data sources in a standardised way.

Think of it as a **plugin system for AI**. Instead of copy-pasting data into a chat window, the AI connects directly to your database, file system, Slack, GitHub, browser, etc.

**Examples of MCP servers:**
- Filesystem access (read/write local files)
- GitHub integration (read PRs, create issues)
- Database connectors (query Postgres, SQLite)
- Browser automation (Playwright, Puppeteer)
- Slack, Jira, Notion connectors

**Best for:**
- Power users who want AI deeply integrated into workflows
- Developers building AI agents
- Eliminating copy-paste between AI and tools

**How to use it:**
- Claude Desktop and Claude Code support MCP natively
- Configure MCP servers in `~/.claude/mcp.json` (or equivalent)
- Community MCP servers available at: github.com/modelcontextprotocol/servers

---

## Choosing Your Interface

| Interface | Technical Skill | Setup | Best Use Case |
|-----------|----------------|-------|---------------|
| Browser | None | None | Quick tasks, exploring |
| Desktop App | Low | Easy | Daily AI assistant |
| IDE Plugin | Medium | Easy | Coding |
| CLI | Medium-High | Medium | Automation, power use |
| API | High | Medium | Building products |
| MCP | High | Advanced | Deep workflow integration |

**Recommended starting path:** Browser → Desktop App → IDE Plugin → CLI → API → MCP

---

*Next: [Chapter 02 — LLM History](02-llm-history.md)*
