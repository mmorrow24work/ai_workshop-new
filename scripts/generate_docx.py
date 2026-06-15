"""Generate the AI Workshop Word document."""

import os
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def set_heading_color(run, r, g, b):
    run.font.color.rgb = RGBColor(r, g, b)


def add_horizontal_rule(doc):
    para = doc.add_paragraph()
    pPr = para._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "4A90D9")
    pBdr.append(bottom)
    pPr.append(pBdr)
    para.paragraph_format.space_after = Pt(6)


def style_heading(para, level=1):
    """Apply consistent heading styling."""
    if level == 1:
        para.style = "Heading 1"
    elif level == 2:
        para.style = "Heading 2"
    else:
        para.style = "Heading 3"


def add_info_box(doc, title, content):
    """Add a styled callout-style paragraph."""
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.3)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    run_title = p.add_run(f"{title}: ")
    run_title.bold = True
    run_title.font.color.rgb = RGBColor(0x1A, 0x5F, 0xAB)
    run_body = p.add_run(content)
    run_body.font.color.rgb = RGBColor(0x33, 0x33, 0x33)


CHAPTERS = [
    {
        "num": "01",
        "title": "AI Interfaces — How You Talk to AI",
        "intro": (
            "There is no single 'right' way to use AI. Depending on your role and task, "
            "you might use a browser, a terminal, an IDE plugin, or a custom API."
        ),
        "sections": [
            ("Browser / Web Interface",
             "The easiest entry point. Open a tab, type a question, get an answer. "
             "No setup required. Examples: ChatGPT, Claude.ai, Gemini, Perplexity.\n"
             "Best for: one-off questions, drafting documents, exploring AI without commitment."),
            ("Desktop Applications",
             "Installed apps that run on your computer, including access to local AI models. "
             "Examples: Claude Desktop, Jan, LM Studio. Support MCP for file/tool access."),
            ("IDE Integration",
             "AI built directly into your code editor. The AI can see your entire codebase "
             "and suggest completions, refactors, and fixes inline. "
             "Examples: GitHub Copilot, Cursor, Windsurf, Continue.dev."),
            ("Command Line Interface (CLI)",
             "Run AI from your terminal. Pipe files and scripts into the AI. "
             "Examples: Claude Code, Aider, Gemini CLI. "
             "Best for: developers, automation, CI/CD pipelines."),
            ("API (Application Programming Interface)",
             "Call AI programmatically from your own application. "
             "You pay per token. Best for building AI-powered products. "
             "Examples: Anthropic API, OpenAI API, Google Gemini API."),
            ("MCP — Model Context Protocol",
             "An open standard that lets AI connect to external tools and data sources. "
             "Think of it as a plugin system for AI. Connect AI directly to your "
             "database, file system, GitHub, Slack, and more."),
        ],
        "tip": "Recommended starting path: Browser → Desktop App → IDE Plugin → CLI → API → MCP",
    },
    {
        "num": "02",
        "title": "LLM History — The Story of Language Models",
        "intro": "Understanding where AI came from helps you appreciate where it is now — and where it's going.",
        "sections": [
            ("1966 — ELIZA",
             "The first chatbot, created at MIT. Used simple pattern matching. Had no real "
             "understanding, but convinced some users they were talking to a real person."),
            ("2017 — 'Attention Is All You Need'",
             "Google's landmark paper introduced the Transformer architecture. "
             "All modern LLMs are built on this foundation."),
            ("2020 — GPT-3",
             "175 billion parameters. Trained on most of the public internet. "
             "Could write code, answer questions, and generate coherent long-form text "
             "with zero task-specific training."),
            ("November 2022 — ChatGPT",
             "OpenAI released ChatGPT as a free demo. Reached 1 million users in 5 days "
             "and 100 million in 2 months — the fastest product adoption in history."),
            ("2023–2026 — The Explosion",
             "GPT-4, Claude, Gemini, Llama 2/3/4, DeepSeek, reasoning models (o1, o3), "
             "and open-source models catching up with closed frontier models."),
        ],
        "tip": "Key lesson: progress is not linear — years of slow progress followed by sudden leaps.",
    },
    {
        "num": "03",
        "title": "Frontier LLMs in 2026",
        "intro": "The LLM landscape in 2026 is rich, fast-moving, and competitive. Here's a practical guide.",
        "sections": [
            ("Claude (Anthropic) — Haiku / Sonnet / Opus",
             "Anthropic's focus is safety, reliability, and long-context reasoning. "
             "Best for: coding (Sonnet 4.x tops coding leaderboards), reasoning, "
             "and following complex instructions. 200k token context window."),
            ("GPT-4o + o3 (OpenAI)",
             "Most widely integrated model family. GPT-4o is multimodal (text/image/audio). "
             "o3 is a reasoning model that thinks step-by-step — best for maths and logic."),
            ("Gemini 2.5 Pro (Google)",
             "Industry-leading context window (1M+ tokens). Deep Google Workspace integration. "
             "Strong video understanding. Best for processing very large documents."),
            ("Open-Weight Models (Llama 4, DeepSeek, Qwen)",
             "Meta's Llama, DeepSeek R2, and Alibaba's Qwen can be run locally via Ollama. "
             "Free to use, private, no API costs. DeepSeek R2 rivals closed models for reasoning."),
            ("How to Choose",
             "Coding: Claude Sonnet / Llama 4. Reasoning: o3 / DeepSeek R2. "
             "Long docs: Gemini 2.5 Pro. Speed: Haiku / GPT-4o mini. "
             "Privacy: Ollama + Llama/DeepSeek."),
        ],
        "tip": "Use the smallest model that meets your requirements — quality and cost both matter.",
    },
    {
        "num": "04",
        "title": "Offline LLM Hosting with Ollama",
        "intro": "Running AI models locally means your data never leaves your machine. No API costs, no privacy concerns.",
        "sections": [
            ("Why Run AI Locally?",
             "Privacy (data stays on your machine), cost (no per-token charges), "
             "compliance (regulated industries), offline capability, experimentation."),
            ("Installing Ollama",
             "curl -fsSL https://ollama.com/install.sh | sh\n"
             "Then: ollama run llama3.2 / ollama run mistral / ollama run phi3"),
            ("Popular Local Models",
             "llama3.2 (8GB RAM min), mistral 7B (8GB), phi3 mini (4GB), "
             "deepseek-coder (coding), llava (vision). "
             "Apple M-series is excellent — unified memory allows large models."),
            ("Alternatives to Ollama",
             "LM Studio (GUI, great for non-developers), Jan (privacy-first ChatGPT replacement), "
             "GPT4All (beginner-friendly), vLLM (production-scale GPU serving), "
             "llama.cpp (runs on CPU, edge devices)."),
        ],
        "tip": "Ollama's API (localhost:11434) is OpenAI-compatible — most tools work with it out of the box.",
    },
    {
        "num": "05",
        "title": "LLM Tokens — What They Are and Why They Matter",
        "intro": "Tokens are the currency of AI. Every interaction consumes tokens — understanding them helps you work smarter.",
        "sections": [
            ("What Is a Token?",
             "A token is ~4 characters or ~¾ of an English word. 100 tokens ≈ 75 words. "
             "Rare words, code, and non-English text often tokenise less efficiently."),
            ("Context Windows",
             "The maximum tokens a model can see at once (input + output combined). "
             "Claude: 200k / Gemini 2.5 Pro: 1M+ / GPT-4o: 128k / Local Mistral: 32k."),
            ("API Pricing",
             "Charged separately for input and output tokens. "
             "Claude Sonnet: $3/M input, $15/M output (June 2026). "
             "Processing a 10-page doc + 500-word summary ≈ 2 cents."),
            ("Prompt Caching",
             "~90% discount on repeated context (system prompts, shared docs). "
             "Major saving for high-volume applications with consistent system prompts."),
            ("Tips for Managing Tokens",
             "Be concise in system prompts. Summarise long conversations. "
             "Use the right model for the task. Set max_tokens limits. Monitor usage."),
        ],
        "tip": "Subscriptions (Claude Pro, ChatGPT Plus) hide the per-token cost but apply usage limits instead.",
    },
    {
        "num": "06",
        "title": "Packages for Newbies",
        "intro": "Subscriptions let you explore AI without worrying about per-token costs. Here's what each offers.",
        "sections": [
            ("Claude Pro — $20/month",
             "All models including Opus. Projects for persistent context. File uploads. "
             "Extended Thinking. Usage limits reset on a rolling window per model. "
             "Opus has lower limits than Sonnet; use Sonnet for most tasks."),
            ("ChatGPT Plus — $20/month",
             "GPT-4o, o3 (limited), DALL-E image generation, voice mode, "
             "Advanced Data Analysis (Python execution), custom GPTs, web browsing."),
            ("GitHub Copilot — $10-19/month",
             "AI directly in your editor. Autocomplete, chat, inline edits, PR summaries. "
             "Free tier: 2,000 autocomplete suggestions + 50 chat messages/month."),
            ("Google One AI Premium — $20/month",
             "Gemini 2.5 Pro + AI in Gmail, Docs, Sheets, Slides. "
             "NotebookLM Plus. 2TB Google Drive storage."),
            ("Free Tiers",
             "All major platforms have free tiers. Try them for 1 week before subscribing."),
        ],
        "tip": "Recommendation: try free tiers for a week, subscribe to whichever fits your workflow.",
    },
    {
        "num": "07",
        "title": "Harness Options — AI Coding Environments",
        "intro": "A 'harness' wraps an LLM with context about your code and work. Choosing the right one is important.",
        "sections": [
            ("Claude Code (CLI Agent)",
             "Most capable agentic tool. Reads/edits entire projects, runs tests, manages git. "
             "CLI interface. Best for complex multi-step engineering tasks."),
            ("Cursor (IDE Fork)",
             "VS Code fork with deep AI. Composer for multi-file edits. "
             "@file and @docs references in chat. Background agents. $20-40/month."),
            ("Windsurf (IDE Fork)",
             "Cursor competitor with stronger free tier. Cascade agentic mode chains "
             "actions autonomously (read → edit → test → fix → repeat)."),
            ("GitHub Copilot (Plugin)",
             "Works in any editor. No fork required. Great autocomplete. "
             "Less capable at complex multi-file tasks. Best GitHub integration."),
            ("Aider (CLI, Open Source)",
             "Works with any LLM including local Ollama models. "
             "Makes git commits for every change — full audit trail. Free (API cost only)."),
            ("Continue.dev (Plugin, Open Source)",
             "Privacy-friendly, bring-your-own-model. Works with Ollama for fully local coding AI."),
        ],
        "tip": "Start: GitHub Copilot free tier → Claude Code for a complex task → Cursor or Windsurf as daily driver.",
    },
    {
        "num": "08",
        "title": "Security Best Practices",
        "intro": "AI introduces new security risks. This chapter covers what every IT professional needs to know.",
        "sections": [
            ("Never Paste Real Client Data into Public AI",
             "Give the AI the structure and problem — not the actual data. "
             "'Write Python to detect anomalies in a customer DOB field' not the actual records."),
            ("API Keys in Environment Variables",
             "Use os.environ['ANTHROPIC_API_KEY'] not api_key='sk-ant-...'. "
             ".env file must be in .gitignore. Use Secrets Manager in production."),
            ("Prompt Injection",
             "Malicious content in user input can trick AI into ignoring your instructions. "
             "Sanitise user input, validate AI output, apply least-privilege to AI agents."),
            ("Data Residency",
             "Check where your provider processes data. EU data on US servers may violate GDPR. "
             "Options: Azure OpenAI EU region, Anthropic via AWS Bedrock EU, or Ollama (local)."),
            ("AI Output Sanitisation",
             "Treat AI output as untrusted content before rendering in a browser (XSS risk), "
             "executing as code, or using in database queries."),
            ("Enterprise Tiers",
             "Claude Teams/Enterprise, Azure OpenAI, Google Vertex AI offer stronger "
             "data isolation and processing agreements."),
        ],
        "tip": "OWASP LLM Top 10 is the go-to reference for AI application security.",
    },
    {
        "num": "09",
        "title": "AI Ethics",
        "intro": "As AI becomes embedded in decisions affecting people's lives, ethics has never been more important.",
        "sections": [
            ("Bias and Fairness",
             "AI trained on historical data amplifies historical bias. "
             "Examples: hiring algorithms downranking women, facial recognition worse for darker skin. "
             "Mitigation: audit across demographic groups, diverse teams, fairness metrics."),
            ("Transparency and Explainability",
             "Modern deep learning is a 'black box'. GDPR may require explanations for decisions. "
             "Tools: LIME, SHAP for individual prediction explanations."),
            ("Accountability",
             "The deploying organisation bears primary responsibility — not the AI vendor. "
             "Document decisions, maintain human oversight, have clear incident response."),
            ("Privacy",
             "AI models may have memorised private data. Deepfakes and synthetic content are risks. "
             "Apply data minimisation and comply with GDPR/CCPA."),
            ("Environmental Impact",
             "Training large models has significant carbon cost. Prefer efficient models; "
             "choose providers using renewable energy."),
        ],
        "tip": "Diverse teams building AI catch more blind spots. Involve affected communities in design.",
    },
    {
        "num": "10",
        "title": "AI Governance",
        "intro": "AI governance refers to the rules and structures ensuring AI is developed and used responsibly.",
        "sections": [
            ("EU AI Act (2024)",
             "World's first comprehensive AI law. Risk-based approach: "
             "Unacceptable risk (banned) → High risk (conformity assessment required) → "
             "Limited risk (transparency required) → Minimal risk (no requirements). "
             "Penalties: up to €35M or 7% of global turnover."),
            ("NIST AI RMF",
             "US voluntary framework: Govern, Map, Measure, Manage. "
             "Practical, tool-agnostic. Widely referenced in contracts and procurement."),
            ("ISO/IEC 42001:2023",
             "First international standard for AI management systems. Certifiable. "
             "Based on same structure as ISO 27001. Useful for demonstrating governance maturity."),
            ("Internal Governance",
             "AI Policy (approved tools, prohibited uses), AI Register (inventory of all AI systems), "
             "AI Review Process (assess before deployment), Human Oversight rules."),
            ("Practical Start",
             "1. Inventory AI tools already in use. 2. Create an acceptable use policy. "
             "3. Designate an AI governance owner. 4. Classify top use cases against EU AI Act."),
        ],
        "tip": "Recommended reading: artificialintelligenceact.eu and nist.gov/artificial-intelligence",
    },
    {
        "num": "11",
        "title": "Staying Current with AI",
        "intro": "AI moves faster than almost any other field. Here's how to stay informed without overload.",
        "sections": [
            ("Top Newsletters",
             "The Batch (Andrew Ng, weekly) — thoughtful, no hype. "
             "TLDR AI (daily, 2 minutes to scan). "
             "The Algorithm (MIT Technology Review) — rigorous, critical."),
            ("Top Podcasts",
             "Lex Fridman (long-form with researchers). "
             "Practical AI (implementation-focused). Hard Fork (NYT, accessible)."),
            ("X / Twitter Accounts",
             "@karpathy (deep explanations), @AnthropicAI, @OpenAI, @goodside (prompt engineering), "
             "@swyx (developer AI news), @ylecun (often contrarian)."),
            ("Communities",
             "r/LocalLLaMA (running models locally), r/MachineLearning (research), "
             "Hugging Face Discord (open-source AI)."),
            ("Benchmarks to Watch",
             "LMSYS Chatbot Arena (human preference), SWE-bench (coding), "
             "HuggingFace Open LLM Leaderboard."),
        ],
        "tip": "Sustainable habit: TLDR AI daily (2 min) + The Batch on Fridays (10 min).",
    },
    {
        "num": "12",
        "title": "AI Fun — Creative Things to Do with AI",
        "intro": "Some of the best ways to learn AI are through play. Here's a collection of things to try.",
        "sections": [
            ("Image Generation",
             "DALL-E 3 (ChatGPT Plus), Midjourney, Stable Diffusion (free, open source). "
             "Try: 'A cyberpunk Sydney Opera House, oil painting style'."),
            ("Music Generation",
             "Suno.com — generate a complete song (vocals, instruments, mastering) from a text prompt. "
             "Try: 'A 90s grunge song about debugging code'."),
            ("Video Generation",
             "Runway ML, Kling, Pika, Sora (OpenAI) — text to short video. "
             "Quality is improving rapidly."),
            ("Voice / Real-Time",
             "ChatGPT Voice Mode — real-time spoken conversation with AI, sub-second latency. "
             "ElevenLabs — voice cloning and professional text-to-speech."),
            ("Build Something",
             "Best project: build something you always wanted but lacked the skills for. "
             "Chatbots, recipe apps, email summarisers, Discord bots — all achievable in a weekend."),
        ],
        "tip": "Drag a whiteboard photo or complex diagram into Claude and ask it to explain or transcribe it.",
    },
    {
        "num": "13",
        "title": "Prompt Engineering — The #1 Skill",
        "intro": "Prompt engineering is the skill of communicating effectively with AI. It's learnable in an afternoon.",
        "sections": [
            ("Anatomy of a Good Prompt",
             "[Role] + [Context] + [Task] + [Format] + [Constraints]. "
             "Example: 'You are a senior business analyst. Write an executive summary (2-sentence finding, "
             "3 bullet insights, 2 recommended actions) of the attached report for a 5-minute reader.'"),
            ("Core Techniques",
             "Zero-shot (just ask), Few-shot (show examples), Chain-of-thought ('think step-by-step'), "
             "Role prompting ('You are a Python expert...'), Structured output (ask for JSON/table)."),
            ("Common Mistakes",
             "Vague asks, no audience context, asking too many things at once, "
             "accepting the first output, not specifying format, not giving examples."),
            ("Advanced Techniques",
             "Prompt chaining (sequence of prompts, output feeds next), "
             "Self-consistency (generate multiple solutions, pick best), "
             "Constitutional prompting (AI critiques its own output against rules)."),
            ("The Mental Model",
             "Treat the AI like a very smart intern who takes instructions literally "
             "and has no context about your situation unless you provide it."),
        ],
        "tip": "Iterate. Don't try to get the perfect output in one prompt — refine in conversation.",
    },
    {
        "num": "14",
        "title": "AI in the Enterprise",
        "intro": "Taking AI from 'cool demo' to production is harder than it looks. Here's what you need to know.",
        "sections": [
            ("Start with Low-Risk Use Cases",
             "Internal knowledge search, meeting summarisation, code review, email drafting, "
             "document classification. These are high-value and low-risk."),
            ("Adoption Journey",
             "1. Exploration (weeks 1-4): let staff experiment, find champions. "
             "2. Pilot (months 1-3): 2-3 use cases, measure ROI. "
             "3. Scale (months 3-12): roll out, governance, integrations. "
             "4. Optimise: continuous improvement."),
            ("Build vs Buy vs Configure",
             "Buy (SaaS) for common use cases. Configure (API + prompt engineering) for differentiated tools. "
             "Build (custom ML) only for genuine competitive advantage."),
            ("Cost Management",
             "Use smallest model for the task. Prompt caching for repeated context. "
             "Set cost alerts. 1,000 users × 20 queries/day = significant token spend."),
            ("Change Management",
             "Address 'AI will take my job' proactively. Leadership must model AI use. "
             "Start with enthusiasts; don't mandate to sceptics first."),
        ],
        "tip": "Measure baseline before you start — time/cost for the process you're improving.",
    },
    {
        "num": "15",
        "title": "Multimodal AI — Beyond Text",
        "intro": "Modern AI handles text, images, audio, video, and code in a single model.",
        "sections": [
            ("Vision — AI That Can See",
             "Claude, GPT-4o, Gemini can analyse images, charts, handwriting, UI screenshots, PDFs. "
             "Drag a whiteboard photo and ask 'convert this to structured text'."),
            ("Audio — AI That Can Hear and Speak",
             "Whisper (OpenAI, open source): high-quality transcription, runs locally. "
             "ElevenLabs: voice cloning and synthesis. GPT-4o voice mode: real-time conversation."),
            ("Video — AI That Can Watch and Create",
             "Gemini 2.5 Pro understands video content directly. "
             "Runway ML, Kling, Sora: text-to-video generation. Length and consistency improving fast."),
            ("Multimodal Workflows",
             "Audio recording → Whisper → Claude (summary + actions) → Notion. "
             "Customer photo → Vision AI → LLM response → Text-to-speech."),
            ("What's Coming",
             "Real-time video AI, 3D spatial AI, embodied robots with language, "
             "native audio I/O in all frontier models."),
        ],
        "tip": "Start simple: drag an image into Claude and ask questions about it — today, no code needed.",
    },
]

