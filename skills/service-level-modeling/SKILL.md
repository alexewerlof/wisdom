---
name: service-level-modeling
description: >-
  Model service boundaries, consumers, and Service Level Indicators (SLIs). Use
  when replacing CPU or vanity metrics with failure symptoms, scoping valid vs.
  total events, slicing bimodal latency percentiles, choosing SLI Compass
  measurement locations, or writing YAML Indicator specs (before setting SLOs).
---

# Service Level Modeling & SLI Design

Go from **who uses your service and what breaks for them** to **consumer-boundary Service Level Indicators (SLIs)** — never vanity dashboards.

## Core Philosophy

- **Consumer boundary, never infrastructure.** A *service* solves a consumer problem (not a microservice name). Service Levels sit at team boundaries; verify one accountable **Service Owner** with **Knowledge**, **Mandate**, and **Responsibility** (broken ownership → `ownership-audit`).
- **Symptoms over root causes.** Consumers feel failed checkouts, slow loads, or stale data — not CPU, memory, pod restarts, or DB locks. Reject vanity metrics that don't alter consumer perception, and separate operational SLIs from quarterly KPIs/OKRs.
- **Degradation AND Disruption.** Partial **Degradation** (wrong prices, stale data, slow segment) often causes greater harm on the 7-tier business impact ladder (impression → support → trust → churn → money loss → fines → existential) than total **Disruption**.
- **Valid over Total:** `SLI = Good / Valid × 100` (not `Good / Total × 100`). Exclude out-of-control invalid events (4xx client typos/bad passwords, bots, synthetic health pings) to prevent alert fatigue. Define success positively (**Upper**, **Lower**, **Range**, **No Bound**); use **SFI** (Service Failure Indicator) to surface failures first.
- **One metric per SLI; percentiles over averages.** Raw averages (`avg`) hide spikes and valleys — prefer percentiles (`P50`→`P95`/`P99`) and slice bimodal **"Crazy Bounce"** distributions (fast `GET` vs. heavy `POST`/`PUT`) by labels. Start small (1 service, 1–3 SLIs).

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Reliability Ecosystem** | [reliability-ecosystem.md](./references/reliability-ecosystem.md) | `~626 tok` | Handoffs to `slo-error-budgets`, `sre-practices`, `tdd`, `prr`. |
| **Service Modeling** | [service-modeling.md](./references/service-modeling.md) | `~1,185 tok` | Provider, Service, Consumer, Stakeholders, Tasks (JTBD). |
| **Ownership & Iteration** | [ownership-and-iteration.md](./references/ownership-and-iteration.md) | `~523 tok` | Ownership Trio (K/M/R), start-small scope, revisit cadence. |
| **Failure Analysis** | [failure-analysis.md](./references/failure-analysis.md) | `~1,289 tok` | Symptom → Consequence → Business Impact (0–100) & Risk Sort. |
| **SLI Fundamentals** | [sli-fundamentals.md](./references/sli-fundamentals.md) | `~1,720 tok` | SLI vs. SFI, Event vs. Time budgeting, Timeslices, Bounds. |
| **SLI Maturity & Location** | [sli-maturity-and-measurement.md](./references/sli-maturity-and-measurement.md) | `~1,523 tok` | SLI Compass, 4 Stages, 6 Locations, Crazy Bounce, KPI contrast. |
| **Metric & Indicator Spec** | [metric-and-indicator-spec.md](./references/metric-and-indicator-spec.md) | `~1,729 tok` | YAML `Indicator` CRD, aggregates, predicates, 4 lint rules. |
| **Quality Rubric** | [rubric.md](./references/rubric.md) | `~940 tok` | Auditing a service model and SLIs before `slo-error-budgets`. |

## Workflow: From Consumer Problem to Meaningful SLIs

When a request is vague (*"what metrics should we track?"*), always start at Step 1.

1. **Map Boundary & Owner:** Name **Provider**, **Service**, **Consumer(s)**, **Stakeholders**, **Tasks (JTBD)**, and accountable **Service Owner** (K/M/R).
2. **Risk-Sort Failures:** For each critical task, list **Degradation** and **Disruption** strictly from the consumer's view: **Symptom** → **Consequence** → **Business Impact (0–100)** & **Likelihood**, sorted by risk.
3. **Pick Compass Quadrant, Location & Budgeting:**
   - **SLI Compass** (*Synthetic vs. Organic* × *Simple vs. Complex*): Use **Synthetic** for low traffic (<100 req/mo, where 1 failure breaks a 99% organic SLO); **Simple & Organic** at gateway fits most single-team APIs; move to Complex/RUM only when ROI justifies and ownership stays single-team.
   - **6 Measurement Locations** (1 closest to user → 6 deepest): `(1)` Client/RUM → `(2)` 3rd-Party Synthetic → `(3)` Same-Cloud Cross-Account → `(4)` Edge/LB/Gateway → `(5)` Cluster → `(6)` Instance/Sidecar (*"headlamps off"* when dead).
   - **Budgeting:** **Event-based** (`Good events / Valid events × 100`, plural noun e.g. `requests`, `transactions`; adjusts to load) vs. **Time-based** (`Good timeslices / Valid timeslices × 100`, explicit slice `1s`/`60s`/`5m` + percentile, never `avg`). Prefer **Homogeneous** (1 metric) over **Heterogeneous** (2 metrics — verify timestamp correlation).
4. **Formalize `Indicator` Spec & Hand Off:**
   - Write `(COUNT <unit> WHERE <good>) / (COUNT <unit> WHERE <valid>) × 100`.
   - For formal YAML `Indicator` specs, define `spec.budgeting`, `spec.valid` (1 `metric` + optional `predicate`), and `spec.outcome` (`predicate` + `isFailure: false|true`), omitting `unit` on `bool`, labels, and ratios.
   - Verify **4 lint checks**: `valid`+`outcome` present, non-contradictory predicates, thresholds within `dataPoint.range`, strictly 1 metric (no `eq`/`ne` on `float`). *(Deep dive: [metric-and-indicator-spec.md](./references/metric-and-indicator-spec.md#4-nuances--linting-checks))*
   - Hand off validated SLIs to **`slo-error-budgets`**.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
