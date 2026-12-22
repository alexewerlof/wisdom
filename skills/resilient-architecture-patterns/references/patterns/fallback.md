# Fallback

**Essence:** Switch to a **different type of solution** to keep **essential functionality alive** in an intentionally **degraded state** when the primary fails — turning a full service disruption into cost-effective service degradation.

Where [Failover](./failover.md) uses redundant replicas of the *same* system for seamless continuity, **Fallback trades full quality for continuity** at a fraction of the cost and is frequently layered *behind* failover as a last resort.

See also: [Fallback](https://blog.alexewerlof.com/p/fallback)

---

## How It Works

```mermaid
flowchart LR
    C["Consumer"] --> R{"Primary Healthy?"}
    R -->|"Yes"| P["Primary System<br/>(Full Experience)"]
    R -.->|"No (Auto or Manual)"| F["Fallback Path<br/>(Degraded Essential Capability)"]
```

1. The primary system serves normal traffic while a simpler/cheaper fallback path stands ready.
2. When the primary fails (detected manually or automatically via a [Circuit Breaker](./circuit-breaker.md) or [Watchdog](./watchdog-timeouts.md)), load shifts to the fallback.
3. Fallback buys time to repair the primary (potentially creating acceptable manual cleanup work afterward).
4. Once healthy, traffic returns to the primary.

### Failover vs. Fallback

| Dimension | Failover | Fallback |
| --- | --- | --- |
| **Mechanism** | Same type of system (replica) | Different solution or degraded mode |
| **Consumer Experience** | Seamless | Noticeable **service degradation** (better than outage) |
| **Automation & Toil** | Heavily automated | Manual switching or post-incident cleanup is often acceptable |
| **Usage Frequency** | Transparently handles routine node/AZ faults | **Last resort** — never a routine crutch |

### Four Degradation Axes

1. **Limited Functionality:** Preserve core tasks while dropping non-essential features (e.g., Windows Safe Mode, skipping personalization widgets).
2. **Poor / Stale Data:** Serve cached or partial critical data (e.g., mobile offline mode, reverse proxy serving stale pages).
3. **Lower Performance:** Slower latency or lower throughput while keeping essential paths working (e.g., hitting origin DB directly if cache dies).
4. **Higher Unit Cost:** Use a pricier backup only during emergencies (e.g., secondary payment processor with higher transaction fees).

> **Not a Fallback:** A *"down for maintenance"* banner is **not** fallback because the consumer cannot complete their task — it is an explicitly accepted outage.

### Homogeneous vs. Heterogeneous & Manual vs. Automated

- **Decouple lifecycles:** *Change is the #1 enemy of reliability.* A **heterogeneous** fallback (different tech/process) — or a lifecycle-decoupled homogeneous fallback (keeping the previous deprecated service version warm during a risky rewrite) — avoids failing simultaneously from the same bad deploy or misconfiguration.
- **Automation ROI is often low:** Because fallback runs rarely and often spans different tech or human workflows, manual switching is frequently cheaper and more accurate than brittle automation.

### Real-World Examples

- **News Media (Varnish + Paywall Bypass):** When the backend died, Varnish served stale cached articles beyond its 5-minute TTL. When another team's paywall API failed, Varnish bypassed the paywall and exposed articles for free rather than showing *"We cannot verify if you've paid!"*
- **Premium Online Sales (Human Fallback):** Capturing customer phone numbers early allowed staff to manually call buyers whenever checkout broke — pushing order completion near `100%` even when site availability was `< 98%`.
- **API Circuit-Breaker Responses (Netflix):** **Fail Fast** (reject immediately to protect recovery), **Fail Silent** (return empty/`null` for optional widgets), or **Custom Fallback** (build degraded output from local cache/cookies).

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - Audit every downstream dependency and classify each as **hard-critical** vs. **optional** — wrap optional calls (analytics, recommendations, paywalls, enrichment) in **Fail Silent** or static defaults first; this often yields huge availability gains in days.
  - Add a reverse-proxy/CDN `stale-if-error` fallback in front of read-heavy legacy endpoints (zero code changes to the legacy app).
  - For high-value, low-volume flows, design a simple **manual operational fallback** (playbook + human workflow) before spending months building redundant infra.
- **Designing a new system:**
  - Explicitly design every external dependency's fallback mode during `tdd` (*Fail Fast*, *Fail Silent*, *Stale Cache*, or *Alternate Provider*).
  - Keep fallback paths structurally decoupled from primary deployment/configuration pipelines so one bad release can't break both.

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Great fit when:** Failover is too costly or infeasible (stateful/vendor-locked), RTO is flexible, and degraded functionality preserves core business value.
- **Skip fallback when:** The consumer cannot tolerate degraded accuracy (e.g., serving wrong e-commerce prices can be *worse* than an outage), or when maintaining an untested fallback path costs more than simply failing cleanly and fixing the primary faster.

---

## Practical Traps

- **Silent rot & false confidence:** Because fallback runs rarely, automated fallbacks break silently due to schema drift or forgotten credentials. **Test fallbacks like fire alarms** (scheduled drills, game days, chaos testing).
- **Normalizing degradation:** Leaning on fallback every week hides a broken primary and burns teams out on manual reconciliation toil.
- **Homogeneous shared fate:** Putting fallback logic inside the same crashing process or reading from the same downed config store means both die together.

---

## Pairs With & Alternatives

- **Seamless alternative:** [Failover](./failover.md)
- **Trigger mechanisms:** [Circuit Breaker](./circuit-breaker.md), [Watchdog Timeouts](./watchdog-timeouts.md)
- **Read fallback substrate:** [Cache-Aside](./cache-aside.md)
- **Legacy retrofit layer:** [Ambassador & Sidecar](./ambassador-and-sidecar.md)