TOP_10_CHANNELS = [
    ("3Blue1Brown (@3blue1brown)", "Visual math; best neural network explainer on YouTube. Start with the 'Neural Networks' playlist."),
    ("Andrej Karpathy (@AndrejKarpathy)", "Former Tesla AI / OpenAI. 'Let's build GPT from scratch' is legendary."),
    ("Two Minute Papers (@TwoMinutePapers)", "Research paper summaries in an accessible, enthusiastic format."),
    ("Yannic Kilcher (@YannicKilcher)", "Deep technical walkthroughs of landmark AI papers."),
    ("Matt Wolfe (@mreflow)", "New AI tools and news — non-technical, accessible, enthusiastic."),
    ("IBM Technology (@IBMTechnology)", "Enterprise AI concepts — professional, clear, no hype."),
    ("Lex Fridman (@lexfridman)", "Long-form interviews with AI founders, researchers, and thinkers."),
    ("Fireship (@Fireship)", "'100 seconds' format quick explainers for developers."),
    ("DeepLearning.AI (@Deeplearningai)", "Andrew Ng's structured learning content; short courses on prompt engineering and RAG."),
    ("AI Explained (@aiexplained-official)", "Thoughtful analysis of major AI developments — more 'what does this mean?' than news."),
]

TOP_10_PROJECTS = [
    ("Whisper (OpenAI)", "Open-source speech recognition running locally. Powers transcription tools globally."),
    ("Stable Diffusion", "Open-source image generation that democratised AI creativity."),
    ("LLaMA (Meta)", "Open-weight LLMs that enabled running frontier AI locally and privately."),
    ("AlphaFold (DeepMind)", "Solved the 50-year protein folding challenge. Accelerated drug discovery."),
    ("AutoGPT / BabyAGI", "Early AI agents that sparked the entire agentic AI category."),
    ("NotebookLM (Google)", "Upload documents, have a conversation with them. Practical RAG for everyone."),
    ("Hugging Face", "The GitHub of AI — 1M+ models, datasets, browser-runnable demos."),
    ("Cursor", "AI-first IDE; glimpse of what software development will look like in 10 years."),
    ("Suno / Udio", "Generate complete songs (vocals, instruments, mastering) from a text prompt."),
    ("Claude Code", "Autonomous AI software engineer. Built this entire workshop guide in one session."),
]


