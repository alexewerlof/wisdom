# Load Shedding & Adaptive Concurrency

**Essence:** When a service nears saturation, **intentionally reject lower-priority requests early and cheaply** (based on real-time server load and in-flight concurrency) so core consumer journeys keep meeting their SLOs instead of letting the entire cluster enter a death spiral.

> **Rate Limiting vs. Load Shedding:** [Rate Limiting](./rate-limiting-and-throttling.md) enforces per-caller fairness even when the server is idle. **Load Shedding** protects the *service itself* based on real-time saturation — regardless of who sent the traffic.

---

## How It Works

```mermaid
flowchart LR
    T["Incoming Traffic<br/>(Critical + Normal + Best-Effort)"] --> A{"In-Flight Concurrency /<br/>Queue Saturation Check"}
    A -->|"Healthy headroom"| P["Process All Requests"]
    A -->|"Elevated load"| S1["Shed BEST-EFFORT<br/>(Analytics / Batch / Recs)<br/>Fast 503"]
    A -->|"Near saturation"| S2["Shed IMPORTANT;<br/>Protect CRITICAL Only<br/>(Checkout / Auth / Payments)"]
```

### Why Saturation Collapses Goodput (Little's Law)

By Little's Law ($\text{Concurrency} = \text{Throughput} \times \text{Latency}$), when a backend or downstream slows down even 3×, in-flight requests triple automatically. Without an in-flight ceiling, queues grow unbounded, memory and GC pause times explode, every request times out *after* doing expensive work, and **useful goodput drops toward zero** (metastable overload).

### Two Complementary Mechanisms

1. **In-Flight Concurrency Limits (Static or Adaptive):**
   - Cap simultaneous executing requests per instance rather than only RPS — automatically adapting when request cost varies or downstreams slow down.
   - **Adaptive concurrency** (inspired by TCP congestion control and Netflix Concurrency Limits) continuously compares live latency against baseline no-load latency, tightening the concurrency ceiling as queuing delay climbs and relaxing it once latency recovers.
2. **Priority-Based Load Shedding** (per Google SRE Workbook, [Handling Overload](https://sre.google/workbook/managing-load/)):
   - Tag every request with a **criticality tier** at the edge (e.g., `CRITICAL`: checkout/payments/auth > `IMPORTANT`: browse/search > `BEST-EFFORT`: analytics, background sync, batch exports, recommendations).
   - Under overload, shed the lowest tier first at the earliest cheapest point (edge/middleware) before parsing large payloads or hitting databases.
   - Shedding 20% of low-priority traffic to keep 100% of checkout within SLO beats letting 100% of users time out.

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - **Add a simple max-in-flight middleware cap** (returning fast `503 Service Unavailable`) based on load-test saturation limits — takes hours, immediately prevents OOM/GC death spirals.
  - **Identify the top 2–3 sheddable endpoints** (recommendations, analytics ingestion, CSV exports, search autocomplete) and wire a feature flag or gateway priority header so on-call responders can shed them cleanly during spikes.
  - Check whether your queues process **LIFO vs. FIFO** during overload: when a backlog is already timing out old requests at the front of a FIFO queue, switching to **CoDel / LIFO** or checking remaining request deadlines avoids wasting CPU on requests whose callers already disconnected.
- **Designing a new system:**
  - Propagate a **`Request-Criticality` header** alongside [request deadlines](./watchdog-timeouts.md) across internal hops so downstream services know which calls to drop first under stress.
  - Load-test to `≥ 2×` expected peak (verified in `prr`) to confirm the service degrades gracefully at its concurrency ceiling instead of crashing.

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Start simple (static concurrency cap + 2–3 priority tiers):** Don't build custom TCP-Vegas adaptive concurrency math on day one if a simple bounded worker/concurrency limit + gateway shedding rule already protects your core SLO.
- **Not a substitute for capacity planning:** Load shedding protects against unexpected spikes and partial outages; if you shed traffic every afternoon at peak hours, you have a capacity or architecture problem.

---

## Practical Traps

- **Shedding too late:** Rejecting a request *after* authenticating, querying three databases, and deserializing a 5MB JSON body saves almost no CPU. Shed at the edge/entry middleware.
- **Shedding health checks or admin/recovery traffic:** Accidentally dropping `/health/ready` or emergency config updates during overload causes orchestrators to kill healthy pods (see [Health Endpoint Monitoring](./health-endpoint-monitoring.md)).
- **Every team marking their requests `CRITICAL`:** Without governance (and SLO alignment), priority inflation renders priority shedding useless — reserve `CRITICAL` strictly for top risk-sorted consumer tasks (`service-level-modeling`).
- **Returning `503` that triggers aggressive client retries:** Pair load shedding with bounded client [retry budgets](./retry.md) or explicit non-retryable / `Retry-After` signaling so shed traffic doesn't bounce right back.

---

## Pairs With & Alternatives

- **Per-caller fairness & quotas:** [Rate Limiting & Throttling](./rate-limiting-and-throttling.md)
- **Isolating priority resource pools:** [Bulkhead](./bulkhead.md)
- **Deferring bursty async work:** [Queue-Based Load Leveling](./queue-based-load-leveling.md)
- **Dropping already-expired work:** [Watchdog Timeouts](./watchdog-timeouts.md)
- **Degraded response when shed:** [Fallback](./fallback.md)
