# SLOs, Targets, Compliance Periods, SLS & Missing Data

---

## 1. Service Level Objective (SLO)

A **Service Level Objective (SLO)** defines the level of commitment against a specific **SLI**. It consists of two elements:
1. An **SLO Target** (percentage), and
2. A **Compliance Period** (time window).

An [SLO](https://blog.alexewerlof.com/p/slo) is a **promise toward consumers**. It indicates the minimum reliability level on the SLI that the service owner commits to provide, setting expectations and shaping [NFRs](https://blog.alexewerlof.com/p/nfr) (non-functional requirements).

- **SLO is never 100%:** The service provider needs an error budget as a margin of error to change and improve the system.
- **Higher SLO = higher cost:** The closer an SLO gets to 100%, the harder and more expensive the service is to architect and operate.

> **Best Practice:** A good SLO should be connected to an [Alert](./alerting.md) — otherwise it just makes for a nice dashboard that gathers dust.

---

## 2. SLO Target

The **SLO Target** specifies the target percentage of success (good events or good timeslices out of valid ones) in a given Compliance Period for an SLI. It is a number between `0` and `100`, typically above `95%`.

Separating the target into an **integer part** (`0–99%`) and a **fractional part** (`0–0.999%`) gives precise control over the resulting [error budget percentage](./error-budgets-and-burn-rate.md) while keeping an eye on concrete failure numbers.

### The "Nines" Shorthand

Because targets often use the digit `9`, teams commonly use these shorthand names:

| Shorthand | Target | Error Budget % |
| --- | --- | --- |
| 2-nines | `99%` | `1%` |
| 2.5-nines | `99.5%` | `0.5%` |
| 3-nines | `99.9%` | `0.1%` |
| 3.5-nines | `99.95%` | `0.05%` |
| 4-nines | `99.99%` | `0.01%` |
| 5-nines | `99.999%` | `0.001%` |

> **The 10× Cost Rule:** For every `9` you add to the target (for example, demanding `99.9%` from a service designed for `99%`), **the cost of reliability increases by roughly a factor of 10**. Always choose targets based on consumer need, historical performance, and real architectural economics — never aesthetics.

---

## 3. Compliance Period (SLO Window)

The **Compliance Period** (also called *SLO Window* or *Window*) is the period of time over which SLI successes and failures are counted to calculate the **SLS**.

There are two types of Compliance Periods:

- **Rolling:** Acts as a sliding look-back window — at any point in time, you look back exactly the duration of the Compliance Period to aggregate successes and failures.
- **Fixed (Calendar-bound):** Anchored to calendar boundaries (days, weeks, months, quarters, years).

### Forgiveness & Budget Accumulation

- **Forgiveness:** The Compliance Period controls how quickly past incidents age out. For example, if an incident happened 33 days ago, a 30-day rolling Compliance Period no longer counts it.
- **Preventing budget accumulation:** Smaller windows prevent the error budget allowance from accumulating into one huge outage. For example, a `99%` time-based availability SLO yields **432 minutes** of allowed downtime per 30-day month (which could be burned in one long 7+ hour outage), whereas the same `99%` SLO allows only **~100 minutes** of downtime per week.

### Typical Compliance Periods

| Type | Period | Purpose |
| --- | --- | --- |
| **Rolling** | `30 days` | Most typical setting for subscription services where accounts are charged every 30 days |
| **Rolling** | `28 days` | Services with weekly seasonality (news sites, online shops, etc.), because 28 days always contains exactly 4 weekends and 4 work-weeks |
| **Fixed** | `Monthly` | Services billed monthly regardless of month length (February has 28 days and March has 31, yet consumers do not perceive reliability differently across those lengths) |
| **Fixed** | `Quarterly` | Financial services where quarterly performance is how users perceive reliability |

Test candidate windows against actual traffic and error budget allowances to verify that the resulting allowed failures match consumer tolerance.

---

## 4. Service Level Status (SLS)

**Service Level Status (SLS)** quantifies the SLI at a given point in time by applying the SLI formula to observed metric data across the Compliance Period. This yields a value between `0` and `100` at any instant.

SLS makes evaluating the SLO unambiguous:

- **`SLS < SLO`:** SLO is **breached**
- **`SLS >= SLO`:** SLO is **met**

**Key distinctions:**
- **SLI** defines *how* we measure success.
- **SLO** defines the *promise / level of commitment*.
- **SLS** quantifies *actual observed performance* (not the promise).

Because SLS is a time series of data points over time, **SLS is itself a metric** — and it is the **primary signal for [alerting](./alerting.md)**.

See also: [Service Level Status](https://blog.alexewerlof.com/p/sls)

---

## 5. Missing Data Strategy

Metrics are not always continuous: a scrape can fail, a timeslice can have no traffic/data, or a measure can return nothing. **Missing data** is the absence of data points where the SLI formula expects them.

An SLO's **missing-data strategy** (`noData` boolean on the Objective spec) defines how gaps count toward the **SLS**:

| `noData` Value | Strategy | When to Use |
| --- | --- | --- |
| `true` *(default)* | Assume **success** when data is missing | Pragmatic default when a gap likely means the measurement/monitoring failed rather than the service itself (e.g., a monitoring outage). |
| `false` | Assume **failure** when data is missing | Strict choice when missing measurements are themselves a symptom of failure, so silence counts as a breach and consumes the error budget allowance. |

> **Distinct from Valid Events:** A **valid event** is an observed event that belongs in the denominator of the SLI formula; **missing data** is a value that never arrived at all.
