---
name: tdd
description: >-
  Technical Design Documents (TDDs) for holistic pre-coding service and
  capability blueprints. Use when product scope is decided and a team needs to
  draft or audit target architecture, dependencies, data flows, APIs, Tech
  Radar stack alignment, failure modes, security, rollout, and SLOs before
  starting implementation.
---

# Technical Design Document (TDD)

A **Technical Design Document (TDD)** aligns an owning team and its stakeholders on **how** to architect, operate, and roll out a service or capability *before* implementation begins — serving as durable context for maintainers and AI coding agents.

## Core Philosophy

### Holistic Blueprint Gates

- **Holistic blueprint, not a single-choice debate.** Use `decision-record` (ADR) to settle a contested multi-option trade-off; use a **TDD** for the coherent end-to-end design of a service. If a major unresolved stack/architecture choice is buried in a TDD, extract a `decision-record` first.
- **Tech Radar & ADR alignment.** Audit every language, database, broker, and framework against your org's `tech-radar`. Flag any unvetted or non-*Adopt* choice (e.g., an unfamiliar DB or runtime) as a blocker unless justified with an approved `decision-record` and an operational support plan.
- **Synchronous & downstream failure modes (reject happy-path illusions).** Never accept *"stateless and scales horizontally"* or *"handle errors gracefully"* without mechanics. Require explicit blast radius, timeouts, bounded retries with jitter, idempotency keys, circuit breakers/fallbacks, async buffering/queues for slow synchronous work (e.g., PDF rendering, external APIs), DB/AZ failover, and bad-deploy rollback.
- **SLOs, load math & observability.** Enforce **composite SLO math**: critical serial dependencies multiply, so a service cannot exceed its serial dependencies' availability without caching, async decoupling, or graceful degradation. Require avg + peak burst traffic, storage growth/retention, golden SLIs (latency, traffic, errors, saturation), structured logs/traces, and burn-rate alerts.
- **Dependencies, APIs, security & rollout.** Map all upstream/downstream dependencies with hosting, AuthN/AuthZ, and failure impact; verify PII classification, encryption in transit/at rest, API/event contracts, incremental rollout (canary/feature flags + rollback), and early `prr` handoff for Tier 1–3 services.
- **Explain to outsiders.** Start with the **30-Second Architecture Card** (purpose, tier, SLO, peak load, non-*Adopt* tech, linked `prd`/`DR`/`prr`), Goals & Non-Goals, and Mermaid Architecture + Data Flow diagrams.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Document Ecosystem** | [document-ecosystem.md](./references/document-ecosystem.md) | `~881 tok` | Choosing between `tdd`, `decision-record`, `prd`, `poc`, `prr`, or `tech-radar`. |
| **AI-Era Guidelines** | [ai-era-guidelines.md](./references/ai-era-guidelines.md) | `~722 tok` | Enforcing sparring-partner mode, scanability, and anti-slop conciseness. |
| **TDD Template** | [template.md](./references/template.md) | `~1,279 tok` | Drafting a full TDD with 30s Card, Dependency/Tech/Failure tables, and Mermaid diagrams. |
| **Process & Lifecycle** | [process.md](./references/process.md) | `~560 tok` | Running `DRAFT` → `PROPOSED` → `APPROVED` \| `REJECTED` \| `CLOSED` and review sessions. |
| **FAQ & Pitfalls** | [faq.md](./references/faq.md) | `~843 tok` | Separating TDD vs. ADR/PRD/PRR, avoiding over-engineering, and handling scope shifts. |
| **Quality Rubric** | [rubric.md](./references/rubric.md) | `~720 tok` | Auditing a draft TDD for architectural gaps, broken SLO math, and filler before review. |

## Workflow: Drafting or Auditing a TDD

1. **Verify format fit.** If *what* to build is unvalidated, redirect to `prd` or `six-pager`. If weighing one contested choice, use `decision-record` first; if an assumption lacks benchmarks, run a `poc` *(Ecosystem map: [document-ecosystem.md](./references/document-ecosystem.md))*.
2. **Audit or interview across all blueprint dimensions:**
   - **Purpose & Scope:** *Raison d'être*, parent `prd`/`six-pager`, Goals & Non-Goals.
   - **Tech Stack Governance:** Non-*Adopt* `tech-radar` choices flagged and backed by a `decision-record`?
   - **Architecture, Dependencies & APIs:** Upstream/downstream AuthN/AuthZ, data boundaries, contracts, Mermaid flows.
   - **Failure Modes & SLO Math:** Concrete handling of synchronous bottlenecks, timeouts, retries, idempotency, DB/broker/AZ outages; dependency-feasible SLOs and avg/peak traffic (tag missing numbers `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]`).
   - **Security, Rollout & Observability:** PII/encryption, canary/rollback path, golden SLIs/alerts/traces, early `prr` link.
3. **Deliver crisp verdict & fixes (or draft).**
   - *When auditing:* Lead with a clear verdict — `READY FOR PROPOSED` | `NEEDS REVISION — DO NOT START CODING` | `WRONG FORMAT`.
   - Split findings strictly into **Blockers** (must fix before coding/review) and **Warnings** (should sharpen), plus companion skill handoffs (`decision-record`, `poc`, `tech-radar`, `prr`).
   - *When drafting:* Produce the **30-Second Architecture Card**, Mermaid Architecture & Data Flow diagrams, and concrete failure/SLO tables *(Full template: [template.md](./references/template.md); review session tips: [process.md](./references/process.md))*.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
