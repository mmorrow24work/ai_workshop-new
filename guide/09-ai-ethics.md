# Chapter 09: AI Ethics — Responsible Use of AI

As AI becomes embedded in decisions that affect people's lives, the ethical dimension of how we build and use it has never been more important.

---

## Why Ethics Matters in AI

AI systems can cause real harm — not through science fiction malevolence, but through:
- Decisions that discriminate against protected groups
- Systems that work well for some people but not others
- Automation of harmful content at scale
- Erosion of privacy and autonomy
- Removal of human accountability from high-stakes decisions

Understanding these risks isn't about being fearful of AI — it's about being a responsible practitioner.

---

## Bias and Fairness

**What it is:** AI systems trained on historical data can learn and amplify existing human biases.

**Real examples:**
- A hiring algorithm trained on historical hires (mostly male) learns to downrank female applicants
- A facial recognition system with 99% accuracy on light-skinned faces and 65% accuracy on dark-skinned faces
- A loan approval model that disadvantages certain postcodes (correlated with race)
- A content moderation system that flags content in minority dialects more aggressively

**Why it happens:**
1. **Training data bias** — the data reflects past human decisions which contained bias
2. **Feature proxy bias** — using postcode/zip code as a feature, which correlates with race
3. **Feedback loops** — biased predictions lead to biased outcomes, which reinforce the training data

**What to do about it:**
- Audit model outputs across demographic groups before deployment
- Use diverse, representative training data
- Measure fairness metrics (equal opportunity, demographic parity) alongside accuracy
- Have diverse teams build AI systems — different perspectives catch different blind spots
- Involve affected communities in design and evaluation

---

## Transparency and Explainability

**What it is:** The ability to understand why an AI made a particular decision.

**The black box problem:** Modern deep learning models are difficult to interpret. A model might give you an answer, but can't clearly explain why.

**Why this matters:**
- In medical AI: "Why did the model flag this scan?" needs an answer
- In credit decisions: Regulations (GDPR, ECOA) may require explanations
- In criminal justice: Defendants should be able to challenge AI-assisted decisions

**Approaches:**
- **LIME / SHAP** — tools that explain individual model predictions
- **Simpler models** — sometimes a less accurate but interpretable model is better than a black box
- **Documentation** — model cards and datasheets that explain what a model can and cannot do
- **Human-in-the-loop** — ensure high-stakes decisions have human review

---

## Accountability

**Who is responsible when AI causes harm?**

This is a live legal and ethical debate. Current thinking:
- The **organisation deploying** the AI bears primary responsibility (not the AI company)
- The **developers** who built the system share responsibility for foreseeable harms
- The **AI itself** has no legal personhood and cannot be held accountable

**Practical implications:**
- Document decisions: what AI was used, what data it was trained on, what it was tested for
- Maintain human oversight of consequential decisions
- Have clear incident response plans for when AI goes wrong
- Don't use AI to diffuse accountability ("the algorithm decided")

---

## Privacy

**Key considerations:**
- AI models trained on internet data may have "memorised" private information
- Generative AI can be used to create synthetic but harmful personal content (deepfakes)
- AI systems often require collecting and processing large amounts of user data
- Inference can reveal information people didn't intend to share (e.g., health status from spending patterns)

**Best practices:**
- Apply data minimisation — collect only what's needed
- Anonymise or pseudonymise data where possible
- Consider privacy-preserving techniques (federated learning, differential privacy) for sensitive applications
- Comply with GDPR, CCPA, and equivalent legislation

---

## Environmental Impact

Training large AI models has a significant carbon footprint. GPT-3 training was estimated to emit 552 tonnes of CO₂. Inference at scale adds ongoing energy costs.

**What individuals and organisations can do:**
- Choose providers using renewable energy
- Use the smallest model that meets your requirements
- Cache repeated queries rather than re-running
- Be aware of the environmental cost when choosing to fine-tune large models

---

## AI and Work

Generative AI is already changing what work looks like. Honest engagement with this:

- Some jobs will be automated or significantly changed
- New types of jobs are being created (AI trainers, prompt engineers, AI safety researchers)
- The transition will not affect everyone equally — workers without AI skills risk being left behind
- Organisations have an ethical responsibility to support workers through transitions

**As an AI practitioner:** Help your colleagues upskill, don't position AI as a threat, and advocate for fair transition support.

---

## Harmful Content and Misuse

AI can be used to generate:
- Misinformation and deepfakes at scale
- Non-consensual intimate imagery
- Phishing emails and social engineering content
- Weapons instructions (though providers add safeguards against this)

**Your responsibility:**
- Don't use AI to create content designed to deceive or harm
- Report misuse to providers
- Advocate for your organisation to have clear policies on acceptable AI use
- Support watermarking and provenance standards for AI-generated content

---

## Ethical AI Principles (Summary)

Most major frameworks (Google, Microsoft, NIST, EU) converge on similar principles:

| Principle | Meaning |
|-----------|---------|
| Beneficence | AI should benefit people |
| Non-maleficence | AI should not cause harm |
| Autonomy | Preserve human agency and choice |
| Justice | Fair outcomes across all groups |
| Transparency | Understandable and explainable decisions |
| Accountability | Clear responsibility for outcomes |
| Privacy | Respect for personal information |

---

## Resources

- **Partnership on AI** — partnershiponai.org
- **AI Now Institute** — ainowinstitute.org
- **Ethics Guidelines for Trustworthy AI** — EU High-Level Expert Group
- **Algorithmic Justice League** — ajl.org (Joy Buolamwini's work on bias)
- **Model Cards** — Google's framework for documenting model capabilities and limitations

---

*Next: [Chapter 10 — AI Governance](10-ai-governance.md)*
