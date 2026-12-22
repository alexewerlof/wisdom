---
name: rfc
description: >-
  Unpreferred fallback guide for generic Request for Comments (RFC) docs. Use
  when asked to write or review an RFC: redirect first to decision-record, poc,
  tdd, prd, six-pager, prr, or tech-radar whenever they fit, and use RFC only
  for open-ended feedback on org policies, company values, or career ladders.
---

# Request for Comments (RFC) *(Unpreferred Fallback)*

**RFC is intentionally the last-resort, unpreferred fallback.** Across organizations, "RFC" gets overloaded into sprawling linear docs that cram unrelated decisions together and get abandoned without clear closure. **Always run the Routing Gate first — never generate an RFC template when a sharper format applies.**

## Mandatory Routing Gate (Apply First!)

| If the user actually wants to... | Redirect to this skill instead |
| --- | --- |
| Weigh alternatives and record a significant trade-off decision | **`decision-record`** *(ADR / DR)* |
| Scope a time-boxed trial, benchmark, or spike for empirical data | **`poc`** |
| Define target architecture, APIs, data flow, failure modes, and SLOs | **`tdd`** |
| Define user problem, measurable product outcomes, requirements & non-goals | **`prd`** |
| Pitch a major new product or strategic bet from the customer backwards | **`six-pager`** *(PR/FAQ)* |
| Audit whether a service is operationally ready for production launch | **`prr`** |
| Introduce, promote, or sunset a technology across the organization | **`tech-radar`** + **`decision-record`** |

- **Sequencing Rule (when a request mixes multiple concerns):** Refuse to cram them into one overloaded RFC. Split them cleanly in dependency order: **`poc`** *(gather empirical benchmark/evidence)* → feeds **`decision-record`** *(weigh alternatives & commit to a choice)* → feeds **`tdd`** *(holistic service blueprint)* → **`prr`** *(production readiness)*.
- **Last-Resort Fallback Rule:** Proceed with a generic RFC **only** when soliciting broad, open-ended feedback that *none* of the 7 specialized formats cover — e.g., **company values, engineering principles, career ladders, or org-wide policies** where you explicitly want comment before choosing a direction.

## Core Philosophy (When an RFC *Is* Warranted)

- **Purpose dictates body sections, hygiene stays strict.** Do not force a rigid universal body, but require 5 non-negotiables: (1) **30-Second Feedback Card** stating *why* RFC is warranted over specialized formats, (2) named **Owner & Target Audience**, (3) **3–5 concrete Feedback Questions** upfront (never vague *"Thoughts?"*), (4) **Explicit Out of Scope** borders, and (5) a hard **Comment Due Date** + **Exit Criteria**.
- **Never leave an RFC in limbo.** Lifecycle is `DRAFT` → `OPEN FOR COMMENT` → `CONCLUDED` | `ABANDONED`. On the due date, publish a **Closing Summary** stating what changed from feedback and which concrete follow-up artifacts were spawned (updated policy, `decision-record`, `prd`, etc.).

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Document Ecosystem** | [document-ecosystem.md](./references/document-ecosystem.md) | `~881 tok` | Comparing all Pillar 1 formats to justify a redirect away from RFC. |
| **AI-Era Guidelines** | [ai-era-guidelines.md](./references/ai-era-guidelines.md) | `~722 tok` | Preventing bloated, aimless prose when working without a fixed template. |
| **RFC Scaffold** | [template.md](./references/template.md) | `~703 tok` | Drafting a genuinely warranted RFC (30s Feedback Card, Questions, Closing Summary). |
| **Process & Lifecycle** | [process.md](./references/process.md) | `~462 tok` | Running the time-boxed comment window and clean closure protocol. |
| **FAQ & Pitfalls** | [faq.md](./references/faq.md) | `~681 tok` | Explaining why RFCs go stale and rescuing or splitting an already-bloated RFC. |
| **Quality Rubric** | [rubric.md](./references/rubric.md) | `~484 tok` | Auditing an RFC to verify routing fit and sharp, answerable feedback questions. |

## Workflow: Handling an RFC Request

1. **Run the Mandatory Routing Gate first.**
   - If the request maps to one or more specialized formats, lead immediately with **`WRONG FORMAT (recommend <skill(s)>)`**, explain *why* an RFC will stall or blur accountability, split mixed items cleanly using the **PoC → DR → TDD** sequence, and **do not emit an RFC template**.
2. **If a genuine last-resort RFC is warranted, interview before drafting:**
   - What exact 3–5 **Feedback Questions** must reviewers answer?
   - Who is the Owner, target audience, and what is explicitly **Out of Scope**?
   - What is the hard **Comment Due Date** and exact **Exit Outcome** once comments close?
3. **Draft or audit tightly** *(Scaffold: [template.md](./references/template.md); audit rules: [rubric.md](./references/rubric.md))*:
   - Include only body sections that directly serve the listed Feedback Questions; cut vague corporate abstractions.
   - For audits, output verdict (`WRONG FORMAT` | `READY FOR COMMENT` | `NEEDS REVISION`), routing check, and concrete question/scope fixes.
4. **Close on the deadline** with a Closing Summary and concrete follow-up artifacts *(Lifecycle: [process.md](./references/process.md))*.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
