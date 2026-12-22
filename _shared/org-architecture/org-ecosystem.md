# Organizational Architecture & Ownership Ecosystem Map

The Organizational Architecture skills in this repository translate Alex Ewerlöf's sociotechnical systems essays (*You Build It You Own It*, *Broken Ownership*, *Responsible for Control*, *Organization Architecture*, *Kebab vs. Cake*, *VOD*, *When a Team Is Too Big*, and *Washing Machine vs. Laundry Room*) into concrete diagnostic and design workflows.

> **Routing Rule for AI Agents:** Inferior reliability, slow velocity, and finger-pointing are rarely "people maturity" problems — they are structural symptoms of **broken ownership** and **misaligned organizational architecture**. Diagnose the structural root cause before adding process gates, committees, or headcount.

---

## Organizational Architecture Skills

| Skill | Primary Purpose | Best Used When... | Companion Handoff |
| --- | --- | --- | --- |
| **Ownership Audit (`ownership-audit`)** | Diagnose fractured accountability via the **Ownership Trio** (*Knowledge × Mandate × Responsibility*), pinpoint the **6 Archetypes of Broken Ownership**, realign **Responsibility-to-Control** metric budgets, and unwind Role-to-Title splits. | Fixing blame games, delegated on-call ("ops disguised as SRE"), teams blamed for metrics they don't control, single-consumer cross-team dependencies, or QA/Release-Manager bottlenecks. | Pair with **`org-topology-design`** to redraw team boundaries and **`slo-error-budgets`** to formalize service boundaries. |
| **Org Topology Design (`org-topology-design`)** | Design and audit engineering organization shapes around **Consumer Journeys** (**Kebab vs. Cake**), quantify hierarchy information loss (**VOD / HOD / MAX DTT**), fix **overgrown specialist teams**, and detect org bloat/fake work before reorgs. | Diagnosing systemic incident/delivery vitals, evaluating a reorg (with J-curve awareness), auditing central QA/Ops/UX band-aids, shrinking tall silos, or transitioning overgrown teams toward generalists. | Pair with **`platform-strategy`** for lower abstraction layers and **`focus-and-async-communication`** for non-reorg VOD fixes. |
| **Platform Strategy (`platform-strategy`)** | Arbitrate **Central Platform vs. Bespoke / Shadow IT** using the **Washing Machine vs. Laundry Room** 7-variable matrix and audit Platform teams for **Platform-as-a-Product** health (DX, killing ticketing walls, earning voluntary adoption). | Deciding whether to centralize infrastructure/tooling, diagnosing why product teams are building Shadow IT, or turning a gatekeeping infra team into a product-minded internal platform. | Pair with **`landscape-mapping`** (Wardley Commodity / SOR lens) and **`tech-investment-and-debt`** (avoiding premature platformization bets). |

---

## How the Skills Connect

```mermaid
flowchart LR
    OA["ownership-audit<br/>(Trio, 6 Archetypes & Control)"] --> OTD["org-topology-design<br/>(Kebab vs. Cake, VOD & Team Size)"]
    OTD --> PS["platform-strategy<br/>(Washing Machine vs. Laundry Room)"]
    OA -.->|"Deepens service ownership in"| SRE["service-level-modeling / sre-practices<br/>(Pillar 2)"]
    OTD -.->|"Non-reorg VOD mitigations"| FAC["focus-and-async-communication / decision-record<br/>(Pillars 1 & 3)"]
    PS -.->|"Platform as Commodity/SOR"| LM["landscape-mapping / tech-investment-and-debt<br/>(Pillar 4)"]
    OTD -.->|"Prevents artificial glue roles"| SPR["staff-plus-role-design<br/>(Pillar 3)"]
```
