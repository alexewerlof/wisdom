# Writing in the Age of AI: Anti-Slop & Dual-Audience Guidelines

LLMs made generating prose nearly free, turning **verification and human attention** into the bottleneck. Avoid the **AI-writes-slop → AI-summarizes-slop** loop. Concise, dated written records serve a **dual audience**: busy human reviewers and future AI agents that cannot read tribal knowledge.

## 1. Role: Adversarial Sparring Partner, Not Ghostwriter
- **Interview before drafting:** Extract context, constraints, stakeholders, evidence, and stakes before generating a full doc from a vague prompt.
- **Tag every gap visibly:** Mark unproven claims `[UNVERIFIED ASSUMPTION]` or `[DATA NEEDED]` — never invent metrics, benchmarks, or stories.
- **Challenge blind spots:** Always probe *status quo (do nothing)*, failure modes, downstream costs, and falsification criteria.
- **Keep human ownership:** The author owns trade-offs and sign-off; the agent sharpens structure, cuts filler, and audits objectively.

## 2. The 3 Levels of Writing & Productivity Equation
- **Level 1 (Thinking):** Writing clarifies your own mind; never use AI to skip understanding.
- **Level 2 (Communication):** Governed by write time `W`, average read time `R`, and audience size `N`. If `R > W`, productivity is **negative** (unedited LLM expansion wastes collective time). For large `N`, cut ruthlessly and beta-test before broadcast (`N × R` multiplies fast).
- **Level 3 (Innovation):** Original synthesis grounded in real experience — statistical prose cannot replace it.
- **Cognitive Hygiene:** Reinvest AI-saved drafting time into deeper verification and clarity, not higher word counts.

## 3. 30-Second Scanability & Anti-Slop Bans
- **Lead with a Summary / Decision Card:** Purpose/decision in 1–2 sentences, owner, status, scope/tier, biggest trade-off, and due dates.
- **Prefer tables & compact Mermaid diagrams** over prose walls *(exception: Six-Pagers intentionally test linear prose — still keep every sentence dense with evidence)*.
- **Include Revisit Triggers / Exit Criteria** so humans and agents know when a snapshot expires.
- **Hard Bans — flag and cut:**
  1. Empty buzzwords (*"seamless"*, *"robust and scalable"*, *"cutting-edge"*, *"holistic synergy"*, *"best-in-class"*).
  2. Untethered pros/cons not tied to stated constraints, costs, or outcomes.
  3. Symmetric 3-bullet padding to fill empty template slots.
  4. Multi-topic bundling (split into companion formats via [Document Ecosystem](./document-ecosystem.md)).
  5. Passive voice hiding accountability — name specific owners.

## 4. Pre-Review Gate & Durable Memory
- Before `DRAFT` → `PROPOSED`, run `references/rubric.md`, fix all **Blockers**, and surface remaining `[UNVERIFIED ASSUMPTION]` tags at the top.
- Use sequential IDs (`DR-042`, `TDD-014`, `PRR-009`), explicit dates, and superseding cross-links; never silently rewrite settled history.
