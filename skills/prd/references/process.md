# PRD Process & Lifecycle

Unlike an immutable Decision Record, a **PRD is a living delivery document** co-created by the product trio (Product, Design, Engineering) during discovery and delivery, then archived once shipped.

## Lifecycle & Statuses

```mermaid
stateDiagram-v2
    direction LR
    [*] --> DRAFT
    DRAFT --> IN_REVIEW : Problem, evidence & scope ready
    IN_REVIEW --> APPROVED : Trio & stakeholders aligned
    IN_REVIEW --> DRAFT : Major gaps or scope pivot
    APPROVED --> SHIPPED : Released & metrics evaluated
    DRAFT --> ARCHIVED : Deprioritized
    IN_REVIEW --> ARCHIVED : Rejected / not worth building
    SHIPPED --> ARCHIVED : Post-launch review complete
```

| Status | Meaning |
| --- | --- |
| `DRAFT` | Problem discovery, user evidence, non-goals, and initial solution framing are being shaped with Design and Engineering. |
| `IN REVIEW` | Ready for async comments and alignment review with core stakeholders (Engineering, Design, GTM, Legal/Compliance as needed). |
| `APPROVED` | Core scope (`P0`), success metrics, and risk mitigations are agreed; Engineering breaks down `tdd` / `decision-record` / tickets. |
| `SHIPPED` | Launched to users; Primary and Guardrail metrics are being evaluated against targets. |
| `ARCHIVED` | Complete (with post-launch outcome recorded) or deprioritized; preserved for institutional memory. |

## Collaborative Discovery Rules

1. **Co-author early, never throw specs over the wall.** Bring Engineering and Design in while the PRD is still at Section 2 (*Problem & Evidence*), before locking into a single UI or solution.
2. **Keep the Decision Log current.** As technical feasibility (`tdd` / `poc`) or usability tests reveal trade-offs, update scope and log the decision with a date and owner.
3. **Close the loop post-launch.** 2–6 weeks after shipping, add a brief 3-line outcome note comparing actual Primary/Guardrail metrics against the targets — otherwise nobody learns whether the bet worked.
