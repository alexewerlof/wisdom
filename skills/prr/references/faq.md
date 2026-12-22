# PRR FAQ & Common Pitfalls

## Frequently Asked Questions

### Do we need a dedicated SRE team to run PRRs?
No. Even in "you build it, you run it" product-team organizations without a separate SRE department, PRR works brilliantly as a **peer review** (e.g., a Staff Engineer or engineer from a neighboring team reviews the checklist with the owning team) or as a **self-assessment audited before launch**.

### Should every service go through the exact same heavy PRR?
No — calibrate rigor to **service criticality tier** (matching the Tier 1–4 impact model in `decision-record`):
- **Tier 1 / 2 (revenue-critical, customer-facing, high-blast-radius):** Full PRR with Early Engagement during `tdd`, load testing, tested restore drills, and independent sign-off.
- **Tier 3 (multi-team internal service):** Standard PRR focusing on SLOs, dependency resilience, alerts/runbooks, and safe rollback.
- **Tier 4 (low-blast-radius internal tool):** Lightweight self-check focusing on security/PII, basic alerting, and clear ownership.

### Can we run a PRR on a service that is *already* in production?
Yes! Running a PRR retroactively on mature or flaky production services is one of the fastest ways to systematically pay down operational debt and prioritize reliability epics.

### What if business pressure demands launching with an open P0 gap?
Never silently look the other way. Record the gap explicitly in the **Remediation & Accepted Risk Log**, document the exact blast radius, and require the **accountable business/engineering leader** (the Tier Approver) to sign off on the waiver in writing with a hard remediation deadline.

---

## Common Pitfalls & Mitigations

| Pitfall | How It Fails | Mitigation |
| --- | --- | --- |
| **Launch-eve gatekeeping** | PRR happens 2 days before a hard marketing launch, turning reliability engineers into "the department of No" or forcing rubber-stamp waivers. | Move to **Early Engagement**: schedule PRR kickoff alongside the `tdd` review weeks before launch. |
| **Checkbox theater (no evidence)** | Every row says "Yes" or "Done", yet alerts are untested and backups have never been restored. | Enforce the **Rule of Evidence**: require clickable links to live dashboards, runbooks, load tests, and restore logs. |
| **Static, rotting checklist** | A checklist written 4 years ago checks obsolete tools while missing today's top outage causes. | Update the PRR checklist after every major postmortem (Phase 6: Continuous Improvement). |
| **Manual toil instead of paved roads** | Reviewing the same 10 missing logging/metrics headers on 50 microservices burns out reviewers and breeds resentment. | Promote recurring requirements into shared platform templates and the `tech-radar` *Adopt* ring. |
| **Unclear ownership after launch** | Service passes PRR, launches, and 3 months later nobody knows who owns the alerts or error budget. | Require verified service-catalog ownership, on-call rotation, and escalation path as a hard P0 check. |
