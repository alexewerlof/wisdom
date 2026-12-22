---
name: tech-radar
description: >-
  Living Tech Radar governance for decentralized technology alignment without
  stack sprawl. Use when setting up a Tech Radar across Adopt, Trial/Incubate,
  Assess, and Hold/Deprecated rings, evaluating, promoting, or sunsetting
  technologies, auditing stack alignment, or wiring radar updates to ADRs,
  TDDs, and PRRs.
---

# Tech Radar Governance

A **Tech Radar** is a **living organizational governance artifact** — not a static slide deck or approval committee — giving product teams and AI coding agents a shared, candid map of the organization's stance on significant technologies.

## Core Philosophy

### 4 Rings & Ecosystem Governance

- **Guidance over committee gatekeeping (anti-Shadow-IT).** **Never** force an Architecture Committee to approve minor libraries (e.g., every npm/PyPI package). Micromanagement creates review bottlenecks, bureaucratic theater, and drives **Shadow IT**; focus the radar exclusively on significant architectural choices (frameworks, runtimes, DBs, message brokers, observability, platforms) across 4 standard **Quadrants**: *Techniques, Platforms, Tools, Languages & Frameworks*.
- **All 4 Maturity Rings (with lean 3-ring equivalents):**
  - **Adopt** *(Adoption)*: Paved road / safe default. Teams adopt freely with zero committee ceremony; backed by platform tooling and `prr` defaults.
  - **Trial** *(Incubate / Incubation)*: Bounded real-world production evaluation by a team that can own operational risk; requires an approved `decision-record` (+ optional `poc`).
  - **Assess**: Research / explore only; *not* yet approved for production workloads.
  - **Hold** *(Deprecated)*: Do not start new usage. **Must specify an *Adopt* migration target, sunset path, and accountable migration owner.**
- **Explicit mutual links to ADR, TDD, and PRR:**
  - **`decision-record` (ADR) ↔ Tech Radar:** Move blips into *Trial*, *Adopt*, or *Hold* only through a problem-driven `decision-record` (never conference hype). When both live in Git, merge the ADR and radar update atomically in one PR.
  - **`tdd` → Tech Radar:** Every TDD flags any component outside the *Adopt* ring and links the motivating `decision-record`.
  - **`prr` ↔ Tech Radar:** PRRs verify on-call maturity for non-*Adopt* tech, promote proven paved-road solutions into *Adopt*, and flag painful tools for demotion to *Hold*.
- **Living cadence, machine-readable schema & sunset accountability:** Store canonical data in Git (`CSV / JSON / Markdown` for visualizers + AI coding agents) with `name`, `quadrant`, `ring`, `moved`, `owner`, `decision_record`, **`last_reviewed` (`YYYY-MM-DD`)**, and candid `description` (*when to use, when NOT to use, known trade-offs* — zero vendor copy). Run a regular refresh cadence (quarterly/bi-annually) to flag stale blips (>12 months unreviewed), *Adopt*-ring overlap sprawl, and perpetual *Trial* items lacking a graduation decision.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Document Ecosystem** | [document-ecosystem.md](./references/document-ecosystem.md) | `~881 tok` | Seeing how `tech-radar` connects mutually with `decision-record`, `poc`, `tdd`, and `prr`. |
| **AI-Era Guidelines** | [ai-era-guidelines.md](./references/ai-era-guidelines.md) | `~722 tok` | Keeping blip rationales candid and operational rather than vendor buzzwords. |
| **Governance & Schema** | [governance.md](./references/governance.md) | `~1,121 tok` | Defining Quadrants, 4-ring vs. 3-ring models, blip CSV/JSON schema, and DR/TDD/PRR wiring. |
| **Process & Cadence** | [process.md](./references/process.md) | `~453 tok` | Bootstrapping a Tech Radar, running refresh workshops, and syncing ADR updates. |
| **FAQ & Pitfalls** | [faq.md](./references/faq.md) | `~690 tok` | Avoiding stale wall art, ring inflation, sprawl, and balancing autonomy vs. anarchy. |
| **Quality Rubric** | [rubric.md](./references/rubric.md) | `~570 tok` | Auditing a Tech Radar or proposed blip move for missing rationale, owners, or staleness. |

## Workflow 1: Designing or Fixing Tech Radar Governance

1. **Reject committee micromanagement.** Replace blanket package-approval boards with high-signal architectural scope, paved-road *Adopt* defaults, and decentralized ADR-driven incubation *(Governance details: [governance.md](./references/governance.md))*.
2. **Establish the 4 rings, quadrants & Git schema.** Define clear ring entry/exit rules, store structured data in Git (`last_reviewed`, `owner`, `decision_record`), and set a quarterly/semi-annual review cadence to retire stale entries and enforce *Hold* sunset migrations *(Bootstrap steps: [process.md](./references/process.md))*.
3. **Wire the 3 mutual feedback loops.** Embed radar checks directly into `decision-record` Action Points, `tdd` Tech Choices tables, and `prr` launch gates.

## Workflow 2: Evaluating, Promoting, or Sunsetting a Blip

1. **Block hype-driven additions.** Require a real problem and a `decision-record` comparing the candidate against current *Adopt* options (plus a time-boxed `poc` if empirical benchmarks are missing).
2. **Verify blip hygiene & sunset ownership.** Confirm named operational `owner`, linked `DR-XXX`, `last_reviewed` date, candid *when to use / avoid* rationale, and — for every `Hold` / `Deprecated` blip — an explicit *Adopt* replacement target and migration owner.
3. **Deliver crisp audit verdict:** `READY TO PUBLISH` | `NEEDS REVISION` with blockers, sprawl/staleness flags, and companion skill handoffs (`decision-record`, `tdd`, `prr`, `platform-strategy`).

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
