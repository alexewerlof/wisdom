---
name: tech-strategy
description: >-
  Draft, audit, and roll out Technical and Engineering Strategies with Rumelt's
  Strategy Kernel (Diagnosis, Guiding Policy, Coherent Actions). Use when
  auditing bad strategy fluff, wish-list KPIs, or plan-as-strategy, untangling
  Vision, Mission, Goals, OKRs, Roadmaps, and Policies, or managing peace-time
  vs war-time FinOps.
---

# Technical Strategy Playbook (Rumelt Kernel & Change Leadership)

Align autonomous teams around validated obstacles and hard trade-offs — cutting fluff, wish-lists, and fake plans.

## Core Philosophy

- **Rumelt's Strategy Kernel (`Diagnosis → Guiding Policy → Coherent Actions`):** Use strategy for multi-quarter cross-team obstacles. Spend most effort on **Diagnosis (`WHY`)** (evidence-backed root causes, not symptoms), set a decisive **Guiding Policy (`HOW` + what we say NO to** — universal buy-in = zero real choice), then link **Coherent Actions (`WHAT/WHO/WHEN` + DoD)**. *No Policy → endless re-debating; no Diagnosis → solution seeking a problem; no Actions → ivory-tower manifesto.*
- **5 Bad Strategy Archetypes:**
  1. **Fluff:** Buzzwords and "Sunday words" masking skipped diagnosis.
  2. **Failure to face the challenge:** Restating the status quo or dodging core org/cultural bottlenecks.
  3. **Mistaking goals/wish-lists for strategy:** "Mom-and-apple-pie" KPIs (*"AI-first, 10× faster"*) with zero non-goals.
  4. **Bad/conflicting objectives:** Contradictory mandates (*"double velocity + 99.99% reliability + cut cost 30%"*).
  5. **Plan-as-strategy:** Dates, budgets, or Jira roadmaps with no Diagnosis or Guiding Policy.
  *(Also reject **Hidden/Ivory-Tower** closed-door decks and **Culture-Blind** big-bang mandates.)*
- **Glossary Separation:** **Vision** (5+ yr world) & **Mission** (enduring purpose) = direction; **Strategy** = overcoming obstacles; **Goals** (1–5 yr) & **OKRs** (1–4 qtr) = targets; **Roadmap** = ordered *WHAT*; **Plan** = *WHO/WHEN/resources* (fragile past 2–4 qtrs); **Policies** = recurring guardrails; **Tactics** = days–weeks actions.
- **FAB & Trade-Offs:** Label claims **Fact** (verified data), **Assumption** (`[UNVERIFIED ASSUMPTION]`), or **Belief** (opinion — never proof). Favor **Perspective** (opposing views + truth-tellers) over **Perception**; rank trade-offs by **Concern Priority**: `Security → Reliability → Usability → Maintainability (DX) → Cost → Performance`.
- **Peace-Time vs. Time-Boxed War-Time FinOps:** Peace-time optimizes *effectiveness*; war-time optimizes *efficiency*. In war-time: keep internal context-holders over consultants, instrument spend before cutting, cut largest impact down, and **require an explicit expiration trigger/date** before top talent burns out and leaves.

---

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Strategy Ecosystem** | [strategy-ecosystem.md](./references/strategy-ecosystem.md) | ~918 tok | Routing across Pillar 4 and execution handoffs. |
| **FAB & Trade-Offs** | [fab-and-tradeoffs.md](./references/fab-and-tradeoffs.md) | ~703 tok | FAB rules, Concern Priority, Cost of Postponing. |
| **Rumelt Kernel & Anti-Patterns** | [rumelt-kernel-and-anti-patterns.md](./references/rumelt-kernel-and-anti-patterns.md) | ~1,168 tok | Tactical vs strategic matrix, fixes, war-time FinOps. |
| **Glossary & Template** | [strategy-glossary-and-template.md](./references/strategy-glossary-and-template.md) | ~1,056 tok | Full glossary levels or Strategy Doc template. |
| **Strategy Audit Rubric** | [rubric.md](./references/rubric.md) | ~679 tok | Pre-review blocker/warning checklist. |

---

## Workflow 1: Auditing an Existing Strategy

1. **Verdict & Kernel Score:** Lead with `COHERENT KERNEL — READY TO PILOT` | `PSEUDO-STRATEGY — BLOCKED` | `NEEDS SHARPER CHOICES` and score Diagnosis, Guiding Policy, and Coherent Actions.
2. **Audit Anti-Patterns:** Flag hits across the **5 Bad Strategy archetypes**, conflicting objectives, glossary abuse, unverified beliefs, closed-door authoring, culture-blind rollouts, and war-time FinOps missing telemetry or an **expiration trigger**. *(Deep dive: [rumelt-kernel-and-anti-patterns.md](./references/rumelt-kernel-and-anti-patterns.md))*
3. **Prescribe Cuts & Pilot:** Name fluff to delete, trade-offs/non-goals to force, and one mature pilot sub-org with metrics + ground-truth feedback. *(Checklist: [rubric.md](./references/rubric.md))*

## Workflow 2: Drafting a Strategy (5-Step Loop)

Interview first for verified pain, culture, constraints, and non-goals:
1. **Kick Start:** Validate root causes vs. symptoms (`FAB`-tagged) and cost of inaction.
2. **Rev Up:** Co-author openly with engineers, EMs, PMs, and truth-tellers on `WHY`.
3. **Pick a Road:** Write 3–5 Guiding Policy guardrails and explicit **Non-Goals**.
4. **Plan the Trip:** Link Coherent Actions (*WHAT/WHO/WHEN/DoD*) starting with one pilot. *(Template: [strategy-glossary-and-template.md](./references/strategy-glossary-and-template.md))*
5. **Drive:** Communicate jargon-free per level, pair metrics with ground-truth feedback, and hand off to `landscape-mapping`, `anti-cargo-cult-transformation`, `ephemeral-taskforce`, or `decision-record`.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
