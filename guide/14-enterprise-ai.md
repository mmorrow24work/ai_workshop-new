# Chapter 14: AI in the Enterprise — From Pilot to Production

Taking AI from "that cool demo" to a production system that delivers business value is harder than it looks. This chapter covers what IT professionals need to know about deploying AI in an organisational context.

---

## Why Enterprise AI Is Different

Personal AI tools are forgiving. Enterprise AI is not. The stakes are higher:

- **Scale:** Thousands of users, millions of requests
- **Compliance:** Data regulations, audit requirements, industry rules
- **Integration:** AI must fit into existing systems and workflows
- **Security:** Client data, IP, and financial information at risk
- **Reliability:** Business processes depend on it working correctly
- **Cost:** Token costs at enterprise scale can be significant
- **Accountability:** When AI fails, someone is responsible

---

## Common Enterprise Use Cases

### High-Impact, Low-Risk (Start Here)

| Use Case | Value | Risk |
|----------|-------|------|
| Internal knowledge search | High | Low |
| Meeting summarisation | High | Low |
| Code review assistance | High | Low |
| Email drafting | Medium | Low |
| Document classification | High | Low |
| IT helpdesk first-response | High | Medium |

### Medium Risk (Proceed with Governance)

| Use Case | Value | Risk |
|----------|-------|------|
| Customer service chatbot | Very High | Medium |
| Contract review (first pass) | High | Medium |
| Recruitment screening (support only) | High | High |
| Financial analysis | High | High |

### High Risk (Proceed Carefully with Expert Guidance)

- Medical decision support
- Autonomous customer decisions (loan approvals, account actions)
- Legal advice
- Safety-critical applications

---

## The AI Adoption Journey

### Phase 1: Exploration (Weeks 1–4)

- Allow staff to experiment with approved AI tools
- Run workshops (like this guide!) to build baseline literacy
- Identify internal AI champions in each team
- Document what use cases staff are already finding valuable

**Key questions:** What problems are people already solving with AI? What inefficiencies exist in our workflows?

### Phase 2: Pilot (Months 1–3)

- Choose 2–3 high-impact, low-risk use cases
- Define success metrics before you start (not after)
- Run with a small group of users
- Gather structured feedback
- Measure actual time/cost savings

**Common mistakes:**
- Piloting for too long without decision criteria
- Choosing complex use cases first
- Not involving end users in design

### Phase 3: Scaling (Months 3–12)

- Roll out proven use cases to full teams
- Build or buy integrations with core systems
- Establish governance processes (see Chapter 10)
- Training and change management
- Cost monitoring and optimisation

### Phase 4: Optimisation (Ongoing)

- Continuous improvement of prompts and workflows
- Evaluate new models as they're released
- Expand to new use cases
- Build internal AI expertise

---

## Build vs Buy vs Configure

When adding AI to a business process, you have three approaches:

### Buy (SaaS AI Products)
Off-the-shelf AI tools for specific functions.

Examples:
- **Notion AI** — AI inside your wiki/project management
- **Salesforce Einstein** — AI in your CRM
- **Microsoft Copilot for M365** — AI in Word, Excel, Teams
- **Zendesk AI** — customer service AI

**Pros:** Fast to deploy, pre-built integrations, vendor manages the AI
**Cons:** Less customisation, vendor lock-in, per-seat cost

### Configure (AI Platform + Prompt Engineering)
Use Claude/GPT/Gemini via API with custom prompts and workflows.

**Pros:** High customisation, use existing models, control over data
**Cons:** Requires technical capability, ongoing prompt maintenance

### Build (Custom AI Development)
Fine-tune models on your data, build custom pipelines, develop AI products.

**Pros:** Maximum customisation and competitive differentiation
**Cons:** Most expensive, requires ML expertise, longest time-to-value

**Recommendation for most organisations:** Start with "buy" for common use cases, "configure" for differentiated internal tools, and "build" only when you have a genuine competitive reason.

---

## Cost Management

### Understanding Token Costs at Scale

See Chapter 05 for token basics. At enterprise scale, costs multiply:

**Example:** Internal search assistant
- 1,000 employees × 20 queries/day × 500 tokens/query = 10M tokens/day
- At $3 per million tokens (Claude Sonnet): **$30/day → ~$900/month**
- With prompt caching (for repeated system prompts): potentially 60% reduction

### Cost Optimisation Strategies

1. **Model selection** — use the smallest model that meets quality requirements
2. **Prompt caching** — cache repeated context (system prompts, shared documents)
3. **Output limits** — set `max_tokens` appropriate to the task
4. **Caching AI responses** — cache common query responses (if staleness is acceptable)
5. **Batching** — process documents in batches rather than real-time where possible
6. **Monitoring** — set cost alerts and dashboards from day one

---

## Change Management

This is where most enterprise AI deployments fail. Technology is the easy part; people are hard.

**Common resistance:**
- "AI will take my job" — address proactively; be honest about what changes
- "I don't trust AI outputs" — start with tasks where errors are low-stakes
- "This adds to my workload" — don't add AI tools on top of existing process; replace steps
- "The output quality isn't good enough" — prompt engineering training; realistic expectations

**What works:**
- Leadership modelling AI use (not just endorsing it)
- Early adopters sharing success stories with peers
- Mandatory training that's actually useful, not just checkbox compliance
- Starting with the enthusiasts, not the sceptics

---

## Vendor Evaluation

When choosing an AI vendor for enterprise deployment, evaluate:

| Criterion | What to Ask |
|-----------|-------------|
| **Data security** | Where is data processed? Is it used for training? |
| **Compliance** | SOC 2 Type II? ISO 27001? GDPR DPA available? |
| **Reliability** | What's the SLA? What was last year's uptime? |
| **Cost predictability** | How are costs structured? Are there rate limits? |
| **Model quality** | Evaluate on YOUR data, not generic benchmarks |
| **Support** | Enterprise support tier? Response times? |
| **Lock-in risk** | How hard is it to switch providers? |
| **Roadmap** | Is the vendor investing in the features you need? |

---

## Building Internal AI Expertise

Organisations that build internal AI capability create compounding advantages:

**Skills to develop:**
- Prompt engineering (everyone)
- AI product management (product teams)
- AI engineering — APIs, RAG, agents (tech teams)
- AI governance and risk (compliance/legal)
- AI procurement evaluation (IT/procurement)

**Ways to build skills:**
- Run internal AI workshops (like this guide!)
- Hackathons with AI tools
- External training (DeepLearning.AI, Coursera, Fast.ai)
- Partner with AI vendors on enablement
- Hire AI-experienced staff

---

## The ROI Question

Executives will ask: "What's the return on investment?"

**Typical categories of value:**
1. **Time savings** — tasks that took hours now take minutes
2. **Quality improvement** — AI catches errors, improves consistency
3. **Capacity** — same team can handle more volume
4. **New capabilities** — things that weren't feasible before are now possible
5. **Risk reduction** — faster compliance checking, better documentation

**Measure before you start:** Document baseline time/cost for the process you're improving. That's the only way to demonstrate ROI credibly.

---

*Next: [Chapter 15 — Multimodal AI](15-multimodal-ai.md)*
