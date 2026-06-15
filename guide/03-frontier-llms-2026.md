# Chapter 03: Frontier LLMs in 2026

The LLM landscape in 2026 is rich, fast-moving, and competitive. Here's a practical guide to the major players.

---

## The Big Closed-Weight Models

### Anthropic — Claude Family

**Claude Sonnet 4.6 / Opus 4.8 / Haiku 4.5**

Anthropic's focus is on safety, reliability, and long-context reasoning. Claude models are widely regarded as the best for:
- Extended reasoning and analysis
- Following complex instructions precisely
- Coding (Sonnet 4.x benchmarks top coding leaderboards)
- Thoughtful, nuanced writing

**Key differentiators:**
- Constitutional AI training for safety
- Native tool use and agentic behaviour
- Claude Code is the leading AI coding CLI
- Long context windows (200k+ tokens)

**Pricing tier:** Haiku (cheapest/fastest) → Sonnet (balanced) → Opus (most capable)

---

### OpenAI — GPT and o-series

**GPT-4o, GPT-4o mini, o3, o4-mini**

OpenAI's models are the most widely integrated into third-party tools and enterprise software.

- **GPT-4o** — multimodal (text/image/audio), very fast, good all-rounder
- **o3 / o4** — "reasoning" models that think step-by-step before answering; best for maths, logic, and complex problem solving
- **GPT-4o mini** — fast, cheap, great for high-volume applications

**Key differentiators:**
- Widest third-party integration ecosystem
- Native voice mode (real-time audio conversation)
- DALL-E image generation built in
- Strongest track record in enterprise

---

### Google — Gemini Family

**Gemini 2.0 Flash, Gemini 2.5 Pro**

Google's Gemini models are natively multimodal and deeply integrated with Google Workspace.

- **Gemini 2.5 Pro** — extremely long context (1M+ tokens), strong reasoning
- **Gemini 2.0 Flash** — fast, cheap, good for real-time applications

**Key differentiators:**
- Industry-leading context windows (useful for processing large codebases or long documents)
- Native integration with Google Search (real-time web access)
- Google Workspace integration (Docs, Sheets, Gmail)
- Strong video understanding capabilities

---

### Mistral AI — Mistral and Mixtral

**Mistral Large 2, Mistral Small, Codestral**

French AI company with a focus on efficiency and European data sovereignty.

- Consistently produce small, efficient models that punch above their weight
- **Codestral** is a dedicated code model
- European hosting options for GDPR compliance

---

## Open-Weight Models (Free to Download and Run)

These models can be run on your own hardware — important for privacy and cost.

### Meta — Llama 4

The latest in Meta's Llama series. State-of-the-art open-weight performance.

- Multiple sizes from 8B to 405B+ parameters
- Runs on consumer GPUs at smaller sizes
- Huge ecosystem of fine-tunes and tools built on top

### DeepSeek — R2 / V3

Chinese AI lab producing models that rival top closed models at a fraction of the cost.

- **DeepSeek R1** — open-weight reasoning model that shocked the AI world
- Excellent at coding and mathematics
- Free to download and run locally

### Alibaba — Qwen 2.5 / 3.0

Alibaba's open-weight models, available in many sizes.

- Strong multilingual capability (especially Chinese)
- Good coding performance
- Runs efficiently on consumer hardware

### Microsoft — Phi-4

Small Language Models (SLMs) optimised for edge devices.

- Runs on laptops, phones, embedded devices
- Trained on synthetic, high-quality data rather than just web scale

---

## Capability Comparison (June 2026)

| Model | Coding | Reasoning | Speed | Context | Cost |
|-------|--------|-----------|-------|---------|------|
| Claude Opus 4.8 | ★★★★★ | ★★★★★ | ★★★ | 200k | $$$ |
| Claude Sonnet 4.6 | ★★★★★ | ★★★★ | ★★★★ | 200k | $$ |
| GPT-4o | ★★★★ | ★★★★ | ★★★★ | 128k | $$ |
| o3 | ★★★★ | ★★★★★ | ★★ | 128k | $$$ |
| Gemini 2.5 Pro | ★★★★ | ★★★★ | ★★★ | 1M+ | $$ |
| Llama 4 (405B) | ★★★★ | ★★★★ | ★★★ | 128k | Free* |
| DeepSeek R2 | ★★★★ | ★★★★★ | ★★★ | 64k | Free* |
| Mistral Large 2 | ★★★ | ★★★★ | ★★★★ | 128k | $$ |

*Free to download; compute costs money to run.

---

## How to Choose

**For coding:** Claude Sonnet 4.6 or Llama 4 (open)

**For reasoning and maths:** o3, Claude Opus 4.8, or DeepSeek R2

**For long documents:** Gemini 2.5 Pro (1M+ context window)

**For speed / real-time:** Gemini 2.0 Flash, GPT-4o mini, Claude Haiku 4.5

**For privacy / offline:** Llama 4, DeepSeek, Qwen via Ollama (see Chapter 04)

**For enterprise / compliance:** Claude (Anthropic), Azure OpenAI, or Mistral (EU hosting)

**For beginners exploring:** Claude Pro or ChatGPT Plus subscription (see Chapter 06)

---

## Keeping Up with Model Releases

LLMs improve monthly. Good benchmarks to follow:
- **LMSYS Chatbot Arena** (lmsys.org) — human preference rankings
- **HumanEval** — coding benchmarks
- **MMLU** — multi-subject knowledge
- **SWE-bench** — real software engineering tasks

---

*Next: [Chapter 04 — Offline LLM Hosting with Ollama](04-offline-hosting-ollama.md)*
