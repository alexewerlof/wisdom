---
name: ephemeral-taskforce
description: >-
  Dismantle stagnant Technical Committees and Architecture Boards (7-stage TCLC)
  and run time-boxed Ephemeral Taskforces (ETFs). Use when auditing a standing
  committee, running a cross-team migration or catalog rollout, drafting an ETF
  charter, securing home-team capacity, or preventing scope creep and knowledge
  evaporation.
---

# Ephemeral Taskforce (ETF) & Anti-Committee Playbook

## Core Philosophy

- **Committees feed on the problems they claim to solve.** Permanent Architecture Boards/Tech Councils burn senior hours (`N × rate × cadence`), become gatekeeping echo chambers, and emit unread manifestos. **Never** fix a decayed committee by creating a second permanent committee.
- **Scope Decision Tree:**
  - *1 person or 1 team?* → Assign directly (**no ETF**).
  - *Cross-team + finite end-state* (OpenTelemetry, migration, compliance, Backstage catalog, SLO rollout)? → **Time-boxed ETF**.
  - *Cross-team + permanent ongoing ownership?* → **No zombie ETF**; reorg (`org-topology-design`) or product platform team (`platform-strategy`).
- **7-Stage Technical Committee Lifecycle (TCLC) Decay:**
  1. **Inception** (seniors unite, *no exit criteria*) → 2. **Cadence** (permanent calendar slot) → 3. **Delivery** (goal ends/stalls; *healthy groups disband here*) → 4. **Inertia** (cost > value; *"What's on the agenda?"*) → 5. **Expansion** (scope widens, vague manifestos) → 6. **Dominance & Backlash** (self-appointed parliament; devs route around it) → 7. **Collapse** (killed, manifesto zombie, builders quit leaving FOMO stragglers, or casual demo).
- **ETF Charter Essentials (1–2 Pages):**
  - **Clear Scope & Measurable DoD:** Verifiable shipped deliverables + explicit **Out of Scope** + formal **Sponsor** change-control gate.
  - **Strict Time-Box & Kickoff:** Fixed disband date + monthly DoD gate + **Week 1–2 Kickoff** producing milestones, owners, dependencies, and working agreements.
  - **Preserved Ownership Trio (2–6 Builders):** Accountable **Executive Sponsor** (owns post-disband adoption metrics) + Staff/Principal/TPM lead + interviewed hands-on SMEs with real home-team **Knowledge, Mandate, Responsibility** + embedded **Permanent Receiver Team** member(s).
  - **Explicit Home-Team Capacity Allocation:** Non-negotiable `%` time (e.g., 50%) signed by line managers, deducted from home-team sprint capacity, and tied to **performance objectives** (zero side-of-desk overtime).
  - **Pilot, Disband & Adoption Handoff:** Co-design with a **guinea-pig pilot team**; write docs/runbooks from Day 1; schedule shadowing/handover; **delete recurring invites** at DoD and celebrate closure.
- **Top Pitfalls → Defenses:** *Advisory-only staffing* → interview for hands-on mandate; *Home-team sabotage & burnout* → signed `%` capacity + perf tie-in + recovery buffers (>2 mo); *Analysis paralysis* → Wk 1–2 execution plan; *Scope creep* → Out-of-Scope + Sponsor gate; *Knowledge evaporation / zero adoption* → embedded Receiver Team + Day-1 docs + pilot + Sponsor metrics; *Delayed disbandment* → hard DoD + delete invites.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Leadership Ecosystem** | [leadership-ecosystem.md](./references/leadership-ecosystem.md) | ~649 tok | Companion strategy/org routing. |
| **T-POP Model** | [t-pop-model.md](./references/t-pop-model.md) | ~983 tok | Cross-org friction & adoption. |
| **Ownership Trio** | [ownership-trio-summary.md](./references/ownership-trio-summary.md) | ~573 tok | Consolidating K/M/R. |
| **Committee vs. ETF** | [committee-vs-taskforce.md](./references/committee-vs-taskforce.md) | ~915 tok | TCLC table, TC vs ETF, scope tree. |
| **Charter & 8 Pitfalls** | [charter-and-pitfalls.md](./references/charter-and-pitfalls.md) | ~1,181 tok | Markdown Charter template & 8 pitfalls. |
| **Audit Rubric** | [rubric.md](./references/rubric.md) | ~660 tok | Blocker check before exit/kickoff. |

## Workflow

1. **Audit & Exit a Committee:** Place on the **7-Stage TCLC**, compare meeting burn vs. shipped outcomes, and pick one exit: **dismantle** (move choices to async **`decision-record`** + **`tech-radar`**), **convert to optional Tech Demo/CoP**, or **spin off a time-boxed ETF** only for a bounded delivery *(Deep dive: [committee-vs-taskforce.md](./references/committee-vs-taskforce.md))*.
2. **Charter & Stress-Test an ETF:** Confirm cross-team + finite scope, draft the 1–2 page Charter with all 5 essentials, and verify pitfall defenses *(Template: [charter-and-pitfalls.md](./references/charter-and-pitfalls.md))*.
3. **Verdict & Handoffs:** Close with verdict (`SHARP ETF` | `ZOMBIE COMMITTEE` | `BLOCKED`) and handoffs (`tech-strategy`, `decision-record`, `org-topology-design`, `platform-strategy`).

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
