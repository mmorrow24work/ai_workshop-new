# Chapter 05: LLM Tokens — What They Are and Why They Matter

Tokens are the currency of AI. Every time you interact with an LLM, you're spending tokens — and understanding them helps you work smarter and cheaper.

---

## What Is a Token?

A **token** is a chunk of text that the model processes. Tokens are not the same as words or characters — they're sub-word units that balance vocabulary size with frequency.

**Rough rule of thumb:**
- 1 token ≈ 4 characters of English text
- 1 token ≈ ¾ of a word
- 100 tokens ≈ 75 words
- 1,000 tokens ≈ 750 words ≈ 1.5 pages of text

**Examples:**
| Text | Approximate Tokens |
|------|--------------------|
| "Hello, world!" | 4 |
| "The quick brown fox jumps over the lazy dog" | 10 |
| A typical email | 100–300 |
| This entire chapter | ~1,500 |
| A 10-page Word document | ~4,000 |
| A 200-page book | ~100,000 |

---

## How Tokenization Works

Models use algorithms like **Byte Pair Encoding (BPE)** or **SentencePiece** to split text into tokens during training. The same tokenizer is used at inference time.

```
"tokenization" → ["token", "ization"]          (2 tokens)
"AI" → ["AI"]                                   (1 token)
"supercalifragilistic" → ["super", "cal", "i", "fra", "g", "il", "istic"] (7 tokens)
```

**Important consequences:**
- Rare words cost more tokens than common ones
- Code and technical text often tokenize inefficiently
- Non-English languages frequently use more tokens per word (up to 2-4x for some scripts)

**Try it yourself:** platform.openai.com/tokenizer lets you paste text and see exactly how it tokenises.

---

## Context Windows

The **context window** is the maximum number of tokens a model can "see" at once — including both your input (prompt) and the model's output (completion).

If your conversation exceeds the context window, older messages are dropped (usually from the beginning). The model then loses access to that earlier context — it "forgets" what was said.

**Current context windows (2026):**
| Model | Context Window |
|-------|---------------|
| Claude (Sonnet/Opus) | 200,000 tokens (~150k words) |
| Gemini 2.5 Pro | 1,000,000 tokens (~750k words) |
| GPT-4o | 128,000 tokens (~96k words) |
| Llama 3.1 (local) | 128,000 tokens |
| Mistral 7B (local) | 32,000 tokens |

A 200k context window can hold approximately a full novel, or the entire codebase of a medium-sized project.

---

## Tokens and Cost

API pricing is based on tokens consumed — separately for input and output.

**Example pricing (approximate, June 2026):**
| Model | Input (per 1M tokens) | Output (per 1M tokens) |
|-------|----------------------|----------------------|
| Claude Haiku 4.5 | $0.25 | $1.25 |
| Claude Sonnet 4.6 | $3.00 | $15.00 |
| Claude Opus 4.8 | $15.00 | $75.00 |
| GPT-4o mini | $0.15 | $0.60 |
| GPT-4o | $5.00 | $15.00 |

**Real-world cost example:**
- Processing a 10-page document (4,000 input tokens) + generating a 500-word summary (650 output tokens)
- With Claude Sonnet: 4,000 × $0.003 + 650 × $0.015 = $0.012 + $0.010 = **~2 cents per document**
- At scale (10,000 documents/day): ~**$200/day**

---

## Prompt Caching

Many providers offer **prompt caching** — if you send the same system prompt or context repeatedly, you're charged at a lower rate for the cached portion.

**Anthropic cache pricing:** Cached tokens cost ~90% less than fresh tokens. Useful when:
- Processing many documents with the same system prompt
- Running agents that reference the same codebase repeatedly

---

## Tips for Managing Tokens

**1. Be concise in system prompts**
Every token in your system prompt is charged on every API call. Trim unnecessary words.

**2. Summarise long conversations**
If a chat history grows long, summarise older portions instead of passing them in full.

**3. Use the right model for the task**
A simple classification task doesn't need Claude Opus. Use Haiku or GPT-4o mini for high-volume, straightforward tasks.

**4. Chunk large documents**
Instead of feeding a whole document into one call, split it into sections. This also improves answer quality.

**5. Monitor your usage**
Most providers have dashboards showing token consumption. Set usage limits/alerts to avoid surprise bills.

**6. Avoid asking for verbose output unnecessarily**
"Explain in great detail" versus "Give a brief summary" can be a 10x difference in output tokens.

---

## Tokens vs Subscriptions

When you use **Claude Pro** or **ChatGPT Plus** (monthly subscription), you don't pay per token — but you do face **usage limits**:
- Daily/weekly message limits (see Chapter 06 for details)
- Rate limiting during peak times
- Reduced limits for the most powerful models

Subscriptions make sense for personal, exploratory use. API pricing makes sense for building products.

---

*Next: [Chapter 06 — Packages for Newbies](06-packages-for-newbies.md)*
