# Production Readiness Review (PRR) Checklist

> **Rule of Evidence:** Every `Pass` item must point to a concrete artifact (dashboard URL, repo link, load test report, runbook, or `tdd` / `decision-record` link). Never mark `Pass` on verbal assurances alone.

## 30-Second Readiness Card

| Field | Value |
| --- | --- |
| **Service & Criticality Tier** | `[Service Name]` — `Tier 1` / `Tier 2` / `Tier 3` / `Tier 4` |
| **PRR Phase / Status** | `ENGAGEMENT` / `ANALYSIS` / `REMEDIATION` / `READY` / `CONTINUOUS` |
| **Service Owner & PRR Reviewer(s)** | `@owner` / `@reviewer` |
| **Target Launch / Audit Date** | `YYYY-MM-DD` |
| **Open Launch Blockers (P0)** | `N` *(must be `0` to mark `READY`)* |
| **Accepted Risks / Waivers** | *(None, or count + approver)* |
| **Linked Artifacts** | *(Links to `TDD-XXX`, `DR-XXX`, `SLD`, `Tech Radar` exceptions)* |

---

## 1. Architecture, Dependencies & Failure Tolerance

| Check | Status (`Pass` / `Gap` / `N/A`) | Evidence / Remediation Link |
| --- | --- | --- |
| Current architecture diagram and data flow exist (linked `tdd`) and match what is actually deployed. | | |
| No unmitigated Single Points of Failure (SPoFs) that violate the target SLO (multi-AZ / failover tested). | | |
| Every upstream and downstream dependency has explicit timeouts, bounded retries with exponential backoff + jitter, and circuit breakers/fallbacks. | | |
| Non-critical dependencies degrade gracefully rather than taking down core user journeys. | | |
| Data consistency, idempotency (for duplicate requests/events), and schema migration compatibility (backward/forward safe) are verified. | | |
| Any technology outside the `tech-radar` *Adopt* ring has an approved `decision-record` and an operational support plan. | | |

---

## 2. SLIs, SLOs & Error Budgets

| Check | Status | Evidence / Remediation Link |
| --- | --- | --- |
| User-centric Service Level Indicators (SLIs) are defined (availability, latency percentiles, correctness/freshness). | | |
| Realistic Service Level Objectives (SLOs) are agreed with consumers (documented in `tdd` / SLD) and mathematically feasible given critical dependencies. | | |
| Error budget policy is agreed (what happens when error budget burns too fast: freeze feature launches, prioritize reliability). | | |

---

## 3. Observability & Actionable Alerting

| Check | Status | Evidence / Remediation Link |
| --- | --- | --- |
| Golden signals (latency, traffic, errors, saturation) are instrumented and visible on a service health dashboard. | | |
| Structured logs (free of secrets/PII) and distributed tracing propagate correlation IDs across service boundaries. | | |
| Alerts are symptom-based (e.g., multi-window SLO burn-rate alerts) rather than noisy cause-based alerts; alert fatigue is actively pruned. | | |
| Every paging alert links directly to a tested runbook explaining impact, triage steps, and immediate mitigation. | | |

---

## 4. Capacity Planning, Load & Overload Protection

| Check | Status | Evidence / Remediation Link |
| --- | --- | --- |
| Expected average load, peak bursts, and 12-month growth projections are quantified (from `tdd`). | | |
| Load / stress testing has been executed at ≥ 2× expected peak (or target burst factor), identifying the true bottleneck. | | |
| Overload protection is in place: rate limiting, load shedding, queue depth bounds, and autoscaling limits/quotas verified. | | |
| Resource requests/limits (CPU, memory, DB connections, file descriptors) are tuned to prevent cascading failures or OOM loops. | | |

---

## 5. Release Engineering & Change Management

| Check | Status | Evidence / Remediation Link |
| --- | --- | --- |
| Deployments are automated via CI/CD with progressive rollouts (canary / blue-green / percentage ramp) rather than big-bang flips. | | |
| Fast, tested rollback procedure exists (including safe handling of database/config changes) and completes within the SLO recovery budget. | | |
| Configuration changes and feature flags are versioned, audited, and decoupled from code deploys where appropriate. | | |
| Infrastructure is defined as code (IaC) and reproducible across staging and production. | | |

---

## 6. Security, Privacy & Compliance

| Check | Status | Evidence / Remediation Link |
| --- | --- | --- |
| Principle of least privilege applied to service identities, IAM roles, network policies, and database accounts. | | |
| Secrets are managed via a secret store (never hardcoded in code/config) with a documented rotation mechanism. | | |
| Encryption in transit (TLS/mTLS) and at rest verified; PII retention, deletion, and audit logging meet compliance rules (e.g., GDPR). | | |
| Dependency vulnerability scanning, container/image scanning, and threat/risk assessment (from `decision-record`) are green. | | |

---

## 7. Data Durability, Backup & Disaster Recovery

| Check | Status | Evidence / Remediation Link |
| --- | --- | --- |
| RPO (Recovery Point Objective) and RTO (Recovery Time Objective) are defined and match business requirements. | | |
| Automated backups are enabled **and a restore drill has actually been tested** (untested backups do not count). | | |
| Regional or zone disaster-recovery plan is documented and ownership is clear. | | |

---

## 8. On-Call, Ownership & Operational Readiness

| Check | Status | Evidence / Remediation Link |
| --- | --- | --- |
| Clear service ownership and escalation path (team, Slack/chat channel, PagerDuty/on-call rotation) are registered in the service catalog. | | |
| On-call engineers (and SREs, if shared support) have completed architecture walkthrough / game-day training and hold required production access. | | |
| Incident response & blameless postmortem process is established to feed production lessons back into this checklist. | | |

---

## Remediation & Accepted Risk Log

| ID | Category | Severity (`P0 Blocker` / `P1 Fast-Follow` / `P2 Accepted Risk`) | Description | Owner | Due Date / Sign-Off |
| --- | --- | --- | --- | --- | --- |
| PRR-1 | *(e.g., Backup)* | `P0 Blocker` | *(Restore drill not yet executed)* | `@name` | `YYYY-MM-DD` |
