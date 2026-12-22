# Pace Layering, NFR Scoping & Enterprise Software Maturity

## 1. Pace Layering ("Shearing Layers" for Internal Governance)

Borrowed from Stewart Brand and Frank Duffy (buildings evolve at different rates: *Shell 50y → Services 15y → Scenery 5–7y → Set monthly*), **Pace Layering** groups your internal IT portfolio by **business-dictated rate of change** — ensuring **loose coupling ("shearing seams")** between layers.

> **Crucial Rule:** Start from **business capabilities** and how fast they *need* to change — do not just slap labels onto legacy apps.

| Pace Layer | Role | Rate of Change | Dev & Release Mindset | Suggested SLO Range | Funding Narrative |
| --- | --- | --- | --- | --- | --- |
| **Systems of Innovation (SOI)** | Skunkworks, experiments, UI/UX storytelling, AI prototypes, A/B tests. | **Fast** (daily / multiple per day) | Rapid iteration, MVPs, cheap learning, low ceremony. | **Lower (~95%)** — wide error budget enables fast change. | Experimentation & discovery bets. |
| **Systems of Differentiation (SOD)** | Unique business logic, custom pricing, recommendations, core workflows. | **Medium** (every few days / weeks) | Agile, configurable, balanced quality & speed. | **Medium (~99.6%)** — balanced reliability & velocity. | Competitive edge & customer value. |
| **Systems of Record (SOR)** | Foundational data, financials, CMS bedrock, auth/IAM, core platforms. | **Slow** (stable APIs, rare breaking changes) | Stability, security, compliance, careful migrations. | **High (~99.99%)** — bedrock for everything above. | Resilience, risk reduction, refactoring *(never force SOR teams to invent "new features" to justify budget)*. |

---

## 2. Wardley Maps vs. Pace Layering (Combine Both!)

| Dimension | Wardley Map (X-Axis Evolution) | Pace Layering (SOI / SOD / SOR) |
| --- | --- | --- |
| **Driving Force** | External market commoditization (supply & demand). | Internal business-dictated change cadence & governance need. |
| **Unit of Analysis** | Individual **components** across a value chain. | Whole **systems/applications** in your internal portfolio. |
| **Strategic Role** | **Situational awareness** (*WHY* and *WHAT* in the market). | **Internal execution & governance** (*HOW* to fund, staff, release, and set NFRs/SLOs). |

*Synthesis Example:* A core accounting **SOR** changes slowly (Pace Layering) and may itself be a **Product/Commodity** on a Wardley Map, built on a **Commodity** database plus one **Custom-Built** integration seam. Pair both lenses with **Domain-Driven Design (Bounded Contexts)** for clean shearing seams, **Team Topologies** for matching team structure (Platform = SOR; Stream-aligned = SOD/SOI), and **City Maps** when explaining high-level IT zones to non-technical executives.

---

## 3. Non-Functional Requirements (NFRs) & The 5 Traps

**Functional Requirements** define *what* the system does (flowcharts, user stories); **NFRs** define *how well* it behaves (reliability, security, latency, scalability, usability, maintainability, compliance). **Functional requirements come first** (*"First make it work, then make it better"*), yet NFRs dictate architecture and total cost (`10 req/min` ≠ `1M req/sec`).

Audit every NFR spec against the **5 NFR Traps**:
1. **Lifecycle Timing:** Retrofitting security/reliability/scale late is brutally expensive — surface critical NFRs early in `tdd`.
2. **Vagueness & Subjectivity:** Ban *"responsive," "user-friendly," "highly available"* — convert into concrete thresholds (e.g., *homepage P95 < 3s, WCAG AA screen-reader compliance, 99.9% availability*).
3. **Measurement & Benchmark Illusion:** Isolated lab benchmarks lie compared to live production interactions — anchor NFRs to real consumer-facing SLIs (`service-level-modeling`).
4. **100× Over-Estimation (Tech Bet Trap):** Guessing futuristic load upfront manufactures over-engineering — tie NFRs to current + near-term business volume and review as expectations evolve.
5. **Hidden Trade-Offs:** Tightening security can hurt UX/latency; chasing scale increases cost — arbitrate explicitly via your ranked **Concern Priority** stack (`fab-and-tradeoffs.md`).

---

## 4. Enterprise Software & Data Maturity (Hardware/Legacy → Digital)

For traditional enterprises (automotive, manufacturing, retail, healthcare) evolving toward software-driven products, map which maturity tier the business actually inhabits before writing strategy:
1. **Physical / Legacy-Driven:** Software treated as outsourced "IT" or a **cost center** on a waterfall hardware cycle (*secretive design → big-bang unveil → yearly model freeze*).
2. **Software-Driven:** First-class iterative onboard/offboard software products owned in-house (*ship early, deploy small, release often*); focus on holistic Customer Experience (CX).
3. **Data-Driven:** Software platform feeds identity-linked telemetry and analytics into data-driven decisions and ML/AI pipelines; focus on shrinking raw-data → insight latency.
4. **Ecosystem / New-Segment Driven:** Correlates product, customer, and market data to unlock entirely new business models (e.g., mobility-as-a-service beyond selling vehicles).

> *Optimize for cost and the product will be cheap. Optimize for value and the product will be worth it.* Calling a product-software division "IT" is an immediate diagnostic red flag that leadership conflates internal IT provisioning with profit-center software engineering.
