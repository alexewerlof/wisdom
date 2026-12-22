---
name: anti-cargo-cult-transformation
description: >-
  Detect Cargo Culting via VSI (Value Dominance, Shallow Understanding,
  Imitation) and diagnose Point A to Point D digital transformation traps. Use
  when auditing copied Big-Tech best practices, shallow imitation, frameworks
  (SAFe, Spotify Model, Kubernetes, OKRs, DORA), consultancy rollouts, or
  transformation hiring sprees.
---

# Anti-Cargo-Cult & Transformation Readiness Playbook

Detect superficial Big-Tech rituals and failing "Digital Transformations" — replacing cargo cults with **Fit Practices** and verifiable Point A → B steps.

## Core Philosophy

- **Fit Practices Over "Best Practices":** Spotify Model, Google SRE, OKRs, DORA, Kubernetes, and SAFe worked under specific margins, talent bars, and eras; copying *WHAT* without *WHY/HOW* breeds cargo cults. Use **FAB** (`Fact` / `[UNVERIFIED ASSUMPTION]` / `Belief`), seek opposing views (**Perspective** over **Perception**), and avoid **infocrastination**.
- **VSI Cargo Cult Triad:**
  1. **Value Dominance:** Authority bias / Big-Tech halo (*"At Google/Spotify we did…"*), consultancy decks, or book-as-bible reverence replacing diagnosis. *Fix:* Ban name-dropping; name what they traded away and where you are stronger.
  2. **Shallow Understanding:** Copying **WHAT** while skipping **WHY/HOW**, prerequisites, and hidden costs (K8s ops toil, SAFe waterfall drag, OKR gaming, golden hammers). *Fix:* Expose local causality and contradictions (e.g., autonomous Spotify Squads clashing with rigid SAFe).
  3. **Imitation:** Prepackaged ceremonies and big-bang mandates creating **fake alignment** while suppressing dissent. *Fix:* Protect truth-tellers; prove ideas via one small pilot.
- **Point A → Point D Trap:** Throwing money, consultancies, frameworks, Agile Coaches, or Point-C hires at a **Point D** end-state while **skipping Point B** (root-cause diagnosis & friction removal) and **Point C** (org maturity, CI/CD, autonomy, trust). *Furnishing a house ≠ building one:* Point-C stars hit Point-A friction and quit; insiders feel patronized. **Transformation is a friction problem, not an IQ problem** — audit internal root causes first: broken ownership, silos, "IT" cost-center framing, gatekeeping, ceremonial vetoes, fake deadlines, blocked insiders, and leaders not modeling change.
- **Strip-vs-Keep:** **Strip** ritual theater, name-dropped frameworks, simultaneous mandates, premature K8s/coach armies, and rosy recruiting pitches; **Keep** adapted principles (clear ownership, fast feedback loops, empirical delivery metrics, small reversible pilots).

---

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Strategy Ecosystem** | [strategy-ecosystem.md](./references/strategy-ecosystem.md) | ~918 tok | Routing across Pillar 4, `ownership-audit`, `org-topology-design`. |
| **FAB & Trade-Offs** | [fab-and-tradeoffs.md](./references/fab-and-tradeoffs.md) | ~703 tok | FAB tags, Perspective vs Perception, truth-tellers. |
| **VSI Cargo Cult Audit** | [vsi-cargo-cult-audit.md](./references/vsi-cargo-cult-audit.md) | ~890 tok | VSI red flags, common cults, book-as-bible checks. |
| **Point A → D Traps** | [point-a-to-d-transformations.md](./references/point-a-to-d-transformations.md) | ~931 tok | 11 internal root causes, A→B vs C→D, honest hiring. |
| **Audit Rubric** | [rubric.md](./references/rubric.md) | ~733 tok | Blocker/warning checklist for Fit-Practice verdicts. |

---

## Workflow 1: Auditing a Proposed "Best Practice" or Framework

1. **Verdict & VSI Audit:** Lead with `GENUINE FIT PRACTICE` | `CARGO CULT ALERT — BLOCKED` | `REQUIRES SMALL PILOT`, then score **Value Dominance**, **Shallow Understanding**, and **Imitation**. *(Deep dive: [vsi-cargo-cult-audit.md](./references/vsi-cargo-cult-audit.md))*
2. **Strip-vs-Keep:** List rituals/hype to **Strip** vs. local Fit-Practice principles to **Keep**.

## Workflow 2: Point A → D Diagnosis & Point A → B Next Steps

1. **Expose the Point A → D Skip:** Pinpoint where budget, frameworks, coaches, or Point-C hires bypass Point B diagnosis and Point C maturity. *(Deep dive: [point-a-to-d-transformations.md](./references/point-a-to-d-transformations.md))*
2. **Concrete Point A → Point B Verifiable Steps:**
   - **Diagnose inside:** Isolate top 1–2 bottlenecks with insiders & truth-tellers (`[DATA NEEDED]` for missing baselines).
   - **Remove 1–2 systemic blockers** (ownership, gatekeeping, CI/CD toil) *before* hiring sprees or re-platforming.
   - **Pilot one slice:** Run one time-boxed pilot in one willing team tracking Lead Time, CFR, and deploy frequency (`poc` / `decision-record`).
   - **Model & hire honestly:** Leaders model change; recruit with unfiltered Point-A honesty. *(Checklist: [rubric.md](./references/rubric.md))* Hand off to `tech-strategy`, `ownership-audit`, `org-topology-design`, or `staff-onboarding`.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
