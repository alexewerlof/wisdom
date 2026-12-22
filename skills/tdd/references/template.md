# TDD-0: [Technical Design Document Title]

> Duplicate with next ID (`TDD-XXX`), delete blockquotes, and follow [AI-Era Guidelines](./ai-era-guidelines.md) (diagrams, tables, and concrete numbers over prose). Lifecycle: `DRAFT` → `PROPOSED` (schedule review session) → `APPROVED` | `REJECTED` | `CLOSED`.

## 30-Second Architecture Card

| Field | Value |
| --- | --- |
| **Service / Capability (1 sentence)** | *(What it does and the business value delivered)* |
| **Status / Dates** | `DRAFT` · Created `YYYY-MM-DD` / Updated `YYYY-MM-DD` |
| **Tier** | `Tier 1` / `Tier 2` / `Tier 3` / `Tier 4` *(same impact-radius model as `decision-record`)* |
| **Owner(s) & Contributors** | `@first.last, ...` |
| **Stakeholders / Approvers** | `@first.last, ...` *(reviewers & sign-off owners)* |
| **Target SLO & Peak Load** | *(e.g., `99.95%` availability, `150 avg / 2,000 peak req/sec`)* |
| **Non-Adopt Tech Choices** | *(None, or list tech outside `tech-radar` Adopt ring + DR link)* |
| **Related Docs** | *(Parent `PRD` / `Six-Pager`, `DR-XXX`, `PoC`, `PRR`, `SLD`)* |

---

## Objectives & Open Questions

> State the sign-off required to move to `APPROVED` and the exact unresolved questions needing decisions in review.

- **Review Goal:** ...
- **Open Questions:** ...

---

## Context, Purpose & Scope

### Context & Purpose
> *Raison d'être*, business value, and organizational ecosystem fit — written clearly for readers outside your immediate team.

### Goals & Non-Goals
- **Goals:** *(Concrete technical/product outcomes this design commits to)*
- **Non-Goals:** *(Explicitly out-of-scope capabilities and deferred work)*

---

## Architecture, Dependencies, Data Flow & APIs

### Dependencies
| Dependency | Direction | Hosting / Region | AuthN / AuthZ | Criticality / Impact if Down |
| --- | --- | --- | --- | --- |
| *(Service / Store)* | Upstream / Downstream | *(Cloud / On-prem)* | *(mTLS, OAuth2, IAM)* | *(Hard fail / Degraded / Async)* |

### Architecture
> Define data boundaries, domain model / aggregate roots, interfaces, and stores.

```mermaid
flowchart LR
    Client["Client / Upstream"] --> API["Service API"]
    API --> DB[("Primary Data Store")]
    API --> Bus["Event Stream / Queue"]
```

### Data Flow
> Critical happy-path and asynchronous flows.

```mermaid
sequenceDiagram
    participant C as Caller
    participant S as Service
    participant D as Data Store
    C->>S: Request
    S->>D: Read / Write
    D-->>S: Result
    S-->>C: Response
```

### APIs & Event Contracts
> Exposed APIs/event schemas, design rationale, and link to OpenAPI/GraphQL/Protobuf/Avro draft.

---

## Technology Choices (Tech Radar Check)

> Flag **any** technology outside your organization's `tech-radar` **Adopt** ring and justify it (or link its `decision-record`).

| Component | Stack & Runtime | Tech Radar Ring | Rationale / Related DR |
| --- | --- | --- | --- |
| *(Component A)* | *(Lang, DB, cache, K8s)* | `Adopt` / `Trial` / `Assess` | *(Why it fits; link DR if non-Adopt)* |

---

## Failure Scenarios & Service Level Objectives (SLOs)

### Failure Scenarios
> Cover broker/DB outage, duplicate requests (idempotency), data drift, AZ loss, downstream timeout/backpressure, and bad deploy rollback.

| Failure Scenario | Blast Radius / Impact | Detection (Alert / Metric) | Recovery & Mitigation |
| --- | --- | --- | --- |
| *(e.g., DB primary failover)* | *(Brief write errors)* | *(Error rate / latency alert)* | *(Retry w/ jitter, read replica)* |
| *(e.g., Duplicate event)* | *(Double charge risk)* | *(Idempotency key metric)* | *(Idempotent consumer by event ID)* |

### Component Availability, SLO Math & Load
> A service cannot out-of-the-box exceed its critical serial dependencies (serial SLOs multiply). Motivate higher targets via multi-region, caching, async buffering, or graceful degradation.

| Critical Dependency / Component | Published / Expected Availability | Notes |
| --- | --- | --- |
| *(e.g., Managed SQL, Multi-AZ Compute)* | `99.99%` | *(Zone-redundant, single region)* |

- **Target Service SLO(s):** *(e.g., `99.9%` availability / 28d rolling; `p99 < 250ms` — link SLD if maintained)*
- **Traffic & Storage:** Avg `X req/sec` · Peak `Y req/sec` *(burst profile)* · Growth `Z GB/mo` · Retention `N yrs`

---

## Security, Privacy, Rollout & Observability

- **Security & Privacy:** AuthN/AuthZ boundaries, PII/sensitive data classification, encryption (in transit / at rest), data retention/deletion, key threat assumptions.
- **Rollout & Observability:** Incremental rollout (canary, feature flags, rollback path), golden SLIs/dashboards, structured logs/traces, burn-rate alerts & playbooks *(trigger early `prr` engagement for Tier 1–3)*.

---

## Meeting Notes, Decisions, Glossary & References

- **Meeting Notes** *(bring ≥2 owning-team members so one takes notes)*: `YYYY-MM-DD`: ...
- **Decisions & Follow-ups** *(track companion `decision-record` / `prr` actions)*: `YYYY-MM-DD`: ...
- **Glossary** *(minimize acronyms)*: `Term` — plain-English definition.
- **References:** Parent PRD/Six-Pager, DRs, API specs, PoC findings, PRR checklist.
