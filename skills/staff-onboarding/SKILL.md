---
name: staff-onboarding
description: >-
  100-day onboarding and self-onboarding guide for Staff+, Principal, and senior
  tech leaders using 3L (Look, Listen, Learn) and T-POP. Use when starting a new
  role or org cluster, planning 30/60/90-day discovery, crafting non-defensive
  Meet & Greet questions, or building a manager/buddy kit with Anchor Team and
  Access to the Room.
---

# Staff+ 100-Day Onboarding & Self-Onboarding

## Core Philosophy

- **Chesterton's Fence — Context & Rapport Before Rewrites:** Never pitch sweeping rewrites, org changes, or *"At my old job…"* fixes in Week 1. Understand historical constraints, trade-offs, and path dependence first — you get **one shot** at initial credibility. (Point C → Point A org? It's friction, not IQ — avoid "kid in a candy shop" scatter.)
- **3L (*Look, Listen, Learn*) + 100-Day Cadence:**
  - **Look** (real behavior vs. org chart), **Listen** (words vs. leaf-node reality), **Learn** (suspend judgment, unlearn baggage, reflect models back).
  - **Month 1 (Days 1–30 — Pure 3L & T-POP):** Declare 3L mode explicitly (*"learning before proposing"*); run F2F/VC Meet & Greets; map systems & informal networks; ship 2–3 Anchor Team tasks; **zero rewrite pitches**.
  - **Month 2 (Days 31–60 — Hypothesis & Pilot):** Play mental model back (*"What am I missing?"*); pick **1–2** high-leverage bets; define metrics; run a small reversible pilot/`poc`; halve weekly **Meeting/Focus Ratio**.
  - **Month 3+ (Days 61–100 — Scale & Write):** Draft a concise `tech-strategy` for multi-week bets; scale via follow-me leadership; keep leaf-node chats open alongside lagging metrics.
- **T-POP Discovery (Tech · People · Operations/Org · Product):** Start from the edge that got you hired (usually **Tech**), then map **People** (org chart + informal influence), **Operations/Org** (ways of working, rituals, path dependence), and **Product** (customer value, profit).
- **Onboarding Mechanics:**
  - **Buddy (NEVER the reporting manager):** Same/higher IC rank, positive, connected, 1–2 mo bandwidth; 2h Day 1 → daily Wk 1 → weekly taper. Check-in: **Feeling / Needs / World Model**.
  - **Anchor Team (With Exit Ramp):** 1 team matching ≥1 known T-POP edge + 2–3 digging tasks. **No Day-1 toxic wasteland dumping**; write explicit Day 30/60 checkpoints to expand cross-team.
  - **Meet & Greet:** Manager gives 4-column list (`Name | Title | Topic | Location/TZ`); **new hire books meetings** (F2F/VC first).
  - **Access to the Room (Manager K/M/R):** Sacrosanct 1:1s, candid win/failure stories, clear vision, and immediate invites to tech, product, and "non-technical" business forums.
- **Curiosity-Driven Discovery Questions:**
  - **5 Core Starters:** *What works well? What's frustrating? How can I help? How does this tie to business goals? Who are your stakeholders?*
  - **Rewrite Judgmental → Collaborative, Curious, Forward-Looking ("We"):**
    - ❌ *"Why is CI/architecture messy?"* → ✅ *"What trade-offs shaped this, what works well, and where does shipping hurt most?"*
    - ❌ *"When are you rewriting legacy code?"* → ✅ *"Which parts aged well, and where would targeted modernization unlock most value?"*
    - ❌ *"Why aren't we using [X]?"* → ✅ *"How do we evaluate new tools while balancing innovation and stability?"*
    - ❌ *"Who has the real power?"* → ✅ *"Beyond the org chart, how do technical ideas build traction across teams?"*

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Leadership Ecosystem** | [leadership-ecosystem.md](./references/leadership-ecosystem.md) | ~649 tok | Routing to Pillar 3/4 skills. |
| **T-POP Model** | [t-pop-model.md](./references/t-pop-model.md) | ~983 tok | Broken T-POP blind spots. |
| **Ownership Trio** | [ownership-trio-summary.md](./references/ownership-trio-summary.md) | ~573 tok | Manager K/M/R duties. |
| **3L & 100-Day Plan** | [3l-and-100-day-plan.md](./references/3l-and-100-day-plan.md) | ~1,057 tok | Month 1–3 plan & Point C → A. |
| **Manager & Buddy Kit** | [manager-and-buddy-playbook.md](./references/manager-and-buddy-playbook.md) | ~1,114 tok | 7 pillars, buddy, focus ratio. |
| **Discovery Questions** | [self-onboarding-questions.md](./references/self-onboarding-questions.md) | ~1,498 tok | 9 rules & 20 `❌ → ✅` rewrites. |
| **Audit Rubric** | [rubric.md](./references/rubric.md) | ~644 tok | Blocker check on plans/kits. |

## Workflow

1. **Self-Onboarding (Block Week-1 Rewrites):** Push back on premature proposals via Chesterton's Fence + 3L; turn critiques into Month-2 hypotheses; build the 30/60/90-day T-POP plan + `❌ → ✅` curiosity rewrites *(Deep dive: [3l-and-100-day-plan.md](./references/3l-and-100-day-plan.md), [self-onboarding-questions.md](./references/self-onboarding-questions.md))*.
2. **Manager & Buddy Kit:** Deliver all 4 pieces (non-manager Buddy, hire-booked 4-column Meet & Greet, Anchor Team + Day 30/60 exit ramp, Manager K/M/R + Access to the Room) *(Deep dive: [manager-and-buddy-playbook.md](./references/manager-and-buddy-playbook.md))*.
3. **Verdict & Handoff:** State verdict (`READY FOR DAY 1` | `BLOCKED` | `NEEDS REBALANCING`) and hand off Month 2+ ambiguity to **`reaching-clarity-and-influence`** and bets to **`tech-strategy`** / **`poc`**.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
