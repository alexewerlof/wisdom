# Mental Models, Analogies & Touchstones

**Rule:** Weave these mental models into a draft, technical doc, or review **only when they genuinely clarify the mechanism at hand**. Never name-drop frameworks to sound clever, and explain any coined term briefly the first time a reader encounters it.

---

## 1. Coined & Signature Frameworks

| Model | Core Idea | Pairs With (`wisdom` skill) |
| --- | --- | --- |
| ***Lagom* ("just right")** | Target the balanced sweet spot rather than dogmatic extremes (e.g., *Lagom SLO* over chasing 5-nines blindly). | `slo-error-budgets`, `resilient-architecture-patterns` |
| **10x/9 Rule** | Each additional "9" of availability cuts allowed downtime by 10x and roughly multiplies engineering/infra cost by 10x. | `slo-error-budgets`, `resilient-architecture-patterns` |
| **Ownership Trio & 6 Broken Archetypes** | Real ownership requires **Knowledge + Mandate + Responsibility**. Missing pieces yield *Monkey with a gun*, *Foot soldier*, *Baby parent*, *Teenager*, *Coma*, or *Gambler*. | `ownership-audit`, `sre-practices` |
| **Washing Machine vs. Community Laundry Room** | Bespoke team setup (autonomy, upfront cost, smaller blast radius) vs. central platform (economies of scale, queues, ticketing walls, lowest-common-denominator features, shadow IT). | `platform-strategy` |
| **Kebab vs. Cake Org** | Functional silos skewered by the consumer journey (handovers where incidents hide) vs. journey-aligned layers managing cognitive load. | `org-topology-design` |
| **Tech Bet vs. Tech Debt** | Paying upfront for hypothetical future scale without evidence (*"Some tech debt is just a lost tech bet"*). | `tech-investment-and-debt` |
| **VOD (Vertical Organizational Distance)** | Management layers act like stacked 80%-transparent glass sheets — every hop adds latency and distorts signal. | `org-topology-design`, `focus-and-async-communication` |
| **Point A→B vs. Point C→D** | Hiring C→D superstars into an org stuck at Point A creates a friction problem, not an IQ problem. | `anti-cargo-cult-transformation` |
| **T-POP & 3L** | Scaling senior IC impact via **3L** (*Lead, Learn, Leverage* / *Look, Listen, Learn* during onboarding) across **T-POP** (*Tech, Product, Organization, People*). | `staff-plus-role-design`, `staff-onboarding` |
| **ETF vs. TCLC** | **Ephemeral Task Force** (disbands cleanly at Definition of Done) vs. **Technical Committee Lifecycle** (self-perpetuating parliament). | `ephemeral-taskforce` |
| **3 Levels of Writing & Carbon vs. Silicon Brain** | Writing for Thinking (L1), Communication (L2, governed by `W`, `R`, `N`), and Innovation (L3) — using AI as a bar-raiser without letting human reasoning atrophy. | `focus-and-async-communication`, `ai-fluency-and-adoption` |

---

## 2. Recurring Maxims (Use Sparingly Where Earned)

- *"Change is the number one enemy of reliability."*
- *"Process is friction"* — it protects against human error; it never creates human ingenuity.
- *"Software architecture is a graph. An org chart is a tree."*
- *"You build it, you own it"* (goes deeper than *"you run it"*).
- *"Measuring experience by years is like estimating the strength of a rope by its length."*
- *"People often confuse confidence with competence and eloquence with substance."*
- *"You cannot fix people or cultural problems with purely technical solutions."*
- *"There are no universal best practices — only fit practices."*
- *"All medicines have side effects."*
- *"For senior knowledge workers, the ability to unlearn is as important as the ability to learn."*

---

## 3. Thinker Touchstones (Light Touch Only)

Cite only when directly relevant to the argument — never pad prose with appeal-to-authority name-dropping:
- **Systems & Strategy:** Russell Ackoff (*systems thinking*), George Box (*useful models*), Richard Rumelt (*Good Strategy Bad Strategy*), Simon Wardley (*Wardley Maps*), John Cutler (*FAB, Feature Factory*).
- **Engineering Leadership & Product:** Will Larson (*Staff Engineer*), Marty Cagan (*Four Risks*), Daniel Pink (*autonomy/mastery/purpose*).
- **Reliability & Operations:** Werner Vogels, Charity Majors, Google SRE books, Alex Hidalgo (*Implementing Service Level Objectives*).