def build_document():
    doc = Document()

    # Page margins
    for section in doc.sections:
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)

    # Title page
    title = doc.add_heading("AI Workshop: Zero to Hero Guide", level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in title.runs:
        run.font.color.rgb = RGBColor(0x1A, 0x5F, 0xAB)

    subtitle = doc.add_paragraph("From first steps to frontier AI — a practical guide for IT professionals")
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.runs[0].font.size = Pt(14)
    subtitle.runs[0].font.italic = True

    doc.add_paragraph()
    doc.add_paragraph("github.com/mmorrow24work/ai_workshop-new").alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("June 2026").alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_page_break()

    # Table of contents header
    toc_heading = doc.add_heading("Table of Contents", level=1)

    for chapter in CHAPTERS:
        p = doc.add_paragraph(style="List Number")
        run = p.add_run(f"Chapter {chapter['num']}: {chapter['title']}")
        run.bold = True

    doc.add_paragraph()
    doc.add_paragraph("Resources:")
    doc.add_paragraph("    • Top 10 YouTube Channels for AI")
    doc.add_paragraph("    • Top 10 Inspiring AI Projects")

    doc.add_page_break()

    # Chapter content
    for chapter in CHAPTERS:
        heading = doc.add_heading(
            f"Chapter {chapter['num']}: {chapter['title']}", level=1
        )
        for run in heading.runs:
            run.font.color.rgb = RGBColor(0x1A, 0x5F, 0xAB)

        add_horizontal_rule(doc)

        intro_para = doc.add_paragraph(chapter["intro"])
        intro_para.paragraph_format.space_after = Pt(8)
        intro_para.runs[0].font.italic = True

        for section_title, section_body in chapter["sections"]:
            sh = doc.add_heading(section_title, level=2)
            for run in sh.runs:
                run.font.color.rgb = RGBColor(0x2E, 0x74, 0xB5)

            for line in section_body.split("\n"):
                if line.strip():
                    doc.add_paragraph(line.strip())

        tip_para = doc.add_paragraph()
        tip_para.paragraph_format.left_indent = Inches(0.3)
        tip_run = tip_para.add_run("Tip: ")
        tip_run.bold = True
        tip_run.font.color.rgb = RGBColor(0x00, 0x70, 0xC0)
        tip_para.add_run(chapter["tip"])

        doc.add_page_break()

    # Resources section
    resources_heading = doc.add_heading("Resources", level=1)
    for run in resources_heading.runs:
        run.font.color.rgb = RGBColor(0x1A, 0x5F, 0xAB)

    add_horizontal_rule(doc)

    # YouTube channels
    yt_heading = doc.add_heading("Top 10 YouTube Channels for AI Newbies", level=2)
    for run in yt_heading.runs:
        run.font.color.rgb = RGBColor(0x2E, 0x74, 0xB5)

    for i, (channel, description) in enumerate(TOP_10_CHANNELS, 1):
        p = doc.add_paragraph(style="List Number")
        run_ch = p.add_run(f"{channel} — ")
        run_ch.bold = True
        p.add_run(description)

    doc.add_paragraph()

    # Inspiring projects
    proj_heading = doc.add_heading("Top 10 Inspiring AI Projects", level=2)
    for run in proj_heading.runs:
        run.font.color.rgb = RGBColor(0x2E, 0x74, 0xB5)

    for i, (project, description) in enumerate(TOP_10_PROJECTS, 1):
        p = doc.add_paragraph(style="List Number")
        run_proj = p.add_run(f"{project} — ")
        run_proj.bold = True
        p.add_run(description)

    output_path = os.path.join(os.path.dirname(__file__), "..", "ai_workshop_guide.docx")
    doc.save(output_path)
    print(f"Saved: {os.path.abspath(output_path)}")


if __name__ == "__main__":
    build_document()
