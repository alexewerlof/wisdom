# Health Endpoint Monitoring

**Essence:** Expose lightweight, purpose-built functional health endpoints that load balancers, orchestrators, and external monitors poll periodically to **detect unhealthy instances fast** and trigger automated traffic routing or recovery — without causing self-inflicted cascading restarts.

---

## How It Works

```mermaid
flowchart LR
    O["Orchestrator / Load Balancer<br/>/ External Probe"] -->|"/health/live (shallow)"| A["App Instance"]
    O -->|"/health/ready (can serve?)"| A
    O -->|"/health/startup (booted?)"| A
    A -.->|"Ready = FAIL → stop routing traffic<br/>(do NOT kill if dependency is down!)"| LB["Remove from LB Pool"]
    A -.->|"Live = FAIL → process wedged"| RS["Restart Instance"]
```

### Separate Three Distinct Probes

Conflating *"is this process deadlocked?"* with *"can this instance serve traffic right now?"* is one of the most common causes of cluster-wide outages. Separate health checks into three distinct endpoints:

| Probe | Question Answered | What It Should Check | Action on Failure |
| --- | --- | --- | --- |
| **Liveness (`/health/live`)** | Is this process alive or permanently wedged (deadlock, OOM-thrash, corrupted event loop)? | **Shallow, local-only checks** inside the process — **never** call downstream databases or external APIs! | Restart the instance. |
| **Readiness (`/health/ready`)** | Should the load balancer send live consumer traffic to this instance right now? | Local readiness (warmed caches, loaded config, open local pools, graceful shutdown drain state). Check *hard* critical dependencies only with extreme caution. | Remove from load balancer rotation (keep process alive to recover). |
| **Startup (`/health/startup`)** | Has a slow-booting app finished initializing? | Initialization complete (migrations loaded, ML model loaded into memory). | Wait before starting liveness checks (prevents infinite kill loops during slow boots). |

### Deep vs. Shallow Health Checks (and External Synthetic Probes)

- **Internal instance probes (LB / orchestrator):** Keep them **shallow and cheap** (`< 50ms`, bounded timeout, cached status if hitting a local check) so monitoring itself doesn't DDoS your service or database.
- **External synthetic monitoring (SLI/uptime probes):** Poll realistic consumer-facing functional endpoints from outside your network to verify end-to-end reachability (remembering that polling every `60s` is a time-based SLI that assumes availability across the entire 60s timeslice).

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - **Audit every existing `/health` endpoint immediately:** If an orchestrator's *liveness* probe queries a shared database or downstream API, **rip that dependency check out of liveness today** — otherwise a 10-second DB blip causes Kubernetes/ASGs to kill and restart your entire app fleet simultaneously, turning a brief hiccup into a prolonged outage!
  - Add **graceful shutdown draining** (flip `/health/ready` to `503` first, wait for LB deregistration, finish in-flight requests, then exit) to eliminate deploy-time `502` spikes.
- **Designing a new system:**
  - Ship separate `/health/live`, `/health/ready`, and (if needed) `/health/startup` endpoints in your standard service template.
  - Protect diagnostic/deep status endpoints from public internet access (never leak internal DB hostnames, library versions, or stack traces publicly).

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Near-zero cost, huge ROI:** Shallow liveness/readiness endpoints are mandatory baseline hygiene for any load-balanced service.
- **Don't build complex "dependency health graphs" inside readiness probes:** If Downstream X dies and every instance fails readiness, your load balancer removes *all* instances — breaking even endpoints that didn't need Downstream X or had a working [Fallback](./fallback.md)! Let per-dependency [Circuit Breakers](./circuit-breaker.md) handle downstream faults instead.

---

## Practical Traps

- **The Cascading Restart Loop (Deep Liveness Trap):** Shared DB hiccups → liveness fails on all 50 pods → orchestrator restarts all 50 pods at once → boot-up storm crushes the recovering DB.
- **Health check DDoS:** Expensive SQL queries running on `/health` every 2 seconds across 100 load-balancer nodes saturating database CPU.
- **Auth/cache bypass bugs:** Health endpoint returns `200 OK` from a reverse-proxy cache even while the backend app is completely dead (always disable caching on health responses: `Cache-Control: no-store`).
- **False green:** Checking only TCP port open while worker threads are completely deadlocked.

---

## Pairs With & Alternatives

- **Triggers automated traffic shift:** [Failover](./failover.md)
- **Handles downstream failures safely (without killing pods):** [Circuit Breaker](./circuit-breaker.md), [Fallback](./fallback.md)
- **Bounds check duration:** [Watchdog Timeouts](./watchdog-timeouts.md)
- **Consumer-level measurement:** `service-level-modeling` skill (SLIs)
