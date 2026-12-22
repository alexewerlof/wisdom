# DR-0 / ADR-0: [Short, Specific Decision Title]

> **Instructions:** Duplicate this template, assign the next sequential number (`ADR-XXX` for engineering/architecture or `DR-XXX` for cross-functional/business decisions), and remove instructional blockquotes once filled in. Follow [AI-Era Writing Guidelines](./ai-era-guidelines.md) — keep every section concise, concrete, and free of filler.

## 30-Second Decision Card

| Field | Value |
| --- | --- |
| **Decision in 1 sentence** | *(What exact choice is being made or recommended?)* |
| **Biggest trade-off** | *(The single most important downside accepted if approved)* |
| **Reversibility** | `Easy` / `Moderate` / `Hard (One-way door)` |
| **Status** | `DRAFT` *(lifecycle: `DRAFT` → `PROPOSED` → `APPROVED` \| `REJECTED` \| `CLOSED`)* |
| **Tier** | `Tier 1` / `Tier 2` / `Tier 3` / `Tier 4` *(see [Tiers](./governance-and-process.md#tiers))* |
| **Owner (creation date)** | `@first.last (YYYY-MM-DD)` |
| **Last updated** | `YYYY-MM-DD` |
| **Contributors** | `@first.last, @first.last, ...` |
| **Approver / Decision Maker (decision date)** | `@first.last (YYYY-MM-DD)` |
| **Chat channel** | `#adr-XXX-short-topic` *(or `#dr-XXX-short-topic`, public kebab-case channel)* |
| **Comment due date** *(optional)* | `YYYY-MM-DD` |
| **Decision due date** *(optional)* | `YYYY-MM-DD` *(prevents stalling; note in Constraints if timing affects the choice)* |
| **Supersedes / Superseded by** *(optional)* | *(Link to an older DR this replaces, or a newer DR that later replaces this one)* |
| **Tech Radar impact** *(optional)* | *(None / Proposes moving `<technology>` to Assess \| Trial \| Adopt \| Hold)* |

---

# Context

> In which environment does this problem exist? What is the high-level picture of the domain, system, or business area? What teams are involved? Write standalone prose for someone outside your immediate team.

## Status quo

> How does the world look right now? What are the problems, and **why** do they matter *now*? Include concrete data/evidence validating the problem. Whose problem are we solving?

## Desired state

> How does the world look when this problem is solved? Who benefits, and what measurable criteria define success?

## Assumptions

> List assumptions about the problem space that must be validated during review. Explicitly tag any claim lacking evidence as `[UNVERIFIED ASSUMPTION]`.

1. `[UNVERIFIED ASSUMPTION]` ...
2. ...

## Constraints

> Hard boundaries every alternative MUST satisfy (timelines, budget, compliance/legal, compatibility, org capacity, or explicit out-of-scope borders).

1. ...
2. ...

---

# Alternatives

> Compare all viable options. If proposing a change to the current state, always include **Alternative 1: Status quo (do nothing)** so the trade-off of acting vs. not acting is explicit. If you lack empirical data to compare alternatives, run a time-boxed experiment (use the `poc` skill).

## At-a-Glance Comparison Matrix

| Criterion / Constraint | Alt 1: Status Quo | Alt 2: [Title] | Alt 3: [Title] |
| --- | --- | --- | --- |
| *Constraint 1 (e.g., Cost)* | | | |
| *Constraint 2 (e.g., Time to ship)* | | | |
| *Constraint 3 (e.g., Operational load)* | | | |
| **Reversibility** | | | |

## Alternative 1: Status Quo (Do Nothing)

What happens over the next 6–24 months if we keep the current approach?

### Pros
- *(Tie directly to a constraint or concrete operational fact)*

### Cons
- *(Tie directly to a constraint or concrete operational fact)*

## Alternative 2: [Title]

Concise description of how this alternative solves the problem.

### Pros
- ...

### Cons
- ...

---

# Decision

> Explain which alternative is chosen (or why none was chosen if `REJECTED` / `CLOSED`) and the rationale behind this choice.
> *Tip: When moving to `PROPOSED`, the owner should pre-fill this section with their recommended alternative to focus review.*

## Consequences

> Engineering and business decisions are about trade-offs. Explicitly list the accepted downsides, ongoing maintenance costs, and follow-on impacts of this choice.

## Revisit Triggers

> Under what concrete conditions should a future team or AI agent reopen this topic with a new Decision Record?

- Revisit if `[metric / volume / cost / regulatory condition]` exceeds `[threshold]`.
- Revisit if `[key assumption]` is invalidated.

## Risk Assessment

> Focus primarily on **compliance, security, privacy, and legal/reputational risks** (general technical/operational trade-offs belong in *Consequences* above).

| Threat | Impact | Likelihood | Mitigation |
| --- | --- | --- | --- |
| *(What could go wrong?)* | *(What happens if it materializes?)* | Low / Medium / High | *(Accepted risk, or concrete mitigation + owner)* |

## Action Points

> Link to your issue tracker (Jira, Linear, GitHub Issues, etc.) for initiatives/epics/tasks to execute this decision, any follow-up `tdd`, and any `tech-radar` update if a technology changes ring.

- [ ] ...

---

# References

> Links to supporting data, prior Decision Records, PoC findings, benchmarks, or related documents.

- ...
