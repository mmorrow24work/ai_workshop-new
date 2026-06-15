# Chapter 02: LLM History — The Story of Language Models

Understanding where AI came from helps you appreciate where it is now — and where it's going.

---

## The Pre-Deep-Learning Era (1950s–2010s)

### 1950 — Alan Turing and the Turing Test
Alan Turing posed the question: *"Can machines think?"* He proposed an "imitation game" — if a human can't reliably tell whether they're talking to a machine or a person, the machine passes. This became the **Turing Test**, still referenced today.

### 1966 — ELIZA
The first chatbot, created at MIT. ELIZA used simple pattern matching to simulate a therapist. It had no real understanding — just clever rules. But it convinced some users they were talking to a real person, an early lesson in how humans anthropomorphise AI.

### 1980s–2000s — Expert Systems and Rule-Based AI
Companies built "expert systems" — AI that encoded human knowledge as if/then rules. Worked in narrow domains but couldn't handle ambiguity. This era ended when the complexity of maintaining rules exceeded the benefits.

### 1990s–2010s — Statistical NLP
Language processing shifted to statistics: count word frequencies, learn patterns from data. Tools like spam filters and early machine translation (e.g., Google Translate v1) worked this way. Better than rules, but still brittle.

---

## The Deep Learning Revolution (2012–2017)

### 2012 — AlexNet and the GPU Moment
A neural network trained on GPUs demolished the competition in the ImageNet image recognition competition. This proved deep learning at scale worked. Researchers began applying neural networks to language.

### 2013 — Word2Vec
Google researchers showed that neural networks could learn **word embeddings** — vector representations where words with similar meanings cluster together. "King" - "Man" + "Woman" ≈ "Queen". This was the first hint that neural networks could learn semantic meaning.

### 2015–2017 — Recurrent Neural Networks (RNNs) and LSTMs
Sequence models could process text word-by-word, with memory of what came before. Used for translation, summarisation, and early chatbots. Still limited by the challenge of "remembering" information over long sequences.

---

## The Transformer Era (2017–Present)

### 2017 — "Attention Is All You Need"
A landmark paper from Google introduced the **Transformer architecture**. Instead of processing text sequentially, Transformers process entire sequences in parallel using **attention mechanisms** — the model learns which words to pay attention to when predicting the next word.

This single paper is the foundation of every modern LLM.

### 2018 — BERT (Google)
**Bidirectional Encoder Representations from Transformers.** Pre-trained on massive text corpora, fine-tuned for specific tasks. BERT was the first model to achieve human-level performance on many NLP benchmarks. Made "pre-training + fine-tuning" the dominant paradigm.

### 2018 — GPT-1 (OpenAI)
OpenAI's first **Generative Pre-trained Transformer**. Trained on books, then fine-tuned. Showed that generative language models could be surprisingly capable. Few people noticed at the time.

### 2019 — GPT-2 (OpenAI)
OpenAI initially *refused to release* GPT-2, calling it "too dangerous." It could generate convincing paragraphs of text. In hindsight, modest by today's standards — but it sparked the first real public debate about AI safety.

### 2020 — GPT-3 (OpenAI)
175 billion parameters. Trained on most of the public internet. Could write code, answer questions, and generate coherent long-form text — with zero task-specific training (few-shot learning). The moment AI became undeniable.

---

## The ChatGPT Moment and Beyond (2022–2026)

### 2022 — InstructGPT and RLHF
OpenAI introduced **Reinforcement Learning from Human Feedback (RLHF)** — training the model to follow instructions using human ratings of outputs. This made GPT-3 dramatically more useful and aligned.

### November 2022 — ChatGPT
OpenAI released ChatGPT as a free demo. It reached **1 million users in 5 days** and **100 million in 2 months** — the fastest product adoption in history. It made LLMs a mainstream topic overnight.

### 2023 — The Explosion
- **GPT-4** (OpenAI) — multimodal, professional exam performance
- **Claude 2** (Anthropic) — strong reasoning, 100k context window
- **Llama 2** (Meta) — open-weights model; anyone could run it locally
- **Gemini** (Google) — natively multimodal from the start
- **Mistral 7B** — small but surprisingly capable open model

### 2024 — Agents and Reasoning
- **Claude 3** family (Haiku, Sonnet, Opus) — state of the art reasoning
- **GPT-4o** — native audio/vision/text in one model
- **o1** (OpenAI) — "thinking" model with extended chain-of-thought
- **Gemini 1.5** — 1 million token context window

### 2025 — The Reasoning and Efficiency Era
- Models got dramatically cheaper and faster
- **Claude 3.5 Sonnet** set a new benchmark for coding ability
- Open-source caught up fast (Llama 3, DeepSeek R1, Qwen 2.5)
- Reasoning models (thinking step-by-step before answering) became standard

### 2026 — Where We Are Now
See [Chapter 03 — Frontier LLMs in 2026](03-frontier-llms-2026.md) for the current state of the art.

---

## Key Lessons from History

1. **Progress is not linear** — years of slow progress followed by sudden leaps (Transformers, ChatGPT)
2. **Scale matters** — larger models with more data consistently outperform clever tricks
3. **Alignment is hard** — making models helpful, harmless, and honest is an ongoing research problem
4. **Open vs. closed** — the tension between open-source and proprietary models shapes the entire field
5. **Nobody predicted this** — even the researchers building these systems underestimated the pace of progress

---

*Next: [Chapter 03 — Frontier LLMs in 2026](03-frontier-llms-2026.md)*
