# Quality & Anti-Slop Rubric (Service Level Modeling)

Run this audit on a service model and its proposed SLIs before handing them off to `slo-error-budgets`, `tdd`, or `prr`.

---

## Blockers (Must Fix)

1. **Consumer, Task (JTBD), and Service boundary explicit?**
   - *Fail if:* Metrics are proposed for an internal microservice or infrastructure component without naming who the consumer is, what task they perform, and what capability the service provides.
2. **Symptoms separated from internal root causes?**
   - *Fail if:* Proposed SLIs measure internal component health (e.g., CPU, memory, pod restarts, queue internals) instead of consumer-visible failure symptoms tied to business impact.
3. **Zero vanity metrics?**
   - *Fail if:* A proposed "good" definition does not change how a consumer perceives the service, is unactionable, or cannot be measured continuously.
4. **Valid events separated from Total where control boundaries matter?**
   - *Fail if:* Events outside the service owner's control (which cause alert fatigue) are dumped uncritically into the denominator without examining `valid` vs. `total`.
5. **Single metric per SLI & logically sound predicates?**
   - *Fail if:* An SLI combines two uncorrelated metrics, omits `valid` or `outcome.predicate`, uses `eq`/`ne` on `float`, uses contradictory `valid`/`outcome` predicates, or puts thresholds outside `dataPoint.range`.
6. **Accountable Service Owner confirmed?**
   - *Fail if:* No owner is named, or ownership is visibly broken (team lacks knowledge, mandate, or on-call responsibility).

---

## Warnings (Should Improve)

1. **Time-based aggregation uses averages or unexamined bimodal data?** Flag `aggregate: avg` — averages hide spikes and valleys; recommend percentiles (e.g., P50 → P95/P99). If a single latency metric mixes heterogeneous operations (e.g., fast `GET` and slow `POST`/`PUT` creating a **"Crazy Bounce"**), slice by label before setting thresholds.
2. **Stuck at Stage 1 (cookie-cutter) or measured too deep inside the stack?** Flag blind 4-Golden-Signal rebrands with no consumer research, or **inside-instance / sidecar** availability probes (*"driving with the headlamps off"* when the instance dies). Move measurement left toward the consumer boundary or justify the trade-off explicitly on the **SLI Compass**.
3. **Low-traffic organic SLI or unverified heterogeneous correlation?** Flag organic percentage SLIs on very low-volume services (e.g., <100 events/month, where 1 failure breaks a 99% SLO — recommend synthetic probes) and 2-metric **heterogeneous** SLIs whose timestamps may drift across lookback windows.
4. **Degradation overlooked in favor of outage only?** Check whether partial degradation (wrong prices, stale data, high latency for a consumer subgroup) carries higher business risk on the 7-tier business impact ladder than total disruption.
5. **Trying to model everything at once or confusing KPIs with SLIs?** Flag sprawling models with dozens of SLIs or aspirational quarterly OKRs masquerading as operational SLIs; start small with the highest-impact consumer failures (risk-sorted).
6. **Event unit vs. Metric unit confusion?** Ensure event units are plural countable units (`requests`, `jobs`) and metric units are omitted on booleans, labels (e.g., HTTP status codes), and dimensionless ratios.
7. **Vendor-default convenience bias or unvalidated assumptions?** Flag metrics chosen solely because Datadog/Grafana emits them out of the box (call out if dedicated instrumentation is needed for high alert precision), and flag AI-guessed consumer tasks or cost tolerances lacking human validation (`[DATA NEEDED]`).

---

## Audit Output Format

1. **Verdict:** `READY FOR SLO SETTING` | `BLOCKED (N issues)` | `NEEDS CONSUMER DISCOVERY`
2. **Blockers:** Concrete boundary, symptom, vanity-metric, or predicate issues to fix.
3. **Warnings:** Aggregation, degradation coverage, scope, or unit improvements.
4. **Handoff Readiness:** Confirm SLIs are ready for `slo-error-budgets` (targets, compliance periods, error budgets, alerts, and SLD).
