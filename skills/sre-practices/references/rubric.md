# Anti-Pattern Audit Rubric (SRE Culture & Practices)

Run this audit when diagnosing why SLOs are ignored, alert fatigue is growing, MTTR is high, or SRE adoption has stalled in an organization.

---

## Blockers (Structural Anti-Patterns)

1. **Broken ownership (delegated on-call)?**
   - *Fail if:* Feature teams ship code while offloading on-call to a separate operations team ("ops disguised as SRE"), severing mandate from responsibility and starving builders of operational knowledge.
2. **SLOs on paper with zero stakeholder buy-in?**
   - *Fail if:* Product Management and Leadership ignore error budgets during planning, turning SLOs into compliance dashboards nobody acts on.
3. **Blame culture / missing psychological safety?**
   - *Fail if:* Postmortems hunt for human fault, or SLO dashboards are used for finger-pointing (which inevitably breeds vanity metrics and information hoarding).
4. **Toil exceeding 50% of team workload?**
   - *Fail if:* Repetitive, manual, growth-scaling operational work crowds out engineering improvements, automation, and SLO iteration.
5. **Paging alerts without playbooks?**
   - *Fail if:* Responders are paged into incidents without pre-written symptoms, diagnostics, mitigations, and escalation steps — leaving MTTR dependent on individual heroes.
6. **Permanent central Firefighter NOC disguised as SRE?**
   - *Fail if:* Central SREs routinely absorb product-team pages beyond the 4 crack-catching exceptions (novel, misrouted, orphaned, MIM) with no self-deprecation metric tracking incidents resolved independently by product teams.

---

## Warnings (Execution Risks)

1. **Big-bang or tool-first premature rollout?** Flag mandates to buy APM/SLO tooling and put uniform availability dashboards on every service before doing consumer research and securing buy-in (start small with one motivated team).
2. **Unaddressed Adoption Obstacles (senior unlearning baggage or SRE-title stigma)?** Check whether seniors are quietly rebranding internal vanity metrics as "SLOs," or whether teams avoid service levels because they lack an "SRE" job title (*every service has a service level*).
3. **No structured on-call onboarding?** Check for missing on-call learning checklists, shadowing before solo rotation, or onboarding playbook reviews.
4. **Mixed-purpose or unowned documentation?** Flag docs that blend tutorial + reference or lack an explicit owner (outdated docs are worse than none).
5. **Unchecked complexity creep?** Flag accumulating dependencies, workarounds, and accidental complexity that are easy to build but painful to operate.

---

## Audit Output Format

1. **Health Verdict:** `GENERATIVE / HEALTHY` | `STRUCTURAL BLOCKERS (N)` | `EARLY ADOPTION`
2. **Structural Blockers & Adoption Obstacles:** Broken ownership, missing buy-in, safety gaps, toil >50%, unbacked paging alerts, permanent central firefighting, or active obstacles from the 7-obstacle checklist.
3. **Pragmatic Next Steps (Start Small):** 1–3 concrete, low-ceremony actions tailored to the organization's realistic budget and scale (not 3-star Michelin theater in a home kitchen).
4. **Companion Handoffs:** Point to `service-level-modeling` (vanity metrics), `slo-error-budgets` (dust-gathering SLOs / noisy alerts), `ownership-audit` (6 archetypes of broken ownership), `platform-strategy` (ticketing-wall Toolsmith teams), or `prr` (production governance).
