# TDD Process & Lifecycle

A TDD keeps architectural alignment lightweight, collaborative, and grounded in operational reality *before* engineers write production code.

## Lifecycle & Statuses

```mermaid
stateDiagram-v2
    direction LR
    [*] --> DRAFT
    DRAFT --> PROPOSED : Ready for stakeholder review
    DRAFT --> CLOSED : Abandoned before review
    PROPOSED --> APPROVED : Ready to build
    PROPOSED --> PROPOSED : Needs revisions (next session)
    PROPOSED --> REJECTED : Design will not be built
    PROPOSED --> CLOSED : Underlying need disappeared
    APPROVED --> [*]
    REJECTED --> [*]
    CLOSED --> [*]
```

| Status | Meaning | Next Status |
| --- | --- | --- |
| `DRAFT` | Team is working through architecture, dependencies, APIs, failure scenarios, and SLOs with early async feedback. | `PROPOSED`, `CLOSED` |
| `PROPOSED` | Design is coherent and ready for a formal TDD review session with team members and stakeholders. | `APPROVED`, `PROPOSED` (iterate), `REJECTED`, `CLOSED` |
| `APPROVED` | Stakeholders and accountable approvers agree the service is ready to be built; work breaks down into tickets and early `prr` checks. | — |
| `REJECTED` | The proposed design will not be built as formulated. | — |
| `CLOSED` | Abandoned because the product need changed or is no longer worth building. | — |

## Running the TDD Review Session

1. **Circulate async first:** Share the `PROPOSED` TDD in a public channel ahead of the session so stakeholders can comment on clarity issues before meeting.
2. **Start with a brief silent read** (10 minutes if attendees haven't read in advance) and focus live discussion on **Objectives of This TDD Session**, **Dependencies**, **Failure Scenarios**, and **SLOs**.
3. **Bring two people from the owning team:** One presents/moderates while the other takes **Meeting Notes** (or rotate).
4. **Record outcomes explicitly:** Fill in the **Decisions** section and post highlights back to the public channel so absent stakeholders stay informed.
5. **Bridge to production readiness:** Invite SRE/Platform partners early (Early Engagement model in the `prr` skill) rather than waiting until launch week to discover missing observability, load limits, or single points of failure.
