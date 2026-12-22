---
name: landscape-mapping
description: >-
  Map capabilities with Wardley Maps (Genesis, Custom, Product, Commodity) and
  Pace Layers (Systems of Innovation SOI, Differentiation SOD, Record SOR). Use
  when making build-vs-buy calls, finding architectural shearing seams, setting
  tier-matched NFRs and SLOs, or shifting hardware enterprises to software and
  data-driven products.
---

# Landscape Mapping: Wardley Maps, Pace Layering & NFR Alignment

Connect invisible technical plumbing to user needs, market evolution, change cadence, NFRs, and investment budgets.

## Core Philosophy

- **Start with Users & User Needs — never the tech stack.** Anchor the **Y-axis** (user visibility) on user needs, trace down to supporting plumbing, and keep maps lean (**6–15 components**).
- **Wardley Evolution (X-Axis — External Market Maturity):** Markets evolve left-to-right; past success breeds inertia. **Buy Commodity/Product; build ONLY Differentiators/Genesis:**
  - **Genesis:** Experimental prototype — build fast, agile, **low SLO**.
  - **Custom-Built:** Competitive advantage where nothing off-the-shelf fits — build *only* for differentiators; watch for commoditization.
  - **Product (+Rental/COTS):** Mature SaaS/OSS (Stripe, Okta/Keycloak, Sentry, billing/auth/SSO) — **buy/adopt** absent extraordinary proof.
  - **Commodity (+Utility):** Utility infra (AWS S3, compute) — **consume as utility**, enforce high SLOs / vendor SLAs.
- **Pace Layering (Internal Change Rate of Systems):** Distinct from Wardley (component maturity ≠ system change speed) — combine both:
  - **Systems of Innovation (SOI):** Experiments, AI prototypes, UX — **fast** (daily deploys), low ceremony, **low SLO (~95%)**.
  - **Systems of Differentiation (SOD):** Competitive business logic, pricing, workflows — **medium** (days–weeks), **medium SLO (~99.6%)**.
  - **Systems of Record (SOR):** Payment ledgers, core data, IAM, compliance — **slow** (stable APIs), **high SLO (~99.99%)**, **protected maintenance budget** *(never require "new features" to fund SOR health)*.
- **Architectural Shearing Seams — Reject Uniform One-Size SLOs & Processes:** Change is the #1 enemy of reliability. Blanket 99.99% SLOs or CAB gates across SOI and SOR choke discovery *and* risk core stability. Enforce **shearing seams** (loose coupling via versioned APIs, async queues, DDD Bounded Contexts; no shared DBs) aligned to Team Topologies (Platform = SOR; Stream-aligned = SOD/SOI).
- **NFRs & Enterprise Maturity:** Functional requirements come first (*make it work, then better*), yet NFRs set architecture/cost. Reject vague adjectives (*"fast, scalable"*), lab benchmarks divorced from SLIs, and **100× Tech Bets**; arbitrate via **FAB** + **Concern Priority** (`Security → Reliability → Usability → Maintainability → Cost → Performance`). Across maturity (`Physical/Legacy → Software-Driven → Data-Driven → Ecosystem`), treating product software as outsourced "IT" on waterfall hardware cycles is a red flag.

---

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Strategy Ecosystem** | [strategy-ecosystem.md](./references/strategy-ecosystem.md) | ~918 tok | Routing across Pillar 4, `tech-radar`, `tdd`, `slo-error-budgets`. |
| **FAB & Trade-Offs** | [fab-and-tradeoffs.md](./references/fab-and-tradeoffs.md) | ~703 tok | FAB separation, Cost of Postponing, Concern Priority. |
| **Wardley Mapping** | [wardley-mapping.md](./references/wardley-mapping.md) | ~1,004 tok | 2D maps, 6 decisions, Climatic Patterns, Doctrine, Gameplay. |
| **Pace Layers & NFRs** | [pace-layering-and-nfrs.md](./references/pace-layering-and-nfrs.md) | ~1,356 tok | Full SOI/SOD/SOR matrix, 5 NFR traps, 4 maturity tiers. |
| **Landscape Audit Rubric** | [rubric.md](./references/rubric.md) | ~688 tok | Blocker/warning audit for build-vs-buy or NFR specs. |

---

## Workflow 1: Lightweight Wardley Map & Build-vs-Buy Audit

1. **Verdict & User Anchor:** Lead with `CLEAR & STRATEGICALLY ALIGNED` | `BLOCKED` | `NEEDS SHARPER SEAMS`, anchor on **User(s) & User Need(s)** (Y-axis), and map 6–15 critical components.
2. **Plot Evolution & Decide:** Classify `Genesis | Custom-Built | Product | Commodity`. Block bespoke Product/Commodity builds (auth/SSO, billing/invoicing, logging), defend Custom differentiators, and flag migrations or spin-offs. *(Deep dive: [wardley-mapping.md](./references/wardley-mapping.md))*

## Workflow 2: Pace Layering, Shearing Seams & NFR Calibration

1. **Classify Capabilities:** Assign **SOI / SOD / SOR** by business change rate (not legacy app names).
2. **Shearing Seams & Tiered Governance:** Decouple SOI from SOR via clean APIs/bounded contexts; reject uniform SLOs/CAB gates; assign tier-matched SLOs (`~95% / ~99.6% / ~99.99%`) and protect SOR maintenance funding.
3. **Quantify NFRs & Maturity:** Set near-term measurable targets (no 100× bets), flag "IT cost-center" framing, and hand off to `slo-error-budgets`, `tech-radar`, `tdd`, `tech-investment-and-debt`, or `tech-strategy`. *(Deep dive: [pace-layering-and-nfrs.md](./references/pace-layering-and-nfrs.md); checklist: [rubric.md](./references/rubric.md))*

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
