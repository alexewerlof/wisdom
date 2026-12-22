# Technical Strategy & Engineering Economics Ecosystem Map

The Technical Strategy skills in this repository translate Alex Ewerlöf's battle-tested writing on strategy, Wardley Mapping, Pace Layering, tech bets vs. tech debt, mature optimization, and dismantling cargo cults into rigorous sparring-partner workflows.

> **Routing Rule for AI Agents:** Strategy is a big gun for big, long-term alignment problems — never a fluffy wish list or a renamed project plan. Route each strategic or prioritization question to the sharpest skill below and hand off cleanly to execution/documentation skills.

---

## Technical Strategy Skills

| Skill | Primary Purpose | Best Used When... | Companion Handoff |
| --- | --- | --- | --- |
| **Technical Strategy (`tech-strategy`)** | Draft, audit, and roll out real strategies built on **Rumelt's Kernel** (*Diagnosis → Guiding Policy → Coherent Actions*), eliminating the 5 pseudo-strategy traps, clarifying the Strategy Glossary, and calibrating peace-time vs. war-time modes. | Writing or reviewing an engineering/tech strategy, turning a reactive firefighting org strategic, or clarifying Vision/Mission/Goals/OKRs/Roadmap/Plan/Policy levels. | Ground strategic bets with **`landscape-mapping`**, validate via **`anti-cargo-cult-transformation`**, and execute cross-org via **`ephemeral-taskforce`**. |
| **Landscape Mapping (`landscape-mapping`)** | Map technical ecosystems with **Wardley Maps** (User Need → Value Chain × Evolution) and **Pace Layering** (SOI / SOD / SOR) to guide build-vs-buy, architectural seams, NFR scoping, enterprise maturity, and tier-matched SLO targets. | Making build-vs-buy calls, justifying unsexy SOR refactoring/budget, scoping NFRs, mapping software vs. hardware maturity, or setting Pace-Layer SLO tiers. | Feed tech stances into **`tech-radar`**, target blueprints into **`tdd`**, and reliability targets into **`slo-error-budgets`**. |
| **Tech Investment & Debt (`tech-investment-and-debt`)** | Separate **Tech Debt** from **Tech Bets**, gate rewrites and optimizations using the **3T's**, **8 Rules of Mature Optimization**, and **Fitting Parts**, and design sustainable **10% Tech Debt Day** paydown programs. | Evaluating a proposed rewrite, migration, or performance optimization; spotting over-engineering; or setting up a team/org tech-debt paydown cadence. | Gate uncertain bets with a time-boxed **`poc`** and record major trade-offs in a **`decision-record`**. |
| **Anti-Cargo-Cult Transformation (`anti-cargo-cult-transformation`)** | Audit proposed "best practices," frameworks (SAFe, Spotify Model, K8s, OKRs), and digital transformations for **VSI Cargo Culting** and **Point A → Point D** mismatch traps before burning budget. | Evaluating a proposed org framework, consultant recommendation, Big-Tech import, or enterprise digital transformation plan. | Fix underlying structural blockers via **`org-topology-design`**, **`ownership-audit`**, and incremental **`tech-strategy`**. |

---

## How the Skills Connect

```mermaid
flowchart LR
    LM["landscape-mapping<br/>(Wardley Maps, Pace Layers & NFRs)"] --> TS["tech-strategy<br/>(Rumelt Kernel & Rollout)"]
    ACC["anti-cargo-cult-transformation<br/>(VSI & Point A-to-D Audit)"] -.->|"Stress-tests assumptions"| TS
    TS --> TID["tech-investment-and-debt<br/>(Tech Bets, 3Ts & Tech Debt Day)"]
    TID -.->|"Gates uncertain bets"| POC["poc / decision-record<br/>(Pillar 1)"]
    LM -.->|"Guides rings & blueprints"| TR["tech-radar / tdd<br/>(Pillar 1)"]
    LM -.->|"Calibrates SOI/SOD/SOR targets"| SEB["slo-error-budgets<br/>(Pillar 2)"]
    TS -->|"Executes cross-org"| ETF["ephemeral-taskforce<br/>(Pillar 3)"]
```
