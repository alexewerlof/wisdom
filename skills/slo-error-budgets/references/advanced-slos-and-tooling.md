# Multi-Tiered SLOs, Cross-Team Budget Splits & Observability Tooling Rubric

Use this reference when a single blanket SLO is too coarse, when an end-to-end budget spans multiple teams, or when auditing how an observability vendor implements SLOs and burn-rate alerts.

---

## 1. Multi-Tiered SLOs (3 Patterns)

There is no rule requiring exactly one SLO target per SLI. Parameterizing either the **SLI definition** or the **SLO window** gives tighter risk control and sharper optimization focus:

| Pattern | Concrete Example | Problem It Solves |
| --- | --- | --- |
| **1. Overlapping Threshold Tiers** *(Google SLD pattern)* | **SLI:** % of sufficiently fast requests at LB.<br>**SLOs:** `90% < 400ms` (desired UX target) **AND** `99% < 850ms` (critical client timeout guarantee). | Protects a hard failure cliff (timeout) while simultaneously pushing optimization on everyday speed. Alert severity differs: breaching `850ms` pages; breaching `400ms` tickets/prioritizes. |
| **2. Operation / Query Segmentation** | **SLI:** GraphQL endpoint latency by operation type.<br>**SLOs:** `99.5% queries < 150ms`, `90% mutations < 400ms`, `95% subscriptions < 100ms`. | Avoids lumping wildly different operation profiles into one misleading target (fixes the **"Crazy Bounce"** bimodal distribution). |
| **3. Multi-Window Error-Budget Smoothing** | **SLI:** Uptime (`99%`).<br>**SLOs:** `99% / 30d` (7h 14m), `99% / 7d` (1h 40m), `99% / 1d` (14m 24s). | Prevents a team from burning its entire 30-day budget in one painful 7-hour continuous outage. When all three hold, no single day suffered >14m 24s of downtime. |

**Trade-off check:** Multi-tiered SLOs add alert-rule and reasoning complexity and require more baseline research. Start with a single SLO per SLI; introduce tiers only when a blanket target hides critical cliffs, mixes distinct operations, or allows unacceptable single-chunk outages.

---

## 2. Cross-Team Budget Allocation ("Responsible for Control")

> *"You should never be responsible for what you don't control. The reverse is also true: you should take control of what you are responsible for."* — Alex Ewerlöf

End-to-end user metrics (e.g., Mobile App + Network + Backend + DB) aggregate variables across multiple teams. Holding the frontend/mobile team alone responsible for total latency creates resentment and helpless finger-pointing.

### Worked Example: Splitting a 500ms User Latency Budget
Suppose UX research sets an end-to-end user budget of **500ms**, and current baseline latency is **602ms**:
- Mobile processing + UI render: **285ms**
- Backend API + DB: **186ms**
- Uncontrolled mobile network overhead: `602 − 285 − 186 =` **131ms**

1. **Subtract uncontrolled overhead first:** Available controllable department budget = `500ms − 131ms =` **369ms** (vs. current controllable sum of `471ms`).
2. **Compare allocation options transparently with both teams** (never by stakeholder politics):
   - *Keep backend unchanged (`186ms`):* Mobile gets `183ms` (must shrink to 64% of current latency).
   - *Keep mobile unchanged (`285ms`):* Backend gets `84ms` (must shrink to 45% of current latency).
   - *Equal proportional reduction (`369 / 471 = 78%`):* Mobile gets `222ms`, Backend gets `145ms`.
   - *Pragmatic engineering negotiation:* Inspect where local headroom actually sits (e.g., 285ms of local phone compute has more optimization room than an already-decent 186ms backend — maybe Backend targets `<180ms` and Mobile targets `<189ms`, or negotiates fallback/caching via `resilient-architecture-patterns`).
3. **Eliminate single-consumer cross-team dependencies:** If Backend depends on `Service X` owned by `Team X` *solely* as a relic of a past reorg (no other consumer), fix the structural boundary instead of managing a permanent cross-team SLO — compare **(a) Move ownership** (often fails if legacy language causes team friction), **(b) Rebuild inside consumer team**, or **(c) Merge into existing service** (often just a few files, restoring full ownership). Hand off deep boundary redesigns to **`ownership-audit`** and **`org-topology-design`**.

---

## 3. Observability Vendor SLO Evaluation Rubric

Distilled from auditing **Elastic**, **Datadog**, and **Grafana** SLO implementations. Never assume a vendor's "SLO feature" is mathematically or operationally sound out of the box — check all 10 criteria before committing:

| Criterion | What to Demand | Common Vendor Flaws to Watch For |
| --- | --- | --- |
| **1. Window Flexibility** | Custom rolling windows — specifically **`28d`** for weekly seasonality — plus calendar-bound windows if contracts demand them. | Hardcoding only `7d / 30d / 90d` (missing `28d`), or calendar weekly windows ignoring regional week-start days (Mon vs. Sun vs. Sat). |
| **2. Target Guardrails & Precision** | Block nonsensical `0%` and `100%` targets; warn loudly on 4–6 nines (`10×/9`); support `≥4` decimal places (e.g., `99.995%`). | Happily accepting `100%` SLO with `0%` budget in green, or silently truncating fractional digits beyond 3 decimals. |
| **3. Integrated Alert Creation** | Prompting/creating burn-rate alerts inside the SLO setup flow (**an SLO without alerting is just an OKR**). | Treating alerts as an optional hidden afterthought after creating a pretty dashboard. |
| **4. Configurable Short Lookback Window** | Exposing both Long and Short lookback windows (defaulting short = `1/12th` of long, tunable when alerts are flaky). | Hiding or hardcoding the short window with zero visibility or tuning controls. |
| **5. Sane Burn Defaults** | Defaulting fast-burn alerts to Google's `≤10%` error budget consumption (e.g., 2% at 14.4×, 5% at 6×). | Defaulting error-budget consumption alerts to **`100%`** (paging only *after* the entire budget is already gone!). |
| **6. Event-Based & Time-Based Parity** | First-class support for both `events` and `timeslices` budgeting without confusing jargon ("theoretical error budget"). | Hiding time-based SLIs or mislabeling SLI templates (`latency`, `availability`) as "SLI types." |
| **7. Full Success Bounds** | Native support for **Upper**, **Lower**, and **Range** bounds on metrics. | Supporting only upper-bound thresholds, forcing ugly metric inversions. |
| **8. Homogeneous vs. Heterogeneous Reality** | Check whether the tool requires 2 separate metrics (heterogeneous — standard across Elastic/Datadog/Grafana) and test timestamp correlation on short alert windows. | Blindly trusting 2-metric ratios that can produce impossible counts (`good > total`) under scrape lag. |
| **9. Org Taxonomy & IaC** | Folders, team ownership fields, custom labels, plus **Terraform** and/or **OpenSLO** support for scaling across dozens of teams. | Flat unowned SLO lists manageable only through click-ops UI. |
| **10. Pricing Sanity** | SLOs included in base observability tiers rather than locked behind Platinum/Enterprise add-on paywalls. | Charging extra for SLOs on data you already ingest — like charging extra for a car's GPS, forcing teams to hack side-tools. |

---

## 4. The SLO vs. OKR Litmus Test

Before signing off on any SLO, ask one blunt question:
> **If this SLO burns 5% of its error budget in 6 hours, who gets alerted and what playbook do they open?**

If the answer is *"nobody — we review it at the end of the quarter,"* stop calling it an SLO. You wrote a quarterly **OKR/KPI**, not a reliability commitment.
