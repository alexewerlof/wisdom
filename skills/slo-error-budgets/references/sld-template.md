# Service Level Document (SLD) Template

> **Purpose:** A **Service Level Document (SLD)** makes service ownership, consumer expectations, SLIs, SLOs, error budgets, alerts, and revisit schedules explicit and discoverable (in a wiki or docs-as-code repo). Pair this document with **`tdd`** (architecture & dependency feasibility) and **`prr`** (production launch verification).
>
> Remove instructional italics once filled in. Mark unknown traffic volumes, historical baselines, or unconfirmed commitments explicitly as `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]`.

---

## 1. Ownership & Document Metadata

| Field | Value |
| --- | --- |
| **Service Name** | `[Service Name]` |
| **Service Provider** | `[System / Platform / Team Boundary]` |
| **Service Owner** | `[Named Owner / Team — holds Knowledge, Mandate, Responsibility]` |
| **Primary Consumer(s)** | `[End users / Internal team / Downstream system]` |
| **Stakeholders** | `[Product, Engineering, Legal (if SLA applies)]` |
| **Status** | `DRAFT` / `ACTIVE` / `UNDER REVIEW` *(Date: `YYYY-MM-DD`)* |
| **Revisit Schedule** | `[e.g., Quarterly / Monthly — Next Review: YYYY-MM-DD]` |
| **Linked Artifacts** | *(Links to `TDD-XXX`, `PRR-XXX`, `DR-XXX`, Dashboards, Playbooks)* |

---

## 2. Service Overview & Consumer Tasks

- **What this service solves:** *(1–2 sentences from the consumer's perspective — not internal implementation details.)*
- **Critical Consumer Task(s) (JTBD):**
  1. `[Consumer A]` → `[Task / Goal]` → `[Top Failure Symptom & Business Impact]`
  2. `[Consumer B]` → `[Task / Goal]` → `[Top Failure Symptom & Business Impact]`

---

## 3. Service Level Definitions (SLI, SLO & SLS)

### SLO-1: `[Descriptive Name, e.g., Checkout API Availability]`

| Attribute | Definition |
| --- | --- |
| **Consumer Failure Symptom Covered** | `[What the consumer sees when this breaches]` |
| **SLI (Human-Readable)** | `[e.g., Percentage of valid checkout requests returning HTTP 200–399]` |
| **SLI Budgeting & Formula** | `Event-based` / `Time-based (slice: __)` — `(COUNT <unit> WHERE <good>) / (COUNT <unit> WHERE <valid>) × 100` |
| **Technical Query / Indicator Spec** | *(Observability query or YAML `Indicator` from `service-level-modeling`)* |
| **SLO Target** | `[e.g., 99.9%]` |
| **Compliance Period** | `[e.g., 28-day Rolling / 30-day Rolling / Monthly Fixed]` |
| **Missing-Data Strategy (`noData`)** | `true` *(assume success)* / `false` *(assume failure)* — *(1-line rationale)* |
| **Target Rationale** | *(Why this target matches consumer expectations, historical baseline, dependency limits, and 10× cost trade-offs)* |
| **External SLA (if any)** | `None (internal SLO only)` — OR `[e.g., 99.5% Monthly Fixed contractual SLA with headroom below internal SLO]` |

*(Duplicate block for each additional SLO — start small with only the highest-impact consumer failures.)*

---

## 4. Error Budget Allowance & Policy

| SLO | Target | Error Budget % | Expected Valid Volume / Period | Error Budget Allowance (Concrete Units) |
| --- | --- | --- | --- | --- |
| `SLO-1` | `[99.9%]` | `[0.1%]` | `[e.g., 10,000,000 requests / 28d]` | `[10,000 failed requests / 28d]` |

### Error Budget Policy

- **When budget is healthy (`SLS >= SLO`):** Team ships product features and changes normally.
- **When budget burns too fast or is exhausted (`SLS < SLO`):** *(Explicit pre-agreed action with Product & Leadership — e.g., pause non-urgent feature releases, prioritize reliability fixes, run postmortem on top burn contributors.)*

---

## 5. Alerting & Operational Links

| SLO | Alert Strategy | Burn Rate & Windows (Long / Short) | Severity | Playbook / Dashboard Link |
| --- | --- | --- | --- | --- |
| `SLO-1` | `Multi-window burn rate` *(or Traditional)* | `Fast: __× (1h / 5m)` · `Slow: __× (6h / 30m)` | `Page` / `Ticket` | `[Playbook URL]` · `[Dashboard URL]` |

---

## 6. Open Questions & Assumptions

- `[DATA NEEDED]` *(e.g., 90-day historical baseline for valid request volume and current P99 latency)*
- `[UNVERIFIED ASSUMPTION]` *(e.g., Dependency X's real availability under peak load)*
