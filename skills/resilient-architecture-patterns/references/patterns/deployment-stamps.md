# Deployment Stamps (Cellular Architecture)

**Essence:** Deploy **multiple independent, self-contained copies ("stamps," "scale units," or "cells")** of your application stack and data stores — each serving a bounded subset of tenants or users — to **cap blast radius** and scale cleanly beyond single-instance infrastructure limits.

---

## How It Works

```mermaid
flowchart LR
    U["Consumers / Tenants"] --> R["Thin Stateless Routing Layer<br/>(Tenant → Stamp Map)"]
    R -->|"Tenants 1–500"| S1["Stamp / Cell 1<br/>(App + Cache + DB)"]
    R -->|"Tenants 501–1000"| S2["Stamp / Cell 2<br/>(App + Cache + DB)"]
    R -->|"Enterprise Tenant X"| S3["Stamp / Cell 3<br/>(Dedicated Stamp)"]
```

- Each **stamp** contains its own compute, caches, queues, and data stores sized for a fixed maximum load (e.g., `N` tenants or `M` RPS) — never shared across stamps.
- A **thin, ultra-simple routing layer** maps each incoming tenant/user to their assigned stamp (avoiding complex business logic in the shared router so the router itself doesn't become a brittle SPoF).
- **Blast-radius containment:** A bad deployment, noisy neighbor, database lockup, or regional fault inside Stamp 1 affects **only Stamp 1's tenants** (converting a 100% **service disruption** into a bounded **service degradation**).
- **Gradual rollouts fit naturally:** Deploy changes to 1 canary stamp first, verify SLIs/error budget burn, then roll across remaining stamps progressively.
- **Regional / compliance flexibility:** Place specific stamps in specific geographic regions to satisfy data-residency rules (e.g., EU/GDPR vs. US) or dedicate an isolated stamp to a massive enterprise customer.

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - **You don't need full cellular architecture overnight.** A pragmatic first step for a growing multi-tenant monolith is carving out **one dedicated stamp** for either (a) your single largest/noisiest enterprise tenant or (b) a new regulatory region (e.g., EU vs. US), using Infrastructure-as-Code templates so spinning up Stamp #2 proves reproducibility.
  - Before splitting into stamps, audit every hidden shared dependency (shared auth/IDaaS, shared analytics DB, shared global feature-flag store) — any un-isolated shared dependency caps your real fault isolation.
- **Designing a new system:**
  - Carry a **`tenant_id` / partition key** cleanly through APIs, storage, and queues from day one — even while starting on **one single stamp** — so splitting into Stamp 2 later is a configuration/routing milestone rather than a painful rewrite.
  - Keep the global routing/control plane dead simple and statically cached so existing stamps keep serving even if the control plane has an outage.

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Massive overkill for early-stage or modest-scale systems:** Managing multi-stamp IaC, schema migrations across *N* databases, cross-stamp observability, tenant rebalancing, and global reporting adds serious operational overhead (and toil if not automated).
- **Skip Deployment Stamps when:**
  - A single well-isolated multi-AZ stack with [Bulkheads](./bulkhead.md) and [Rate Limiting](./rate-limiting-and-throttling.md) comfortably meets your Lagom SLO and scale.
  - Your product requires frequent **cross-tenant joins, global transactions, or shared social graphs** across all users (stamps work best when tenants are naturally independent!).

---

## Practical Traps

- **Shared control-plane SPoF:** Making every request synchronously query a central routing database — if that central DB dies, *all* stamps go down together. Cache routing maps aggressively or encode stamp routing in DNS/subdomains/JWTs.
- **Simultaneous deploys across all stamps:** Rolling a bad migration or config change to every stamp at the same minute destroys the blast-radius benefit you paid for. Always stagger rollouts across stamps.
- **Stamp sprawl & configuration drift:** Hand-tweaking Stamp 3 differently from Stamp 1 creates snowflake pets that break during incidents. Every stamp must be stamped out identically from IaC.
- **Painful tenant rebalancing:** When one tenant outgrows its stamp, moving live stateful data to a new stamp without downtime is hard — design tenant export/migration tooling early if tenant sizes vary wildly.

---

## Pairs With & Alternatives

- **Lighter-weight in-service isolation (start here first):** [Bulkhead](./bulkhead.md)
- **Within-stamp continuity:** [Failover](./failover.md)
- **Noisy-neighbor protection inside a stamp:** [Rate Limiting & Throttling](./rate-limiting-and-throttling.md), [Load Shedding](./load-shedding.md)
- **Cross-stamp backup discipline:** [Backups & Recovery](./backups-and-recovery.md)
