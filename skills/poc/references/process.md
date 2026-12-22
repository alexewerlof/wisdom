# PoC Process & Lifecycle

A PoC succeeds when it produces **maximum learning for minimum investment** — and never quietly mutates into unreviewed production code or permanent shadow processes.

## Lifecycle & Statuses

```mermaid
stateDiagram-v2
    direction LR
    [*] --> DRAFT
    DRAFT --> ACTIVE : Scope, hypothesis & safety approved
    DRAFT --> CANCELLED : No longer needed
    ACTIVE --> COMPLETED : Time-box ended & data recorded
    ACTIVE --> CANCELLED : Invalidated early or blocked
    COMPLETED --> [*]
    CANCELLED --> [*]
```

| Status | Meaning | Next Status |
| --- | --- | --- |
| `DRAFT` | Hypothesis, scope, participants, safety guardrails, and timeline are being aligned across teams. | `ACTIVE`, `CANCELLED` |
| `ACTIVE` | Experiment is running within its agreed time-box and safe environment/cohort. | `COMPLETED`, `CANCELLED` |
| `COMPLETED` | Time-box finished; empirical findings are documented, fed back into the parent decision, and experimental artifacts are torn down. | — |
| `CANCELLED` | Stopped early because the parent decision changed, prerequisites were unavailable, or safety thresholds tripped. | — |

## Roles

- **PoC Owner:** Writes and maintains the PoC document, tracks prerequisites across teams, records empirical results objectively, updates the parent decision/channel, and ensures teardown happens.
- **Participating Teams / Contributors:** Supply prerequisite access/contracts, run test scenarios, and validate observations.
- **Sponsor / Parent Decision Approver:** Confirms the PoC scope will actually produce the evidence needed to unblock the decision (preventing wasted effort).

## Operating Cadence

1. **Align before building:** Share the `DRAFT` in the parent Decision Record's public channel (or dedicated `#poc-XXX` channel) and confirm with the Approver: *"If this PoC yields X, will that be enough to decide?"*
2. **Start early on cross-team prerequisites:** Surface holidays, regional vacations, access approvals, and external dependencies in the **When?** section before starting the clock.
3. **Keep experiments separate:** If an initiative has 4 distinct unknowns (e.g., auth flow, consent, data sync, account deletion), run them as **PoC 1, PoC 2, PoC 3, PoC 4** — not one monolithic mega-PoC.
4. **Publish raw findings, not spin:** Document failed cases and surprises honestly in the Test Matrix. A disproved hypothesis that prevents a bad 6-month build is a huge win.
5. **Tear down on schedule:** Delete temporary endpoints, feature flags, test accounts, or pilot overrides when the PoC closes so "temporary" hacks never become production debt.
