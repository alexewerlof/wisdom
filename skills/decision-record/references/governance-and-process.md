# ADR / DR Governance, Lifecycle, Roles & Tiers

Keep Decision Records **cheap**: if effort or bureaucracy exceeds value, teams bypass them and org alignment collapses.

## Policy

- **Significance threshold (*X* months / *Y* teams):** Require an ADR/DR when impact lasts beyond ***X* months** or blast radius exceeds ***Y* people/teams**. Start with **large *X* and *Y***; lower gradually as maturity grows while avoiding over-documentation.
- **Dedicated public channel:** Every ADR gets a public channel (`#adr-XXX-short-topic` / `#dr-XXX-short-topic`) for all discussion. Owner keeps the doc synced with channel insights; Contributors help verify completeness.
- **Announce transitions:** Post every status change (`DRAFT` → `PROPOSED` → `APPROVED` | `REJECTED` | `CLOSED`) in the channel.
- **Open authoring, accountable approval:** Anyone may create and own an ADR; only an accountable party per [Tiers](#tiers) may approve it.
- **Central & accessible:** Store all ADRs in one org-wide repo so anyone can learn or contribute.

## Lifecycle & Process

Three phases: work in progress (`DRAFT`), ready for review (`PROPOSED`), and commenced/settled (`APPROVED`, `REJECTED`, `CLOSED`).

```mermaid
stateDiagram-v2
    direction LR
    [*] --> DRAFT
    DRAFT --> PROPOSED
    DRAFT --> CLOSED
    PROPOSED --> APPROVED
    PROPOSED --> REJECTED
    PROPOSED --> CLOSED
    APPROVED --> [*]
    REJECTED --> [*]
    CLOSED --> [*]
```

| Status | Meaning | Next |
| --- | --- | --- |
| `DRAFT` | Problem, constraints, and options shaped via open feedback. | `PROPOSED`, `CLOSED` |
| `PROPOSED` | Ready for tier review (and [ADR Forum](./rollout-and-forum.md#adr-forum) if needed). | `APPROVED`, `REJECTED`, `CLOSED` |
| `APPROVED` | Option accepted; work starts (epics/tickets; optional `tdd` — [Document Ecosystem](./document-ecosystem.md)). | — |
| `REJECTED` | No option chosen; decided not to solve problem as formulated. | — |
| `CLOSED` | Abandoned: problem invalid or not worth solving. | — |

- **Superseding (immutable snapshots):** Not a status. Freeze commenced ADRs (`APPROVED`/`REJECTED`/`CLOSED`) as dated snapshots; write a new ADR and cross-link `Supersedes` / `Superseded by` in metadata.
- **Reopening `CLOSED` / `REJECTED`:** Treat `CLOSED` like a closed PR — reopen and re-propose, or recycle into a new ADR. Invite stakeholders and notify original participants in the channel.
- **Async-first, sync as escalation:** Default to async comments/threads. Hold a focused **working meeting** only if async lacks bandwidth, then immediately post agenda + outcomes to the channel and doc so nobody feels left out. Escalate cross-team/contested `PROPOSED` ADRs to [ADR Forum](./rollout-and-forum.md#adr-forum); settle Tier 4 decisions in-team.

## Roles

Apply pragmatically — focus on value contributed, not territorial mandates.

- **Owner** *(accountable for **document & process**)*: Drafts/updates ADR from feedback & channel; clarifies context, assumptions, constraints, and options; creates `#adr-XXX`, invites stakeholders, broadcasts org-wide, and answers questions; identifies all Approvers, coordinates decision, and schedules/moderates the Forum; records decision, consequences, risks, and actions with Approver; announces status transitions. Switching owners or **co-owning** is normal.
- **Contributor** *(consulted for expertise & critique)*: Sharpens framing, assumptions, constraints, options, pros/cons, and risks in doc/channel; cannot approve/veto (Approver's mandate), though strongly shapes outcome; may implement or advise.
- **Approver** *(accountable for **the decision itself**)*: Approves/rejects, allocates resources, and lives with trade-offs. Must cover *every* implementing/maintaining team and *every* impacted consuming team (**no partial sign-off**). May equal Owner for small internal calls where author holds accountability.

## Tiers

Decide with the **smallest impacted group** (implementers + consumers) so decisions live where consequences live ([ownership trio](https://alexewerlof.medium.com/the-ownership-trio-482a4e5f666d)).

| Tier | Impact Radius | Typical Approver | Contributors | Example |
| --- | --- | --- | --- | --- |
| **Tier 1** | Company-wide | VP / CTO / Enterprise Architecture | Team, Staff+, Enterprise Architects | Changing primary cloud (GCP/AWS/Azure) |
| **Tier 2** | Domain / Business unit | Director / Head of Engineering | Team, Sr Staff, Directors, Architects | Domain-wide Tech Radar rollout |
| **Tier 3** | Multi-team / cluster(s) | Sr EM / Director / cluster Staff Eng | Team, Staff Eng, EMs | Shared API REST → GraphQL |
| **Tier 4** | Single team (external API intact) | Engineering Manager / Team | Team members | Spring Boot → Dropwizard in one service |

- **Org-size adaptation:** Titles vary between ~1,500- and ~15,000-engineer orgs (EAs, Sr EMs, Clusters/ARTs). Map *Approver* to real accountability lines while keeping the 4 impact boundaries intact.
- **Rules of thumb:** Tier 4 internal refactors stay in-team (no cross-org ceremony); Tier 3 (outer group interfaces intact) goes to cluster leader(s) + Staff Eng; Tiers 1–2 get broader review with accountable approvers.

## Decision Anti-Patterns

Never decide by:
- **Majority voting:** Skewed by attendance; fails unless context, accountability, implementation effort, and maintenance burden are evenly distributed.
- **HiPPO (Highest Paid Person's Opinion):** Seniority does not confer full awareness of technical nuance.
- **Loudest voice:** Talk is cheap; evidence and reasoning must beat airtime dominance.
