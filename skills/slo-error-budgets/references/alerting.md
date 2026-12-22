# Alerting on Service Levels

An **alert** monitors [Service Level Status (SLS)](./slo-and-targets.md#4-service-level-status-sls) to notify the [Service Owner](./ownership-and-iteration.md) when the [error budget allowance](./error-budgets-and-burn-rate.md#3-error-budget-allowance-absolute) is burning too fast.

> What is the point of setting SLIs and SLOs if we are not going to take action when the SLO is violated?

Alerting on error budget burn keeps teams ahead of unreliability before consumers experience prolonged pain or the entire compliance-period budget disappears.

---

## 1. Traditional vs. Error-Budget Alerting

| Approach | Mechanism | Trade-Offs |
| --- | --- | --- |
| **1. Traditional** | Fixed thresholds + simple look-back windows | Simple to set up, acceptable for secondary/internal signals, but noisy and prone to false alerts. |
| **2. Error-Budget Burn Rate** | Dynamic alerts triggered by the rate at which the error budget allowance is consumed | Significantly reduces false positives and alert fatigue; recommended for user-facing SLOs, though harder to implement. |

### The Burn-Rate Sensitivity Trade-Off

Choosing the burn-rate trigger balances two risks:
- **Too sensitive (too fast):** Causes false positives (paging unnecessarily) and **alert fatigue**.
- **Too slow:** The error budget allowance is already burned before anyone responds.

For deeper strategy progressions, see Google's SRE Workbook chapter on [6 alerting strategies based on SLOs](https://sre.google/workbook/alerting-on-slos/).

---

## 2. Multi-Window Burn-Rate Alerting (Long + Short Windows)

We must **not** wait until 100% of the error budget allowance is exhausted to fire an alert — by then it is too late to protect the SLO. Instead, pair a **long look-back window** with a **short look-back window** to maximize alert precision and timeliness:

### Long Look-Back Window

- Defines how far back in time we evaluate SLS to calculate the [burn rate](./error-budgets-and-burn-rate.md#4-error-budget-burn-rate).
- Triggers the alert **before** a significant portion of the error budget allowance is consumed (allowing fast-burn alerts for acute outages and slow-burn alerts for creeping degradation).

### Short Look-Back Window

- Verifies that the error budget allowance is **still burning at a bad rate right now**, immediately before firing the alert.
- Prevents stale pages when a brief spike already resolved and the system has recovered.
- **Rule of thumb:** Set the short look-back window to **`1/12th` of the long look-back window** (e.g., a `1h` long window pairs with a `5m` short window; a `6h` long window pairs with a `30m` short window).

---

## 3. Alert Policy & Playbook Pairing

An **Alert Policy** expresses the alerting condition as tool-agnostic pseudo-code tying the SLI metric, SLO target, compliance period, burn rate, and long/short windows together, which the team then translates into their observability/alerting tool (Prometheus, Datadog, Grafana, etc.).

Example policy structure:

```text
ALERT <ServiceName>_FastBurn (Page)
  IF burn_rate(SLI, long_window=1h) > <fast_burn_rate>
  AND burn_rate(SLI, short_window=5m) > <fast_burn_rate>
  THEN page <ServiceOwner> with playbook <link>

ALERT <ServiceName>_SlowBurn (Ticket / Warning)
  IF burn_rate(SLI, long_window=6h) > <slow_burn_rate>
  AND burn_rate(SLI, short_window=30m) > <slow_burn_rate>
  THEN notify <ServiceOwner> with playbook <link>
```

> **Non-Negotiable Rule:** Every alert that pages a human must link to a corresponding **playbook entry** documenting symptoms, diagnostic steps, mitigation actions, and escalation paths (see **`sre-practices`**).
