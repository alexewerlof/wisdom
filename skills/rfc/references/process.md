# RFC Process & Lifecycle

Because RFCs lack the built-in decision structure of a `decision-record` or `tdd`, the process must enforce **sharp questions, a hard comment deadline, and a mandatory closing summary** — otherwise RFCs turn into endless comment threads that fade into obscurity.

## Lifecycle & Statuses

```mermaid
stateDiagram-v2
    direction LR
    [*] --> DRAFT
    DRAFT --> OPEN_FOR_COMMENT : Feedback questions & deadline set
    DRAFT --> ABANDONED : Redirected to specialized format or dropped
    OPEN_FOR_COMMENT --> CONCLUDED : Deadline reached & closing summary published
    OPEN_FOR_COMMENT --> ABANDONED : Topic no longer relevant
    CONCLUDED --> [*]
    ABANDONED --> [*]
```

| Status | Meaning |
| --- | --- |
| `DRAFT` | Owner is clarifying the topic, verifying no specialized format fits better, and framing specific feedback questions. |
| `OPEN FOR COMMENT` | Published in a public channel with a clear **Comment Due Date** and target audience. |
| `CONCLUDED` | Comment window closed, **Closing Summary** written, and any concrete follow-up artifacts (policy edits, `decision-record`s, `prd`s) linked and announced in the public channel. |
| `ABANDONED` | Closed without action (or superseded by migrating into a sharper format like `decision-record` or `tdd`). |

## Operating Rules

1. **Always check if it should split or convert:** If an RFC starts attracting heated debates over *specific technical alternatives*, stop trying to resolve them in the RFC — spin them out into focused `decision-record`s.
2. **Enforce the Comment Due Date:** Do not leave an RFC open indefinitely. Send a 48-hour reminder before the deadline, then close and synthesize.
3. **Never leave commenters hanging:** Always publish the **Closing Summary** in the public channel so contributors see how their input shaped the outcome.
