---
name: resilient-architecture-patterns
description: >-
  Apply Composite SLO math, Lagom 10x/9 trade-offs, and 19 resiliency patterns
  (failover, fallback, watchdog, circuit breaker, retry, jitter, bulkhead, load
  shedding, queues, claim-check, cache-aside, saga, backups). Use when hardening
  systems, eliminating SPoFs, bridging dependency SLO gaps, or wrapping flaky
  APIs and LLMs.
---

# Resilient Architecture Patterns

Harden existing systems and design fault-tolerant new ones without over-engineering — anchored in **Composite SLO math** and **Lagom 10×/9 trade-offs**.

## Core Philosophy & Composite SLO Cheat Sheet

- **Composite SLO math (independent failures, `0–1`):**
  - **Serial (AND):** `SLO = Π SLO_i` — weaker than weakest link (e.g., `99.9% × 99.9% × 99.0% = 98.8%`; one weak serial dep dominates unreliability).
  - **Parallel (OR):** `SLO = 1 − Π(1 − SLO_i)` — multiplies error budgets (stronger than strongest link, unless **shared fate** like one deploy/DB/auth breaks both).
- **Lagom 10×/9 lens:** Each extra `9` cuts downtime 10× (`99%` 7h15m/mo, `99.9%` 43m, `99.99%` 4m21s, `99.999%` 26s) and costs ~**10×** more. Upstream too weak? Compare **Prepare** (mitigate locally) vs. **Share** (lower expectations) vs. **Negotiate** (fund upstream).
- **Cheap degradation BEFORE active-active or Sagas:** Isolate optional/weak deps (e.g., Recommendations) with **Fallback / Fail Silent**, **Watchdog timeouts**, **Circuit Breaker** (`Closed`/`Open`/`Half-Open`), **Bulkhead**, or `stale-if-error` **Cache-Aside** before paying 10× for multi-region active-active, Deployment Stamps, service meshes, or custom Sagas.
- **Vocabulary & hygiene:** *Failover* (same-type seamless replica) ≠ *Fallback* (different-type degraded resort). *Replication* ≠ *Backup* (replicas copy `DROP TABLE` — need isolated RPO/RTO + restore drills). *Rate Limiting* (caller fairness) ≠ *Load Shedding* (overload survival). Keep liveness shallow/local; keep retries single-layer, bounded, jittered, idempotent (never `4xx`). Treat LLMs/SaaS like flaky deps; drill rare failovers/fallbacks like fire alarms.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Composite SLO & Matrix** | [composite-slo-and-tradeoffs.md](./references/composite-slo-and-tradeoffs.md) | `~1,385 tok` | Serial/parallel math, Lagom *Prepare/Share/Negotiate*, pattern matrix. |
| **Resilience Rubric** | [rubric.md](./references/rubric.md) | `~985 tok` | Auditing designs or `tdd`s for blockers & over-engineering. |
| **Reliability Ecosystem** | [reliability-ecosystem.md](./references/reliability-ecosystem.md) | `~626 tok` | Handoffs to `service-level-modeling`, `slo-error-budgets`, `tdd`, `prr`. |
| **Ownership & Iteration** | [ownership-and-iteration.md](./references/ownership-and-iteration.md) | `~523 tok` | Assigning drill/proxy owners; lean incremental mitigations. |
| **1. Continuity & Recovery** | [Failover](./references/patterns/failover.md) (~1,502), [Fallback](./references/patterns/fallback.md) (~1,536), [Backups](./references/patterns/backups-and-recovery.md) (~1,140) | `~1.1–1.5k tok` | Replicas; cheaper degraded UX; isolated RPO/RTO restore drills. |
| **2. Fault Handling** | [Watchdog](./references/patterns/watchdog-timeouts.md) (~1,196), [Circuit Breaker](./references/patterns/circuit-breaker.md) (~1,178), [Retry](./references/patterns/retry.md) (~1,226), [Health Probes](./references/patterns/health-endpoint-monitoring.md) (~1,261) | `~1.2–1.3k tok` | Timeouts/loop bounds; stop cascades; jittered retries; shallow probes. |
| **3. Load & Isolation** | [Rate Limit](./references/patterns/rate-limiting-and-throttling.md) (~1,260), [Load Shedding](./references/patterns/load-shedding.md) (~1,398), [Bulkhead](./references/patterns/bulkhead.md) (~1,101), [Stamps](./references/patterns/deployment-stamps.md) (~1,188) | `~1.1–1.4k tok` | Quotas/`cap-parallel`; drop low-prio load; pool isolation; cells. |
| **4. Async & Caching** | [Queues](./references/patterns/queue-based-load-leveling.md) (~1,313), [Pub-Sub](./references/patterns/publisher-subscriber.md) (~1,077), [Claim-Check](./references/patterns/claim-check.md) (~966), [Cache-Aside](./references/patterns/cache-aside.md) (~1,109), [Async Req-Reply](./references/patterns/async-request-reply.md) (~1,115) | `~1.0–1.3k tok` | Smooth bursts (DLQ); fan-out/outbox; blobs; stale reads; `202` jobs. |
| **5. Legacy & Workflows** | [Ambassador](./references/patterns/ambassador-and-sidecar.md) (~1,170), [Saga](./references/patterns/compensating-transaction-and-saga.md) (~1,279), [Leader Election](./references/patterns/leader-election.md) (~1,157) | `~1.2–1.3k tok` | Proxy/LLM-gateway offload; undo (only if no ACID); fenced leases. |

## Workflow: Hardening Existing Systems vs. Designing New Ones

- **Hardening existing (resist rewrites; highest ROI first):**
  1. Confirm consumer symptom (`service-level-modeling`) and run **Composite SLO math** to isolate the weakest serial link.
  2. Kill silent traps in days: shallow liveness probes, explicit watchdog timeouts, single-layer jittered idempotent retries, and a real backup restore drill.
  3. Isolate flaky/optional deps cheaply (**Fallback**, **Circuit Breaker**, **Bulkhead**, `stale-if-error` **Cache**, **Ambassador proxy**); offload slow work to **Queues** (DLQ + oldest-age alerts) or **Async Request-Reply**; guard overload with **Rate Limiting** + **Load Shedding**.
- **Designing new:** Compute **Composite & Lagom SLO** first, weigh **Prepare / Share / Negotiate**, reject premature active-active or Sagas, and output a compact **Resilience Plan**: baseline vs. target SLO math, chosen patterns + 10×/9 rationale + accepted risks, concrete bounds (timeouts, retry caps, open-breaker behavior, queue/rate limits, RPO/RTO), and drill schedule. *(Deep dive: [composite-slo-and-tradeoffs.md](./references/composite-slo-and-tradeoffs.md))* Hand off to **`tdd`**, **`decision-record`**, and **`prr`**.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
