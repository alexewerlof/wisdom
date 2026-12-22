# Composite SLO Math, Lagom SLO & Pattern Selection

Before adding resilient patterns, prove **where your reliability ceiling sits** and **whether closing the gap justifies the cost**.

## 1. Composite SLO: Serial vs. Parallel Dependencies

Assuming **independent failures** (probabilities in `0–1`):
1. **Serial (AND) — multiply SLOs:** all parts must work; composite is **weaker than weakest link** ($\text{SLO} = \prod \text{SLO}_i$).
2. **Parallel (OR) — multiply error budgets:** fails only when all paths fail together; **stronger than strongest link** ($\text{EB} = \prod (1 - \text{SLO}_i)$, $\text{SLO} = 1 - \text{EB}$).

**Worked Examples:**
- **Serial:** DB (`99.8%`) × hard Upstream API (`95.3%`) = $0.998 \times 0.953 = \mathbf{95.11\%}$.
- **Parallel:** Region A (`99.8%`, `EB 0.002`) || Region B (`95.3%`, `EB 0.047`) → $\text{EB} = 0.000094$ (`0.0094%`) → $\text{SLO} = \mathbf{99.9906\%}$.
- **End-to-End:** Browser app depends serially on (1) **CDN** (3 parallel nodes, each `99.9% × 98% = 0.97902`, `EB 0.02098` → $0.02098^3 = 0.00000923$ → `99.9991%`), (2) **API (`95%`) × IDaaS (`99%`)** = `94.05%`, (3) **Browser → IDaaS (`99%`)** ⇒ $0.999991 \times 0.9405 \times 0.99 \approx \mathbf{93.1\%}$.

> **Shared-Fate Nuance:** Homogeneous replicas sharing a bad deploy, DB, or region fail together, eroding parallel gains. See [Composite SLO](https://blog.alexewerlof.com/p/composite-slo).

## 2. Lagom SLO & The 10×/9 Cost Reality

**Lagom** (*"just right"*) sets the **lowest reliability you can get away with** while keeping consumers happy enough:
- **10×/9 rule:** Each extra `9` cuts allowed downtime 10× (`99%` = 7h15m/mo, `99.9%` = 43m/mo, `99.99%` = 4m21s/mo, `99.999%` = 26s/mo) and raises total eng/infra/ops cost ~**10×** ([10×/9 Rule](https://blog.alexewerlof.com/p/10x9)).
- **Human-in-the-loop cliff:** At 5-nines (26s/mo), paging a human exceeds the monthly budget — forcing full automation. Never pay 10× for diminishing returns consumers don't feel.

**Dependency SLO too low? Prepare, Share, or Negotiate** ([Lagom SLO](https://blog.alexewerlof.com/p/lagom-slo)):
1. **Prepare:** Absorb internally (failover, fallback, cache, queue, breaker, retries) — *you* pay the cost.
2. **Share:** Communicate constraints and lower consumer expectations.
3. **Negotiate:** Fund raising upstream SLO centrally — often cheaper than 10 teams building bespoke workarounds.

> **The Chubby Trap ("Too Good" Dependencies):** Running far above stated SLO without burning budget causes consumers to build brittle hard couplings → cascading outages when it finally fails.

## 3. Master Pattern Selection Matrix

| Failure Mode / Risk | Primary Pattern(s) | Consumer UX | Cost |
| --- | --- | --- | --- |
| Instance/AZ/region loss; zero downtime | **[Failover](./patterns/failover.md)** + **[Health Endpoint Monitoring](./patterns/health-endpoint-monitoring.md)** | Seamless continuity | **High** (replicas/auto) |
| Dependency fails; degraded UX/toil ok | **[Fallback](./patterns/fallback.md)** | Intentional degradation | **Low–Med** |
| Hung I/O, stalled workers, agent loops | **[Watchdog Timeouts](./patterns/watchdog-timeouts.md)** | Bounded latency/fail | **Very Low** (baseline) |
| Failing downstream hangs callers | **[Circuit Breaker](./patterns/circuit-breaker.md)** + **[Fallback](./patterns/fallback.md)** | Fail fast/silent/fallback | **Low–Med** |
| Transient network, lock, or `429` blips | **[Retry (Backoff, Jitter & Idempotency)](./patterns/retry.md)** | Transparent recovery | **Low** (1-layer+cap) |
| Unfair tenants, LLM bursts, fan-out | **[Rate Limiting & Throttling](./patterns/rate-limiting-and-throttling.md)** | Predictable `429`/pace | **Low–Med** |
| Real-time server overload / collapse | **[Load Shedding](./patterns/load-shedding.md)** | Low-prio dropped | **Low–Med** |
| Slow dependency/batch starves core | **[Bulkhead](./patterns/bulkhead.md)** | Pool blast isolation | **Medium** |
| Multi-tenant blast radius / compliance | **[Deployment Stamps](./patterns/deployment-stamps.md)** | Per-cell isolation | **High** (IaC/routing) |
| Bursty writes or worker downtime | **[Queue-Based Load Leveling](./patterns/queue-based-load-leveling.md)** | Writes ok; async smooth | **Medium** (DLQs) |
| Sync fan-out drags core availability | **[Publisher-Subscriber](./patterns/publisher-subscriber.md)** | Core ok; async catch-up | **Medium** (outbox) |
| Oversized payloads slow/crash brokers | **[Claim-Check](./patterns/claim-check.md)** | Transparent blob ptr | **Low–Med** |
| High read load or origin downtime | **[Cache-Aside](./patterns/cache-aside.md)** | Fast hits; `stale-if-error` | **Low–Med** |
| Slow multi-sec/min ops trip HTTP | **[Asynchronous Request-Reply](./patterns/async-request-reply.md)** | `202` + poll/webhook | **Medium** |
| Legacy/polyglot lacks timeouts/mTLS | **[Ambassador & Sidecar](./patterns/ambassador-and-sidecar.md)** | Hardened w/o rewrite | **Medium** (proxy) |
| Partial multi-service fail w/o 2PC | **[Compensating Transaction & Saga](./patterns/compensating-transaction-and-saga.md)** | Semantic undo | **High** (avoid if ACID) |
| Singleton task SPoF or duplicates | **[Leader Election](./patterns/leader-election.md)** | Singleton handoff | **Medium** (stateless 1st) |
| Deletion, bad migration, corrupt state | **[Backups & Recovery](./patterns/backups-and-recovery.md)** | Rewind ≤ RPO/RTO | **Low–Med** (drills!) |
| Risky releases (*#1 reliability enemy*) | **Gradual Release** (canary, blue-green, flags — `prr`) | Capped bad deploy | **Medium** |
