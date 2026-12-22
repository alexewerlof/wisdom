# Quality & Anti-Slop Rubric (SLOs, SLAs & Error Budgets)

Run this audit on any proposed SLO, SLA boundary, error budget calculation, alert policy, or Service Level Document (SLD) before publishing or signing off in a `prr`.

---

## Blockers (Must Fix)

1. **No `100%` SLOs or unjustified ultra-strict targets?**
   - *Fail if:* An SLO target is `100%`, or demands 4–5 nines (`99.99%` / `99.999%`) without justifying the 10×-per-nine architectural cost, verifying dependency bounds, and confirming the monthly allowance isn't shorter than monitoring/alert latency (e.g., 26 seconds/month at 5-nines).
2. **Error Budget Percentage and Allowance kept distinct and concrete?**
   - *Fail if:* Error budget is left only as an abstract percentage (`0.1%`) without calculating the concrete **Error Budget Allowance** in normalized units (`requests`, `minutes`, `timeslices`) over the chosen Compliance Period.
3. **Every SLO connected to actionable alerting and a playbook?**
   - *Fail if:* An SLO exists only on a reporting dashboard with no alert wired to it (**an unalerted SLO is just an OKR**), an alert defaults to firing only at `100%` budget exhaustion, or a paging alert has no playbook entry.
4. **Missing-data strategy (`noData`) explicitly chosen?**
   - *Fail if:* Gaps in metric collection (scrape failure, zero traffic) are left undefined or confused with invalid events.
5. **Internal SLOs separated from contractual SLAs (with headroom)?**
   - *Fail if:* Internal team commitments are mislabeled as legal SLAs, or an external SLA is as strict as (or stricter than) the internal SLO defending it.
6. **Agreed Error Budget Policy, Control Alignment & Accountable Service Owner named?**
   - *Fail if:* Nobody knows what happens when the error budget runs out, a team is held accountable for uncontrollable cross-team/network variables without budget splitting, or no accountable owner with knowledge, mandate, and on-call responsibility is named.

---

## Warnings (Should Improve)

1. **Compliance Period matches consumer perception & seasonality?** Flag `30d` rolling on strongly weekly-seasonal consumer products where `28d` rolling (4 weekends + 4 work-weeks) fits better, or overly long windows that let huge single-chunk outages accumulate (consider a Multi-Tiered `1d`/`7d`/`30d` window).
2. **Burn-rate alerting uses paired Long + Short windows & sane vendor config?** For user-facing SLOs, check that the short window (~1/12th of long window) is explicit and tunable, and verify vendor SLO defaults (precision, bounds, heterogeneous metric lag, OpenSLO/Terraform governance).
3. **Single blanket target hiding bimodal cliffs?** Flag one latency SLO covering both hard client timeouts and everyday UX targets, or mixing fast queries with slow mutations (consider Multi-Tiered SLOs).
4. **Revisit schedule defined?** Flag SLDs without an explicit revisit date/cadence — SLOs are meant to be iterated, not set and forgotten.
5. **Underlying SLI verified consumer-visible?** If the SLI looks like an internal infrastructure metric or vanity metric, send it back through `service-level-modeling`.

---

## Audit Output Format

1. **Verdict:** `READY TO PUBLISH` | `BLOCKED (N issues)` | `NEEDS DATA / STAKEHOLDER ALIGNMENT`
2. **Blockers:** Concrete math, target realism, alerting, SLA headroom, or ownership issues to fix.
3. **Warnings:** Window choice, short-window alert tuning, revisit cadence, or upstream SLI quality notes.
4. **Next Step:** Hand off to `sre-practices` (buy-in & playbooks) or `prr` (production readiness audit).
