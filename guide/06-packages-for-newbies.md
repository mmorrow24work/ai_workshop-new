# Chapter 06: Packages for Newbies — What to Buy and What You Get

When you're starting out, subscriptions are the best way to explore AI without worrying about per-token costs. Here's what each major option offers.

---

## Claude Pro (Anthropic)

**Price:** ~$20 USD/month (individual), $25/seat/month (Teams)
**URL:** claude.ai

### What You Get
- Access to all Claude models including Claude Opus (the most capable)
- Significantly higher usage limits than the free tier
- Priority access during high-demand periods
- Projects — persistent contexts for ongoing work
- File uploads (PDFs, images, documents)
- Extended Thinking (Claude reasons through problems step-by-step)
- Claude Code integration

### Usage Limits
Claude Pro does **not** give you unlimited usage. Limits are applied per **session** and weekly.

- **Message limits** vary by model. More powerful models (Opus) have lower limits than faster models (Sonnet, Haiku).
- **Context consumed per message** counts toward your limit — a message with a 50-page PDF costs more limit than a short question.
- Limits **reset on a rolling basis** (typically every few hours, not at midnight).
- During high demand, you may see: *"You've reached your usage limit for Claude Opus. Try again in X hours or switch to Claude Sonnet."*

### Session Limits
A "session" in Claude Pro typically refers to the web conversation context. There's no hard cut-off per conversation, but:
- Very long conversations (100k+ tokens) may hit limits faster
- Starting a new conversation resets the current context (not the usage counter)

### Tips for Claude Pro Users
- Use **Claude Sonnet** for most tasks — it's very capable and has higher limits
- Reserve **Opus** for genuinely complex tasks where you need the best
- Use **Projects** to maintain context without re-uploading files every session
- If you hit limits, the limit refreshes in a few hours — you don't have to wait until next month

### Claude Pro vs Teams vs Enterprise
| Feature | Free | Pro | Teams | Enterprise |
|---------|------|-----|-------|------------|
| Claude Opus | No | Yes (limited) | Yes | Yes |
| Usage limits | Very low | Moderate | Higher | Custom |
| Admin controls | No | No | Yes | Yes |
| SSO/SAML | No | No | No | Yes |
| Custom data retention | No | No | No | Yes |
| Price | Free | $20/mo | $25/seat/mo | Custom |

---

## ChatGPT Plus (OpenAI)

**Price:** $20 USD/month
**URL:** chat.openai.com

### What You Get
- GPT-4o access (multimodal — text, images, voice)
- Access to o3 reasoning model (limited)
- DALL-E image generation built in
- Advanced data analysis (upload files, run Python code)
- Custom GPTs (no-code AI app builder)
- Memory (AI remembers facts about you across conversations)
- Voice Mode (real-time audio conversation)
- Web browsing (up-to-date answers via search)

### Usage Limits
- GPT-4o: high limits (~80 messages/3 hours in practice)
- o3: significantly lower limits (perhaps 10–20 per day depending on load)
- Limits reset on a rolling 3-hour window
- If you hit GPT-4o limits, you drop back to GPT-4o mini (still capable, but less powerful)

### ChatGPT Free vs Plus
| Feature | Free | Plus |
|---------|------|------|
| GPT-4o | Limited | Full access |
| o3 reasoning | No | Limited |
| Image generation | No | Yes |
| File uploads | Limited | Yes |
| Web browsing | Limited | Yes |
| Custom GPTs | View only | Create |
| Memory | No | Yes |
| Price | Free | $20/mo |

---

## GitHub Copilot

**Price:** $10–19 USD/month (individual), from $19/seat/month (Business)
**URL:** github.com/features/copilot

### What You Get
This is AI specifically for software development. It integrates into your editor (VS Code, JetBrains, Visual Studio, Vim).

- **Autocomplete:** Suggests code as you type (whole functions, boilerplate, algorithms)
- **Chat:** Ask questions about your code; get explanations and fixes
- **Inline edit:** Select code, ask it to change something
- **Pull request summaries:** Auto-generates PR descriptions
- **CLI assistance:** Suggests terminal commands

### Which Models Does It Use?
Copilot cycles between multiple models (GPT-4o, Claude Sonnet, Gemini) depending on the task and load. In 2025–2026, Anthropic's Claude Sonnet became the default for Copilot's chat features after benchmarking strongly.

### Usage Limits
Individual Copilot has no hard message limits for most features. Heavy API usage for chat may be rate-limited.

### Copilot vs Cursor vs Claude Code
See [Chapter 07](07-harness-options.md) for a full comparison.

---

## Google Gemini Advanced / One AI Premium

**Price:** $19.99 USD/month (bundled into Google One AI Premium)
**URL:** gemini.google.com

### What You Get
- Gemini 2.5 Pro access (best reasoning and longest context)
- Gemini in Gmail, Docs, Sheets, Slides ("Help me write", summaries)
- Gemini in Google Meet (real-time meeting notes)
- NotebookLM Plus (AI research assistant)
- 2 TB Google Drive storage

### Best For
If you live in Google Workspace (Gmail, Docs, Sheets), this gives you AI everywhere in your workflow without switching tools.

### Usage Limits
Similar rolling window limits to others. Gemini 2.5 Pro (the best model) has lower per-window limits.

---

## Choosing Your First Subscription

| If you... | Consider |
|-----------|----------|
| Want the best AI for general tasks and writing | Claude Pro |
| Want the best AI for coding | Claude Pro or GitHub Copilot |
| Want to build custom GPT tools without code | ChatGPT Plus |
| Are a developer working in VS Code | GitHub Copilot |
| Live in Google Workspace | Google One AI Premium |
| Want to try everything first | All have free tiers |

**My recommendation for newbies:** Start with the free tier of Claude and ChatGPT. After a week, you'll know which fits your workflow — then subscribe to that one.

---

## Free Tiers Worth Knowing

- **Claude Free** — Claude Sonnet, limited messages per day
- **ChatGPT Free** — GPT-4o with limits, no image generation
- **Google Gemini Free** — Gemini 2.0 Flash
- **GitHub Copilot Free** — 2,000 autocomplete suggestions + 50 chat messages per month
- **Perplexity Free** — AI search, useful for research

---

*Next: [Chapter 07 — Harness Options](07-harness-options.md)*
