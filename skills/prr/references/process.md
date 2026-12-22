# PRR Process & Evolving Engagement Models

Based on Google's [The Evolving SRE Engagement Model](https://sre.google/sre-book/evolving-sre-engagement-model/), PRR works best both as a **structured 6-phase workflow** for individual services and as an **organizational governance model** that matures over time.

## The 6 PRR Phases

```mermaid
flowchart LR
    E["1. Engagement<br/>(Align scope & owners)"] --> A["2. Analysis<br/>(Run PRR checklist)"]
    A --> R["3. Refactoring / Remediation<br/>(Fix P0 landmines)"]
    R --> T["4. Training<br/>(Runbooks & game days)"]
    T --> O["5. Onboarding / Launch<br/>(Ramp traffic & on-call)"]
    O --> C["6. Continuous Improvement<br/>(Postmortems -> update checklist)"]
    C -.-> A
```

1. **Engagement:** Service owners and reviewers (SRE / Staff / Platform) align on scope, service criticality tier, launch timeline, and expectations.
2. **Analysis:** Walk through [checklist.md](./checklist.md) examining architecture (`tdd`), dependencies, SLIs/SLOs, observability, load, security, and release paths to uncover reliability landmines.
3. **Refactoring / Remediation:** Fix `P0` launch blockers before exposing production traffic (e.g., adding timeouts/retries, eliminating SPoFs, setting up canary rollbacks, proving backup restores).
4. **Training:** Build shared operational muscle — write and verify runbooks, walk through failure modes, and run tabletop or chaos game days.
5. **Onboarding / Launch:** Ramp production traffic incrementally, verify dashboards and alerts under real load, and activate on-call support.
6. **Continuous Improvement:** Feed lessons from real incidents and blameless postmortems back into the service *and* into the organization's PRR checklist and `tech-radar`.

---

## Evolving Your Org's PRR Maturity (Three Stages)

Organizations typically scale PRR governance through three stages:

### Stage 1: Simple PRR Model (Reactive / Pre-Launch)
- **How it works:** Reviewers evaluate a service right before launch or SRE handoff using the checklist.
- **Limitation:** Uncovering deep architectural flaws (e.g., non-idempotent writes, single-region coupling, unsupported databases) late in delivery causes painful delays or political pressure to waive critical risks.

### Stage 2: Early Engagement Model (Proactive / Design-Time)
- **How it works:** Operational reviewers engage *during* the `tdd` and `decision-record` phases, long before code freezes.
- **Benefit:** Eliminates architectural reliability flaws while changes are still cheap lines on a diagram instead of months of rewritten code.

### Stage 3: Frameworks & Paved Platforms (Scale by Default)
- **How it works:** Instead of manually auditing every microservice from scratch, the organization encodes PRR standards directly into shared internal platforms, starter templates, CI checks, and `tech-radar` *Adopt* components (e.g., standard observability SDK, automated canary deploys, managed multi-AZ databases).
- **Benefit:** Teams using the paved road satisfy 70–80% of the PRR automatically, reserving human review bandwidth for genuinely novel or high-tier risks.
