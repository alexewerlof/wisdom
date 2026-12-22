# Wardley Mapping Playbook for Technical Strategy

Created by Simon Wardley, a **Wardley Map** is a 2D visual GPS of your competitive and technical landscape. Unlike static architecture box-and-arrow diagrams, it captures **user value visibility**, **dependency chains**, and **market movement over time**.

---

## 1. The Two Axes

### Y-Axis: Value Chain (Visibility to the User)
- **Top:** Anchor explicitly on your **User(s)** and **User Need(s)** — your North Star.
- **Upper rows:** Components directly visible to the user (UI, mobile app, storefront).
- **Lower rows:** Invisible supporting plumbing (APIs, CMS, auth, databases, cloud compute, power).
- **Edges:** Dependency links showing how invisible plumbing directly enables (or breaks) visible user value.

### X-Axis: Evolution (Market Maturity Driven by Supply & Demand)

| Stage | Character | Engineering Parallel | Typical Build/Buy & Process Fit |
| --- | --- | --- | --- |
| **1. Genesis** | Brand new, uncertain, experimental, likely to break, potentially game-changing. | Hackathon prototype held together with duct tape and dreams. | Build in-house quickly; agile/exploratory; **low SLO** (don't strangle discovery). |
| **2. Custom-Built (Bespoke)** | Tailored to your unique advantage because nothing off-the-shelf fits. | Proprietary pricing engine, custom storytelling headless CMS, specialized internal API. | Invest selectively *only* where it differentiates; monitor market for emerging replacements. |
| **3. Product (+Rental / COTS)** | Solved and sold commercially or as mature OSS/SaaS. | Stripe (payments), Okta/Keycloak (auth), Akamai (CDN), React, managed DBs. | **Buy / rent / adopt** unless you have an extraordinary business justification. |
| **4. Commodity (+Utility)** | Standardized, utility-grade, thin-margin, pay-per-use. | AWS S3, managed Kubernetes compute, basic object storage, electricity. | **Consume as utility**; automate & optimize cost; enforce **high SLOs / vendor SLAs**. |

---

## 2. Six Concrete Decisions a Wardley Map Unlocks

1. **Spot Build-vs-Buy Red Flags:** Critical user-facing capability sitting atop a fragile bespoke component when battle-tested Product/Commodity options exist (e.g., maintaining a homegrown auth or logging pipeline).
2. **Focus Headcount & Budget:** Justify funding *toward* Custom-Built differentiators (e.g., a custom headless CMS powering journalism speed) while starving undifferentiated plumbing.
3. **Spot Migration & TCO Reductions:** A system you *had* to build bespoke 5 years ago may now be a cheap Product/Commodity — flag it for a staged migration (**`tech-investment-and-debt`**).
4. **Calibrate SLOs & Vendor SLAs:** Early-stage (Genesis/Custom) components need looser SLOs so error budgets permit rapid iteration; Product/Commodity components demand strict SLOs (and contractual SLAs for third-party vendors).
5. **Identify Spin-Off / Monetization Plays:** An elegant Custom-Built tool solving an industry-wide unmet problem may be a candidate external product.
6. **Translate Plumbing for C-Suite / CFO:** Visually proves *why* an invisible lower-layer component (database, identity, infra) directly protects visible customer revenue.

---

## 3. Advanced Wardley Power-Ups

- **Climatic Patterns ("Rules of the Game"):** Predictable market forces — *everything evolves left-to-right*; *past success breeds inertia* (slowing adaptation).
- **Doctrine ("Fit Operating Principles"):** Universal good hygiene — *know your users*, *challenge assumptions*, *use appropriate methods* (Agile for Genesis, Lean for Product, Six Sigma/automation for Commodity).
- **Gameplay ("Strategic Moves"):** Deliberate plays to shift the board — e.g., open-sourcing a competitor's Product differentiator to accelerate its collapse into Commodity.

## 4. Keep It Lean (Anti-Clutter Rule)
Never map your entire enterprise on one canvas. Pick **one user story, feature, or contested investment** and map only the 6–15 components needed to spark a 15-minute alignment conversation.
