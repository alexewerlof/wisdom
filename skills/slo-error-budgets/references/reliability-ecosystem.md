# Reliability Engineering Ecosystem Map

> **Routing Rule:** Always start from the **consumer's perception of failure** — never vanity internal metrics, arbitrary "nines," or unjustified over-engineering.

| Skill | Core Scope | Trigger When | Key Handoffs |
| --- | --- | --- | --- |
| **`service-level-modeling`** | Model Provider, Service, Consumer, Task (JTBD), Ownership, Risk-Sorted Failures (degradation vs. disruption), and formal SLIs (`Good/Valid`, SLI Compass, YAML `Indicator`). | Deciding what to measure, separating symptoms from root causes, cutting vanity metrics, or formally specifying an SLI. | Hand off clean SLIs to **`slo-error-budgets`**. |
| **`slo-error-budgets`** | Realistic SLO targets (10×/9 cost), compliance windows, SLS, missing-data rules, SLO vs. legal SLA separation, error budget allowances, multi-window burn-rate alerts, and SLDs. | Setting reliability targets, negotiating SLAs, sizing error budgets, replacing static threshold alerts, or drafting an SLD. | Use **`resilient-architecture-patterns`** to bridge SLO gaps and **`sre-practices`** for adoption/playbooks. |
| **`resilient-architecture-patterns`** | Composite SLO math, Lagom 10×/9 trade-offs, and 19 vendor-neutral fault-tolerance patterns (failover, fallback, breakers, retries, timeouts, limits, queues, bulkheads, sagas, backups). | Hardening production services, wrapping flaky dependencies/LLM APIs, eliminating SPOFs, or auditing mitigation ROI. | Feed into **`tdd`** (failure modes), **`decision-record`** (10×/9 bets), and **`prr`** (drills). |
| **`sre-practices`** | 4 SRE Archetypes, 7 SLO adoption obstacles, stakeholder buy-in, true service ownership, psychological safety, toil (<50%), incident playbooks (~3× MTTR gain), docs, and training. | Rolling out SLOs, fixing delegated on-call, cutting toil, building playbooks, or running blameless postmortems. | Operationalize with **`service-level-modeling`**, **`slo-error-budgets`**, and **`prr`**. |

## Cross-Pillar Connections
- **`tdd` & `prr` (Pillar 1):** Embed consumer SLIs, composite SLO math, failure mitigations, burn-rate alerts, playbooks, and restore drills before coding (`tdd`) and before launch (`prr`).
- **`decision-record` (Pillar 1):** Record major 10×/9 architecture or failover-vs-fallback trade-offs.
- **`ownership-audit`, `org-topology-design`, `platform-strategy` (Pillar 5):** Fix structural org root causes (delegated on-call, broken Ownership Trio, tall VOD silos, ticketing walls) whenever SRE culture stalls.
