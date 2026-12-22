# Architecture Resilience & Anti-Over-Engineering Rubric

Run this audit on any existing system hardening plan, new service design (`tdd`), or resilience architecture proposal before committing engineering effort or signing off in `prr`.

---

## Blockers (Must Fix)

1. **Target SLO mathematically feasible given serial dependencies?**
   - *Fail if:* Architecture promises an SLO (e.g., `99.95%`) while depending serially on an unmitigated upstream with a lower SLO (e.g., `99.0%`) without failover, fallback, cache, or queue decoupling.
2. **Every I/O call, queue job, and agentic loop has explicit watchdog timeouts?**
   - *Fail if:* HTTP clients, DB queries, background workers, or LLM/agent loops rely on unbounded or default infinite timeouts.
3. **Liveness probes strictly shallow & local (zero cascading restart traps)?**
   - *Fail if:* Orchestrator liveness checks query shared databases or downstream APIs (turning a brief dependency blip into a fleet-wide restart loop).
4. **Retries bounded, jittered, single-layer, and idempotent?**
   - *Fail if:* Retries lack max caps or retry budgets, omit jitter (thundering herd), retry `4xx` errors, stack blindly across client + proxy/ambassador + app SDK, or retry mutations without idempotency keys.
5. **Stateful systems have isolated backups with explicit RPO/RTO — not just replication?**
   - *Fail if:* Team relies on multi-AZ replication as "backup" with no isolated point-in-time checkpoint and no tested restore drill.
6. **Overload & cascading-failure boundaries protected?**
   - *Fail if:* User-facing or high-fanout services lack rate limiting / concurrency capping / load shedding, or let a slow non-critical dependency starve shared threads/DB pools (missing bulkhead/circuit breaker/fallback).
7. **Messaging & async workflows protected against silent failure?**
   - *Fail if:* Queues/subscriptions lack Dead-Letter Queues, oldest-message-age alerting, consumer idempotency, or Claim-Check offloading for oversized payloads; or if `Async Request-Reply` only measures `202` latency instead of end-to-end job completion.
8. **Distributed workflows & singletons handle split-brain / partial failure?**
   - *Fail if:* Multi-service Sagas ignore compensating-action failures, or Leader Election lacks fencing tokens / safe leases.

---

## Warnings (Anti-Over-Engineering & Silent-Rot Checks)

1. **10×/9 Cost Justification Check:** Flag multi-region active-active failover, multi-cloud setups, full service meshes, Deployment Stamps (cells), or distributed Sagas when a simpler pattern (multi-AZ, shared HTTP client library, local ACID transaction, Fallback, or accepting risk) satisfies the Lagom SLO.
2. **Untested last-resort fallbacks & failovers:** Flag rare automated failover/fallback paths with no scheduled fire-alarm test, chaos drill, or game-day verification.
3. **Hidden shared fate (homogeneous coupling):** Flag "redundant" failover, fallback, or stamp topologies that secretly share the same bad deploy pipeline, central routing DB, config store, auth/IDaaS provider, or single-region database.
4. **Cache safety:** Flag Cache-Aside without stampede protection (`singleflight`/TTL jitter), cold-cache protection, or strict tenant/PII key scoping.
5. **Precision vocabulary:** Flag architectures that conflate Failover with Fallback, treat a maintenance banner as Fallback, or confuse Rate Limiting with Load Shedding.

---

## Audit Output Format

1. **Resilience Verdict:** `SOUND & LAGOM` | `BLOCKED (N reliability gaps)` | `OVER-ENGINEERED (simplify)`
2. **Blockers:** Missing bounds, deep liveness traps, broken composite SLO math, retry storms, SPoFs, or backup/async gaps.
3. **Over-Engineering / Simplification Flags:** Heavy patterns that can be replaced with simpler retrofits, local transactions, fallbacks, or accepted risk.
4. **Verification Gaps:** Failovers, fallbacks, or backups needing fire-alarm / restore drills before launch (`prr`).
