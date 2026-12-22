# SLI Fundamentals

## Service Level Indicator (SLI)

A **Service Level Indicator (SLI)** defines how [consumers](./service-modeling.md#consumer-service-consumer) perceive the reliability and health of a [service](./service-modeling.md#service).

- The **SLI** defines *how* we measure reliability from the consumer's view.
- The **SLO** defines the level of commitment against that SLI.
- The **SLS** (Service Level Status) quantifies the actual service level at a point in time by plugging observed metric values into the SLI formula.

SLIs are normalized to a percentage between `0` and `100`:

$$
\text{SLI} = \frac{\text{Good}}{\text{Valid}} \times 100
$$

Common SLIs include **availability**, **latency**, **yield**, **durability**, **correctness**, and **freshness**.

See also: [Service Level Indicators](https://blog.alexewerlof.com/p/sli), [What are good events?](https://blog.alexewerlof.com/p/sli-good), and [Valid vs. Total](https://blog.alexewerlof.com/p/valid-vs-total).

---

## Service Failure Indicator (SFI)

The **Service Failure Indicator (SFI)** is the inverse of the SLI — it calculates the percentage of **failures** rather than successes.

SFI is useful during analysis because the reliability of a service is often clearer and easier to reason about when we think of it as the **absence of failure**.

---

## SLI Budgeting: Event-Based vs. Time-Based

SLI budgeting defines what is tallied as good/bad and valid in the SLI formula. There are two strategies:

- **Event-based SLI:** Counts the percentage of good **events** (using raw event counts across the compliance period).
- **Time-based SLI:** Counts the percentage of good **timeslices** (aggregating metric data points inside small timeslices across the compliance period).

| Dimension | Event-Based | Time-Based |
| --- | --- | --- |
| **Use when** | Consumers perceive reliability by events | Consumers perceive reliability by time |
| **Counts** | Good events | Good timeslices |
| **Advantage** | More accurately adjusts to the amount of load | More forgiving toward the negative impact of failed events |
| **Formula** | $\frac{\text{Good events}}{\text{Valid events}} \times 100$ | $\frac{\text{Good timeslices}}{\text{Valid timeslices}} \times 100$ |
| **Implementation** | Evaluate each metric data point against the SLI predicate | Aggregate multiple data points per timeslice (e.g., percentile, average, min, max, sampling), then calculate the percentage of good timeslices |

See also: [Time-based vs. Event-based SLIs](https://blog.alexewerlof.com/p/time-based-vs-event-based)

---

## SLI Formulas

Depending on the budgeting strategy, where $T$ is the compliance period:

### Event-Based Budgeting

$$
\text{SLI} = \frac{\sum_{t \in T} \text{events}_{\text{good}}(t)}{\sum_{t \in T} \text{events}_{\text{valid}}(t)} \times 100
$$

Count the number of good events and divide by the number of valid events in the compliance period $T$.

### Time-Based Budgeting

$$
\text{SLI} = \frac{\sum_{t \in T} \text{timeslice}_{\text{good}}(t)}{\sum_{t \in T} \text{timeslice}_{\text{valid}}(t)} \times 100
$$

Count the number of good timeslices and divide by the number of valid timeslices in the compliance period $T$.

---

## Time-Slices (Time-Based Resolution)

A **timeslice** specifies the time resolution for time-based SLIs.

- Typical timeslices are `1s`, `60s` (1 minute), `600s` (10 minutes), or `3600s` (1 hour).
- There is no rule requiring a timeslice to be ≥ 1 second — `10ms` is valid if that is how consumers perceive service reliability.
- Time-based SLIs aggregate metric data over each timeslice to mark the whole timeslice as success or failure.

### Resolution & Aggregation Caveats

- **Sampling reduces resolution:** Probing an endpoint every `60s` to check availability assumes the endpoint remained available for the entire 60 seconds.
- **Avoid averages:** Comparing the average of data points against a threshold hides spikes and valleys in the data. Prefer [percentiles](https://github.com/alexewerlof/percentile) instead (for example, calculating P99 latency every 5 minutes uses a `5 × 60 = 300s` aggregation window).

---

## Valid vs. Total Events

Although **total** is often assumed to be the denominator in the SLI formula, there is a critical difference between **valid** and **total** ([Valid vs. Total](https://blog.alexewerlof.com/p/valid-vs-total)):

1. **You are not responsible for what you cannot control** (see [Ownership](./ownership-and-iteration.md)).
2. **Including invalid data points in alerts causes unnecessary pages and alert fatigue.**

Defining **valid** deliberately scopes the SLI for two reasons:
- **Focus the optimization effort** on traffic/operations that matter to consumers.
- **Clarify responsibility and control** (e.g., excluding malformed client traffic or unauthenticated bot probes when those are outside the service's commitment).

> **Note:** Missing data (values that never arrived due to a scrape failure or gap) is distinct from valid vs. invalid events — missing data is governed by the SLO's missing-data strategy.

### Common Event Units

Use a **plural, lowercase** noun for the event unit so formulas read naturally. Do not confuse the **event unit** (e.g., `requests`) with the **metric unit** (e.g., `milliseconds`, `bytes`).

| Event | Use Case |
| --- | --- |
| `requests` | Count each request to an API endpoint |
| `messages` | Used in messaging and streaming use cases |
| `operations` | Every time a consumer performs an operation |
| `downloads` | Every time a file is downloaded |
| `sessions` | Useful for media streaming services |
| `transactions` | All-or-nothing checkouts, payments, or data mutations |

Estimating expected **daily valid event volume** lets you see how many events are allowed to fail during the compliance period once an SLO target is chosen.

---

## Success & SLI Bounds

In the SLI formula, **success** is a positive declaration grounded in consumer perception of the service level. Success falls into four bound types:

- **Upper Bound:** Successful when the value is *below* a threshold (e.g., latency `< 500ms` via `lt: 500` or `le: 500`; values above mark failure).
- **Lower Bound:** Successful when the value is *above* a threshold (e.g., throughput `> 15` via `gt: 15` or `ge: 15`, or high worker utilization; values below mark failure).
- **Range Bound:** Successful when the value falls *within* a specific window (e.g., HTTP status `[200, 399]` or temperature between `-10°C` and `+43°C`).
- **No Bound:** A binary subset of time or events (e.g., a "successful minute" where the site is reachable, or `eq: true`).

> **Key Philosophy:** Success must always be a **positive indicator** reflecting desired behavior from the consumer's perspective. If a definition of "good" does not impact how a consumer perceives the service, it is a **vanity metric** — drop it.
