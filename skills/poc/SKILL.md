---
name: poc
description: >-
  Proof of Concept (PoC) scoping and review across engineering, product,
  marketing, and business pilots. Use when a decision lacks empirical data or
  benchmarks, when scoping a time-boxed spike or trial with falsifiable
  hypotheses, out-of-scope borders, and success criteria, or auditing a PoC to
  block prod leakage and enforce teardown.
---

# Proof of Concept (PoC)

A **Proof of Concept (PoC)** scopes a **time-boxed, controlled experiment** to gather empirical evidence, test a falsifiable hypothesis, and unblock a real decision across engineering, product, marketing, or business pilots.

## Core Philosophy

### 5 Non-Negotiable PoC Gates

Every PoC draft or audit must enforce these **5 hard gates** before work begins:

1. **Strict Time-Box Deadline:** Require explicit start and hard stop dates (`YYYY-MM-DD` to `YYYY-MM-DD`). Reject open-ended *"until we're happy"* timelines.
2. **Falsifiable Quantitative Hypothesis & Pass/Fail Criteria:** State a concrete claim (`If X, we expect metric Y, which unblocks decision Z`) plus **both** quantitative *Success (Proved)* and *Falsification (Disproved)* thresholds. Reject vague goals like *"see if it feels better"* or *"explore X"*.
3. **Explicit Out-of-Scope Borders:** Name adjacent concerns deliberately excluded and deferred to PoC 2 or full implementation so scope creep never turns a 1-week spike into a miniature product build.
4. **Named Teardown Owner & Safe Disposal Plan (Zero Prod Leakage):** Run technical spikes in QA/sandbox (or product pilots in a bounded, reversible cohort with zero PII/production risk) and assign a named **Kill / Teardown Owner** to delete throwaway clusters, flags, and accounts on the stop date. **Never ship or keep a PoC cluster straight into production** — graduating requires separate `decision-record`, `tdd`, and `prr` approval.
5. **Flag Missing Baselines (`[DATA NEEDED]`):** Never invent current latency, throughput, cost, or conversion baselines; mark missing numbers and cross-team prerequisites `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` upfront.

- **Lifecycle & anatomy:** `DRAFT` → `ACTIVE` → `COMPLETED` | `CANCELLED`. Organize around a **30-Second Experiment Card** (hypothesis, decision unblocked, time-box, safe environment/cohort, Teardown Owner) + **Who / What / How / When** + a concrete **Test Matrix** (scenario, setup, expected vs. observed result) and **Prerequisites table**.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Document Ecosystem** | [document-ecosystem.md](./references/document-ecosystem.md) | `~881 tok` | Checking whether the user needs a `poc` or a `decision-record`, `tdd`, `prd`, or `six-pager`. |
| **AI-Era Guidelines** | [ai-era-guidelines.md](./references/ai-era-guidelines.md) | `~722 tok` | Enforcing sparring-partner mode, scanability, and anti-slop rules. |
| **PoC Template** | [template.md](./references/template.md) | `~1,219 tok` | Generating a full `Who / What / How / When` PoC document with Test Matrix and Prerequisites tables. |
| **Process & Lifecycle** | [process.md](./references/process.md) | `~655 tok` | Running `DRAFT` → `ACTIVE` → `COMPLETED` \| `CANCELLED` and feeding findings back to parent docs. |
| **FAQ & Pitfalls** | [faq.md](./references/faq.md) | `~827 tok` | Handling PoC-to-production pressure, confirmation bias, splitting large spikes, and calendar bottlenecks. |
| **Quality Rubric** | [rubric.md](./references/rubric.md) | `~513 tok` | Running a detailed audit of a PoC plan before moving to `ACTIVE`. |

## Workflow: Scoping or Auditing a PoC

1. **Verify format fit.** If enough empirical data already exists to decide, skip the PoC and route straight to `decision-record` *(Ecosystem map: [document-ecosystem.md](./references/document-ecosystem.md))*.
2. **Interrogate the 5 PoC gates.** For any draft or prompt, extract or challenge:
   - What parent decision (`DR-XXX`, `PRD`, `Six-Pager`) is actually blocked?
   - What **falsifiable quantitative hypothesis** and pass/fail metrics replace subjective judgment?
   - What current **baselines** are missing (`[DATA NEEDED]`)?
   - What is explicitly **Out of Scope**?
   - What safe non-prod environment/cohort, hard **time-box deadline**, and named **Teardown Owner** prevent production leakage?
   - What cross-team prerequisites (credentials, datasets, legal sign-off, holidays) could stall the clock?
3. **Draft or deliver an audit verdict.**
   - *When auditing:* Lead with verdict (`READY FOR ACTIVE` | `NEEDS REVISION` | `WRONG FORMAT`), list concrete blockers against the 5 gates, challenge confirmation bias/prod-leak risks, and provide a tightened Experiment Card or skeleton.
   - *When drafting:* Build a crisp 30-Second Experiment Card, In/Out of Scope, Test Matrix, and Prerequisites table *(Full boilerplate: [template.md](./references/template.md); detailed audit rules: [rubric.md](./references/rubric.md))*.
4. **Close the loop & execute teardown.** Upon `COMPLETED`, log empirical observations in the Test Matrix, record verdict (`Hypothesis Confirmed` / `Disproved` / `Inconclusive`), feed evidence into the parent `decision-record` / `prd` / `six-pager`, and confirm the **Teardown Owner** disposed of all throwaway assets *(Lifecycle details: [process.md](./references/process.md))*.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
