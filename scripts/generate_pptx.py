"""Generate the AI Workshop PowerPoint slide deck."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

# Colour palette — dark tech theme
DARK_BG = RGBColor(0x0D, 0x1B, 0x2A)       # Deep navy
ACCENT = RGBColor(0x00, 0xC8, 0xFF)          # Cyan
HEADING_WHITE = RGBColor(0xFF, 0xFF, 0xFF)   # White
BODY_LIGHT = RGBColor(0xCC, 0xDD, 0xEE)     # Light blue-grey
SUBTLE = RGBColor(0x66, 0x88, 0xAA)          # Muted blue


def set_slide_bg(slide, prs):
    """Fill slide background with dark colour."""
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = DARK_BG


def add_text_box(slide, text, left, top, width, height,
                 font_size=18, bold=False, color=None, align=PP_ALIGN.LEFT):
    txBox = slide.shapes.add_textbox(
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = color or HEADING_WHITE
    return txBox


def add_accent_line(slide, top_inches):
    """Add a horizontal cyan accent line."""
    from pptx.util import Pt as PtLine
    line = slide.shapes.add_shape(
        1,  # MSO_SHAPE_TYPE.RECTANGLE
        Inches(0.5), Inches(top_inches), Inches(9), Inches(0.04)
    )
    line.fill.solid()
    line.fill.fore_color.rgb = ACCENT
    line.line.fill.background()


def add_bullet_points(slide, items, left, top, width, height, font_size=14):
    txBox = slide.shapes.add_textbox(
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.space_before = Pt(4)
        run = p.add_run()
        run.text = f"• {item}"
        run.font.size = Pt(font_size)
        run.font.color.rgb = BODY_LIGHT


def make_title_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    set_slide_bg(slide, prs)

    # Big title
    add_text_box(slide, "AI Workshop", 0.5, 1.2, 9, 1.2,
                 font_size=54, bold=True, color=HEADING_WHITE, align=PP_ALIGN.CENTER)

    # Subtitle in cyan
    add_text_box(slide, "Zero to Hero Guide", 0.5, 2.5, 9, 0.8,
                 font_size=32, bold=False, color=ACCENT, align=PP_ALIGN.CENTER)

    add_accent_line(slide, 3.5)

    add_text_box(slide, "From first steps to frontier AI — a practical guide for IT professionals",
                 0.5, 3.7, 9, 0.7, font_size=16, color=BODY_LIGHT, align=PP_ALIGN.CENTER)

    add_text_box(slide, "github.com/mmorrow24work/ai_workshop-new",
                 0.5, 6.5, 9, 0.4, font_size=12, color=SUBTLE, align=PP_ALIGN.CENTER)


def make_toc_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, prs)

    add_text_box(slide, "What We'll Cover", 0.5, 0.3, 9, 0.7,
                 font_size=28, bold=True, color=ACCENT)
    add_accent_line(slide, 1.1)

    left_items = [
        "01  AI Interfaces",
        "02  LLM History",
        "03  Frontier LLMs in 2026",
        "04  Offline Hosting (Ollama)",
        "05  LLM Tokens",
        "06  Packages for Newbies",
        "07  Harness Options",
        "08  Security Best Practices",
    ]
    right_items = [
        "09  AI Ethics",
        "10  AI Governance",
        "11  Staying Current",
        "12  AI Fun",
        "13  Prompt Engineering",
        "14  Enterprise AI",
        "15  Multimodal AI",
        "     Resources & Projects",
    ]

    add_bullet_points(slide, left_items, 0.5, 1.3, 4.5, 5.5, font_size=13)
    add_bullet_points(slide, right_items, 5.0, 1.3, 4.5, 5.5, font_size=13)


def make_content_slide(prs, title, bullet_points, chapter_num=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, prs)

    if chapter_num:
        add_text_box(slide, f"Chapter {chapter_num:02d}", 0.5, 0.2, 2, 0.4,
                     font_size=11, color=SUBTLE)

    add_text_box(slide, title, 0.5, 0.55, 9, 0.8,
                 font_size=26, bold=True, color=HEADING_WHITE)
    add_accent_line(slide, 1.45)
    add_bullet_points(slide, bullet_points, 0.5, 1.6, 9, 5.2, font_size=14)


def make_section_divider(prs, section_title, subtitle=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, prs)

    # Vertical accent bar
    bar = slide.shapes.add_shape(
        1, Inches(0), Inches(0), Inches(0.15), Inches(7.5)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT
    bar.line.fill.background()

    add_text_box(slide, section_title, 0.5, 2.5, 9, 1.2,
                 font_size=40, bold=True, color=HEADING_WHITE, align=PP_ALIGN.CENTER)
    if subtitle:
        add_text_box(slide, subtitle, 0.5, 3.8, 9, 0.6,
                     font_size=18, color=ACCENT, align=PP_ALIGN.CENTER)


SLIDES = [
    {
        "type": "content",
        "num": 1,
        "title": "AI Interfaces — How You Talk to AI",
        "bullets": [
            "Browser / Web — ChatGPT, Claude.ai, Gemini (easiest entry point)",
            "Desktop Apps — Claude Desktop, LM Studio, Jan (persistent, private)",
            "IDE Integration — GitHub Copilot, Cursor, Windsurf (AI in your editor)",
            "CLI (Command Line) — Claude Code, Aider, Gemini CLI (power users)",
            "API — Anthropic/OpenAI/Gemini API (build AI-powered applications)",
            "MCP (Model Context Protocol) — connect AI to your tools and data",
            "Recommendation: Browser → Desktop → IDE → CLI → API → MCP",
        ],
    },
    {
        "type": "content",
        "num": 2,
        "title": "LLM History — Key Milestones",
        "bullets": [
            "1966 — ELIZA: first chatbot (pattern matching, no understanding)",
            "2017 — 'Attention Is All You Need': Transformer architecture invented",
            "2018 — BERT (Google) + GPT-1 (OpenAI): pre-training era begins",
            "2020 — GPT-3: 175B parameters, few-shot learning, the moment AI became undeniable",
            "2022 — InstructGPT + RLHF: training models to follow instructions",
            "Nov 2022 — ChatGPT: 100M users in 60 days — fastest adoption in history",
            "2023–2026 — Claude, Gemini, Llama, o1, reasoning models, open-source explosion",
        ],
    },
    {
        "type": "content",
        "num": 3,
        "title": "Frontier LLMs in 2026",
        "bullets": [
            "Claude (Anthropic) — Haiku / Sonnet / Opus. Best for coding & reasoning",
            "GPT-4o + o3 (OpenAI) — multimodal, reasoning, widest ecosystem",
            "Gemini 2.5 Pro (Google) — 1M+ token context, Google Workspace integration",
            "Llama 4 (Meta) — open-weight, run locally, huge ecosystem",
            "DeepSeek R2 — open-weight reasoning model that rivals closed models",
            "Mistral Large 2 — European hosting, GDPR-friendly",
            "Key principle: use the smallest model that meets your requirements",
        ],
    },
    {
        "type": "content",
        "num": 4,
        "title": "Offline Hosting with Ollama",
        "bullets": [
            "Why local? Privacy, cost, compliance, offline capability",
            "Ollama — 'Docker for LLMs'. Install in one command, run any model",
            "ollama run llama3.2 / ollama run mistral / ollama run phi3",
            "Local API at localhost:11434 — OpenAI-compatible",
            "LM Studio — GUI alternative, great for non-developers",
            "Jan — privacy-first ChatGPT replacement for desktop",
            "Hardware: 8GB RAM for small models; Apple M-series excellent for large models",
        ],
    },
    {
        "type": "content",
        "num": 5,
        "title": "LLM Tokens — What They Are",
        "bullets": [
            "Token ≈ 4 characters ≈ ¾ of a word (English). Not words, not characters",
            "Context window = max tokens model can 'see' at once (input + output)",
            "Claude: 200k tokens / Gemini 2.5 Pro: 1M tokens / GPT-4o: 128k tokens",
            "API cost = (input tokens × input price) + (output tokens × output price)",
            "Claude Sonnet: $3/million input, $15/million output (June 2026)",
            "Prompt caching: 90% discount on repeated context — major saving at scale",
            "Tip: use the smallest/cheapest model for high-volume simple tasks",
        ],
    },
    {
        "type": "content",
        "num": 6,
        "title": "Packages for Newbies",
        "bullets": [
            "Claude Pro ($20/mo) — all models incl. Opus, Projects, file uploads, Extended Thinking",
            "Limits: rolling window per model; Opus has lower limits than Sonnet/Haiku",
            "ChatGPT Plus ($20/mo) — GPT-4o, DALL-E, voice mode, custom GPTs",
            "GitHub Copilot ($10-19/mo) — AI in your editor, autocomplete + chat",
            "Google One AI Premium ($20/mo) — Gemini 2.5 Pro + Workspace integration",
            "Free tiers: Claude, ChatGPT, Gemini, Copilot — all worth trying first",
            "Recommendation: try free tiers for 1 week, then subscribe to your favourite",
        ],
    },
    {
        "type": "content",
        "num": 7,
        "title": "Harness Options — AI Coding Environments",
        "bullets": [
            "Claude Code (CLI) — most autonomous, reads/edits whole codebase, runs commands",
            "Cursor (IDE fork) — VS Code + deep AI; Composer for multi-file edits",
            "Windsurf (IDE fork) — Cursor competitor, strong free tier, Cascade agent mode",
            "GitHub Copilot (plugin) — stays in your editor, great autocomplete, GitHub integration",
            "Aider (CLI, open source) — any LLM including local, commits to git as it goes",
            "Continue.dev (plugin) — open source, bring your own model, privacy-friendly",
            "Recommendation: Copilot (free) → Claude Code (complex tasks) → Cursor (daily driver)",
        ],
    },
    {
        "type": "content",
        "num": 8,
        "title": "Security Best Practices",
        "bullets": [
            "NEVER paste real client data into public AI — use anonymised structure instead",
            "Treat AI prompts like logs — assume they may be reviewed",
            "API keys in environment variables ONLY — never in code or git",
            "Check data residency — where does your provider process data? (EU AI Act)",
            "Prompt injection — sanitise user input before sending to AI",
            "Sanitise AI output before rendering in browser (XSS risk)",
            "Enterprise tiers (Claude Teams/Enterprise, Azure OpenAI) = stronger data guarantees",
        ],
    },
    {
        "type": "content",
        "num": 9,
        "title": "AI Ethics",
        "bullets": [
            "Bias: AI trained on historical data amplifies historical bias (hiring, lending, facial recognition)",
            "Explainability: can you explain why the AI made a decision? Regulations may require it",
            "Accountability: the deploying organisation is responsible — not the AI",
            "Privacy: AI may have memorised private data; inference can reveal sensitive info",
            "Environmental: training large models = significant carbon footprint",
            "Work: some jobs will change or disappear; support transitions proactively",
            "Key principle: diverse teams building AI catch more blind spots",
        ],
    },
    {
        "type": "content",
        "num": 10,
        "title": "AI Governance",
        "bullets": [
            "EU AI Act (2024) — world's first comprehensive AI law; risk-based approach",
            "High-risk AI (hiring, credit, medical) requires conformity assessment + human oversight",
            "Penalties: up to €35M or 7% of global turnover for violations",
            "NIST AI RMF — voluntary US framework: Govern, Map, Measure, Manage",
            "ISO/IEC 42001 — certifiable AI management system standard",
            "Internal governance: AI Policy, AI Register, AI Review Process, human oversight rules",
            "Start: inventory your AI tools → create an acceptable use policy → assign an owner",
        ],
    },
    {
        "type": "content",
        "num": 11,
        "title": "Staying Current with AI",
        "bullets": [
            "Newsletters: The Batch (Andrew Ng, weekly), TLDR AI (daily, 2 min scan)",
            "Podcasts: Lex Fridman (long-form interviews), Practical AI, Hard Fork (NYT)",
            "X accounts: @karpathy, @ylecun, @AnthropicAI, @OpenAI, @goodside",
            "Reddit: r/LocalLLaMA (local models), r/MachineLearning (research)",
            "Benchmarks: LMSYS Chatbot Arena (human preferences), SWE-bench (coding)",
            "Research: Papers With Code, arXiv — Yannic Kilcher explains papers on YouTube",
            "Sustainable habit: TLDR AI daily (2 min) + The Batch weekly (10 min)",
        ],
    },
    {
        "type": "content",
        "num": 12,
        "title": "AI Fun — Things to Try Right Now",
        "bullets": [
            "Image generation: DALL-E 3 (ChatGPT), Midjourney, Stable Diffusion (local/free)",
            "Music: Suno.com — generate a full song from a text prompt in 30 seconds",
            "Video: Runway ML, Kling, Pika — text-to-video (improving fast)",
            "Voice: ChatGPT voice mode for real-time spoken conversation with AI",
            "Build a chatbot in 15 lines of Python with the Anthropic API",
            "Drag a whiteboard photo into Claude and ask it to explain/transcribe",
            "Best project: build something you always wanted but lacked skills for",
        ],
    },
    {
        "type": "content",
        "num": 13,
        "title": "Prompt Engineering — The #1 Skill",
        "bullets": [
            "Anatomy: [Role] + [Context] + [Task] + [Format] + [Constraints]",
            "Zero-shot: just ask. Few-shot: show examples first",
            "Chain-of-thought: 'think step-by-step before answering' → dramatically better reasoning",
            "Role prompting: 'You are a senior Python developer who values clean code...'",
            "Structured output: ask for JSON, tables, numbered lists to get predictable format",
            "Iterate — don't try to get the perfect output in one prompt; refine in conversation",
            "Mental model: treat AI like a smart intern who takes instructions literally",
        ],
    },
    {
        "type": "content",
        "num": 14,
        "title": "AI in the Enterprise",
        "bullets": [
            "Start with high-impact, low-risk: knowledge search, meeting summaries, code review",
            "Adoption journey: Exploration → Pilot (2-3 use cases) → Scale → Optimise",
            "Build vs Buy vs Configure: most orgs should 'buy' for common, 'configure' for differentiated",
            "Cost at scale: 1,000 users × 20 queries/day = significant token spend — model & cache wisely",
            "Change management is harder than the technology — address 'AI will take my job' head-on",
            "Vendor evaluation: data residency, SOC 2, SLA, cost predictability, lock-in risk",
            "ROI: document baseline before you start — time saved, quality improved, capacity gained",
        ],
    },
    {
        "type": "content",
        "num": 15,
        "title": "Multimodal AI — Beyond Text",
        "bullets": [
            "Vision: Claude/GPT-4o/Gemini can read images, charts, handwriting, UI screenshots",
            "Use case: drag a PDF into Claude and ask 'what are the 3 most important points?'",
            "Audio: Whisper (open source, local) for transcription; ElevenLabs for voice synthesis",
            "Video generation: Runway ML, Kling, Sora — from text to short video (improving fast)",
            "Video understanding: Gemini 2.5 Pro can analyse video content directly",
            "Multimodal workflow: audio → Whisper → Claude → structured output → database",
            "What's coming: real-time video AI, 3D spatial AI, embodied robots with language",
        ],
    },
]

RESOURCE_SLIDES = [
    {
        "title": "Top 10 YouTube Channels for AI",
        "bullets": [
            "3Blue1Brown — visual math; best neural network explainer on YouTube",
            "Andrej Karpathy — 'Let's build GPT from scratch' (legendary video)",
            "Two Minute Papers — research paper summaries; fun and fast",
            "Yannic Kilcher — deep technical paper walkthroughs",
            "Matt Wolfe — new AI tools and news (non-technical, accessible)",
            "IBM Technology — enterprise AI concepts, no hype",
            "Lex Fridman — long-form interviews with AI founders and researchers",
            "Fireship — '100 seconds' format; quick concept explainers for devs",
            "DeepLearning.AI — Andrew Ng's structured learning content",
            "AI Explained — thoughtful analysis of major AI developments",
        ],
    },
    {
        "title": "Top 10 Inspiring AI Projects",
        "bullets": [
            "Whisper (OpenAI) — open-source speech recognition; run locally",
            "Stable Diffusion — open-source image generation; sparked a movement",
            "LLaMA (Meta) — open-weight LLMs; democratised frontier AI",
            "AlphaFold (DeepMind) — solved 50-year protein folding challenge",
            "AutoGPT / BabyAGI — early agents that started the agentic AI wave",
            "NotebookLM (Google) — upload docs, have a conversation with them",
            "Hugging Face — the GitHub of AI; 1M+ models, run in browser",
            "Cursor — AI-first IDE; glimpse of future software development",
            "Suno / Udio — generate complete songs from a text prompt",
            "Claude Code — autonomous AI engineer; built this guide",
        ],
    },
]


def main():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    make_title_slide(prs)
    make_toc_slide(prs)

    # Guide chapter slides
    for slide_data in SLIDES:
        make_content_slide(
            prs,
            slide_data["title"],
            slide_data["bullets"],
            slide_data["num"],
        )

    # Resource section divider
    make_section_divider(prs, "Resources", "Channels, Projects & Where to Go Next")

    # Resource slides
    for r in RESOURCE_SLIDES:
        make_content_slide(prs, r["title"], r["bullets"])

    # Closing slide
    make_section_divider(prs, "Start Building", "github.com/mmorrow24work/ai_workshop-new")

    output_path = os.path.join(os.path.dirname(__file__), "..", "ai_workshop_guide.pptx")
    prs.save(output_path)
    print(f"Saved: {os.path.abspath(output_path)}")


if __name__ == "__main__":
    main()
