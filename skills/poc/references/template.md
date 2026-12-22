# PoC-N: [Short Experiment Title]

> **Important disclaimer:** This PoC is a **time-boxed experiment** to gather empirical data (e.g., to unblock `DR-XXX` / `ADR-XXX` or validate a product/business assumption). It is **not** a production solution to be scaled or rolled out broadly unless explicitly decided through the relevant review process. Run technical PoCs in a non-production/QA/sandbox environment, and bound customer/market pilots to an explicit, reversible test cohort.

## 30-Second Experiment Card

| Field | Value |
| --- | --- |
| **Hypothesis in 1 sentence** | *(If we do X, we expect to observe Y, which resolves Z.)* |
| **Decision unblocked** | *(Link to parent `DR-XXX` / `PRD` / `Six-Pager` / business question)* |
| **Status** | `DRAFT` *(lifecycle: `DRAFT` → `ACTIVE` → `COMPLETED` \| `CANCELLED`)* |
| **Owner (creation date)** | `@first.last (YYYY-MM-DD)` |
| **Time-box** | `YYYY-MM-DD` to `YYYY-MM-DD` *(hard stop date)* |
| **Environment / Cohort** | *(e.g., QA / Sandbox / 2% opt-in beta / single market pilot)* |
| **Kill / Teardown Owner** | `@first.last` *(who cleans up artifacts/flags/accounts when the time-box ends)* |
| **Chat channel** | `#poc-XXX-short-topic` *(or parent `#adr-XXX` channel)* |

---

## Who?

> Identify all participating teams and the specific technical, product, marketing, or business roles needed from each side so expectations and bandwidth are explicit.

| Team / Function | Participants & Roles |
| --- | --- |
| Team A | `@name` (Lead), `@name` (Product / Business Owner) |
| Team B | `@name` (Lead), `@name` (Architect / Specialist) |

---

## What?

> Define the exact experiment, target environment/cohort, hypothesis, empirical data to gather, risks, and sharp scope boundaries.

### Hypothesis & Evaluation Criteria

- **Hypothesis:** *What specific claim are we testing?*
- **Success criteria (Proved):** *What concrete empirical evidence confirms viability?*
- **Falsification criteria (Disproved / Pivot):** *What observation tells us to reject or redesign this approach?*
- **Data to gather:** *Exact metrics, latency/load measurements, conversion rates, qualitative user feedback, or operational observations.*
- **Experiment risks & mitigations:** *What could break shared environments, leak data/PII, confuse customers, or incur unexpected cost — and how do we contain it?*

### In Scope (What this PoC WILL address)

- Scenario / capability 1
- Scenario / capability 2

### Out of Scope (What this PoC will NOT address)

> Explicitly defer adjacent concerns to separate PoCs or later implementation phases so this experiment stays small, fast, and unambiguous.

- Concern A *(deferred to PoC 2)*
- Concern B *(deferred to full implementation after decision approval)*

---

## How?

> Capture the experimental setup: architecture or operational flow, integrations/APIs, variant approaches under test, and open questions.

### Setup & Flow

*(Include a Mermaid diagram or concise step-by-step flow showing the components, systems, or customer journey involved in the experiment.)*

### Open Questions & Variants to Compare

- **Question 1:** *e.g., Trade-offs between Variant A vs. Variant B (robustness, cost, operational complexity, security/compliance).*
- **Question 2:** *e.g., Impact on downstream teams, contracts, or legal/consent requirements.*

### Test Cases & Empirical Results

| Use Case / Scenario | Setup / APIs / Channel Required | Expected Outcome | Observed Result & Date |
| --- | --- | --- | --- |
| Scenario 1 | *(Details)* | *(Expected behavior/metric)* | *Pending / Passed / Failed (YYYY-MM-DD)* |
| Scenario 2 | *(Details)* | *(Expected behavior/metric)* | *Pending / Passed / Failed (YYYY-MM-DD)* |

---

## When?

> Call out calendar constraints (e.g., regional holidays, vacations, release freezes, cross-time-zone handoffs) and list concrete milestones plus prerequisite inputs needed from each team.

### Timeline & Deliverables

- [ ] Milestone 1 *(e.g., share contract/assets and configure sandbox)* — `YYYY-MM-DD`
- [ ] Milestone 2 *(e.g., execute experiment scenarios and collect data)* — `YYYY-MM-DD`
- [ ] Milestone 3 *(e.g., document findings and update parent Decision Record)* — `YYYY-MM-DD`
- [ ] Milestone 4 *(e.g., teardown experimental infrastructure / flags / test data)* — `YYYY-MM-DD`

### Prerequisites & Information Needed

| Prerequisite / Input Needed | Provider | Status |
| --- | --- | --- |
| *(e.g., Test credentials, API endpoint, sample dataset, legal review)* | Team / `@name` | Pending / Done |

---

## Outcome & Recommendation *(Fill Upon Completion)*

- **Verdict:** `Hypothesis Confirmed` / `Hypothesis Disproved` / `Inconclusive (needs PoC N+1)`
- **Key empirical findings:** *(Bullet points backed by data from the Test Matrix above)*
- **Next step:** *(Link to updated parent Decision Record / PRD / TDD, and confirm teardown completed)*
