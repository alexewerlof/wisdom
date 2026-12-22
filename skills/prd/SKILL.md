---
name: prd
description: >-
  Lean Product Requirements Documents (PRDs) linking validated user and business
  problems to scoped outcomes. Use when drafting or auditing a PRD for solution
  bias, Non-Goals, user flows, Primary and Guardrail metrics, or Cagan's Four
  Risks (Value, Usability, Feasibility, Viability) across Product, Design,
  Engineering, and GTM.
---

# Product Requirements Document (PRD)

A lean **Product Requirements Document (PRD)** connects a **validated user and business problem (*why*)** to a **tightly scoped solution (*what*)** and **measurable outcomes** — aligning Product, Design, Engineering, and GTM without turning into a waterfall spec.

## Core Philosophy

### Mandatory PRD Gates

- **Problem before solution (reject solution-bias).** Stay strictly in the problem space first: name a specific target user segment (never *"all users"*), the failing job-to-be-done, and **empirical evidence** (interviews, funnel drop-off, support tickets, churn, revenue). Flag prescribed UI widgets or tech stacks lacking user-problem validation as severe solution-bias; tag missing evidence `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]`.
- **Explicit Non-Goals prevent scope creep.** Every PRD must state what is deliberately *not* being built in this iteration (and why) to protect focus and align stakeholder expectations.
- **Measurable Primary Metric + Guardrail Metrics.** Reject output or vanity goals (*"ship feature"*, *"delight users"*, *"increase engagement"*). Require baseline, target, and measurement window for:
  - **Primary Success Metric:** Observable user or business behavior change proving value.
  - **Guardrail Metrics:** What must *not* regress (latency, crash/error rate, support volume, core conversion, unit cost).
- **Marty Cagan's Four Big Risks (all 4 mandatory, evaluated with Design & Engineering):**
  1. **Value Risk:** Will target users actually want and adopt this?
  2. **Usability Risk:** Can users discover and complete the flow without confusion?
  3. **Feasibility Risk:** Can Engineering build, scale, and operate it within time/cost/tech constraints?
  4. **Viability Risk:** Does it work for business model, pricing, legal, privacy/GDPR, compliance, and GTM/support?
- **Lean 1–3 page spec & right altitude.** Slice oversized scope into milestones; prioritize requirements `P0 / P1 / P2` with **testable acceptance criteria** and key edge cases (empty states, permissions, error/offline states, existing-user migration). Leave technical *how* to `tdd` / `decision-record`, and keep a living **Decision Log** as discovery evolves.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Document Ecosystem** | [document-ecosystem.md](./references/document-ecosystem.md) | `~881 tok` | Routing between `prd`, `six-pager` (major strategic bet), `poc` (validation spike), `tdd`, or `decision-record`. |
| **AI-Era Guidelines** | [ai-era-guidelines.md](./references/ai-era-guidelines.md) | `~722 tok` | Enforcing sparring-partner mode, 30-second scanability, and anti-slop rules. |
| **PRD Template** | [template.md](./references/template.md) | `~1,323 tok` | Drafting a full lean PRD (30s Product Card, Metrics table, P0/P1/P2 requirements, Four Risks, Decision Log). |
| **Process & Lifecycle** | [process.md](./references/process.md) | `~495 tok` | Running collaborative discovery (`DRAFT` → `IN REVIEW` → `APPROVED` → `SHIPPED` / `ARCHIVED`). |
| **FAQ & Pitfalls** | [faq.md](./references/faq.md) | `~700 tok` | Separating PRD vs. Six-Pager vs. TDD, avoiding feature-factory specs, and handling discovery pivots. |
| **Quality Rubric** | [rubric.md](./references/rubric.md) | `~617 tok` | Auditing a PRD thoroughly for solution bias, missing Non-Goals, vanity metrics, and AI fluff. |

## Workflow: Drafting or Auditing a PRD

1. **Verify format fit.** Pitching an unproven multi-quarter strategic bet? Route to `six-pager`. Purely internal infra with no user requirements? Use `tdd` or `decision-record`. High demand uncertainty? Run a time-boxed `poc` first *(Ecosystem map: [document-ecosystem.md](./references/document-ecosystem.md))*.
2. **Interrogate the core gates (or audit the draft):**
   - **Problem & Evidence:** Specific user segment + real evidence, free of solution-bias?
   - **Non-Goals:** Explicit out-of-scope boundaries listed?
   - **Metrics:** Quantifiable Primary Metric + Guardrail Metrics with baselines/targets (not *"delight users"*)?
   - **Four Risks:** Concrete questions and validation plans across **Value, Usability, Feasibility, and Viability**?
   - **Requirements & Edge Cases:** Prioritized `P0 / P1 / P2`, testable acceptance criteria, Core Trio (`PM / Design / Eng`), and zero premature DB/architecture dictation?
3. **Deliver crisp verdict & concrete next steps (or draft).**
   - *When auditing:* Lead with verdict (`READY FOR REVIEW` | `NEEDS REVISION` | `WRONG FORMAT`), list concrete blockers (solution-bias, missing Non-Goals, vague metrics, unaddressed Four Risks), cut vague buzzwords, and pose sharp discovery questions across all 4 risks.
   - *When drafting:* Fill the 30-Second Product Card, Metrics table, scoped requirements, and Four Risks check *(Full template: [template.md](./references/template.md); lifecycle tips: [process.md](./references/process.md))*.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
