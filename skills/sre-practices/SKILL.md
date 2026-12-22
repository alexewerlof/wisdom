---
name: sre-practices
description: >-
  Build generative SRE culture, stakeholder buy-in, true service ownership,
  toil caps (<50%), and incident playbooks (~3x MTTR). Use when rolling out
  SLOs, overcoming adoption obstacles, fixing delegated on-call or permanent
  Firefighter SRE teams, building psychological safety, or improving on-call
  training and operational docs.
---

# SRE Culture, Ownership & Operational Practices

Make SRE, SLOs, and operational discipline stick **without** Google's budget, scale, or talent bar — fixing ownership and culture before adding tools.

## Core Philosophy & SRE Cheat Sheet

- **Fix broken ownership first.** True ownership binds **Knowledge**, **Mandate**, and **Responsibility** (*you build it, you own it*). Delegated on-call ("ops disguised as SRE") severs learning and drives burnout (deep 6-archetype audits → **`ownership-audit`**).
- **Name the 4 SRE Archetypes (stop permanent Firefighter NOCs):**
  - **Admin:** Cloud/IaC/vendor ops (software engineering over pure click-ops).
  - **Firefighter:** IcM/PRR crack-catching *only* (**4 valid cases:** novel, misrouted, orphaned/unanswered, MIM). **Must self-deprecate** — track `% incidents resolved without central SRE`, never a permanent NOC.
  - **Toolsmith (Platform):** Self-service DX, golden paths, toil automation (no ticketing walls → **`platform-strategy`**).
  - **Architect:** Consulting/embedded NFRs, resilience co-design, SLO & ownership coaching (ship with teams, no ivory tower).
- **Toil `< 50%` & utmost simplicity:** **Toil** = *manual, repetitive, automatable, tactical, scales with growth*. Cap toil `< 50%`; use SLOs/error budgets to automate high-impact rote work or defer tasks that won't threaten the budget, and fight accidental complexity.
- **Blameless psychological safety:** Never ask *"who broke prod?"* — blame turns useful metrics into vanity gaming; postmortems fix systems and processes.
- **Incident Playbooks (`~3×` MTTR):** Users care about reliability, not incident counts. Pair **every paging alert** with a playbook (symptoms, diagnostics, mitigations, escalation), declare early with clear command, and refresh playbooks via postmortems & onboarding.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Reliability Ecosystem** | [reliability-ecosystem.md](./references/reliability-ecosystem.md) | `~626 tok` | Handoffs to `service-level-modeling`, `slo-error-budgets`, `tdd`, `prr`. |
| **Culture & Buy-In** | [culture-and-buy-in.md](./references/culture-and-buy-in.md) | `~1,139 tok` | Generative culture, stakeholder framing, psychological safety. |
| **Archetypes & Obstacles** | [sre-archetypes-and-adoption-obstacles.md](./references/sre-archetypes-and-adoption-obstacles.md) | `~1,609 tok` | 4 SRE Archetypes, Firefighter self-deprecation, 7 Obstacles. |
| **Ownership & Iteration** | [ownership-and-iteration.md](./references/ownership-and-iteration.md) | `~523 tok` | Ownership Trio (K/M/R), start-small scope, revisit cadence. |
| **Simplicity & Toil** | [simplicity-and-toil.md](./references/simplicity-and-toil.md) | `~709 tok` | 5 toil traits, `<50%` ceiling, SLO-driven automation. |
| **Incidents & Playbooks** | [incidents-and-playbooks.md](./references/incidents-and-playbooks.md) | `~778 tok` | MTTF/MTTR (`~3×` via playbooks), command, postmortems. |
| **Docs & Training** | [documentation-and-training.md](./references/documentation-and-training.md) | `~1,027 tok` | 5 singular-purpose doc types, doc owners, checklists, shadowing. |
| **Anti-Pattern Rubric** | [rubric.md](./references/rubric.md) | `~849 tok` | Auditing SRE health for blockers and pragmatic next steps. |

## Workflow: Rolling Out SLOs & Fixing Operational Maturity

1. **Diagnose Ownership, Safety & 7 Adoption Obstacles:** Audit K/M/R ownership, blame culture, and which of the **7 Adoption Obstacles** stalls rollout: **(1) Senior unlearning baggage** (rebranded vanity metrics), **(2) Jargon/math fear** (use concrete counts), **(3) Poor vendor tooling**, **(4) Premature tool-first rollout** (buy-in before APM), **(5) Weaponized history**, **(6) Unrealistic `10×/9` expectations**, **(7) SRE-title stigma** (*every service has a service level — no "SRE" title needed*).
2. **Start Small & Frame by Stakeholder:** Skip org-wide mandates — pick one motivated team + one service (`service-level-modeling` + `slo-error-budgets`), win early, and frame value by audience: **Engineers** (fewer noisy pages, sleep on-call), **Product** (predictable velocity, objective feature vs. reliability trade-offs), **Leadership** (quantified risk).
3. **Right-Size SRE Archetype & Cap Toil `< 50%`:** Stop central SRE from absorbing product pages/tickets — return on-call + mandate to builders, track `% resolved without central SRE`, automate high-impact toil, and defer non-budget-threatening work. *(Deep dive: [sre-archetypes-and-adoption-obstacles.md](./references/sre-archetypes-and-adoption-obstacles.md))*
4. **Close Incident, Playbook & Docs Loops:** Enforce blameless postmortems, **1 playbook per paging alert**, 5 singular-purpose doc types (Reference, Design, Tutorials, Conceptual, Landing) with explicit owners, and responder onboarding via checklists, shadowing, and senior-reviewed playbook updates. *(Deep dive: [rubric.md](./references/rubric.md))*

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
