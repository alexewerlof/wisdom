# Failover

**Essence:** Shift load from a failing primary system to one or more **redundant systems of the same type (replicas)** to preserve seamless **service continuity** and minimize downtime — directly raising parallel availability in [Composite SLO math](../composite-slo-and-tradeoffs.md#1-composite-slo-serial-vs-parallel-dependencies).

Unlike [Fallback](./fallback.md) (which uses a *different* solution to keep essential functionality alive in a degraded state), **Failover aims for zero consumer-visible degradation**.

See also: [Failover](https://blog.alexewerlof.com/p/failover)

---

## How It Works

```mermaid
flowchart LR
    C["Consumer"] --> D{"Health Check<br/>& Traffic Router"}
    D -->|"Normal"| P["Primary System"]
    D -.->|"Primary fails:<br/>Auto-switch"| S["Secondary Replica(s)<br/>(Same Type)"]
    P -.->|"Recovers:<br/>Switch back"| D
```

1. The **primary system** serves load while one or more **secondary replicas** share load or stand ready.
2. An **automatic fault-detection mechanism** (see [Health Endpoint Monitoring](./health-endpoint-monitoring.md)) observes health continuously.
3. On failure, traffic switches automatically to the secondary — buying time for engineers or automation to recover the primary.
4. Once healthy, the primary resumes serving load.

### Three Core Dimensions

| Dimension | Option A | Option B | Key Trade-Off |
| --- | --- | --- | --- |
| **Load handling** | **Active-Active** (all replicas serve live load; enables *hedged requests* returning the fastest replica to tighten latency SLOs; global active-active across regions is sometimes called the *Geode* topology) | **Active-Passive / Standby** (secondary takes load only on failure) | Active-active avoids cold-start surprises and idle capacity; active-passive avoids cross-region latency or active-active write-conflict complexity. |
| **Readiness** | **Hot** (secondary already running, ready immediately — or minimal warm nodes that autoscale on switch) | **Cold** (hibernated/unprovisioned; must spin up compute and sync state before serving) | Hot protects continuity at higher ongoing cost; cold is cheaper but stretches recovery time (compare against your SLO/RTO). |
| **Primary handling** | **Hard** (immediately kill/restart primary — fast for stateless compute) | **Soft / Graceful** (drain traffic while leaving primary alive to diagnose and repair) | Hard failover is risky on stateful databases/queues; soft failover preserves forensic state and prevents corruption. |

### Real-World Examples

- **Multi-AZ Active-Active (High-ROI Default):** Running stateless app instances across multiple Availability Zones behind a load balancer, or using multi-AZ managed queues/stores. One of the cheapest, highest-leverage ways to raise availability.
- **Multi-Region Active-Passive Hot Failover (Stockholm → Ireland):** Serving Scandinavian users primarily from Stockholm with hot standby servers in Ireland via DNS failover. Because a stateful downstream database stayed in Stockholm (multi-region DB replication wasn't justified by cost or team mandate), failing over to Ireland added cross-region round-trip latency — an explicitly accepted trade-off that kept Stockholm as the preferred active primary.

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - Start by spreading stateless compute across **multiple Availability Zones** behind existing load balancers before even discussing multi-region failover.
  - Refactor hidden local state (in-memory sessions, local disk uploads) into external stores so existing instances can actually fail over cleanly.
  - Verify your failover path in staging/production via scheduled failover drills — DNS TTLs and stale connection pools often break assumed failover.
- **Designing a new system:**
  - Keep application tiers **stateless by default** so active-active multi-AZ failover is nearly free.
  - Place stateful dependencies in the same fault-domain strategy as the compute tier, or explicitly accept and budget for cross-region latency if they stay single-region.
  - Check regulatory data-residency boundaries (e.g., **GDPR**) before choosing failover regions.

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Skip failover when:** Your consumer SLO and profit margin don't justify redundant infrastructure and automation complexity (sometimes [Fallback](./fallback.md) or explicitly accepting brief downtime is wiser).
- **Avoid premature multi-region or multi-cloud:** Multi-cloud hot failover (e.g., AWS → GCP) is almost always overkill outside hyperscalers. Multi-region active-active (*Geode*) demands globally distributed stateful storage, conflict resolution, and high engineering cost — justify it with the [10×/9 rule](../composite-slo-and-tradeoffs.md#2-lagom-slo--the-109-cost-reality) first.

---

## Practical Traps

- **Hidden shared fate:** Failing over stateless compute to another region while a stateful database, auth provider, or bad config deploy remains shared between both regions leaves you with false redundancy (or brutal cross-region latency).
- **Cold standby that can't scale under full load:** A warm standby with 2 nodes that fails to autoscale fast enough collapses the moment 100% of production traffic shifts over.
- **Hard failover on stateful clusters:** Abruptly terminating a primary database node risks split-brain or un-replicated transaction loss.
- **Assuming failover replaces backups:** Replicas faithfully replicate `DROP TABLE`, bad migrations, and corrupted data — see [Backups & Recovery](./backups-and-recovery.md).

---

## Pairs With & Alternatives

- **Cheaper alternative / safety net:** [Fallback](./fallback.md)
- **Trigger mechanism:** [Health Endpoint Monitoring](./health-endpoint-monitoring.md), [Watchdog Timeouts](./watchdog-timeouts.md)
- **Blast-radius isolation:** [Deployment Stamps](./deployment-stamps.md), [Bulkhead](./bulkhead.md)
- **Data corruption protection:** [Backups & Recovery](./backups-and-recovery.md)
