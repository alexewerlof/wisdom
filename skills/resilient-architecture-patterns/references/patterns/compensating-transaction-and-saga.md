# Compensating Transaction & Saga

**Essence:** Maintain business consistency across **multi-step distributed workflows** where traditional ACID distributed transactions (two-phase commit / 2PC) are unavailable or too brittle — breaking work into local atomic steps and executing explicit **compensating actions** to semantically undo prior steps when a later step fails.

---

## How It Works

```mermaid
flowchart LR
    S1["Step 1: Reserve Inventory"] --> S2["Step 2: Charge Payment"] --> S3["Step 3: Book Shipping"]
    S3 -.->|"Fails!"| C2["Compensate 2: Refund Payment"] -.-> C1["Compensate 1: Release Inventory"]
```

- **Local Steps:** Each service commits its own local transaction independently (no long-held cross-service locks blocking availability).
- **Compensating Transaction:** Because earlier steps already committed and may have been observed externally, you cannot execute a raw SQL `ROLLBACK`. Instead, run an explicit **semantic undo** (e.g., *issue refund* instead of deleting the charge; *cancel reservation*; *send correction email*).
- **Two Coordination Styles:**
  1. **Orchestration (Recommended default for > 3 steps):** One explicit **Saga Coordinator / Workflow Engine** drives the state machine (`Step 1 → Step 2 → Step 3` and triggers compensations on failure). Easy to inspect, monitor, timeout, and debug.
  2. **Choreography:** Services react to each other's [Pub/Sub events](./publisher-subscriber.md). Works for tiny 2–3 step flows, but quickly turns into untraceable spaghetti with hidden cyclic dependencies as steps grow.

### Three Types of Saga Steps

- **Compensatable steps:** Steps before the point of no return that have a defined undo action.
- **Pivot step:** The go/no-go decision step (e.g., payment authorization) — once it succeeds, the saga runs forward to completion rather than rolling back.
- **Retryable steps:** Steps *after* the pivot that must eventually succeed via durable retries ([Queue-Based Load Leveling](./queue-based-load-leveling.md)) and idempotency.

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - Audit existing multi-service workflows (checkout, onboarding, provisioning) where a partial failure currently leaves "half-created" corrupt records requiring manual DB surgery.
  - **First ask if you actually need a distributed saga:** Often the pragmatic fix is moving two tightly coupled tables back into the **same database transaction** (simplifying architecture!) or deferring non-critical post-pivot steps (email, CRM sync) onto durable retry queues.
  - Where distributed steps are unavoidable (e.g., calling an external payment gateway + shipping carrier), persist an explicit **workflow state table** (`PENDING`, `CHARGED`, `COMPENSATING`, `FAILED_NEEDS_MANUAL_REVIEW`) and write a reconciliation job/playbook for stuck states.
- **Designing a new system:**
  - Design **compensating actions and idempotency keys** alongside the forward path from day one — retrofitting undo semantics after launch is notoriously painful.
  - Put a **deterministic [Watchdog](./watchdog-timeouts.md) & escalation path** on every saga so stuck workflows never sit silently in limbo.

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Avoid distributed sagas whenever a local ACID transaction works!** Sagas introduce **lack of isolation** (dirty reads: a customer briefly sees an order before it gets cancelled), complex edge cases when a compensating transaction *itself* fails, and heavy testing overhead.
- **Never split a cohesive monolith into microservices just to reinvent database transactions poorly as Sagas.** Remember simplicity (*"the price of reliability is the pursuit of utmost simplicity"*).

---

## Practical Traps

- **Assuming compensating transactions never fail:** A refund API call can time out just like a charge call. Compensating actions **must themselves be idempotent, retryable, and eventually escalate to a human operational alert/playbook** if retries exhaust.
- **Ignoring isolation anomalies (semantic locks):** While Step 2 is running, another request reads or modifies the uncommitted Saga state. Use explicit status states (`RESERVING`, `PAYMENT_PENDING`) so concurrent callers treat in-flight records safely.
- **Forgetting that some real-world actions cannot be undone:** You can't "un-send" an SMS or un-ship a physical truck — order your saga so irreversible external actions sit **after** the pivot step whenever possible.
- **Untraceable Choreography:** Spreading a 6-step financial workflow across implicit event listeners with no single place to inspect workflow state during an incident.

---

## Pairs With & Alternatives

- **Simpler alternative for one-way async work:** [Queue-Based Load Leveling](./queue-based-load-leveling.md), [Publisher-Subscriber](./publisher-subscriber.md)
- **Required for safe step & compensation retries:** [Retry (with Idempotency)](./retry.md)
- **Preventing hung workflows:** [Watchdog Timeouts](./watchdog-timeouts.md)
- **Keeping clients informed of multi-step progress:** [Asynchronous Request-Reply](./async-request-reply.md)
