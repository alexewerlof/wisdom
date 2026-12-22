---
name: ownership-audit
description: >-
  Diagnose Broken Ownership using the Ownership Trio (Knowledge, Mandate,
  Responsibility), 6 Archetypes, and Responsibility vs. Control. Use when
  fixing blame games, delegated on-call, managers overriding without context,
  metrics outside team control, single-consumer dependencies, or Role-to-Title
  walls (QA, Release Manager, Ops).
---

# Ownership Audit (Trio, 6 Archetypes & Control Alignment)

Map who holds **Knowledge (K)**, **Mandate (M)**, and **Responsibility (R)** across a service or value stream, name exact broken-ownership archetypes, and prescribe structural fixes instead of process band-aids.

## Core Philosophy

- **Ownership is binary — partial ownership is broken ownership.** *You build it, you OWN it.* **R requires M** (no fair accountability without control), **M requires K** (authority without context misfires), and **K requires R** (on-call pain drives learning). Separate **Responsibility** (keeping the service healthy) from **Accountability** (business/contractual consequence).
- **The 6 Archetypes of Broken Ownership** *(always hunt for mirror pairs)*:
  1. **Monkey with a Gun** (`M` only — dictates without K or R)
  2. **Foot Soldier** (`K+R` — builds & on-call, no M)
  3. **Baby Parent** (`R` only — cleans up ops/incidents without K or M)
  4. **Teenager** (`M+K` — ships code over the wall without R/on-call)
  5. **Coma** (`K` only — sidelined expert with no M or R)
  6. **The Gambler** (`M+R` — isolated ops/exec guessing without K)
  - **Mirror pairs:** *Monkey with a Gun ↔ Foot Soldier*, *Teenager ↔ Baby Parent*, *The Gambler ↔ Coma*. Never patch broken pairs with a CAB, ticket queue, or central QA gate — restore the full `K+M+R` triad.
- **Align Responsibility to Control (both ways):**
  - *Never own uncontrolled variables:* strip external noise (mobile networks, pricing, upstream APIs) from SLIs/KPIs, then split shared internal budgets transparently (baseline-weighted, proportional, or architecture-informed — never political loudness).
  - *Eliminate single-consumer bottlenecks:* if Service X in Team B serves **only** Team A, close the cross-team crack via **Move ownership**, **Rebuild**, or **Merge into Team A** *(often highest ROI)*.
- **Collapse Role-to-Title fragmentation:** Slicing outcome-owning Roles (Engineer, PM) into narrow output Titles (`QA`, `Release Manager`, `DevOps`, `PO`, `Architect`, `Ops`) creates handover walls and fake work. Test every narrow title: *Does it fill 40 productive hours/week without gatekeeping or handoffs?*
- **Balance full autonomy with 3 safeguards:** strategic alignment (`tech-strategy`, `decision-record`), objective SLOs (`service-level-modeling`, `slo-error-budgets`), and cognitive-load support (`platform-strategy`, `sre-practices`).

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Org Ecosystem** | [references/org-ecosystem.md](./references/org-ecosystem.md) | ~854 tok | Routing across Pillar 5 org skills and Pillar 2 SRE skills. |
| **Ownership Trio** | [references/ownership-trio.md](./references/ownership-trio.md) | ~624 tok | Deepening K/M/R rules, Responsibility vs. Accountability, or 3 autonomy safeguards. |
| **6 Broken Archetypes** | [references/six-broken-ownership-archetypes.md](./references/six-broken-ownership-archetypes.md) | ~911 tok | Full symptom-to-fix table for all 6 archetypes and mirror pairs. |
| **Control & Role Splits** | [references/responsibility-control-and-roles.md](./references/responsibility-control-and-roles.md) | ~946 tok | Worked latency-budget split, Move/Rebuild/Merge matrix, and Role-to-Title fixes. |
| **Audit Rubric** | [references/rubric.md](./references/rubric.md) | ~654 tok | Blocker/warning checklist for formal charters or operating-model reviews. |

## Workflow: Auditing & Repairing Broken Ownership

Gather who builds the service, approves changes, carries the pager, and owns target KPIs/SLOs; tag missing facts `[DATA NEEDED]`.

1. **Map the K / M / R Matrix:** List each actor/team (Dev, EM/Exec, Platform, Ops/SRE, QA, Architect, Security) and mark **K**, **M**, and **R** across build, deploy, architecture, and on-call. *(Deep dive: [ownership-trio.md](./references/ownership-trio.md))*
2. **Name Exact Archetypes & Mirror Pairs:** Classify every incomplete triad using the **6 exact archetype names** above, link mirror pairs, and flag **Role-to-Title** gatekeepers. *(Deep dive: [six-broken-ownership-archetypes.md](./references/six-broken-ownership-archetypes.md))*
3. **Audit Control & Single-Consumer Dependencies:** Isolate uncontrolled variables on blamed metrics, split shared internal budgets transparently, and pick **Move / Rebuild / Merge** for single-consumer upstream APIs. *(Deep dive: [responsibility-control-and-roles.md](./references/responsibility-control-and-roles.md))*
4. **Deliver the Repair Plan:** State a verdict (`TRUE OWNERSHIP` | `BROKEN OWNERSHIP — BLOCKED` | `BOUNDARY MISALIGNED`), concrete K/M/R transfers (retiring gatekeepers, putting builders on-call, delegating mandate via `decision-record`), and the 3 autonomy safeguards. *(Checklist: [rubric.md](./references/rubric.md))*

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
