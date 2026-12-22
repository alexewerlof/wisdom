# Rate Limiting & Throttling

**Essence:** Control how fast requests or resource consumption happen — both **server-side** (protecting shared backends, enforcing per-tenant fairness, capping third-party/LLM spend) and **client-side** (capping outbound parallelism to avoid exhausting local sockets/memory or triggering upstream `429` storms).

---

## How It Works

```mermaid
flowchart LR
    subgraph Client["Client-Side Rate / Concurrency Control"]
        Q["Work Items (e.g. 10k)"] --> P["Bounded Worker Pool<br/>(e.g. max 5 in-flight)"]
    end
    P -->|"Smoothed traffic"| G{"Server-Side Limiter<br/>(Token Bucket / Sliding Window)"}
    G -->|"Within quota"| S["Backend Service"]
    G -.->|"Over quota"| R["429 Too Many Requests<br/>+ Retry-After header"]
```

### Server-Side Throttling Algorithms

| Algorithm | Mechanism | Burst Handling | Memory & Best Fit |
| --- | --- | --- | --- |
| **Token Bucket** | Tokens refill at a steady rate up to bucket capacity; each request consumes a token. | Allows controlled short bursts, then smooths to steady rate. | `O(1)` per key. Best default for most APIs. |
| **Leaky Bucket** *(Queue)* | Requests enter a bounded queue and drain at a flat output rate; overflow is rejected. | Eliminates bursts into a constant stream. | Protects fragile backends with strict steady-rate ceilings, adding slight queuing delay. |
| **Fixed Window Counter** | Counts requests in fixed buckets (e.g., `:00–:59`). | **Boundary flaw:** up to `2×` limit can pass across a window edge. | Simplest (`O(1)`), fine for coarse quotas where edge spikes don't hurt. |
| **Sliding Window Counter** | Weighted blend of previous and current window counts. | Eliminates fixed-window boundary bursts. | Near-exact accuracy at `O(1)` memory (avoids storing every request timestamp). |

### Client-Side Concurrency Capping

Unbounded async fan-out on the client (e.g., `Promise.allSettled(items.map(fetchItem))` across thousands of records) causes two immediate failures (see Alex Ewerlöf's [Async Map with Limited Parallelism / `cap-parallel`](https://github.com/alexewerlof/cap-parallel)):
1. **Local resource exhaustion:** Thousands of concurrent calls pin memory, file descriptors, and TCP sockets until settled.
2. **Self-inflicted `429` throttling:** Bursting an upstream API trips rate limits and degrades reliability for everyone.

Using a tiny fixed worker pool / semaphore pulling lazily from a queue keeps local memory flat and smooths outbound calls cleanly.

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - **Add edge rate limiting first (no app rewrite):** Put Token Bucket limits at your existing API gateway, CDN, or reverse proxy keyed by **authenticated tenant/API key** (with a fallback IP limit for unauthenticated endpoints like `/login`).
  - **Audit batch jobs & scripts:** Wrap existing unbounded `Promise.all` / parallel worker scripts in a concurrency cap before they keep tripping internal or third-party APIs.
  - Ensure `429` responses include a clear `Retry-After` header so polite clients back off instead of retrying immediately.
- **Designing a new system:**
  - Define **multi-layered limits**: per-tenant fairness quota + global safety ceiling + cost-weighted limits (e.g., tokens/min for LLM endpoints, query cost for GraphQL/search).
  - Explicitly choose **fail-open vs. fail-closed** if your distributed counter store (e.g., Redis) goes down — or back it with a coarse in-process local limiter as fallback.

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Don't build globally exact distributed counters unless billing requires it:** Exact real-time synchronization across dozens of nodes adds latency and creates a central SPoF. Local per-node quotas or async-replicated counters are usually *lagom* for stability protection.
- **Rate limiting alone does not prevent overload:** Even when every caller stays inside its quota, aggregate traffic or slow downstreams can still saturate your server — pair with [Load Shedding](./load-shedding.md).

---

## Practical Traps

- **Keying only by IP address:** Throttles an entire office, university, or mobile carrier behind shared NAT because of one noisy user.
- **Ignoring request cost heterogeneity:** Allowing 100 RPS of cheap `GET /status` and 100 RPS of heavy `POST /export-pdf` under the same flat counter.
- **Silent fail-open during Redis outage:** One Redis blip turns off rate limiting globally right when abuse or bursts hit.
- **Retrying `429` without backoff:** Clients that immediately retry `429` responses double gateway CPU load during throttling events.

---

## Pairs With & Alternatives

- **Real-time saturation protection:** [Load Shedding](./load-shedding.md)
- **Smoothing bursty async work:** [Queue-Based Load Leveling](./queue-based-load-leveling.md)
- **Well-behaved callers:** [Retry (honoring `Retry-After`)](./retry.md)
- **Resource pool isolation:** [Bulkhead](./bulkhead.md)
- **Legacy edge enforcement:** [Ambassador & Sidecar](./ambassador-and-sidecar.md)
