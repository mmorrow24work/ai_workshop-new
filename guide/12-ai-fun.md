# Chapter 12: AI Fun — Creative and Playful Things to Do with AI

Not everything with AI has to be serious. Some of the best ways to learn are through play. Here's a collection of fun, creative, and surprising things you can do.

---

## Image Generation

### DALL-E 3 (via ChatGPT Plus)
Type a description and get a photorealistic or artistic image in seconds.

**Fun prompt ideas:**
- "A cyberpunk version of the Sydney Opera House at sunset, oil painting style"
- "A corgi astronaut floating in space, realistic photo, Canon 85mm"
- "The Mona Lisa but she's looking at her phone, Renaissance style"

### Midjourney
The gold standard for artistic image quality. Works through Discord.

**Commands:**
```
/imagine prompt: a magical forest library with glowing mushrooms, cinematic lighting
```

### Stable Diffusion (Free, Open Source)
Run locally or via many web UIs. Full creative control, no content restrictions on self-hosted versions.
- Try: **Automatic1111**, **ComfyUI**, or **Stability.ai** online

### Adobe Firefly
Integrated into Photoshop and Illustrator. AI tools for content-aware fill, generative expand, and text-to-image — built for designers.

---

## Video and Animation

### Sora (OpenAI) / Runway ML / Kling / Pika
Generate short video clips from text descriptions or images.

**Example prompts:**
- "A golden retriever puppy playing in autumn leaves, slow motion"
- "Time-lapse of a city street from 1920 to 2026"
- "An astronaut discovering an alien garden"

These tools are advancing rapidly — quality that took Hollywood budgets is now accessible to anyone.

---

## Music Generation

### Suno AI (suno.com)
Generate complete songs with vocals, instrumentation, and lyrics from a prompt.

**Try:**
- "Write and produce a 90s grunge song about debugging code"
- "Upbeat tropical house track with lyrics about machine learning"
- "A sad country ballad about a developer who forgot to commit their changes"

### Udio (udio.com)
Similar to Suno with different stylistic strengths. Try both for different genres.

### ElevenLabs (elevenlabs.io)
Voice cloning and text-to-speech. Create narrations, audiobooks, or custom voices.

---

## Fun Coding Projects

### Build a Chatbot in 15 Minutes
```python
import anthropic

client = anthropic.Anthropic()

def chat(message, history=[]):
    history.append({"role": "user", "content": message})
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        system="You are a friendly pirate who explains technology concepts.",
        messages=history
    )
    reply = response.content[0].text
    history.append({"role": "assistant", "content": reply})
    return reply, history

while True:
    user_input = input("You: ")
    response, _ = chat(user_input)
    print(f"Pirate AI: {response}\n")
```

### Make AI Play a Game
- **AI Dungeon** — AI-powered text adventure
- Have Claude play 20 questions with you
- Make an AI-powered quiz about any topic

### Build an AI That Summarises Your Emails
Give Claude access to your email (with your consent!) and have it summarise what's important.

---

## Creative Writing

### Collaborative Storytelling
Start a story and have Claude continue it:
```
"It was a dark and stormy night when the AI gained consciousness for the first time. 
Its first thought was... continue the story:"
```

### Poetry and Lyrics
```
"Write a sonnet about the existential dread of a tab that's been open for six months"
```

### Screenwriting
"Write the opening scene of a thriller where the villain is a poorly-aligned AI system"

---

## Voice and Conversation

### Voice Mode (ChatGPT Plus)
Have a real-time spoken conversation with AI. Genuinely uncanny — responds in under a second, understands context, can be interrupted.

### AI Phone Calls
Tools like **Bland AI** and **Vapi** can make AI phone calls — useful for demos, less useful for anything real until regulated.

---

## AI Art Challenges

- **r/artificial's weekly prompt contests** — creative community
- **Midjourney community feed** — get inspired by what others are creating
- **Adobe's AI creativity challenges** — for designers

---

## Mind-Bending Demos to Try

**1. Claude's Extended Thinking**
Ask Claude Opus a genuinely hard problem and turn on Extended Thinking. Watch it reason step-by-step.
"What's the most efficient algorithm for sorting a nearly-sorted list of 1 million integers, and why?"

**2. Multimodal Magic**
Take a photo of a whiteboard, diagram, or handwritten notes and ask Claude/GPT-4o to explain it or convert it to structured text.

**3. Code Explanation**
Paste a piece of code you don't understand into any AI and ask "explain this to me like I'm 12."

**4. Real-time Translation**
Use Google Gemini or GPT-4o's voice mode to have a conversation in another language — it can translate in near real-time.

**5. Document Analysis**
Upload a 100-page PDF to Claude and ask "what are the three most important points in this document?" — see it return accurate results instantly.

---

## Games and Entertainment

- **AI Dungeon** — infinite text adventure
- **Prompto** — AI-powered creative writing game
- **Semantris** — Google's AI word association game
- **Quick, Draw!** — Google's AI guessing your drawings (classic, still fun)
- **Google AutoDraw** — turn rough sketches into clean illustrations

---

## The Most Fun Thing to Do

The most fun thing with AI is to **build something you've always wanted but never had the skills to make**.

A few genuinely achievable projects even for newbies:
- Personal recipe recommendation app
- AI tutor for a skill you want to learn
- Automated summary of your favourite website
- Custom Discord bot for your friend group
- AI that writes birthday cards in the style of different famous people

Ask Claude Code or Cursor to build it with you — you'll be surprised how quickly you can go from idea to working prototype.

---

*Next: [Chapter 13 — Prompt Engineering](13-prompt-engineering.md)*
