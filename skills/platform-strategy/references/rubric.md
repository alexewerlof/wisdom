# Quality & Anti-Slop Rubric (Platform Strategy)

Run this audit on any platform centralization charter, platform-team operating model, migration proposal, or anti-Shadow-IT initiative before committing headcount or issuing mandates.

---

## Blockers (Must Fix)

1. **Mandate-card enforcement against Shadow IT?**
   - *Fail if:* Leadership plans to ban bespoke platforms or force migrations via policy/escalation rather than diagnosing why the central platform is slower or costlier than DIY.
2. **Ticketing walls & Babysitter operating model?**
   - *Fail if:* Routine developer workflows require Jira/ServiceNow tickets or handoffs across multiple infra silos, or the platform team hoards keys/access instead of shipping self-service and deprecating manual work.
3. **Premature platformization (industrial laundry room for 2 services)?**
   - *Fail if:* A large central platform team (or consultant engagement) is proposed before repeated multi-team service patterns, regulatory needs, or scale ROI exist.
4. **One-size-fits-all platform forced onto wildly diverse workloads?**
   - *Fail if:* Incompatible workloads (e.g., edge CDN vs. GPU AI training, or Genesis SOI experiments vs. heavily regulated SOR workloads) are jammed onto a single rigid platform whose SLO is set by the most sensitive tenant.
5. **Consultant white-label lock-in?**
   - *Fail if:* External consultants are hired to build a bespoke internal platform without building internal ownership and operational capability to run and evolve it afterward.
6. **Zero application-developer voice (missing Platform-as-a-Product)?**
   - *Fail if:* The platform roadmap, SLOs, and DX priorities are decided solely inside an isolated infra silo without technical product management or developer consumer-journey evidence.

---

## Warnings (Execution Risks)

1. **Unaccounted Opex headcount share:** Flag centralization proposals that ignore the typical **20–50% engineering workforce** maintenance cost of central platforms.
2. **DevOps/SRE title theater:** Flag traditional ticket-driven ops teams relabeled as "DevOps" or "SRE" merely because they use IaC (*"an ostrich has feathers too"*).
3. **Tall-silo alignment risk:** Flag migrations where a product team moves onto a central platform sitting in a separate reporting silo all the way to the CEO without formal prioritization leverage or clear escape hatches.
4. **Upgrade-spam tax on low-risk tenants:** Check whether the central platform's strictest tenant is imposing constant breaking upgrade churn on unrelated product teams.

---

## Audit Output Format

1. **Platform Verdict:** `CENTRALIZE (PRODUCT-MINDED)` | `KEEP BESPOKE / DEFER` | `HYBRID (SPLIT BY WORKLOAD)` | `SHADOW-IT INCIDENT (FIX PLATFORM DX FIRST)`
2. **7-Variable Trade-Off Summary:** Compact table scoring Initial Cost, Flexibility, Opex, Blast Radius, Compliance/Observability, Cognitive Load, and Alignment.
3. **Blockers & Voluntary-Adoption Fixes:** Concrete actions across DX, self-service, killing ticket walls, technical PM, and turnaround speed.
4. **Companion Handoffs:** Point to `ownership-audit` (Babysitter / broken ownership), `org-topology-design` (tall infra silos), `landscape-mapping` (Wardley Commodity/SOR check), `tech-investment-and-debt` (Tech Bet sizing), or `service-level-modeling` (developer-facing platform SLIs).
