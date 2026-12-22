# PRD: [Initiative / Feature Name]

> **Instructions:** Keep this lean and readable — aim for a 1–3 page spec that aligns Product, Design, Engineering, and GTM on *why* and *what* (leaving deep technical *how* to a linked `tdd` or `decision-record`). Follow [AI-Era Guidelines](./ai-era-guidelines.md).

## 30-Second Product Card

| Field | Value |
| --- | --- |
| **Problem & Goal in 1 sentence** | *(For `[target user]` who struggle with `[problem]`, we will `[capability]` to achieve `[measurable outcome]`.)* |
| **Status** | `DRAFT` *(lifecycle: `DRAFT` → `IN REVIEW` → `APPROVED` → `SHIPPED` / `ARCHIVED`)* |
| **Owner (PM)** | `@first.last (YYYY-MM-DD)` |
| **Core Trio (Product / Design / Eng)** | `@pm`, `@designer`, `@tech-lead` |
| **Target Release / Milestone** | *(Date or Quarter)* |
| **Primary Success Metric** | *(e.g., `+15% 30-day feature retention`)* |
| **Biggest Risk (Value/Usability/Feasibility/Viability)** | *(Name the #1 risk and how we de-risk it)* |
| **Related Docs** | *(Links to parent `Six-Pager`, `PoC`, `TDD`, `DR-XXX`, Figma, Analytics dashboard)* |

---

## 1. Context & Overview

> 2–3 sentence executive summary written for an engineer, designer, or stakeholder who missed every prior meeting.

---

## 2. The Problem & Evidence (The "Why")

> Stay strictly in the **problem space** — completely agnostic of UI mockups or technical implementation.

- **Target Audience:** *(Be specific — e.g., "Multi-tenant enterprise admins managing >50 seats", not "all users".)*
- **Problem Statement:** *(What job-to-be-done is failing, how often, and why does solving it matter **now**?)*
- **Supporting Evidence:**
  - *Quantitative:* *(Funnel drop-off, churn driver, support ticket volume, revenue impact — tag unbacked estimates `[UNVERIFIED ASSUMPTION]`.)*
  - *Qualitative:* *(Links to user interview notes, session replays, customer quotes, sales call insights.)*

---

## 3. Scope & Non-Goals

### In Scope (This Iteration)
- ...

### Non-Goals (Explicitly Out of Scope)
> Equally important as In Scope — state what we are deliberately *not* solving now (and why) to prevent scope creep and surprise stakeholder expectations.

- **Not doing X** *(because ...)*
- **Not doing Y** *(deferred to Phase 2 after validating metric Z)*

---

## 4. Success Metrics & Guardrails

| Type | Metric | Baseline | Target | Measurement Method / Window |
| --- | --- | --- | --- | --- |
| **Primary** | *(Outcome that proves user/business value)* | *(Current)* | *(Goal)* | *(Dashboard / experiment window)* |
| **Secondary** | *(Supporting adoption / efficiency metric)* | | | |
| **Guardrail** | *(What must NOT regress — e.g., latency, crash rate, support load, core conversion)* | | *(Floor/Ceiling)* | |

---

## 5. Proposed Solution & Requirements (The "What")

> Keep requirements specific enough to bound scope and acceptance criteria, while leaving architectural and UI craft open for Design and Engineering collaboration.

### High-Level Approach
*(2–4 sentences describing how the solution addresses the user problem.)*

### Functional Requirements

| ID | Priority (`P0` / `P1` / `P2`) | Requirement | Acceptance Criteria (How We Verify) |
| --- | --- | --- | --- |
| R1 | `P0` | *(Must-have capability for launch)* | *(Testable user-observable behavior)* |
| R2 | `P1` | *(Important, ship if time allows)* | |
| R3 | `P2` | *(Nice-to-have / fast-follow)* | |

---

## 6. User Flows & Edge Cases

- **Happy-path flow:** *(Step-by-step journey from entry point to completion, or link to prototype/Figma.)*
- **Key edge cases & conditional logic:**
  - *Empty / first-time state:* ...
  - *Permission / role boundaries:* ...
  - *Error / offline / partial-failure UX:* ...
  - *Backwards compatibility / existing user migration:* ...

---

## 7. Risks & Mitigations (Four Big Risks Check)

| Risk Type | Specific Question / Concern | Mitigation & Validation Plan |
| --- | --- | --- |
| **Value** | Will customers actually want and adopt this? | *(e.g., Customer interviews, fake-door test, `poc` pilot)* |
| **Usability** | Can users complete the flow without confusion? | *(e.g., Interactive prototype usability testing with 5 users)* |
| **Feasibility** | Can engineering build and operate this within constraints? | *(e.g., Early `tdd` review, technical `poc` spike)* |
| **Viability** | Legal, privacy, pricing, support, or compliance blockers? | *(e.g., Legal/GDPR sign-off, unit-economics check)* |

---

## 8. Launch Plan & Operational Readiness

- **Rollout strategy:** *(e.g., Internal dogfood → 5% beta flag → 25% → 100%, rollback criteria)*
- **Go-To-Market (GTM) & Enablement:** *(Support docs, sales/CS training, release notes, marketing comms)*
- **Engineering handoff:** *(Links to `tdd`, `decision-record`, and `prr` for production readiness)*

---

## 9. Open Questions & Decision Log

### Open Questions
| Question | Owner | Due Date | Status |
| --- | --- | --- | --- |
| *(Unresolved product/design/tech question)* | `@name` | `YYYY-MM-DD` | Open / Resolved |

### Decision Log
> Unlike frozen Decision Records, a PRD evolves during delivery. Log scope cuts and trade-offs here so nobody asks "why did we drop feature X?" three months later.

- `YYYY-MM-DD`: *(Decision made, rationale, owner — link to `DR-XXX` if architecturally significant)*
