---
name: decision-record
description: >-
  Architecture Decision Records (ADRs) and Decision Records (DRs) across
  engineering, product, and business teams. Use when weighing multi-option
  trade-offs, drafting, reviewing, or unblocking an ADR/DR, or rolling out
  decision policy, tiered approvals, roles, ADR Forum moderation, cold-ADR
  fixes, or ADR tooling evaluation.
---

# Decision Records (ADR / DR)

A lightweight, async-first method for drafting, auditing, and unblocking **Architecture Decision Records (ADRs)** and general **Decision Records (DRs)** across engineering, product, marketing, and business teams.

## Core Philosophy

- **Keep it cheap & selective.** Skip trivial, reversible choices; require a DR when impact lasts >*X* months or crosses >*Y* teams (blast radius, duration, reversibility).
- **Status quo (do nothing) is mandatory.** Whenever proposing a change, include **Status quo (do nothing)** alongside real alternatives to test whether the effort pays off.
- **Reject decision anti-patterns.** Never decide by **majority voting**, **HiPPO (Highest Paid Person's Opinion)**, or the **loudest voice**.
- **Accountable Tier 1–4 approvers (no partial sign-off).** Decide with the smallest impacted group covering *every* implementing and impacted consuming team:
  - **Tier 1 (Company-wide):** VP / CTO / Enterprise Architecture · **Tier 2 (Domain/BU):** Director / Head of Eng
  - **Tier 3 (Multi-team/cluster):** Sr EM / Director / cluster Staff Eng · **Tier 4 (Single team, API intact):** EM / Team
- **Async-first, frozen snapshots.** Discuss in `#adr-XXX-topic`; lifecycle `DRAFT` → `PROPOSED` → `APPROVED` | `REJECTED` | `CLOSED`. Freeze once commenced; later shifts supersede via `Supersedes` / `Superseded by` links.
- **Required structure:** **30-Second Decision Card** (choice, trade-off, tier, reversibility, due dates), Context & Constraints, **Comparison Matrix** + Alternatives (incl. Status quo), Recommended Decision, **Revisit Triggers**, **Consequences** (ops/business trade-offs) strictly separate from **Risk Assessment** (security, privacy, compliance, legal threats), and Action Points.
- **Interview before drafting.** Ask for missing throughput, maintenance ownership, constraints, and evidence first; never invent metrics — tag gaps `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]`.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Document Ecosystem** | [document-ecosystem.md](./references/document-ecosystem.md) | `~881 tok` | Routing between DR and `poc`, `tdd`, `prd`, `six-pager`, `prr`, `tech-radar`, `rfc`. |
| **AI-Era Guidelines** | [ai-era-guidelines.md](./references/ai-era-guidelines.md) | `~722 tok` | Sparring-partner mode, 30-second scanability, and anti-slop rules. |
| **DR / ADR Template** | [template.md](./references/template.md) | `~1,272 tok` | Full Decision Record boilerplate with all tables and metadata fields. |
| **Quality Rubric** | [rubric.md](./references/rubric.md) | `~857 tok` | Detailed line-by-line audit before moving `DRAFT` → `PROPOSED`. |
| **Governance & Process** | [governance-and-process.md](./references/governance-and-process.md) | `~1,390 tok` | *X* months/*Y* teams policy, lifecycle diagram, Owner/Contributor/Approver roles, Tiers. |
| **Rollout & ADR Forum** | [rollout-and-forum.md](./references/rollout-and-forum.md) | `~1,321 tok` | Pilot launch, 5 rollout risks, and 10-min silent-read ADR Forum moderation. |
| **FAQ & Pitfalls** | [faq.md](./references/faq.md) | `~1,724 tok` | Cold ADRs, splitting wide choices, urgent/blocked/retrospective ADRs, Tech Radar incubation. |
| **Tooling Evaluation** | [tooling.md](./references/tooling.md) | `~1,402 tok` | Scoring 7 platforms (Notion, GitHub, Confluence, etc.) on 18 criteria + AI discovery. |

## Workflow 1: Drafting, Auditing, or Unblocking an ADR / DR

1. **Check format fit & impact.** Redirect to `poc` (spike), `tdd` (service blueprint), `prd`, or `six-pager` if sharper; skip trivial reversible calls.
2. **Interview before drafting.** Extract the exact choice, real pain, constraints, measured throughput/load, operational ownership, and accountable Tier 1–4 approvers. Refuse majority voting; assign named Approvers for all implementers and consumers.
3. **Draft or audit** *(Template: [template.md](./references/template.md); deep audit: [rubric.md](./references/rubric.md))*:
   - Require **Status quo (do nothing)**, concrete constraint-tested alternatives (no vague pros/cons), **30-Second Decision Card**, **Comparison Matrix**, **Revisit Triggers**, and separate **Risk Assessment** vs. **Consequences**.
   - For audits, lead with verdict (`READY FOR PROPOSED` | `NEEDS REVISION` | `WRONG FORMAT`), concrete blockers, slop cuts, and missing stakeholders.
4. **Unblock & close.** Spin up a time-boxed `poc` if blocked on data. Escalate deadlocked `PROPOSED` DRs to an **ADR Forum** (10-min silent read; ask *"Is there anyone who needs more time?"*; no spectators; publish notes to `#adr-XXX`). Update `tech-radar` / `tdd` in Action Points.

## Workflow 2: Org-Wide Rollout & Practice Repair

1. **Pilot small:** Start with one team, large *X*/*Y* thresholds, and high-signal examples; defer tooling debates *(Deep dive: [rollout-and-forum.md](./references/rollout-and-forum.md))*.
2. **Fix failure modes:** Cure cold ADRs (usually bloated scope — split into linked DRs — unclear writing, wrong audience, or missing WIIFM) and weaponized transparency (enforce due dates) *(Deep dive: [faq.md](./references/faq.md); platforms: [tooling.md](./references/tooling.md))*.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
