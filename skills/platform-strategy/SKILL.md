---
name: platform-strategy
description: >-
  Arbitrate Central vs. Bespoke platforms (Washing Machine vs. Laundry Room)
  and audit Platform-as-a-Product health. Use when deciding whether to
  centralize infra or tooling, diagnosing Shadow IT, fighting forced adoption
  mandates, killing ticketing walls and babysitting, or avoiding premature
  platformization.
---

# Platform Strategy: Washing Machine vs. Laundry Room

Decide **when to centralize infrastructure vs. stay bespoke** and turn gatekeeping infra silos into a **Platform-as-a-Product** that earns voluntary adoption instead of breeding Shadow IT.

## Core Philosophy

- **Washing Machine (bespoke) vs. Laundry Room (central) is a 7-variable trade-off:**
  - **Community Laundry Room (central):** economies of scale and uniform security, compliance, and observability — at the cost of queues, lowest-common-denominator features, shared blast radius, and noisy-neighbor upgrade churn (the **most sensitive tenant** dictates everyone's SLO/upgrades).
  - **Private Washing Machine (bespoke):** upfront build/upkeep cost — for speed, autonomy, application-tuned fit, and isolated failure.
  - **7 variables:** (1) Initial Cost & consultant white-label lock-in, (2) Flexibility vs. gatekeeping, (3) Opex (**20–50% of engineering headcount**), (4) Blast Radius & strictest-tenant SLO tax, (5) Compliance/Security/Observability, (6) Cognitive Load (real SRE vs. ticket-ops-with-IaC theater — *"an ostrich has feathers too"*), (7) Org Alignment (tall silo to CEO vs. near revenue).
- **Shadow IT is product-market-fit feedback — never insubordination.** Central platforms create Shadow IT when `Total Cost of Central (wait + tickets + gatekeeping + workarounds) > Total Cost of Bespoke (build + run)`. Treat rogue stacks as a **P1 product incident**; interview app developers (VIP customers closer to revenue).
- **Reject top-down mandates before fixing self-service friction.** Banning cloud accounts or forcing migrations at gunpoint migrates workloads while losing hearts. Fix DX, speed, and self-service first so migration beats DIY voluntarily.
- **Run Platform-as-a-Product (6 voluntary-adoption rules):**
  1. **DX & Golden Paths:** optimize end-to-end developer journeys; kill multi-team handoffs.
  2. **Trust Devs & Deprecate Yourself:** ship self-service + guardrails; end key-hoarding **Babysitter** culture.
  3. **Kill Ticketing Walls:** replace routine Jira/ServiceNow queues with self-service, pairing, and direct chat.
  4. **Technical PM & Escape Hatches:** run internal user research, developer SLIs, and fair edge-case paths (unjust "no"s breed Shadow IT).
  5. **Zero Mandate Card:** earn voluntary adoption; treat defection as PMF feedback.
  6. **Beat Bespoke Speed:** outpace DIY turnaround or expose clean extension points.
- **20–50% Opex & premature platformization check:** Don't build an industrial laundry room when you should still be hand-washing (2–3 services, wildly diverse workloads like CDN vs. GPU training, consultant lock-in, or naive leadership copying a prior company's org chart). Centralize early only for **repetitive service creation** or **heavy regulatory/security regimes**, and only on **Commodity / System of Record** layers (`landscape-mapping`, `tech-investment-and-debt`) — never lock **Genesis** bets onto rigid rails.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Org Ecosystem** | [references/org-ecosystem.md](./references/org-ecosystem.md) | ~854 tok | Routing across Pillar 5, `landscape-mapping`, and `tech-investment-and-debt`. |
| **Ownership Trio** | [references/ownership-trio.md](./references/ownership-trio.md) | ~624 tok | Checking how central gatekeeping strips Mandate and Knowledge from teams. |
| **Washing Machine vs. Laundry Room** | [references/washing-machine-vs-laundry-room.md](./references/washing-machine-vs-laundry-room.md) | ~1,667 tok | Full 7-variable matrix, 4 triggers, consultant lock-in, and tall-silo traps. |
| **Platform as a Product & Shadow IT** | [references/platform-as-a-product.md](./references/platform-as-a-product.md) | ~1,416 tok | Deepening the 6 adoption rules, premature-platformization filters, and dev interviews. |
| **Quality Rubric** | [references/rubric.md](./references/rubric.md) | ~834 tok | Formal blocker/warning check for a platform charter or anti-Shadow-IT plan. |

## Workflow: Centralization & Shadow-IT Diagnosis

Gather service count, workload diversity, compliance regime, platform org placement, and dev wait times; tag missing facts `[DATA NEEDED]`.

1. **Score the 7 Variables & 4 Triggers:** Assess centralization fit (Opex headcount share, workload diversity, repetitive creation, regulatory risk, naive leadership). *(Deep dive: [washing-machine-vs-laundry-room.md](./references/washing-machine-vs-laundry-room.md))*
2. **Audit Shadow IT & Adoption Health:** Interview app devs on lead time, ticket hops, and escape hatches; test against the 6 Platform-as-a-Product rules and reject premature mandates. *(Deep dive: [platform-as-a-product.md](./references/platform-as-a-product.md))*
3. **Deliver Verdict & Roadmap:** Issue a verdict (`CENTRALIZE (PRODUCT-MINDED)` | `KEEP BESPOKE / DEFER` | `HYBRID (SPLIT BY WORKLOAD)` | `SHADOW-IT INCIDENT (FIX PLATFORM DX FIRST)`), define central vs. bespoke scope, prioritize self-service DX fixes, set revisit triggers (`decision-record`), and hand off to `ownership-audit`, `org-topology-design`, `service-level-modeling`, or `landscape-mapping`. *(Checklist: [rubric.md](./references/rubric.md))*

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
