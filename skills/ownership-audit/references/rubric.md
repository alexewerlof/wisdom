# Ownership Audit Rubric

Run this audit on any team charter, service boundary, metric/KPI assignment, or DevOps/SRE operating model.

---

## Blockers (Must Fix)

1. **Split Knowledge / Mandate / Responsibility triad (any of the 6 broken archetypes)?**
   - *Fail if:* Builders lack deployment/architecture mandate (*Foot Soldier*), carry zero on-call accountability (*Teenager*), or push operational cleanup onto a black-box ops team (*Baby Parent*), or managers/architects dictate choices without context or on-call pain (*Monkey with a Gun* / *Gambler*).
2. **Team held accountable for variables it cannot control?**
   - *Fail if:* An SLI, SLO, or KPI bundles uncontrolled third-party networks, upstream teams' latency, or business demand without subtracting/isolating uncontrolled factors or negotiating explicit shared budgets.
3. **Orphan single-consumer dependency locked in another team?**
   - *Fail if:* Service X serves *only* Team A yet lives in Team B solely due to historic reorgs or language preferences, forcing perpetual handover friction instead of Move / Rebuild / Merge.
4. **Gatekeeping narrow titles blocking normal flow?**
   - *Fail if:* Separate Release Managers, black-box QA sign-off gates, or ticket-gated Ops teams block competent engineers from shipping and owning production end-to-end.

---

## Warnings (Execution Risks)

1. **Autonomy without the 3 companion safeguards?** When granting full ownership, verify the team also has (a) strategic alignment (`tech-strategy`), (b) objective SLO commitments (`slo-error-budgets`), and (c) sustainable cognitive-load support (`platform-strategy`).
2. **Accountability vs. Responsibility confusion?** Clarify who keeps the service running day-to-day (*Responsible*) vs. who owns business/contractual consequences (*Accountable*).
3. **Blame-driven dashboards?** Flag ownership transitions where leadership intends to weaponize SLOs/metrics against individuals instead of running blameless learning loops.

---

## Audit Output Format

1. **Ownership Verdict:** `TRUE OWNERSHIP (K+M+R INTACT)` | `BROKEN OWNERSHIP — BLOCKED (N archetypes)` | `BOUNDARY MISALIGNED`
2. **K/M/R Matrix & Named Archetypes:** Exact actor-by-actor table identifying every broken pair (e.g., *Teenager ↔ Baby Parent*).
3. **Structural Remediation Plan:** Concrete mandate/on-call transfers, cross-team budget splits, Move/Rebuild/Merge calls, and gatekeepers to retire.
4. **Companion Handoffs:** Point to **`org-topology-design`** (Kebab → Cake boundaries), **`platform-strategy`** (cognitive-load reduction), or **`sre-practices`** (blameless culture & playbooks).
