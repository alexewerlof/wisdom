# SLI Maturity, Measurement Location, Percentiles & KPI Contrast

Use with [sli-fundamentals.md](./sli-fundamentals.md) and [metric-and-indicator-spec.md](./metric-and-indicator-spec.md) to judge SLI signal-to-noise ratio (SNR), ROI, and measurement placement.

## 1. The SLI Compass (Fidelity × Granularity)

- **Fidelity:** **Synthetic** (probes/scripts; cheap, predictable, **essential for low-traffic services** — 1 failure in 50 req/mo drops organic SLS to 98%, breaking 99% SLO; *isolate from MAU*) vs. **Organic** (real gateway/RUM traffic; highest realism, costly at high volume, noisy at low volume).
- **Granularity:** **Simple** (one endpoint/variable; cheap, clean single-team ownership, misses multi-step flows) vs. **Complex** (multi-step journey like login → cart → checkout; higher fidelity, costlier, aggregation lag, **blurs multi-team ownership**).

| Quadrant | Availability | Latency | Trade-Off |
| --- | --- | --- | --- |
| **Simple & Synthetic** *(Top-Left)* | 1m `/health` ping (% 200s). | P99 periodic `GET /health`. | **Cheapest start**; weakest user proxy. |
| **Simple & Organic** | % valid API reqs/mins at gateway. | P99 real API reqs at gateway. | ROI sweet spot for single-team APIs. |
| **Complex & Synthetic** | Scheduled Playwright checkout (% pass). | E2E simulated checkout time. | Catches flow regressions; script upkeep. |
| **Complex & Organic** *(Bottom-Right)* | RUM % sessions finishing journey. | RUM full load + render time. | **Highest realism**; highest cost/complexity. |

**Compass rules:** (1) *SNR:* fires on business-threatening incidents, and every anomaly = real incident? (2) *ROI:* start Top-Left; move Bottom-Right only when ROI justifies — step back if cost beats signal. (3) *Ownership:* keep aggregated variables inside **one team's control**.

## 2. Four SLI Evolution Stages & Business Impact Ladder

| Stage | Characteristics | Blind Spot / Next Step |
| --- | --- | --- |
| **1. Traditional** | Provider + generic chart / blind 4 Golden Signals; no consumer research. | Confuses provider with service; noisy pages. |
| **2. Consumer-Aware** | Identifies real **Consumer** & **Usage** via interviews/observation. | Knows *who* calls, not *why* or what breaks. |
| **3. Task-Aware (SFI)** | Maps **Goals → Tasks → Failures** via **Service Failure Indicator (SFI)**. | Surfaces many failures without priority. |
| **4. Business-Aware** | Traces **Symptom → Consequence → Business Impact**; risk-sorts SLIs. | Highest maturity — tied to revenue/cost. |

**7-Tier Business Impact Ladder (ascending):** (1) **Bad impression** → (2) **Support cost** → (3) **Breaching trust** (absurd price bug) → (4) **Losing potential customers** (downtime → competitors) → (5) **Direct money loss** (underpriced orders) → (6) **Legal/regulatory fines** (PII leak + missed 72h GDPR → €20M / 4% turnover) → (7) **Existential** (VW emissions). *(Incident severity sets triage urgency; SLIs use **error budget burn rate**.)*

## 3. Six SLI Measurement Locations

**1 = closest to consumer (realistic, noisier, costlier). 6 = deepest in stack (easier, more control, blind to outages).**

| # | Location | Pros | Blind Spots / Cons |
| --- | --- | --- | --- |
| **1** | **Client App (Web/Mobile/RUM)** | True end-user experience. | Uncontrollable noise (Wi-Fi, device); huge cost. |
| **2** | **3rd-Party Synthetic** (Pingdom, Datadog) | Cheaper than RUM; external check. | Drifts from real journeys; probe backbone beats users. |
| **3** | **Outside Account, Same Cloud** | Survives AZ/region loss; low ops. | **Coupled fate:** cloud outage kills monitor & service. |
| **4** | **Edge / LB / Gateway** (ALB, Istio) | Clean team-vs-internet boundary. | **False negative:** blind to DNS / edge-link failure. |
| **5** | **Inside Cluster** (Kubernetes) | Matches team control tightly. | Coupled to cluster; failover already failed. |
| **6** | **Inside Instance / Sidecar** | Easiest to collect. | Weakest signal — dead instance = **headlamps off**. |

## 4. Homogeneous vs. Heterogeneous SLIs

| Dimension | Homogeneous *(Preferred)* | Heterogeneous *(Vendor Common)* |
| --- | --- | --- |
| **Mechanism** | Filters **1 metric** for `valid`, then `good`/`bad`. | Divides **2 metrics** (`good/valid` or `bad/valid`). |
| **Pros** | Guaranteed 1:1 correlation; half storage/queries. | Cross-system events; native in Datadog/Elastic/Grafana. |
| **Cons** | Cross-system needs pre-correlation; rarely native. | **Timestamp/correlation drift** skews short alerts. |

**Rule:** Prefer **homogeneous** on one stream; when **heterogeneous**, verify tight timestamp coupling and test under spikes.

## 5. Percentiles & The "Crazy Bounce" Trap

- **Selection vs. Aggregation:** **Averages** *aggregate* a synthetic value (1.94 children) hiding spikes/canceling tails. **Percentiles** sort and *select* a real point (`P50`, `P95`, `P99`, `P1`, `P0.1`).
- **Optimization:** Inspect sorted distribution first; optimize `P50` → narrow to tails (`P95` → `P99`/`P1`) only when ROI justifies.
- **"Crazy Bounce" (Bimodal):** Sharp low-to-high jump signals mixed operations (e.g., fast `GET` + heavy `POST`/`PUT`). **Fix:** Slice by labels (HTTP verb, endpoint, operation, tenant tier) or use Multi-Tiered SLOs (`slo-error-budgets`).

## 6. SLI vs. KPI / OKR

| Dimension | KPI / OKR | SLI / SLO |
| --- | --- | --- |
| **Focus** | Business performance (MAU, revenue). | Consumer-boundary reliability (availability, latency, correctness). |
| **Scale** | Raw counts/currency. | Normalized `0–100%` (`Good / Valid × 100`) for SLS vs. SLO. |
| **Mindset** | **Shoot for the stars** (partial progress ok). | **Under-promise, over-deliver** (breach = failure). |
| **Horizon** | Quarterly (Parkinson's Law, shifting goals). | Short rolling windows (`28d`/`30d`) driving rapid response. |
| **Control** | Cross-org; rarely drives alerts. | Single **service owner**, wired to alerts. |

**Conversion:** Simplify any SLI to an exec KPI. Converting KPI → SLI adds normalization, valid scope, thresholds, compliance period, and alerting — **an SLO without alerting is just an OKR.**
