---
name: staff-plus-role-design
description: >-
  Design, audit, hire, and promote Staff+, Senior Staff, Principal, EM, and TPM
  roles. Use when deciding if you need Staff+ or Technical Program Managers,
  clarifying Staff vs EM vs TPM boundaries, diagnosing Non-Technical EMs, Ivory
  Tower Architects, or Staff Archetype title traps, or building interview loops
  and promotion criteria.
---

# Staff+, Principal, EM & TPM Role Design

## Core Philosophy

- **Staff+ is a new job, not "more Senior."** Primary leverage shifts cumulatively: **Senior** (hard craft, 1 team) → **Staff** (soft skills, cross-team multiplier, 1–3 yr horizon) → **Senior Staff** (scales beyond 1:1s via writing, deep-dives, taskforces) → **Principal** (business acumen linking code, NFRs, and ROI to P&L). Decouple pay (`Senior 1/2/3`) from leadership titles.
- **T-POP Boundaries (Tech · Product · Organization/Operations · People):** Tech is home turf, never isolated from Product (profit/customer outcomes), Org/Operations (ways of working), and People (dotted-line trust).
  - **EM:** Accountable for *both* people (1:1s, hiring, comp, growth) *and* team tech health; **must stay technically literate** (architecture, CI/CD, PRs/TDDs, pushing back on unrealistic exec timelines).
  - **Staff+:** Cross-team tech ownership, zero direct reports, hands-on code + on-call. Single-team Staff is overkill unless temporary (onboarding, new EM on legacy tech, acute debt rescue).
  - **TPM:** Cross-functional program nervous system (schedules, risks, dependency graphs, zero decision mandate). Hire *only* on opportunity cost — never as a Jira groomer.
- **Non-Technical EM / Staff-as-Surrogate ("techno-king"):** Never hire Staff+ to cover a non-technical EM. Splitting EM Mandate from Staff Knowledge breaks the **Ownership Trio (Knowledge · Mandate · Responsibility)**, creating **The Gambler** manager + unaccountable **techno-king** translator. Fix admin bloat with admin/tooling help; fix non-technical EMs via upskilling or technical hiring bars.
- **Ivory Tower Architect (ITA):** *Monkey with a Gun* — gatekeeping Mandate without hands-on code Knowledge or on-call Responsibility (diagrams divorced from prod, zero on-call, committees, preening, 3rd-person *"engineers"*, devs routing around them).
- **Will Larson's 4 Staff Archetypes are lenses, NEVER job titles:**
  - *Architect* → ITA gatekeeper → stay hands-on/on-call; use `decision-record` & paved roads.
  - *Tech Lead (1 team)* → duplicates technical EM → time-box with multi-team exit ramp.
  - *Solver (solo coder)* → title inflation without soft skills → decouple pay (`Senior 1/2/3`).
  - *Right Hand (borrowed rank)* → loses peer truth → embrace zero mandate + follow-me leadership.
- **Broad Roles > Narrow Titles (`Output → Outcome → Impact`):** Slicing one role into narrow titles (`Architect`, `QA`, `Release Manager`, `PO`) fractures ownership.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Leadership Ecosystem** | [leadership-ecosystem.md](./references/leadership-ecosystem.md) | ~649 tok | Cross-skill Pillar 3 routing. |
| **T-POP Model** | [t-pop-model.md](./references/t-pop-model.md) | ~983 tok | Broken T-POP blind spots. |
| **Ownership Trio** | [ownership-trio-summary.md](./references/ownership-trio-summary.md) | ~573 tok | 6 broken ownership archetypes. |
| **Role Boundaries** | [role-boundaries-and-progression.md](./references/role-boundaries-and-progression.md) | ~1,703 tok | Staff/EM/TPM tables, 5 Principal pillars. |
| **Anti-Patterns** | [anti-patterns-and-diagnostics.md](./references/anti-patterns-and-diagnostics.md) | ~1,699 tok | 9-pt EM literacy test, 14 ITA symptoms. |
| **Hiring & Promotion** | [hiring-and-promotion.md](./references/hiring-and-promotion.md) | ~1,014 tok | JDs, Stimulus×Response, Role Model test. |
| **Audit Rubric** | [rubric.md](./references/rubric.md) | ~695 tok | Final blocker check on charters/ladders. |

## Workflow

1. **Audit Need & Anti-Patterns:** Challenge the root cause first:
   - Admin-overloaded EM → admin/tooling help; Non-Technical EM → flag literacy blocker before hiring Staff+.
   - Silo glue work → fix shape (`org-topology-design`) or ownership (`ownership-audit`); solo pay ceiling → `Senior 1/2/3`.
   - List Ownership Trio splits, ITA/surrogate traps, and archetype title bugs in **tight bullets — never build huge multi-column diagnostic tables that starve remediation space** *(Deep dive: [anti-patterns-and-diagnostics.md](./references/anti-patterns-and-diagnostics.md))*.
2. **Prescribe Concrete Remediations:** Re-embed hands-on code/PoCs + on-call rotation; replace gatekeeping with async `decision-record`, paved roads, or time-boxed `ephemeral-taskforce` missions; restore EM technical bar; write crisp T-POP charters.
3. **Design Hiring & Promotion Bars:** Replace YoE with **Stimulus × Response**, unlearning, and full T-POP evidence. Weight code + architecture equally, drill deep into one real deploy pipeline or incident (catches ITAs), state EM tech rounds in the JD, and apply the **Role Model litmus test** *(Deep dive: [hiring-and-promotion.md](./references/hiring-and-promotion.md))*.
4. **Verdict & Handoffs:** Close with verdict (`SOUND & ACCOUNTABLE` | `BLOCKED` | `NEEDS SHARPENING`) and handoffs (`ownership-audit`, `ephemeral-taskforce`, `staff-onboarding`).

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
