# Cache-Aside & Stale-Read Resilience

**Essence:** Load frequently read data on demand into a fast cache outside the primary data store — cutting origin load, tightening read latency SLIs, and enabling **stale-read fallback** so consumers keep getting served even when the upstream database or API goes down.

---

## How It Works

```mermaid
flowchart LR
    C["Service / Proxy"] -->|"1. Check cache"| CA["Cache (Edge / Redis / Local)"]
    CA -->|"Hit (or stale-if-error)"| C
    CA -.->|"2. Miss"| DB["Primary Data Store / Origin"]
    DB -->|"3. Return data"| C
    C -->|"4. Populate cache + TTL + Jitter"| CA
```

1. **Read path:** Check the cache first. On a **hit**, return immediately. On a **miss**, fetch from the primary data store, write into the cache with a bounded TTL, and return.
2. **Resilience upgrade (`stale-if-error` & `stale-while-revalidate`):**
   - Instead of throwing away an entry the instant its TTL expires, keep a **stale grace window**.
   - **`stale-while-revalidate`:** Serve the slightly stale value instantly while refreshing asynchronously in the background (hiding origin latency spikes from consumers).
   - **`stale-if-error`:** If the origin fails or times out, serve the stale cached entry as an automatic [Fallback](./fallback.md) (just like the Varnish news-site example serving articles when the backend died).

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - **Highest-leverage zero-code win:** Put an HTTP reverse proxy or CDN with `Cache-Control: stale-while-revalidate, stale-if-error` in front of read-heavy public/catalog endpoints — cuts origin load dramatically and protects availability during backend outages with minimal code changes.
  - Before adding Redis in front of a slow SQL query, verify whether a missing database index or a tiny in-process local cache (with 30–60s TTL) solves 90% of the pain without operating a new distributed system.
- **Designing a new system:**
  - Explicitly define **freshness tolerance** per data domain (catalog metadata can be stale for 5 minutes; account balances and inventory locks cannot).
  - Build **stampede protection** and **strict tenant/PII key scoping** into your caching helper from day one.

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Skip caching when:**
  - Data must be strictly consistent/real-time (financial balances, auth revocation, seat reservations) — serving stale data here causes **worse degradation than an outage** (e.g., selling items at wrong lower prices).
  - Workload is write-heavy or every query has a unique uncacheable key (low hit rate adds latency and complexity with no load reduction).
- **Don't treat the cache as a primary data store:** Assume the cache can vanish completely at any moment; your system must survive a **cold cache** without entering a death spiral.

---

## Practical Traps

- **Cache stampede (thundering herd):** A single hot key expires under 5,000 RPS → all 5,000 misses slam the database at the same millisecond → DB collapses. Mitigate with **request coalescing (`singleflight`)**, **random TTL jitter** (so keys planted during a deploy don't expire simultaneously), or background refresh.
- **Cold-cache overload:** Cache restarts empty (or new region spins up) and 100% of read traffic hits an origin database sized only for 5% cache misses. Protect the origin with [Rate Limiting](./rate-limiting-and-throttling.md), [Load Shedding](./load-shedding.md), or pre-warming.
- **Cross-tenant PII leakage:** Caching private responses (including **semantic LLM caches**) without scoping the key strictly to `(tenant_id, user_id, ...)` leaks one user's private data to another.
- **Cache-failure cascading outage:** Calling Redis with a 30-second timeout and no [Circuit Breaker](./circuit-breaker.md) turns a cache hiccup into a full app outage — keep cache timeouts ultra-short (e.g., `10–50ms`) and fail gracefully to origin (bounded by load limits).

---

## Pairs With & Alternatives

- **Stale-data degradation philosophy:** [Fallback](./fallback.md)
- **Protecting origin during cold cache / misses:** [Load Shedding](./load-shedding.md), [Rate Limiting & Throttling](./rate-limiting-and-throttling.md)
- **Fast cache failure detection:** [Watchdog Timeouts](./watchdog-timeouts.md), [Circuit Breaker](./circuit-breaker.md)
- **Write-side decoupling counterpart:** [Queue-Based Load Leveling](./queue-based-load-leveling.md)
