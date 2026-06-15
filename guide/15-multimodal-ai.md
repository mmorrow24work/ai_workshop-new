# Chapter 15: Multimodal AI — Beyond Text

For most of AI's history, models processed one type of data — usually text. Modern AI systems handle text, images, audio, video, and even code in a single model. This chapter introduces the world of multimodal AI.

---

## What Is Multimodal AI?

A **multimodal** AI model can process and generate multiple types of data simultaneously.

**Text-only (unimodal):** GPT-3 (2020) — only understands and produces text

**Multimodal (2023–2026):** GPT-4o, Claude (Sonnet/Opus), Gemini — can see images, hear audio, watch video, and respond in any combination

The shift to multimodal AI mirrors how humans naturally experience the world — through multiple senses simultaneously.

---

## Vision — AI That Can See

### What Current Models Can Do with Images

Modern LLMs with vision capabilities can:
- **Describe** images in detail
- **Analyse** charts, graphs, and data visualisations
- **Read text** in images (OCR), including handwriting
- **Identify objects**, people, places, and scenes
- **Answer questions** about image content
- **Compare** multiple images
- **Generate code** from UI mockup screenshots
- **Interpret diagrams**, flow charts, and architectural drawings

### Practical Use Cases

**Document processing:**
```
[Upload photo of handwritten form]
"Extract all information from this form and return it as JSON"
```

**Code from screenshots:**
```
[Upload UI mockup]
"Write the HTML and CSS to build this UI component"
```

**Data analysis:**
```
[Upload chart screenshot]
"Summarise the key trends in this chart and identify any anomalies"
```

**Medical (with caveats — always verify with professionals):**
```
[Upload X-ray — only with proper authorisation and HIPAA compliance]
"Describe what you observe in this chest X-ray. Note: AI assistance only; 
all findings must be reviewed by a qualified radiologist."
```

### Vision-Capable Models

| Model | Vision Capability |
|-------|-----------------|
| Claude Sonnet / Opus | Images, PDFs, documents |
| GPT-4o | Images, screenshots, multi-image |
| Gemini 2.5 Pro | Images, video frames, documents |
| Llava (open, via Ollama) | Images (local/private) |
| Idefics (HuggingFace) | Open-source vision model |

---

## Audio — AI That Can Hear and Speak

### Speech-to-Text (Transcription)

**OpenAI Whisper** is the benchmark for high-quality transcription — open source and runs locally.

```python
import whisper

model = whisper.load_model("base")
result = model.transcribe("meeting_recording.mp3")
print(result["text"])
```

**Use cases:**
- Meeting transcription and summarisation
- Podcast transcription
- Voice commands
- Accessibility features

**Commercial alternatives:** Deepgram, AssemblyAI, Google Speech-to-Text (faster, often more accurate for production use)

### Text-to-Speech (Voice Generation)

**ElevenLabs** — highest quality voice cloning and synthesis available. Can clone a voice from a short audio sample.

**OpenAI TTS** — clean, natural voices, cheaper for high volume

**Google Text-to-Speech / Microsoft Azure TTS** — enterprise-grade, many languages and voices

**Use cases:**
- Audiobook production
- Podcast creation
- Accessibility (screen readers for visual impairment)
- Customer service voice bots
- Video narration

### Real-Time Audio AI

**GPT-4o's voice mode** enables real-time spoken conversation with:
- Sub-second response latency
- Emotion detection in voice
- Interruption handling
- Tone and style adaptation

This is qualitatively different from text chat — the conversational flow feels natural in a way that text doesn't.

---

## Video — AI That Can Watch and Create

### Video Understanding

AI models can now analyse video content:

- **Google Gemini 2.5 Pro** has native video understanding
- Upload a video and ask: "Summarise the key points in this presentation"
- Useful for: meeting recording analysis, surveillance review, content moderation, educational content processing

### Video Generation

The most visually striking modality — AI generating video from text.

**Sora (OpenAI):** Photorealistic short videos from text descriptions. Limited access as of 2026.

**Runway ML (gen-3):** Creative AI video, strong for artistic and marketing content.

**Kling (Kuaishou):** Fast, high-quality video generation with strong motion dynamics.

**Pika Labs:** Accessible, good for social media content.

**Stable Video Diffusion:** Open-source video generation, runs locally.

**What you can generate:**
- "A timelapse of a forest through the seasons"
- "A product demo of a coffee machine, studio lighting, 4K"  
- "An animated explainer showing how TCP/IP works"

### Video Limitations (2026)

Current limitations:
- Length: most tools max out at 5–30 seconds of high quality
- Consistency: characters change appearance across scenes
- Physics: subtle physics violations (hands, fluid dynamics)
- Cost: expensive per minute of generated video
- Temporal consistency: things appearing/disappearing

These limitations are improving rapidly.

---

## Document AI

Beyond plain images, AI can process complex documents:

### PDFs and Documents
- Claude and Gemini can accept PDFs directly
- Ask questions, summarise, extract data
- Compare multiple documents

### Code Understanding
- AI models understand code not just as text but as structured programs
- Can read a screenshot of code and explain/fix it
- Can process full codebases through file system access (MCP)

### Structured Data (Tables, Spreadsheets)
- GPT-4o's Advanced Data Analysis can execute Python against uploaded CSV/Excel files
- Generate charts, run statistical analysis, clean data

---

## Multimodal Workflows

The real power comes from combining modalities:

**Example 1: Meeting Intelligence Pipeline**
```
Audio recording → Whisper (transcription) → Claude (summarisation + action items) 
→ structured output → Notion/Confluence
```

**Example 2: Visual QA System**
```
Customer uploads product photo → Vision AI (identify product, defects) 
→ LLM (generate support response) → Text-to-speech (audio response)
```

**Example 3: Document Processing**
```
Scanned PDF → Vision AI (OCR + layout understanding) 
→ LLM (extract structured data) → Database / downstream system
```

---

## Getting Started with Multimodal AI

**Today, with no code:**
1. Drag an image into Claude or ChatGPT — ask it questions about it
2. Use ChatGPT Voice Mode — speak to it, have it respond in real-time
3. Try Suno for music, Sora/Runway for video, DALL-E for images

**With a bit of code:**
1. Use Whisper to transcribe a recording
2. Use the Anthropic API to analyse images
3. Build a multimodal chatbot that accepts both text and images

**Production projects:**
- Document intelligence pipeline for processing incoming paperwork
- Meeting assistant (record → transcribe → summarise → action items)
- Visual defect detection for quality control
- Accessibility tools (image description, audio summaries)

---

## What's Coming

The boundaries between modalities continue to blur:

- **Native audio I/O** in all frontier models (not just text that gets converted to speech)
- **Video generation** at much longer length and better quality
- **Real-time video understanding** (AI watching live feeds)
- **3D and spatial AI** (understanding and generating 3D environments)
- **Embodied AI** (robots with multimodal perception and language)

---

*You've reached the end of the main guide! Return to [README](../README.md) for resource lists and downloads.*
