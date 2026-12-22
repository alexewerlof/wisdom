# Error Budgets & Burn Rate

## 1. Why Error Budgets Exist

The **error budget** is one of the core ideas behind using SLIs and SLOs to improve reliability. Instead of denying or forbidding errors, an error budget allows the system to fail within a pre-defined limit.

> **The number one enemy of reliability is change.** Yet we *need* change to improve the system. Error budgets resolve that tension by giving the team an explicit budget of acceptable failure to ship improvements while keeping consumers happy enough.

An error budget is expressed in **two distinct ways that must never be confused**: a **percentage** (relative) and an **allowance** (absolute).

---

## 2. Error Budget Percentage (Relative)

The **error budget percentage** is the complement of the [SLO Target](./slo-and-targets.md#2-slo-target), expressed as a percentage. It specifies what share of valid events (or timeslices) may fail before the SLO is violated.

$$
\text{error\_budget\_percentage} = 100 - \text{SLO}
$$

*Example:* If the SLO target is `99%`, the error budget percentage is `100 − 99 = 1%`.

---

## 3. Error Budget Allowance (Absolute)

The **error budget allowance** is the **absolute number of failures allowed** within the [Compliance Period](./slo-and-targets.md#3-compliance-period-slo-window). Its unit matches the SLI's normalized unit — e.g., `requests` for an event-based SLI or `5m_timeslices` for a time-based SLI.

**The allowance is the concrete number that burn rate consumes and that alerts watch.**

$$
\text{error\_budget\_allowance} = \text{valid events} \times \frac{\text{error\_budget\_percentage}}{100}
$$

| Quantity | Subtract (Failure Budget) | Add (Success Floor) |
| --- | --- | --- |
| **Error Budget Allowance** | Bad events / timeslices allowed | Good events / timeslices required (`valid − allowance`) |

---

## 4. Error Budget Burn Rate

**Burn rate** is the **speed at which failures consume the error budget allowance** — equivalently, the rate at which [Service Level Status (SLS)](./slo-and-targets.md#4-service-level-status-sls) drops relative to the SLO target line.

- **`1×` burn rate:** Consumes 100% of the error budget allowance over the full Compliance Period (acceptable baseline pace).
- **`2×` burn rate:** Consumes the entire error budget allowance in **half** the Compliance Period (unacceptable — at this pace, the SLO will be breached halfway through the window).

Burn rate is the **primary signal for [alerting](./alerting.md)** to detect service degradation or disruption, because it shows *how rapidly* the budget is disappearing rather than merely flagging a static threshold breach.

---

## 5. Key Practical Nuances

- **Sensitivity depends on SLI budgeting type:**
  - **Event-based SLIs** are far more sensitive to burn-rate spikes and can detect catastrophic failures (e.g., a `1000×` burn rate) almost immediately.
  - **Time-based SLIs** react more slowly because they must aggregate and evaluate over predefined timeslices.
- **Anti-pattern — Ultra-strict targets (e.g., 5-nines):** Setting an SLO target too high (such as `99.999%`, leaving only **26 seconds** of monthly budget) creates a burn rate so volatile that a single monitoring scrape lag or brief alert delay can burn the entire month's budget. Ensure your target, timeslice, and monitoring latency are mutually realistic.
