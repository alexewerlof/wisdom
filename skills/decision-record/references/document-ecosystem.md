# Document Ecosystem Map (Written Collaboration)

Route every writing request to the sharpest purpose-built format **before** drafting. Redirect generic `RFC` requests unless no specialized format applies.

| Skill / Format | Purpose | Use When | Do NOT Use When | Lifecycle |
| --- | --- | --- | --- | --- |
| **`decision-record`** *(ADR/DR)* | Compare explicit alternatives; record a significant trade-off. | Hard-to-reverse or multi-team tech/product/business choice. | No real options, trivial/reversible change, or full service design. | Dated snapshot (`DRAFT`→`PROPOSED`→`APPROVED`/`REJECTED`/`CLOSED`) |
| **`poc`** | Scope a time-boxed experiment with falsifiable hypotheses. | Decision blocked by missing empirical data (spike/trial/pilot). | Answer is already known, or plan is to ship PoC straight to prod. | Time-boxed (`DRAFT`→`ACTIVE`→`COMPLETED`/`CANCELLED`) |
| **`tdd`** | Specify holistic service architecture, APIs, flows, failure modes, SLOs. | Capability is clear; team needs technical alignment before coding. | Single narrow choice (`decision-record`) or product discovery (`prd`/`six-pager`). | Blueprint (`DRAFT`→`PROPOSED`→`APPROVED`/`REJECTED`/`CLOSED`) |
| **`prd`** | Link validated user/business problem & metrics to scoped solution + Non-Goals. | Aligning Product, Design, Eng, GTM on *why* and *what* to build. | Pure internal infra (`tdd`) or unproven multi-year bet (`six-pager`). | Living spec (`DRAFT`→`IN REVIEW`→`APPROVED`→`SHIPPED`) |
| **`six-pager`** *(PR/FAQ)* | Work backwards from future customer outcome in ≤6 pages of prose. | Pitching a major new product, strategic bet, or org initiative. | Single tech choice (`decision-record`) or incremental feature (`prd`). | Narrative (`DRAFT`→`REVIEW`→`GREENLIT`/`ITERATE`/`STOPPED`) |
| **`prr`** | Audit operational, reliability, security, and on-call readiness. | Launching a service, onboarding to SRE/on-call, or ops audit. | Early architecture exploration (`tdd`, though early PRR input helps). | Recurring checklist (`ENGAGEMENT`→`ANALYSIS`→`REMEDIATION`→`READY`) |
| **`tech-radar`** | Living org map of tech stances (*Adopt / Trial / Assess / Hold*). | Curbing stack sprawl and guiding decentralized tech choices. | One-off project trade-off (`decision-record`, which updates Radar). | Living governance (updated via DRs & scheduled cadence) |
| **`rfc`** *(Unpreferred fallback)* | Open-ended feedback when no specialized format fits. | Org policies, company values, career ladders, open exploration. | Any decision, spike, design, product spec, or launch audit. | Time-boxed comment (`DRAFT`→`OPEN`→`CONCLUDED`/`ABANDONED`) |
| **`alex-voice`** *(Editorial pass)* | Draft essays, de-AI prose, and write direct, calm peer reviews. | Tightening drafts/docs/ADRs or writing blunt-on-systems reviews. | Doc structure is undecided — pick the format above first. | Cross-cutting editorial pass |

## Lifecycle Flow & Cross-Pillar Handoffs
- **Core chain:** `six-pager` (bet) → `prd` (problem & scope) → `decision-record` (trade-offs; spin off `poc` when blocked on data; update `tech-radar` on tech shifts) → `tdd` (service blueprint) → `prr` (launch gate). Pair `alex-voice` to cut slop.
- **Reliability Engineering companions:** Pair `tdd` and `prr` with **`service-level-modeling`** (consumer-visible SLIs), **`slo-error-budgets`** (SLOs, SLAs, error budgets, burn-rate alerts, SLDs), **`resilient-architecture-patterns`** (composite SLOs & 19 fault-tolerance patterns), and **`sre-practices`** (ownership, buy-in, playbooks).
