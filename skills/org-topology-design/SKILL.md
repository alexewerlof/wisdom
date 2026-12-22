---
name: org-topology-design
description: >-
  Design org topology using Consumer Journeys (Kebab vs. Cake), Vertical
  Organizational Distance (VOD, HOD, DTT), team sizing, and org bloat audits.
  Use when fixing functional silos, central QA/Ops/UX band-aid teams,
  reporting-layer distortion, overgrown specialist teams, or reorg J-curve
  risks.
---

# Organizational Topology & Information Flow Design

Shape engineering orgs so reliable systems emerge naturally — aligning teams to **Consumer Journeys (Kebab vs. Cake)**, minimizing **VOD / HOD / MAX DTT** distortion, right-sizing teams, and guiding reorgs through the J-curve.

## Core Philosophy

- **Org shape drives reliability (macro-optimization).** *Software architecture is a graph; the org chart is a tree.* Companies ship their org structure; team handovers hurt reliability more than service dependencies. Watch **8 macro-health vitals** as topology alarms: velocity, TBF, Lead Time (LT), CFR, TTR (owner hunting), blast radius, manual-vs-auto detection, and false pages.
- **Kebab vs. Cake is an explicit trade-off:**
  - **Kebab (functional/capability silos — iOS, Web, Backend, Data):** Specializes inward, but consumer journeys pierce >3 teams like a skewer, causing delays, blame, and fake work. Breeds 4 band-aid central teams: **Keb-UX** (detached UI), **QA-bab** (black-box gate), **KebOps** (central ops entrenching *Teenager/Baby Parent*), and **Kebab PM** (waterfall backlog chasing).
  - **Cake (consumer-journey cross-functional slices):** Owns end-to-end journeys outward. Cap cognitive load with **≤2–3 internal abstraction layers** (never 4+), tooling, generalists, and clean NFR seams (isolate Auth/Payments compliance from fast UI). Put top engineers on key consumer teams and shared foundations.
- **VOD / HOD / MAX DTT hierarchy distortion:**
  - **VOD** = vertical people between two roles; **MAX DTT** = leaf builder distance to top exec; **HOD** = horizontal hops across silos.
  - **80% Glass Model:** each reporting layer filters ~20% of signal (`0.8^n` retention; <25% survives 6–7 layers) via **Delay, Distortion, and Reduction** up and down. *Most "politics" is reasonable conversations in rooms you weren't in.*
  - **4 Non-Reorg VOD Mitigations:** tiered async **`decision-record`**s, **Skip-Levels** (5–10% time), **Weekly Async Report-Downs**, and **Stay-Interviews** (`focus-and-async-communication`).
- **Team sizing (~5–9) & generalist transition (>10–12 specialists):**
  - Overgrown teams (14–22 specialists) get boring standups and side-favors from specialty silos and missing shared goals. Reject halfway fixes (async Slack standups, FE/BE layer splits, ad-hoc taskforces leaving orphan code).
  - Split along **sub-journeys into ~5–9 cross-functional teams** using **generalists + mob programming** — explicitly planning for **high-utilization burnout** (WIP caps, vacation, learning slack, specialist attrition) and **shallower tech depth** (focused upskilling + SME coaching).
- **Reorg J-curve & org bloat:**
  - Productivity always dips first. Name what gets *easier* vs. *harder*, enforce **transition WIP guardrails**, commit to riding out the J-curve, and cut **"work around the work"** bloat (coordinators, ceremonial titles, resume-driven fake products).

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Org Ecosystem** | [references/org-ecosystem.md](./references/org-ecosystem.md) | ~854 tok | Routing across Pillar 5 skills and `focus-and-async-communication`. |
| **Ownership Trio** | [references/ownership-trio.md](./references/ownership-trio.md) | ~624 tok | Checking whether team boundaries preserve or shatter K/M/R. |
| **Kebab vs. Cake** | [references/kebab-vs-cake.md](./references/kebab-vs-cake.md) | ~1,287 tok | Deepening journey mapping, band-aid teams, and hybrid Cake layers. |
| **VOD, Sizing & Bloat** | [references/vod-and-team-sizing.md](./references/vod-and-team-sizing.md) | ~1,069 tok | Deepening 80% Glass loss, non-reorg VOD fixes, and generalist transitions. |
| **Topology Rubric** | [references/rubric.md](./references/rubric.md) | ~715 tok | Pre-announcement blocker/warning check for an org chart or reorg. |

## Workflow: Diagnosing & Redesigning Org Topology

Gather primary Consumer Journeys, team layout, incident vitals, reporting depth, and central support teams; tag missing facts `[DATA NEEDED]`.

1. **Audit Kebab vs. Cake:** Count journey handovers (flag >3), inspect the 8 vitals, call out central band-aid teams, and propose a hybrid **Cake** shape (≤2–3 layers, NFR seams). *(Deep dive: [kebab-vs-cake.md](./references/kebab-vs-cake.md))*
2. **Quantify Hierarchy Loss:** Compute `0.8^n` retention across MAX DTT/VOD/HOD and pair delayering with the 4 non-reorg VOD mitigations. *(Deep dive: [vod-and-team-sizing.md](./references/vod-and-team-sizing.md))*
3. **Right-Size Teams & Cut Bloat:** Split >10–12 specialist teams by sub-journey into ~5–9 generalist teams with burnout/depth guardrails; prune ceremonial bloat.
4. **Plan J-Curve & Verdict:** Issue a verdict (`CONSUMER-ALIGNED & LEAN` | `STRUCTURAL SILO RISK — BLOCKED` | `NEEDS LAYER / VOD TUNING`), state trade-offs and WIP guardrails, and hand off to `ownership-audit` or `platform-strategy`. *(Checklist: [rubric.md](./references/rubric.md))*

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
