# SRE Archetypes & Service Level Adoption Obstacles

> *"Google's version of SRE is like a cookbook for 3-star Michelin meals. Other companies got excited and decided to try it. As soon as they looked in their home-grade kitchen, they saw a mess."* — Alex Ewerlöf

---

## 1. The 4 SRE Archetypes (Real-World Centers of Gravity)

Outside Google, "SRE" is a catch-all label spanning four distinct operational centers of gravity. One engineer may wear multiple hats over time, but hiring or organizing without naming the archetype creates mismatched expectations and burnout:

| Archetype | Core Focus | Key Activities | Guardrail / Anti-Pattern |
| --- | --- | --- | --- |
| **1. Admin** | Infrastructure, cloud & vendor administration | Provision/maintain cloud & K8s, CDN, observability stack, secrets, SSO/IAM, 3rd-party contracts (AWS/GitHub/Datadog), FinOps, IaC/scripting. | Pure click-ops without software engineering automation drifts into legacy sysadmin work. |
| **2. Firefighter** | Incident management, PRR & gap-filling triage | Own PRR & Incident Management (IcM), bootstrap on-call rotations for product teams (*you build it, you own it*), run SOP mitigations, automate recurring firefighting away. | **Must actively self-deprecate.** Track **% of incidents resolved without central SRE involvement** — alert fatigue destroys morale. |
| **3. Toolsmith (Platform)** | Developer Experience (DX) & toil elimination | Build internal golden paths, self-service provisioning, observability templates, automated E2E production probes, load/QA frameworks, and mass patching. | Becoming a ticketing-wall gatekeeper instead of enabling self-service (see **`platform-strategy`**). |
| **4. Architect** | NFRs, resilience design & org-wide ownership coaching | Co-design systems for failover/fallback/graceful degradation, bottleneck troubleshooting, risk assessments, setting consumer SLIs/SLOs, and fixing broken ownership with leadership. | Producing ivory-tower diagrams without pairing with product teams or shipping real code. |

### The 4 Valid Cases for Central Firefighter Triage (Only to Catch Cracks)
Central SREs should **never** replace product-team on-call. Firefighting by a central SRE team is justified only for:
1. **Novel incidents** with no existing alert (validate, assess priority, route to the owning team).
2. **Misrouted alerts** where symptoms fire on Team A while the root cause lives in Team B's dependency (use cross-system architectural knowledge to route fast).
3. **Orphaned / unanswered alerts** where no team owns the alert or the product on-call is unreachable.
4. **Major Incident Handling (MIM)** where blast radius demands legal, security, or formal public communications.

### Why DevOps Is NOT an Archetype — and the 6 Core Tenets of SRE
DevOps is a set of **cultural, educational, tooling, and organizational principles**, not a job title for one person. All four SRE archetypes share **6 Core Tenets**:
1. Apply **software engineering practices** to operations (SREs understand and contribute to code and architecture).
2. Eliminate **toil** (manual, repetitive, low-cognitive-load work).
3. Replace "zero failures" dogma with **consumer-perceived SLIs, Lagom SLOs, error budgets, and symptom alerts**.
4. Reduce **cognitive load** via DX, tooling, and education so product teams fully own their products.
5. Invest in **culture and education** — no single role can deliver reliability alone.
6. Accept that **you cannot fix organizational problems with technical tools**, and true SRE maturity takes years.

---

## 2. Seven Service Level Adoption Obstacles (and How to Unblock Each)

Why do teams resist Service Levels even though they are the highest-leverage tool for measuring and optimizing complex systems? Diagnose which of these **7 obstacles** is stalling your rollout before pushing harder:

| Obstacle | Symptom in the Wild | Pragmatic Counter-Move |
| --- | --- | --- |
| **1. Mental Shift (Senior Baggage)** | Juniors adopt SLIs/SLOs quickly, while opinionated seniors quietly rebrand existing internal vanity metrics as "SLOs" and keep panicking on threshold alerts. | Focus on **unlearning**, not just learning. Walk seniors through consumer boundaries and real incident noise reduction before asking them to rename dashboards. |
| **2. Jargon & Math Intimidation** | Stakeholders freeze at a wall of acronyms (*SLI, SLO, SLS, SLA, Burn Rate, Composite, Multi-Tier, Percentiles*) even though the math is below 10th-grade level. | Strip jargon in stakeholder rooms; demonstrate interactively with concrete request/minute counts (e.g., Service Level Calculator visuals) instead of formulas. |
| **3. Poor Observability Tooling** | Vendor "checkbox SLO" UIs break math, lack `28d` windows, default to `100%` burn alerts, or paywall SLOs — making early trials painful. | Audit vendor flaws upfront (see `slo-error-budgets` vendor rubric); start with simple, clean instrumentation before committing to heavy vendor SLO features. |
| **4. Premature Tool-First Implementation** | Teams read Google's SRE Workbook Chapter 2, cargo-cult APM + TV dashboards + uniform availability SLOs across every team — two years later, dashboards gather dust. | Flip the order: **consumer research + ownership + buy-in first**, tooling second. Reject one-size-fits-all availability mandates. |
| **5. Prior Negative / Weaponized Experience** | A previous leader (often a Big Tech hire executing mechanics without culture) used SLO dashboards to judge engineers or punish misses. | Explicitly separate **measuring services** from **measuring people/productivity**. Restore blameless postmortems and psychological safety before publishing org-wide SLO scorecards. |
| **6. Unrealistic Expectations (`10×/9`)** | Leadership demands 4–5 nines or zero downtime far beyond the org's architecture, budget, and ownership maturity. | Put the **10× cost per nine** and current baseline SLS on the table; negotiate a realistic **Lagom SLO** backed by error-budget trade-offs. |
| **7. The SRE Stigma** | Org rejects service levels because *"we don't have SREs," "SRE only works at Google,"* or *"Platform Engineering replaced SRE."* | Drop the title baggage: **if you have a service, you already have a service level — whether you measure it or not.** Any software engineer can talk to consumers, set boundary alerts, normalize failure with percentages, and automate toil without "SRE" in their job title. |
