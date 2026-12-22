# Metrics, Data Points & Formal Indicator Specification

Maps raw observability **Metrics** and **Data Points** into a formal **Indicator (SLI)** with `budgeting`, `valid`/`outcome` slots, `predicates`, and linting rules.

## 1. Data Points & Metrics

A **Metric** is a time series of **Data Points**; an SLI attaches predicates giving them reliability meaning.
- **Conceptual Types:** **Boolean** (`true`/`false`); **Number** — **Count** (occurrences), **Sum** (running total), or **Rate** (count per [timeslice](./sli-fundamentals.md#time-slices-time-based-resolution), e.g., req/min).
- **`Metric` CRD Schema:**
  - `kind: Metric` *(optional inside `Indicator.spec.valid.metric`)*; `metadata.name` *(K8s-style name)*; `spec.measure` *(observability measure, e.g., `response.latency`, `request.rate`, `health-check.status`)*.
  - `spec.dataPoint`:
    - `type`: `bool` | `float` | `int` | `string`
    - `unit`: scale unit (`ms`, `req/sec`, `tokens`), rendered directly after numeric thresholds (`response.latency ≤ 500ms`). **Omit `unit`** for `bool`, **labels** (name in `measure`: `response.code`, `incident.severity`, not `200 status`), and **dimensionless ratios** (`queue.throughput_ratio > 1`).
    - `range` *(optional, `int`/`float`)*: inclusive domain bounds (`min` default $-\infty$, `max` default $+\infty$) for linting thresholds & simulation.

## 2. Embedding a Metric into an Indicator (SLI)

`kind: Indicator` embeds one metric via **Budgeting**, **Slots (`valid` + `outcome`)**, and **Predicates**.

### 2.1 Budgeting (`spec.budgeting`)
Negotiated by stakeholders and service owner from consumer perception:
- **Time-based (`spec.budgeting.time.slice`):** Slices (`1s`, `60s`, `5m`, `1h`). `spec.valid.metric.spec.aggregate` reduces slice points to good/bad. Omitting `aggregate` means strictly 1 point/slice (`response.latency ≤ 2,000`); setting it renders `IN <slice>` (`avg(response.latency IN 60s) ≤ 2,000`).
- **Event-based (`spec.budgeting.events.title`):** Evaluates each point individually; lowercase plural noun (`requests`, `jobs`, `payments`).

| Category | Supported `aggregate` Functions |
| --- | --- |
| **Sampling** | `first`, `last`, `random` (one representative point per slice). |
| **Central / Extremes** | `avg` (mean — *hides spikes/valleys*), `min`, `max`, `range` (`Max - Min`), `mode`. |
| **Percentiles** | Sort ascending, index `round(P * N / 100)`: `p99` (612 pts → `606`), `p95`, `p50` (median). |
| **Totals / Spread / Rank** | `count`, `sum`, `stddev` (same unit), `stdvar` (squared unit), `topk` / `bottomk`. |

### 2.2 Slots (`spec.valid` and `spec.outcome`)
- **`spec.valid` (required):** Carries the single `metric` + optional narrowing `predicate` (omitted → `ALL <unit>`).
- **`spec.outcome` (required `predicate`, never a metric):** Evaluates that same metric; `isFailure` chooses the complementary count:
  - `isFailure: false` *(default — successes)*: $\text{SLI} = \frac{\text{success}}{\text{valid}} \times 100$
  - `isFailure: true` *(failures; $\text{good} = \text{valid} - \text{failure}$)*: $\text{SLI} = \frac{\text{valid} - \text{failure}}{\text{valid}} \times 100$

Canonical formula: `(COUNT <unit> WHERE <good>) / (COUNT <unit> WHERE <valid>) x 100`. `isFailure` **never rewrites the predicate** — it flips good/bad interpretation (prefer `true` when tracking rare failures):
```text
# isFailure: false -> (COUNT requests WHERE response.latency ≤ 2,000) / (ALL requests) x 100
# isFailure: true  -> ((ALL requests) - (COUNT requests WHERE response.latency ≤ 2,000)) / (ALL requests) x 100
# valid.predicate  -> (COUNT requests WHERE response.code == 200) / (COUNT requests WHERE response.code > 0) x 100
```

### 2.3 Predicates (`predicate`)
Hard-coded operands; **one operator** per predicate:

| Predicate | `dataPoint.type` | Rules |
| --- | --- | --- |
| `eq`, `ne` | `bool`, `string`, `int` | 1 operand. **No `float`** (precision error). `bool`/`string` never carry units. |
| `lt`, `le`, `gt`, `ge` | `int`, `float` | 1 operand; renders localized with unit (`≤ 500ms`, unitless `≤ 2,000`). |
| `and`, `or` | `int`, `float` | Range (`lt`\|`le`) + (`gt`\|`ge`). **`and`**: `ge`/`gt` < `le`/`lt`; **`or`**: `ge`/`gt` > `le`/`lt`. |
| `matches`, `notmatches` | `string` | `{ pattern, flags? }`. Substring default (`^`/`$`), renders `=~`/`!~`, single-quote YAML (`'^\d{3}$'`). |

## 3. Concrete YAML Indicator Examples

**Ex 1 — Upper Bound (event-based, `float` + `unit`, `< 500ms`):**
```yaml
kind: Indicator
metadata: { name: api-latency-sli }
spec:
  budgeting: { events: { title: requests } }
  valid:
    metric:
      metadata: { name: resp-latency }
      spec: { measure: response.latency, dataPoint: { type: float, unit: ms } }
  outcome: { predicate: { lt: 500 } }
```

**Ex 2 — Range / Lower Bound (event-based, `int` + `range`, HTTP `[200, 400)`):**
```yaml
kind: Indicator
metadata: { name: api-http-sli }
spec:
  budgeting: { events: { title: requests } }
  valid:
    metric:
      metadata: { name: resp-code }
      spec: { measure: response.code, dataPoint: { type: int, range: { min: 100, max: 511 } } }
  outcome: { predicate: { and: { ge: 200, lt: 400 } } } # Lower bound: gt: 0 (e.g., jobs.finished)
```

**Ex 3 — Failure Counting (`isFailure: true`) + Regex (`string`):**
```yaml
kind: Indicator
metadata: { name: non-fatal-errors-sli }
spec:
  budgeting: { events: { title: errors } }
  valid:
    metric:
      metadata: { name: error-log }
      spec: { measure: log, dataPoint: { type: string } }
  outcome: { isFailure: true, predicate: { matches: { pattern: '^fatal', flags: i } } } # Bool: eq: true
```

**Ex 4 — Time-Based + Percentile (`time.slice` + `aggregate: p99`):**
```yaml
kind: Indicator
metadata: { name: api-p99-sli }
spec:
  budgeting: { time: { slice: 60s } }
  valid:
    metric:
      metadata: { name: health-lat }
      spec: { measure: response.latency, dataPoint: { type: float, unit: ms }, aggregate: p99 }
  outcome: { predicate: { le: 2000 } } # Omit aggregate for 1 pt/slice probes (e.g., eq: 200)
```

## 4. Nuances & Linting Checks

Validate every proposed SLI against four failure modes:
1. **Missing `valid` or Empty `outcome`:** `valid` (with `metric`) is required as denominator; `outcome` requires a `predicate` for one complementary count (`failure = valid - success`).
2. **Impossible Predicate Combinations:** Flag contradictory `valid.predicate` vs. `outcome.predicate` — e.g., `valid: { predicate: { ge: 500 } }` with `outcome: { predicate: { and: { gt: 100, lt: 500 } } }` (empty intersection).
3. **Predicate Thresholds Outside `dataPoint.range`:** E.g., `range: [100, 511]` with `gt: 1000` is trivially always false/true — flag any out-of-range operand.
4. **Strictly One Metric Per SLI:** `valid` and `outcome` must filter one metric. If success lives on another measure (e.g., *jobs added* vs. *finished*), **correlate into one measure first** — separate series rarely align.
