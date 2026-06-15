# Chapter 13: Prompt Engineering — Get Better Results from Any AI

Prompt engineering is the skill of communicating effectively with AI. The difference between a mediocre prompt and a great one can be the difference between a useless output and a genuinely valuable one.

---

## Why This Is the #1 Skill for AI Newbies

You don't need to know how AI works internally to use it well. But you do need to know how to ask. A poor prompt gets you a generic, shallow response. A good prompt gets you exactly what you need.

The good news: prompt engineering is learnable in an afternoon and improves with practice.

---

## The Anatomy of a Good Prompt

A strong prompt has up to five components:

```
[ROLE] + [CONTEXT] + [TASK] + [FORMAT] + [CONSTRAINTS]
```

**Poor prompt:**
```
Summarise this document.
```

**Good prompt:**
```
You are a senior business analyst. I need to share the key findings from this 
20-page market research report with an executive team who have 5 minutes to 
read. Write a structured executive summary with: (1) a 2-sentence overall 
finding, (2) three key insights as bullet points, and (3) two recommended 
actions. Avoid jargon. Assume the audience doesn't know the methodology.

[paste document]
```

---

## Core Techniques

### 1. Zero-Shot Prompting

Just ask directly. Works for simple tasks.

```
Translate this text to Spanish: "The meeting has been postponed to Friday."
```

### 2. Few-Shot Prompting

Show the AI examples of what you want before asking for the real thing.

```
Classify the sentiment of the following text as Positive, Negative, or Neutral.

Text: "I love this product!"
Sentiment: Positive

Text: "The shipping took three weeks."
Sentiment: Negative

Text: "The package arrived today."
Sentiment: Neutral

Text: "The support team resolved my issue within the hour."
Sentiment:
```

The AI learns the pattern from your examples and applies it to the new input.

### 3. Chain-of-Thought Prompting

Ask the model to think step-by-step before giving an answer. Dramatically improves accuracy on reasoning tasks.

```
A bat and a ball together cost $1.10. The bat costs $1.00 more than the ball.
How much does the ball cost? Think through this step-by-step before answering.
```

Without "think step-by-step," the AI often says $0.10 (wrong). With it, it works through the algebra correctly.

### 4. Role Prompting

Give the AI a persona or role that fits the task.

```
You are an experienced Python developer who values clean, readable code and 
thorough testing. Review the following code and give honest feedback:

[code]
```

Roles help anchor the AI's tone, vocabulary, and priorities.

### 5. Structured Output

Ask for a specific format — JSON, markdown tables, numbered lists, etc.

```
Extract the following fields from this job description and return them as JSON:
- job_title
- required_experience_years (number, or null if not specified)
- required_skills (array of strings)
- salary_range (string, or null if not mentioned)
- remote_allowed (boolean)

Job description:
[text]
```

### 6. Iterative Refinement

Don't try to get the perfect output in one prompt. Treat it as a conversation.

```
Turn 1: "Write a cover letter for a senior developer role at a fintech startup."
Turn 2: "Make the second paragraph shorter and more confident."
Turn 3: "Add a specific mention of experience with payment systems in the opening."
```

---

## System Prompts

When using the API (or tools like Claude Code), you can set a **system prompt** — permanent instructions that apply to the entire conversation.

```python
response = client.messages.create(
    model="claude-sonnet-4-6",
    system="""You are a precise, technical assistant for software engineers.
    - Always provide working code examples
    - Use Python 3.12+ syntax
    - Prefer stdlib solutions over third-party packages where equivalent
    - Keep explanations concise
    - Flag any security implications""",
    messages=[{"role": "user", "content": "How do I read a JSON file?"}]
)
```

---

## Common Mistakes and Fixes

| Mistake | Fix |
|---------|-----|
| Vague ask ("make this better") | Specific ask ("make this more concise by 30% without losing the main argument") |
| No context about the audience | State who will read/use the output |
| Asking for too many things at once | Break complex tasks into multiple prompts |
| Accepting the first output | Iterate — ask for revisions |
| No format specified | Tell it exactly what format you want |
| Not giving examples | Show a few examples of ideal output |
| Trusting AI for facts | Always verify facts and figures |

---

## Advanced Techniques

### Prompt Chaining
Break complex tasks into a sequence of smaller prompts, where the output of one feeds into the next.

```
Step 1: "Extract all action items from this meeting transcript."
Step 2: "For each action item, assign a priority (High/Medium/Low) based on..."
Step 3: "Format these as a JIRA ticket template..."
```

### Self-Consistency
Ask the AI to generate multiple solutions, then pick the best one.

```
"Solve this problem in 3 different ways, then tell me which approach you'd recommend and why."
```

### Constitutional Prompting
Give the AI rules to follow when critiquing its own output.

```
"After writing the code, review it against these principles:
1. Is it readable by a junior developer?
2. Are edge cases handled?
3. Is there any potential security vulnerability?
Then revise based on your review."
```

---

## Prompting for Specific Domains

### Code
```
Write a Python function that [specific task]. 
Requirements: [list requirements]
Include: error handling, type hints, a docstring, and at least 3 unit tests.
```

### Writing
```
Edit the following text to improve clarity. Keep the author's voice and any 
technical terminology. Aim for 20% shorter. Return the edited version only.
```

### Analysis
```
Analyse the following data and identify the top 3 trends. For each trend:
1. Describe what you observe
2. Explain a likely cause
3. Suggest one action based on this insight

Data: [data]
```

### Research
```
Research [topic] and provide:
- A brief overview (2-3 sentences)
- 5 key facts
- 3 common misconceptions and corrections
- 2 resources for learning more

Note: If you're uncertain about any fact, say so explicitly.
```

---

## Prompt Engineering Tools

- **PromptPerfect** — automatically improves prompts
- **LangSmith** — debugging and evaluating prompts at scale
- **Anthropic Workbench** — test prompts and see token usage
- **OpenAI Playground** — experiment with model settings
- **PromptBase** — marketplace for buying and selling prompts (useful for inspiration)

---

## The Meta-Skill

The best prompt engineers don't memorise techniques — they develop intuition for how AI thinks. The key insight is: **treat the AI like a very smart intern who takes instructions literally and has no context about your situation unless you provide it.**

Everything flows from that.

---

*Next: [Chapter 14 — AI in the Enterprise](14-enterprise-ai.md)*
