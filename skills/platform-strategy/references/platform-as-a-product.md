# Platform as a Product & Avoiding Unnecessary Shadow IT

> *"Central platforms are responsible for creating Shadow IT. For your platform to be a viable product, it needs to be cheaper than a bespoke solution. Never hold developers at gunpoint to migrate — the workload may eventually migrate, not the people's hearts."* — Alex Ewerlöf

---

## 1. The Shadow IT Economic Equation

Product teams do not build bespoke platforms out of rebellion or boredom. They build them when:

$$\text{Total Cost of Central Platform (wait time + tickets + gatekeeping + workarounds)} \;>\; \text{Total Cost of Bespoke Platform (build + run)}$$

Every time a team defects to Shadow IT, the central platform's cost-per-tenant rises — eroding its own budget justification and tempting leadership to respond with mandates. **Mandates treat the symptom while worsening the disease.**

---

## 2. Six Rules to Earn Voluntary Platform Adoption

Application developers are closer to the business (how the company makes money) and must be treated as **VIP customers**. Audit every central platform team against these six rules:

| Rule | What Good Looks Like | Anti-Pattern / Failure Mode |
| --- | --- | --- |
| **1. Invest in Developer Experience (DX)** | Fast onboarding, self-service operational tooling, clear docs, and direct support. Measure end-to-end consumer journeys (e.g., time and handoffs to ship a new endpoint). | Optimizing for the platform team's own convenience — e.g., forcing a developer across **7 infrastructure teams** just to add a new endpoint. |
| **2. Trust the Devs & Deprecate Yourself** | Give developers access when they need it, educate them on guardrails, and measure success by how much manual babysitting you eliminate. | Hoarding keys, secrets, and tribal knowledge for job security (**Babysitter** archetype). *"I had more responsibility as an SRE, but my brain worked harder when I was a developer."* |
| **3. Frictionless Support (Kill Ticketing Walls)** | Embedded pairing, office hours, direct Slack/chat triage, and self-service automation that actually break the dev/ops wall. | Treating colleagues like external customers behind Jira/ServiceNow ticket queues. If you need tickets for routine work, you haven't built DevOps — you built old-school Ops with YAML. *(Exception: platforms sold externally under a real contractual SLA.)* |
| **4. Platform as a Product (with a Technical PM)** | Run the platform with a genuinely technical Product Manager, explicit internal user research, product-market fit metrics, and consumer-perceived platform SLIs (`service-level-modeling`). | Pretending internal stakeholders don't count as real customers, or issuing arbitrary "no"s to edge-case requests. Remember: **every unjust "no" pushes a team closer to rolling their own platform.** |
| **5. Never Play the Mandate Card** | Treat every instance of Shadow IT as a **P1 product incident / symptom**. Interview the defecting team, find what made the central platform too slow or rigid, and make migration cheaper than staying bespoke. | Escalating to VPs/CTOs to ban bespoke stacks or enforce top-down migration deadlines. Nobody loves a forced monopoly — *"even in communist countries."* |
| **6. Be Quick** | Beat bespoke turnaround time on common requests, or provide escape hatches/extension points so teams don't block on central sprints. | Parking urgent product requests in a company-wide backlog until the requesting team gives up, refactors around you, or builds a competing solution before you ship. |

---

## 3. Preventing Premature Platformization

Cross-check every new platform proposal against strategic evolution and investment discipline:

1. **Wardley / Pace Layering Filter (`landscape-mapping`):**
   - Only centralize capabilities that have stabilized into **Product/Commodity** or **System of Record (SOR)** infrastructure (CI/CD primitives, auth, logging, cluster bootstrapping, billing rails).
   - Never force **Genesis / System of Innovation (SOI)** experiments onto rigid central platform constraints — premature standardization kills innovation speed.
2. **Rule of Three / Tech Bet Filter (`tech-investment-and-debt`):**
   - Do not build an internal platform to serve 1–2 services ("just in case we scale"). Treat speculative multi-tenant platform builds as high-risk **Tech Bets**, not hygiene.
   - Start small (hand-wash → private washing machine → shared platform only when repeated patterns and compliance/scale ROI are proven).
3. **Platform Consumer SLOs (`service-level-modeling` + `slo-error-budgets`):**
   - Measure the platform from the **developer's boundary** (e.g., deployment success rate, endpoint provisioning lead time, CI feedback latency, cluster availability), never just internal node uptime.
   - Beware the **most-sensitive-tenant trap**: if one legacy or regulated workload forces ultra-strict SLOs and upgrade cadence onto every experimental product team, consider tiered platform offerings or explicit isolation rather than one-size-fits-all friction.

---

## 4. Quick Diagnostic: Is Your Central Platform Healthy or Breeding Shadow IT?

Ask 3 application developers (outside the platform team):
1. *"Walk me through the last time you added a new service or endpoint — how many teams, tickets, and days did it take?"*
2. *"If you had budget tomorrow and zero corporate mandate, would you stay on the central platform or move off it? Why?"*
3. *"When you hit an edge case the platform didn't support, how fast did you get an escape hatch or solution?"*

If developers answer with ticket numbers, workarounds, or *"we'd leave tomorrow if allowed,"* the central platform has lost product-market fit.
