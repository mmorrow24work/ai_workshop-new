# Chapter 10: AI Governance — Frameworks, Regulations, and Policies

AI governance refers to the rules, processes, and structures organisations and governments put in place to ensure AI is developed and used responsibly. This chapter covers what you need to know as an IT professional.

---

## Why Governance Matters Now

Until recently, AI governance was a theoretical concern. In 2024–2026, it became urgent:

- The **EU AI Act** became the world's first comprehensive AI regulation with real penalties
- Major enterprises started requiring AI risk assessments as standard
- Insurance companies began asking about AI governance as part of cyber risk assessments
- Regulators in financial services, healthcare, and legal sectors issued specific AI guidance
- Public AI failures (biased hiring tools, harmful medical AI) prompted regulatory action

If you're working with AI in a professional context, understanding governance is no longer optional.

---

## Key Frameworks

### EU AI Act (2024–2026 Phased Implementation)

The most significant AI regulation globally. It applies to any organisation placing AI systems on the EU market — even if headquartered outside the EU.

**The risk-based approach:**

| Risk Level | Examples | Requirements |
|------------|----------|-------------|
| **Unacceptable risk** (Banned) | Social scoring by governments, real-time biometric surveillance | Prohibited |
| **High risk** | CV screening, credit scoring, medical devices, critical infrastructure | Conformity assessment, transparency, human oversight, risk management system |
| **Limited risk** | Chatbots, deepfake generators | Transparency obligations (must disclose it's AI) |
| **Minimal risk** | Spam filters, AI in games | No requirements (encouraged to follow codes of practice) |

**Key obligations for high-risk AI systems:**
- Risk management system throughout lifecycle
- Data governance and quality requirements
- Technical documentation
- Transparency and provision of information to users
- Human oversight measures
- Accuracy, robustness, and cybersecurity

**Penalties:** Up to €35 million or 7% of global annual turnover (whichever is higher) for the most serious violations.

---

### NIST AI Risk Management Framework (AI RMF)

Published by the US National Institute of Standards and Technology. Voluntary (in the US), but widely adopted and referenced in contracts.

**Four core functions:**
1. **Govern** — establish organisational culture and accountability for AI risk
2. **Map** — identify and categorise AI risks in context
3. **Measure** — analyse and assess AI risks
4. **Manage** — prioritise and act on AI risks

The AI RMF is practical and tool-agnostic — it helps organisations build risk management processes without prescribing specific tools.

**Where to find it:** nist.gov/artificial-intelligence

---

### ISO/IEC 42001:2023 — AI Management Systems

The first international standard specifically for AI management. Based on the ISO management system structure (similar to ISO 27001 for information security).

**What it covers:**
- Establishing an AI policy
- Defining roles and responsibilities
- Risk assessment and treatment
- Supplier and third-party management
- Incident management
- Continual improvement

**For organisations seeking certification:** ISO 42001 provides a certifiable framework — useful for demonstrating AI governance maturity to clients and regulators.

---

### Sector-Specific Regulations

Many industries have added AI-specific guidance on top of general regulations:

| Sector | Key Guidance |
|--------|-------------|
| Financial Services | FCA/PRA (UK), OCC (US) — model risk management, fair lending |
| Healthcare | FDA (US) — Software as a Medical Device; MHRA (UK) |
| Legal | Various bar associations — disclosure requirements for AI use |
| Employment | EEOC (US) guidance on AI in hiring; EU AI Act high-risk classification |
| Government | White House AI Executive Order; UK AI Safety Institute |

---

## Organisational AI Governance

Beyond external regulations, mature organisations establish internal governance:

### AI Policy
A written statement of principles governing how the organisation will and will not use AI. Should cover:
- Approved AI tools and vendors
- Prohibited uses (e.g., no autonomous decisions on hiring/firing without human review)
- Data handling requirements
- Security requirements (see Chapter 08)

### AI Register
A catalogue of all AI systems in use, including:
- Purpose and scope
- Data used (training and inference)
- Risk classification
- Owner and accountability
- Review schedule

### AI Review Process
A process for evaluating new AI deployments before launch:
- Risk assessment
- Legal/compliance review
- Privacy impact assessment
- Security review
- Fairness/bias evaluation

### Human Oversight Requirements
Define which AI decisions require human review before action:
- High-stakes decisions (loan approval, medical diagnosis support) — always
- Customer-facing AI outputs — spot-checking minimum
- Automated content generation — review for compliance

---

## Audit and Monitoring

Once AI systems are deployed, they need ongoing monitoring:

- **Performance monitoring** — does the model still perform as expected on new data?
- **Bias monitoring** — have demographic outcomes changed?
- **Drift detection** — has the world changed in ways that make the training data stale?
- **Incident tracking** — log and investigate AI failures
- **Third-party audits** — independent assessment of high-risk AI systems

---

## Practical Starting Points for Your Organisation

**If you're just starting:**
1. Inventory what AI tools are already in use (shadow AI is common — assume more than you think)
2. Create a simple AI acceptable use policy
3. Designate an AI governance owner (doesn't need to be a full-time role initially)
4. Assess your top 3 AI use cases against the EU AI Act risk classification

**If you're building AI-powered products:**
1. Adopt the NIST AI RMF as your baseline framework
2. Conduct a Privacy Impact Assessment before launch
3. Build a model card for each AI system
4. Implement logging and audit trails from day one

---

## Keeping Up with AI Governance

The regulatory landscape is moving fast. Recommended sources:

- **EU AI Act full text** — artificialintelligenceact.eu
- **NIST AI RMF** — nist.gov/artificial-intelligence
- **UK AI Safety Institute** — gov.uk/ai-safety-institute
- **Future of Life Institute** — futureoflife.org
- **BSA's AI Policy Hub** — bsa.org/ai

---

*Next: [Chapter 11 — Staying Current with AI News](11-ai-news-and-updates.md)*
