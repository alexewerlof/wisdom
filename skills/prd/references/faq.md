# PRD FAQ & Common Pitfalls

## Frequently Asked Questions

### When should I write a PRD vs. a Six-Pager?
- Use a **Six-Pager / PR/FAQ (`six-pager`)** for a **major strategic bet, brand-new product line, or big organizational investment** where leadership needs to see the long-term customer vision and business model before funding a team.
- Use a **PRD (`prd`)** once an initiative is funded/prioritized and a product trio needs to align on **user problem, measurable outcomes, concrete P0/P1 scope, non-goals, user flows, and launch plan** for execution.

### When is a PRD overkill?
Skip a full PRD for bug fixes, minor copy/UI tweaks, pure technical debt refactors (use a `decision-record` or `tdd`), or obvious small improvements that fit in a single issue ticket with acceptance criteria.

### How much technical detail belongs in a PRD?
Almost none — only **business/product constraints** that shape engineering (e.g., latency noticeable to users, regulatory data residency, backwards compatibility, rollout timeline). Architecture, data models, APIs, and component SLOs belong in a companion `tdd` and `decision-record`.

### How do PRDs work with AI coding agents?
A crisp PRD with explicit **Non-Goals**, **Edge Cases**, and **Testable Acceptance Criteria** gives both engineers and AI coding agents unambiguous boundaries — preventing agents from gold-plating out-of-scope features or missing error/empty states.

---

## Common Pitfalls & Mitigations

| Pitfall | How It Fails | Mitigation |
| --- | --- | --- |
| **Solution masquerading as a problem** | Section 2 says *"The problem is we don't have a dark-mode AI chatbot"* instead of naming an actual user pain point. | Enforce strict separation: describe user pain and evidence completely independently of the proposed feature. |
| **Missing Non-Goals** | Every stakeholder quietly assumes their pet edge case is included, causing mid-sprint scope explosions. | Make **Non-Goals** a mandatory blocker in the Pre-Review Rubric. |
| **Vanity or missing metrics** | Success is defined as *"Launch feature by Q3"* or *"Increase engagement"* with no baseline, target, or guardrails. | Require a concrete **Primary Outcome Metric** + **Guardrail Metrics** with baselines (or tag `[BASELINE NEEDED]`). |
| **Over-the-wall PM handoff** | PM spends 3 weeks polishing a spec in isolation; Engineering immediately rejects it as infeasible or 5× too expensive. | Co-author with the product trio (PM + Design + Eng) during `DRAFT` and check Cagan's **Four Big Risks** early. |
| **20-page waterfall monolith** | Nobody reads past page 2, reviewers skim with an AI summarizer, and critical edge cases slip through. | Apply the **1-pager mindset**: keep it crisp, use tables for requirements/risks, and slice huge initiatives into phased releases. |
