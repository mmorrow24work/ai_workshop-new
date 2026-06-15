# Chapter 04: Offline LLM Hosting — Run AI Locally with Ollama

Running AI models locally means your data never leaves your machine. No API costs, no privacy concerns, no internet required.

---

## Why Run AI Locally?

- **Privacy:** Client data, code, and documents never sent to external servers
- **Cost:** No per-token charges after initial setup
- **Speed:** No network latency for small models
- **Compliance:** Many regulated industries (healthcare, finance, legal) restrict what data can leave the network
- **Offline:** Works without internet access
- **Experimentation:** Try hundreds of community models for free

**The catch:** You need decent hardware, and local models lag behind frontier closed models in capability (though the gap narrows every month).

---

## Ollama — The Easiest Way to Run Local LLMs

**What it is:** An open-source tool that makes downloading and running LLMs as easy as using Docker.

**Website:** ollama.com

### Installation

```bash
# macOS / Linux
curl -fsSL https://ollama.com/install.sh | sh

# Windows
# Download installer from ollama.com
```

### Running Your First Model

```bash
# Download and run Llama 3 (8B — works on most computers)
ollama run llama3.2

# Run Mistral 7B
ollama run mistral

# Run Microsoft Phi-3 (small, very fast)
ollama run phi3

# Run DeepSeek Coder for programming
ollama run deepseek-coder
```

### Useful Ollama Commands

```bash
ollama list              # See downloaded models
ollama pull llama3.2     # Download without running
ollama rm llama3.2       # Remove a model
ollama serve             # Start the API server (port 11434)
ollama ps                # See running models
```

### The Ollama API

Ollama exposes a local REST API compatible with the OpenAI API format:

```python
import requests

response = requests.post("http://localhost:11434/api/chat", json={
    "model": "llama3.2",
    "messages": [{"role": "user", "content": "Explain what an LLM is"}]
})
print(response.json()["message"]["content"])
```

Or use the OpenAI Python client:
```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
response = client.chat.completions.create(
    model="llama3.2",
    messages=[{"role": "user", "content": "Hello!"}]
)
```

---

## Popular Models to Try

| Model | Size | Best For | Min RAM |
|-------|------|----------|---------|
| llama3.2 | 3B/8B | General purpose | 8 GB |
| llama3.1:70b | 70B | High quality tasks | 48 GB |
| mistral | 7B | Instruction following | 8 GB |
| phi3 | 3.8B | Fast, efficient | 4 GB |
| phi3:medium | 14B | Better quality | 16 GB |
| deepseek-coder | 7B/33B | Coding | 8 GB |
| codellama | 7B/34B | Coding | 8 GB |
| nomic-embed-text | — | Embeddings/RAG | 2 GB |
| llava | 7B | Vision (images) | 8 GB |

---

## Ollama Alternatives

### LM Studio

**Website:** lmstudio.ai

A polished desktop GUI for downloading, managing, and chatting with local models. Best for non-technical users who want a nice interface.

**Features:**
- Drag-and-drop model management
- Built-in chat interface
- Local API server compatible with OpenAI SDK
- Supports GGUF model format (Hugging Face)

**Best for:** Non-developers, anyone wanting a GUI

---

### Jan

**Website:** jan.ai

An open-source, offline-first ChatGPT alternative that runs entirely on your computer.

**Features:**
- Full chat UI with conversation history
- Extension system for connecting to remote APIs too
- Cross-platform (Mac, Windows, Linux)

**Best for:** Replacing ChatGPT with a privacy-first alternative

---

### GPT4All

**Website:** gpt4all.io

Nomic's desktop app for local LLMs. Good for beginners.

**Features:**
- Simple setup, low technical friction
- LocalDocs feature (chat with your own documents)
- Supports many model formats

**Best for:** Total beginners, document Q&A

---

### vLLM

**Website:** github.com/vllm-project/vllm

A high-performance inference server for running LLMs at scale. Used by teams serving models to many users.

**Features:**
- Extremely fast (PagedAttention for memory efficiency)
- OpenAI-compatible API
- Supports batch processing
- GPU required

**Best for:** Engineers building production AI services

---

### llama.cpp

**Website:** github.com/ggerganov/llama.cpp

The engine under the hood of many tools. Enables LLMs to run on CPUs (no GPU needed), Apple Silicon, and even Raspberry Pi.

**Best for:** Developers who want fine-grained control, embedded/edge deployments

---

## Hardware Recommendations

| Hardware | Recommended Models |
|----------|-------------------|
| 8 GB RAM (CPU only) | phi3, llama3.2:3b |
| 16 GB RAM or 8 GB VRAM GPU | llama3.2:8b, mistral:7b |
| 24 GB VRAM GPU (e.g., RTX 3090/4090) | llama3.1:13b-70b |
| Apple M-series (M2/M3/M4) | Excellent — unified memory, run 70B models on M3 Max |
| Multi-GPU workstation | Any model including 405B |
| Cloud GPU (runpod.io, vast.ai) | Rent by the hour for large models |

---

## Security Note

When running models locally, ensure:
- The Ollama server (port 11434) is **not exposed to the internet** by default
- Models downloaded from Ollama are cryptographically verified
- Third-party GGUF files from Hugging Face should come from trusted sources

---

*Next: [Chapter 05 — LLM Tokens](05-llm-tokens.md)*
