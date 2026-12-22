# Bulkhead

**Essence:** Partition shared resources (thread pools, semaphores, database connection pools, worker queues, or service instances) into **isolated compartments** so a slow dependency, bursty feature, or noisy tenant cannot exhaust shared capacity and bring down unrelated parts of the system.

Named after watertight compartments in a ship's hull (Michael Nygard, *Release It!*): flooding one compartment degrades that feature instead of sinking the whole ship — directly containing **blast radius**.

---

## How It Works

```mermaid
flowchart LR
    API["API Service"] --> P1["Pool A (max 20)<br/>Core Payments DB"]
    API --> P2["Pool B (max 5)<br/>Flaky 3rd-Party Shipping API"]
    API --> P3["Pool C (max 5)<br/>Analytics / LLM Enrichment"]
    P2 -.->|"Saturated / Hung:<br/>Only Shipping degrades;<br/>Payments stays healthy!"| X["Fast Reject / Fallback"]
```

### Four Levels of Bulkhead Isolation

1. **In-Process Semaphore / Thread Pool Isolation:** Give each slow or untrusted outbound dependency its own bounded concurrency semaphore or thread pool so a wedged external API cannot consume all web-server worker threads.
2. **Database Connection Pool Isolation:** Separate latency-sensitive interactive pools (checkout/login) from heavy reporting, admin, or background-job connection pools.
3. **Queue & Worker Pool Isolation:** Run fast interactive notifications (password resets, OTPs) on a separate queue/worker pool from slow bulk batch jobs (weekly newsletters, backfills).
4. **Process / Service / Tenant Isolation:** Run critical workflows in separate deployments or isolate mega-tenants onto dedicated pools (scaling up to full [Deployment Stamps](./deployment-stamps.md) when tenant blast radius demands total isolation).

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - **Find the highest-leverage split first:** Look at recent incidents where one slow endpoint, cron job, or external API starved the entire app. Split *that* database connection pool or put a concurrency semaphore around *that* external client first.
  - Move heavy batch/export workers off the same container/pool serving live user traffic — often achievable in a single deployment config change with zero code rewrite.
- **Designing a new system:**
  - Isolate **third-party SaaS and LLM/MaaS calls** in bounded concurrency pools from day one (paired with [Watchdog Timeouts](./watchdog-timeouts.md) and [Circuit Breakers](./circuit-breaker.md)).
  - Separate read/reporting workloads (e.g., read replicas + separate connection pool) from core transactional write pools.

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Fragmented capacity costs money:** Ten isolated pools cannot borrow idle capacity from each other — meaning you provision slightly more total threads/connections/compute than one shared pool.
- **Start coarse, never over-partition:** Creating 30 tiny thread pools on day one creates tuning nightmares and artificial bottlenecks. Isolate only across **meaningful risk/latency boundaries** (critical vs. non-critical, fast vs. slow, trusted vs. external).

---

## Practical Traps

- **Isolating app threads while still sharing one downstream bottleneck:** Giving Feature A and Feature B separate HTTP thread pools does nothing if both still fight over the same 20-connection DB pool or the same single-threaded CPU lock. Trace the **entire critical path** for shared bottlenecks.
- **Undersized bulkheads throttling healthy peak load:** Size pool limits from measured latency × peak throughput (Little's Law) with headroom, and expose pool utilization metrics so saturation is visible *before* rejection starts.
- **Unbounded wait queues in front of a bulkhead:** A semaphore of 10 with an infinite waiting queue still leaks memory and causes timeouts — pair bulkheads with zero or tiny wait timeouts (fail fast / [Fallback](./fallback.md)).

---

## Pairs With & Alternatives

- **Stopping calls to a saturated dependency:** [Circuit Breaker](./circuit-breaker.md)
- **Dropping low-priority load globally:** [Load Shedding](./load-shedding.md)
- **Bounding caller parallelism:** [Rate Limiting & Throttling](./rate-limiting-and-throttling.md)
- **Full multi-tenant / regional isolation:** [Deployment Stamps](./deployment-stamps.md)
- **Separating fast vs. slow async jobs:** [Queue-Based Load Leveling](./queue-based-load-leveling.md)
