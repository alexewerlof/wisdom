# Ambassador & Sidecar (Resilience Proxy)

**Essence:** Deploy a lightweight **co-located helper proxy (Sidecar / Ambassador)** or centralized **gateway proxy** alongside an application to offload cross-cutting reliability mechanisms — **timeouts, bounded retries, circuit breakers, rate limiting, failover, mTLS, and telemetry** — without modifying or duplicating complex resilience code inside every service.

---

## How It Works

```mermaid
flowchart LR
    subgraph Host["App Host / Pod (Localhost Hop)"]
        APP["Primary Application<br/>(Legacy or Polyglot Service)"] -->|"Plain localhost call"| AMB["Ambassador / Sidecar Proxy<br/>(Timeouts · Retries · Breaker · mTLS · Metrics)"]
    end
    AMB -->|"Protected outbound traffic"| EXT["Remote Dependency /<br/>3rd-Party SaaS / LLM Provider"]
```

- **Sidecar:** A co-located process/container sharing the host/pod lifecycle with the primary app for peripheral concerns (log shipping, metrics scraping, config sync, secret rotation, TLS termination).
- **Ambassador:** A specialized sidecar acting as an **outbound client proxy** on localhost. The application sends simple requests to the ambassador; the ambassador applies standardized [Watchdog Timeouts](./watchdog-timeouts.md), [Retries with Jitter](./retry.md), [Circuit Breakers](./circuit-breaker.md), [Failover](./failover.md) / [Fallback](./fallback.md), and SLI instrumentation.
- **LLM Gateway (Centralized Resilience Proxy):** The exact same concept applied to Model-as-a-Service (MaaS) APIs — a proxy handling API keys, token/RPM rate limiting, `429` retries, and cross-provider failover/fallback cleanly outside application code.

---

## Existing Systems vs. New Designs

- **Improving an existing system (Highest-Leverage Retrofit Pattern!):**
  - **Ideal for legacy, vendor, or polyglot services:** When you have an aging monolith or 5 different languages (Java, Python, Go, Node, Ruby) that lack consistent timeouts, circuit breakers, or TLS — or where touching core business code is high-risk — placing an **Ambassador proxy** (e.g., Envoy, NGINX, Caddy, or a lean local proxy) in front of outbound calls lets you harden reliability **without rewriting application logic**.
  - Start by putting an Ambassador/Gateway **only** on the single flakiest external integration (e.g., legacy ERP, payment vendor, or LLM APIs) rather than rolling out a full cluster-wide service mesh on day one.
- **Designing a new system:**
  - Decide early whether cross-cutting resilience belongs in a **shared language library** (simpler if your org runs 1–2 standard languages on your `tech-radar`) or in a **sidecar/service mesh** (justified when supporting many languages or strict zero-trust mTLS requirements).

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Don't cargo-cult a full service mesh for 5 microservices:** A full sidecar mesh adds memory/CPU overhead per pod, extra network hops, steeper debugging curves, and upgrade toil. If your org uses one language and has 6 services, a clean shared HTTP client library is far more *lagom*.
- **Skip proxies for ultra-low-latency inner loops** where even a sub-millisecond localhost serialization hop blows the latency budget, or for **business-semantic fallbacks** (a generic HTTP proxy can't know how to compute a domain-specific degraded response).

---

## Practical Traps

- **Double retries (App SDK + Proxy both retrying):** Enabling 3× retries inside the Ambassador while the app's HTTP client *also* retries 3× quietly turns every blip into a 9× retry storm. Explicitly disable retries in one layer!
- **Centralized gateway becoming a Single Point of Failure:** Unlike per-pod sidecars (whose blast radius is one instance), a shared centralized gateway (such as an LLM Gateway) sits on the critical path for every caller — make it stateless, multi-AZ active-active, and dead simple.
- **Proxy startup/shutdown race conditions:** The app starts making outbound calls before the sidecar is ready, or the sidecar shuts down before the app finishes draining in-flight requests — coordinate startup probes and graceful drain order.
- **Hidden ownership:** Nobody knows whether the app team or platform team owns proxy timeout configs when incidents hit (see [Ownership](../ownership-and-iteration.md)).

---

## Pairs With & Alternatives

- **Patterns offloaded to the proxy:** [Watchdog Timeouts](./watchdog-timeouts.md), [Retry](./retry.md), [Circuit Breaker](./circuit-breaker.md), [Rate Limiting & Throttling](./rate-limiting-and-throttling.md), [Failover](./failover.md)
- **Platform governance:** `tech-radar` skill (deciding whether a service mesh belongs in *Adopt* or *Hold* for your org size)
