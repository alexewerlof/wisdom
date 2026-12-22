# Circuit Breaker

**Essence:** Monitor calls to a remote dependency and **temporarily stop sending traffic** when failures cross a threshold — preventing cascading failures, protecting caller threads/connections, and giving the struggling dependency room to recover.

Popularized by Michael Nygard (*Release It!*), Martin Fowler, and Netflix's API resilience work ([Making the Netflix API More Resilient](https://netflixtechblog.com/making-the-netflix-api-more-resilient-a8ec62159c2d)).

---

## How It Works

```mermaid
stateDiagram-v2
    [*] --> Closed
    Closed --> Open: Failure / slow-call rate exceeds threshold
    Open --> HalfOpen: Cooldown timer expires
    HalfOpen --> Closed: Probe request(s) succeed
    HalfOpen --> Open: Probe request fails
```

1. **Closed (Normal):** Calls pass through while the breaker tracks recent outcomes (infrastructure errors + [watchdog timeouts](./watchdog-timeouts.md)) over a rolling window.
2. **Open (Tripped):** Once failures exceed the threshold (above a minimum call volume so 1 failure out of 1 doesn't trip it), calls short-circuit immediately without touching the broken dependency, executing one of three responses:
   - **Fail Fast:** Return an error immediately so caller resources stay free and the dependency can recover.
   - **Fail Silent:** Return empty/`null` for non-essential features (recommendations, analytics).
   - **Custom Fallback:** Serve cached/local/degraded output (see [Fallback](./fallback.md)).
3. **Half-Open (Probing):** After a cooldown timer, a **small bounded number of probe requests** test recovery. Success closes the breaker; failure trips it back to **Open** and resets the timer.

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - Start only at the **flakiest, slowest, or least-trusted external boundaries** (third-party payment/shipping/SaaS APIs, LLM/MaaS providers, historically unstable internal dependencies) — don't spray breakers on every internal helper call.
  - If the legacy codebase is hard to modify, inject circuit breaking transparently via a proxy or sidecar ([Ambassador & Sidecar](./ambassador-and-sidecar.md) / LLM Gateway).
  - Run in **shadow / metrics-only mode** first to observe when it *would* have tripped before enabling active short-circuiting.
- **Designing a new system:**
  - Pair every remote client wrapper with **Watchdog Timeout + Circuit Breaker + explicit Open behavior** (*Fail Fast / Fail Silent / Custom Fallback*).
  - Scope one breaker **per dependency or critical endpoint** (and isolate pools via [Bulkheads](./bulkhead.md)) so a failing secondary service never trips core checkout.
  - For AI/LLM workloads, place per-provider circuit breakers in an **LLM Gateway** to fail over cleanly between providers or degrade to a smaller model when a provider suffers outages or `429` storms.

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Skip circuit breakers when:**
  - Calling a local or co-located resource with no shared failure domain.
  - Low-traffic, simple internal paths where an explicit [watchdog timeout](./watchdog-timeouts.md) + [load shedding](./load-shedding.md) already prevents resource exhaustion without tuning rolling failure windows and cooldowns.
  - Writing stateful/asynchronous workflows where buffering in a [queue](./queue-based-load-leveling.md) handles downstream downtime far more cleanly than shedding calls synchronously.

---

## Practical Traps

- **Counting `4xx` client errors as dependency failures:** Just like **Valid vs. Total** in SLIs, bad user input (`400`, `401`, `404`) does *not* mean the dependency is down. Count only `5xx`, connection failures, and timeouts.
- **Missing underlying timeouts:** Without a [watchdog timeout](./watchdog-timeouts.md), a hung dependency ties up every thread before the breaker even sees a failure.
- **Half-Open thundering herd:** Releasing 100% of queued traffic the instant the cooldown ends knocks a barely recovered service right back down. Cap Half-Open concurrency tightly.
- **One global breaker across unrelated endpoints:** Letting a broken `/analytics` endpoint trip the breaker for `/payments`.
- **Silent configuration drift:** Untuned minimum-volume thresholds trip falsely during low-traffic overnight hours (e.g., 2 errors out of 3 requests at 3 AM).

---

## Pairs With & Alternatives

- **Required foundation:** [Watchdog Timeouts](./watchdog-timeouts.md)
- **What to return while Open:** [Fallback](./fallback.md)
- **Short transient faults (before tripping):** [Retry (Backoff, Jitter & Idempotency)](./retry.md)
- **Pool containment:** [Bulkhead](./bulkhead.md)
- **Legacy retrofit:** [Ambassador & Sidecar](./ambassador-and-sidecar.md)
