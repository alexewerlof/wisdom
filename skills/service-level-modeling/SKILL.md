---
name: service-level-modeling
description: >-
  Model service boundaries, consumers, Failure Matrix, SFIs, and SLIs. Use when
  facilitating workshops, replacing CPU or vendor-default metrics with failure
  symptoms, scoping valid vs. total events, slicing bimodal latency percentiles,
  choosing SLI Compass locations, or writing Indicator specs (pre-SLO).
---

# Service Level Modeling & SLI Design

Go from **who uses your service and what breaks for them** to **consumer-boundary Service Level Indicators (SLIs)** — never vanity dashboards.

## Core Philosophy

- **Consumer boundary, never infrastructure.** A *service* is a logical product feature (not a microservice/DB). Consumers include **internal teams** (IDPs/platforms), not just retail users. Confirm one accountable **Service Owner** with **K/M/R** (`ownership-audit`).
- **Failure-first & symptoms over root causes.** Start with **failures and cost** (**SFI** = `1 − SLI`, **Error Budget** = `1 − SLO`) before uptime %. Consumers feel failed checkouts or locked car boots — not CPU, memory, or DB locks. Push back on **OOTB vendor defaults** (Datadog/Grafana); budget dev work for high-precision signals. Separate SLIs from KPIs/OKRs.
- **Degradation AND Disruption.** Partial **Degradation** (wrong prices, stale data) often hurts more on the 7-tier impact ladder (impression → support → trust → churn → money → fines → existential) than total **Disruption**.
- **Valid over Total:** `SLI = Good / Valid × 100`. Exclude out-of-control invalid events (4xx typos, bots, health pings). Use **Upper**, **Lower**, **Range**, or **No Bound**.
- **One metric per SLI; percentiles over averages.** `avg` hides spikes — use `P50`/`P95`/`P99` and slice bimodal **"Crazy Bounce"** distributions (fast `GET` vs. heavy `POST`/`PUT`) by label. Start small (1 service, 1–3 SLIs).
- **Human-owned boundary.** Skills scaffold and challenge; they **never** replace consumer interviews, stakeholder cost tolerance, or on-call ownership.

## Reference Library (Progressive Disclosure)

Use the core rules below for fast answers; open at most 1–2 references matching your exact task.

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Reliability Ecosystem** | [reliability-ecosystem.md](./references/reliability-ecosystem.md) | `~700 tok` | Handoffs across reliability skills. |
| **Workshop & Facilitation** | [workshop-and-facilitation.md](./references/workshop-and-facilitation.md) | `~1,150 tok` | Pitches, AI-era accountability, vendor-default pushback, `srvlvl.com`. |
| **Service Modeling** | [service-modeling.md](./references/service-modeling.md) | `~1,185 tok` | Provider, Service, Consumer, Stakeholders, Tasks (JTBD). |
| **Ownership & Iteration** | [ownership-and-iteration.md](./references/ownership-and-iteration.md) | `~523 tok` | Ownership Trio (K/M/R), start-small scope, revisit cadence. |
| **Failure Analysis** | [failure-analysis.md](./references/failure-analysis.md) | `~1,420 tok` | 2D Failure Matrix, Symptom → Consequence → Impact (0–100). |
| **SLI Fundamentals** | [sli-fundamentals.md](./references/sli-fundamentals.md) | `~1,720 tok` | SLI vs. SFI, Event vs. Time budgeting, Timeslices, Bounds. |
| **SLI Maturity & Location** | [sli-maturity-and-measurement.md](./references/sli-maturity-and-measurement.md) | `~1,523 tok` | SLI Compass, 4 Stages, 6 Locations, Crazy Bounce, KPIs. |
| **Metric & Indicator Spec** | [metric-and-indicator-spec.md](./references/metric-and-indicator-spec.md) | `~1,729 tok` | YAML `Indicator` CRD, predicates, 4 lint rules. |
| **Quality Rubric** | [rubric.md](./references/rubric.md) | `~1,020 tok` | Auditing a service model and SLIs pre-SLO. |

## Workflow: From Consumer Problem to Meaningful SLIs

When a request is vague (*"what metrics should we track?"*), start at Step 1.

1. **Frame & Map Boundary:** For workshops, deliver engineer (AI writes code, AI can never be accountable) and leadership (accountability, data-driven decisions) pitches — [workshop-and-facilitation.md](./references/workshop-and-facilitation.md). Name **Provider**, **Service**, **Consumer(s)**, **Stakeholders**, **Tasks (JTBD)**, and **Service Owner** (K/M/R).
2. **Risk-Sort the Failure Matrix:** On *Consumers/Tasks × Providers/Services*, list **Degradation** and **Disruption**: **Symptom** → **Consequence** (failed, manual fallback, downstream friction, emotional) → **Business Impact (0–100 / cost)** & **Likelihood**.
3. **Crowdsource Symptom Metrics & Pick Location/Budgeting:**
   - Reject root-cause infra metrics and OOTB vendor defaults; flag instrumentation work needed for high precision.
   - **SLI Compass:** **Synthetic** for low traffic (<100 req/mo); **Simple & Organic** at gateway fits most APIs.
   - **6 Locations:** `(1)` RUM → `(2)` 3rd-Party Synthetic → `(3)` Cross-Account → `(4)` Edge/LB/Gateway → `(5)` Cluster → `(6)` Instance (*"headlamps off"*).
   - **Budgeting:** **Event-based** (`Good/Valid × 100`, plural noun) vs. **Time-based** (explicit slice + percentile, never `avg`). Prefer **Homogeneous** (1 metric) over **Heterogeneous**.
4. **Formalize, Calibrate & Hand Off:**
   - Write `(COUNT <unit> WHERE <good>) / (COUNT <unit> WHERE <valid>) × 100` (or **SFI** = `Bad / Valid × 100`). Use **`srvlvl.com`** to convert raw streams into windowed SFI/SLI % and map failure-cost tolerance (dollars/contracts).
   - YAML `Indicator`: `spec.budgeting`, `spec.valid` (1 `metric`), `spec.outcome` (`isFailure: false|true`); omit `unit` on `bool`, labels, ratios. Verify **4 lint checks** *(see [metric-and-indicator-spec.md](./references/metric-and-indicator-spec.md#4-nuances--linting-checks))*.
   - Hand off SFIs/SLIs to **`slo-error-budgets`** and high-cost intersections to **`resilient-architecture-patterns`**.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
