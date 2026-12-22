# Pre-Review Quality & Anti-Slop Rubric (PRR)

Run this audit on a completed or in-progress PRR before declaring a service `READY` for production.

---

## Blockers (Must Fix Before `READY`)

1. **Verifiable evidence for every `Pass`?**
   - *Fail if:* Checklist rows say "Yes", "Done", or "Handled by cloud provider" without links to actual dashboards, IaC, load test results, alert rules, or runbooks.
2. **Zero unaddressed P0 Launch Blockers?**
   - *Fail if:* Critical gaps (no rollback, untested backups on stateful data, missing auth/PII controls, single point of failure breaking target SLO, no alerting/on-call) remain open without remediation or explicit accountable leadership waiver.
3. **SLOs grounded in real dependency bounds & load tests?**
   - *Fail if:* SLO numbers are copy-pasted boilerplate (`99.99%`) not verified against dependencies (`tdd`) or actual load/overload testing.
4. **Alerts are actionable & paired with runbooks?**
   - *Fail if:* Paging alerts fire on noisy internal symptoms without clear triage/mitigation runbooks.
5. **Non-Adopt Tech Radar stack risks addressed?**
   - *Fail if:* Service relies on experimental or deprecated tech (`tech-radar` *Assess/Hold*) in production without an approved `decision-record` and on-call expertise.

---

## Warnings (Should Improve)

1. **30-Second Readiness Card complete?** Tier, open P0 count, waivers, and linked `tdd` / `decision-record` / SLD immediately scannable.
2. **Anti-slop check:** Flag generic AI assurances (*"auto-scaling handles all traffic spikes"*, *"Kubernetes ensures zero downtime"*) that ignore connection pools, cold starts, database bottlenecks, or bad deployments.
3. **Proportionality check:** Flag over-engineering if Tier 1 heavyweight checks are blocking a trivial Tier 4 internal script.

---

## Audit Output Format

1. **Readiness Verdict:** `READY FOR PRODUCTION` | `BLOCKED (N P0 gaps)` | `INCOMPLETE EVIDENCE`
2. **P0 Launch Blockers:** Concrete missing controls or unproven claims.
3. **Slop & False-Safety Flags:** Statements relying on magic cloud/framework assumptions without verification.
4. **Platform / Tech Radar Feedback:** Recurring gaps that should become paved-road defaults instead of one-off fixes.
