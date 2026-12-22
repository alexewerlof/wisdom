# Washing Machine vs. Laundry Room: Central vs. Bespoke Platforms

> *"Efficiency is often considered the main reason to centralize platforms. Having experienced both the community laundry room and the private washing machine, I see a multi-variable equation."* — Alex Ewerlöf

---

## 1. The Metaphor

| Dimension | Community Laundry Room (Central Platform) | Private Washing Machine (Bespoke Platform) |
| --- | --- | --- |
| **Upfront setup** | Zero — show up with dirty clothes (funded via shared monthly fee). | Buy, install, sacrifice floor space, read the manual. |
| **Hardware & quality** | Industrial, rugged machines maintained by dedicated specialists. | Consumer-grade machines: lower raw capacity, more specialized programs. |
| **Operations & failure** | Not your job to fix — file a ticket, lose your slot, rebook later. | Breaks? You fix it and pay electricity, water, and service directly. |
| **Friction & constraints** | Wait times, rigid schedules, lowest-common-denominator features, noisy neighbors (spilled detergent, people pulling your wet clothes out). | Runs on your schedule, tuned to your exact needs, isolated failure. |

**Why teams walk away from the central platform:** Whenever homeowners *can afford* a private washing machine, the friction of the community laundry room pushes them to buy one. In enterprises, that exact dynamic creates **Shadow IT**.

---

## 2. The 7-Variable Trade-Off Matrix

Never evaluate centralization on "efficiency" alone. Score every proposal across all 7 variables:

| Variable | Central Platform ("Laundry Room") | Bespoke Platform ("Washing Machine") | Hidden Trap to Audit |
| --- | --- | --- | --- |
| **1. Initial Cost** | High — must accommodate diverse workloads; platform engineers are expensive to hire/retain. | Lower upfront — scoped to one product's immediate needs. | **Consultant white-label lock-in:** Burning platform budget on consultants who build a custom platform only *they* know how to operate. |
| **2. Flexibility & Control** | Low — edge-case changes pass through central gatekeepers and org-wide backlogs. | High — direct autonomy, paired with direct responsibility to fix what breaks. | Outsourcing operations breaks the **Ownership Trio** (`Mandate` + `Knowledge` atrophy). |
| **3. Maintenance & Opex** | Central platform teams routinely consume **20–50% of total engineering workforce**. | Distributed part-time across product engineers who also ship revenue-generating features. | Bespoke engineers tune infra to actual product needs (higher *effectiveness*, not just efficiency). |
| **4. Risk Tolerance & Blast Radius** | High shared blast radius — all eggs in one basket. **Platform SLO is set by the most sensitive tenant.** | Isolated — one team's failure doesn't take down the entire company's laundry room. | Central platforms constantly spam low-risk tenants with urgent dependency/cluster upgrades driven by one high-risk tenant. |
| **5. Compliance, Security & Observability** | Significantly cheaper to audit, secure, and observe homogeneously (unified logs/metrics/traces). | Nightmare to trace and audit across heterogeneous stacks (Kubernetes + EC2 + Elastic + Grafana mix). | Full "you build it, you run it" on compliance-heavy stacks can exceed acceptable product-team cognitive load. |
| **6. Cognitive Load** | Dedicated infrastructure specialists absorb infra complexity. | Product teams carry both application and infra cognitive load. | **Label theater:** Calling a ticket-driven ops silo "DevOps" or "SRE" because *"we use IaC!"* — *"Yeah, an ostrich has feathers too."* |
| **7. Isolation & Org Alignment** | Often sits in a **tall silo extending to the CEO** with its own roadmap, schedules, and zero formal leverage from product teams closer to revenue. | Embedded inside the same org building the customer-facing product. | Isolated central teams treat devs as external ticket submitters and morph into **Babysitters** (see `ownership-audit`). |

---

## 3. Four Situational Triggers: When to Use What

Central platforms raise **compliance, security, observability, and economies of scale**. Bespoke platforms raise **flexibility, autonomy, resilience diversification, and product alignment**. Pick based on four concrete conditions:

| Trigger | Favor Central Platform When... | Favor Bespoke Platform (or Defer) When... |
| --- | --- | --- |
| **1. Repetitive Service Creation** | You provision new services frequently; solving provisioning, observability, security, and access control *once* delivers high early ROI on both creation and operation. | You only have a handful of long-lived services (e.g., 2–3 core systems) — hand-washing beats buying an industrial laundry room. |
| **2. Workload Diversity** | Workloads share similar compute, networking, storage, and deployment profiles. | Workloads diverge sharply (e.g., bandwidth-heavy image CDN vs. beefy GPU AI model training). Start separate; unify *only* once real common patterns emerge. *(Only AWS/Azure/GCP are in the business of selling universal platforms.)* |
| **3. Regulatory & Security Risk** | Heavily regulated or high-security domains (finance, healthcare, defense, critical infra) where centralized access control, SMEs, and audit tooling sharply cut risk cost. | Lower regulatory blast radius where diversifying platform failure modes matters more than uniform gatekeeping. |
| **4. Leadership Realism Check** | Leadership understands the business model, actual workloads, and failure risks — and asks hard ROI questions before signing headcount. | **Naive leadership anti-pattern:** Executives copy what worked at their previous company, while senior engineers overengineer "best practices" in the wrong context — resulting in **friction at scale**. |

---

## 4. The Org-Chart Root Cause Behind Failed Migrations

Even when a bespoke team *wants* to migrate onto a central platform (e.g., moving from Convox/EC2 onto central Kubernetes), product leadership frequently blocks the move — and often for sound structural reasons:
- **Loss of formal leverage:** When the central platform lives in a separate tall silo reporting up to the CEO/CTO while the product org sits closer to revenue, product teams have no formal mechanism to prioritize urgent customer-blocking platform work.
- **Re-erecting the DevOps wall:** Handing operational responsibility to a separate org abstracts away learning and re-creates traditional dev-vs-ops friction under modern cloud labels.
- **Test before migrating:** Always verify whether alignment, escalation paths, and self-service autonomy survive the migration — not just whether the central Kubernetes cluster looks cleaner on paper.
