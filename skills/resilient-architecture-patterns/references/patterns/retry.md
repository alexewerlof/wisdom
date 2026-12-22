# Retry (Bounded Backoff, Jitter & Idempotency)

**Essence:** Transparently repeat failed operations to absorb **brief, transient faults** (network blips, single-node restarts, momentary lock contention, `429` throttling) without amplifying outages into self-inflicted **retry storms**.

---

## How It Works

```mermaid
flowchart LR
    C["Call Dependency"] --> R{"Transient Fault?"}
    R -->|"No (Success or 4xx)"| D["Return Result Immediately"]
    R -->|"Yes"| B{"Within Max Attempts<br/>& Retry Budget<br/>& Deadline?"}
    B -->|"Yes"| W["Sleep: Exponential Backoff + Full Jitter"] --> C
    B -->|"No"| F["Fail / Trigger Fallback"]
```

### Five Non-Negotiable Rules

1. **Retry only transient faults:**
   - **Retry:** network resets, connection refused, safe timeouts, `429 Too Many Requests` (honoring `Retry-After`), `502`/`503`/`504`.
   - **Never retry:** `400`, `401`, `403`, `404`, `422`, schema/validation errors, or deterministic business rejections.
2. **Always combine Exponential Backoff + Jitter:**
   - Fixed retry intervals synchronize every failing client into a **thundering herd** that hammers the recovering server in waves.
   - Increase delay exponentially (`base × 2^attempt`, capped at `max_delay`) and add random jitter — per AWS Builders' Library ([Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)), **Full Jitter** (`random(0, min(cap, base × 2^attempt))`) spreads retries evenly and minimizes server work.
3. **Bound attempts AND enforce a Retry Budget:**
   - Cap interactive retries tightly (**1–3 attempts**), always bounded by the caller's remaining [watchdog deadline](./watchdog-timeouts.md).
   - Add a **client-side retry budget** (e.g., retries cannot exceed **10%–20%** of total requests over a rolling window) so a sustained outage never multiplies traffic across the fleet.
4. **Retry at ONE layer, not every hop:**
   - In a 3-hop chain `A → B → C` where every layer retries 3×, 1 user request becomes **`3 × 3 × 3 = 27` requests** hitting a struggling `C` (a **retry storm**). Assign retry ownership to one layer — typically closest to the transient fault, or at the edge when propagating deadlines.
5. **Enforce Idempotency before retrying writes:**
   - A timeout does *not* prove the write didn't commit. For mutations (payments, orders, state transitions), require a client-generated **idempotency key** persisted atomically with the operation outcome so retries return the original result instead of double-executing.

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - **Audit existing retry amplification first:** Map every retry loop across browser/mobile clients, API gateways, service meshes, SDK defaults (many cloud/HTTP SDKs enable silent 3–5× retries out of the box!), and background workers. Remove redundant inner-layer retries immediately.
  - Add **jitter** to any existing fixed-delay or bare exponential retry loop — a tiny code change that eliminates recovery waves.
  - Add idempotency checks before turning on retries for any write endpoint.
- **Designing a new system:**
  - Standardize one shared retry policy library (or [Ambassador/Sidecar](./ambassador-and-sidecar.md) config) with full jitter, `Retry-After` support, retry budgets, and `4xx` exclusion.
  - Design all mutation APIs and queue consumers to be **idempotent by default**.

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Wrong tool for sustained outages:** If a dependency is down for minutes rather than milliseconds, retries just burn CPU, latency budget, and error budget. Hand off to a [Circuit Breaker](./circuit-breaker.md) or [Queue-Based Load Leveling](./queue-based-load-leveling.md).
- **Skip retries on ultra-latency-sensitive user paths** where even one retry breaches the latency SLO — prefer [Fallback](./fallback.md) or active-active hedged reads (see [Failover](./failover.md)) if the cost is justified.

---

## Practical Traps

- **Compounding multi-hop retry storms:** SDK retries + service mesh retries + frontend retries quietly multiplying load 10×–27× during an incident.
- **Retrying after the caller already gave up:** Continuing to retry a downstream call after the HTTP client disconnected wastes backend capacity.
- **Retrying non-idempotent POSTs:** Double charges, duplicate emails, duplicate order records.
- **Ignoring `Retry-After` on `429`:** Tight-looping against a rate-limited SaaS or LLM API extends lockout penalties.

---

## Pairs With & Alternatives

- **Sustained dependency failures:** [Circuit Breaker](./circuit-breaker.md)
- **Time bounds:** [Watchdog Timeouts](./watchdog-timeouts.md)
- **Async durable retries for slow recovery:** [Queue-Based Load Leveling](./queue-based-load-leveling.md)
- **Cooperating with upstream limits:** [Rate Limiting & Throttling](./rate-limiting-and-throttling.md)
