# Publisher-Subscriber (Async Event Decoupling)

**Essence:** Decouple event producers from downstream consumers via a topic/event broker so a publisher announces facts once and **any number of independent subscribers process them asynchronously** — preventing a slow or broken downstream subscriber from blocking the publisher or other subscribers.

---

## How It Works

```mermaid
flowchart LR
    P["Order Service<br/>(DB + Outbox Table)"] -->|"Transactional Outbox<br/>Relay"| B["Event Broker / Topic<br/>(order.placed)"]
    B --> S1["Billing Subscription<br/>(Healthy)"]
    B --> S2["Inventory Subscription<br/>(Healthy)"]
    B -.->|"Down 30 mins:<br/>Buffers safely & catches up"| S3["Analytics Subscription<br/>(Isolated Failure)"]
```

- The publisher emits immutable domain events (`order.placed`, `user.verified`) without knowing who listens, how many subscribers exist, or whether they are currently online.
- Each subscriber maintains its **own independent queue/offset** — if Analytics goes down for an hour, Billing and Inventory keep running at full SLO while Analytics's subscription buffers events until it recovers.
- **Transactional Outbox (preventing dual-write loss):** When a service must both update its database *and* publish an event, write the event to an `outbox` table **inside the same local database transaction**, then relay outbox rows to the broker asynchronously. This eliminates the classic crash-between-DB-and-broker gap without distributed 2PC locks.

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - Look for brittle synchronous fan-out chains (e.g., `Order API` synchronously calling Billing, Email, Loyalty, CRM, and Analytics inside one HTTP request — dragging [Composite SLO](../composite-slo-and-tradeoffs.md#1-composite-slo-serial-vs-parallel-dependencies) into the floor). Move non-critical side effects to pub/sub events first so checkout succeeds even when CRM or Analytics is down.
  - Add an **Outbox table** on the highest-value business events (payments, orders) where silent event loss hurts revenue, before attempting full event-driven rewrites.
- **Designing a new system:**
  - Keep event payloads **versioned, backward-compatible, and lean** (use [Claim-Check](./claim-check.md) for bulky data).
  - Require every subscriber to be **idempotent** (at-least-once delivery is the norm) and attach a monitored **Dead-Letter Queue** per subscription.

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Event-driven ≠ automatically simpler:** Pub/sub trades synchronous availability coupling for **eventual consistency, harder end-to-end tracing, schema evolution governance, and distributed debugging complexity**.
- **Skip pub/sub when:**
  - There is only **one** consumer executing a direct command (use a simple point-to-point [Queue](./queue-based-load-leveling.md) or direct HTTP call with timeouts/fallbacks).
  - The caller strictly needs an immediate, strongly consistent answer before responding to the user.

---

## Practical Traps

- **Event-driven spaghetti (hidden choreography):** Chaining 7 services via implicit pub/sub hops with no correlation IDs or central visibility makes incident debugging a nightmare (for complex multi-step business flows with rollback needs, see [Compensating Transaction & Saga](./compensating-transaction-and-saga.md)).
- **Shared consumer group by mistake:** Two unrelated services accidentally subscribing under the same consumer group steal messages from each other instead of each getting every event.
- **Breaking schema changes:** Removing or renaming a field in an event silently crashes downstream subscribers you didn't know existed — treat event schemas like public APIs with contract tests.
- **Broker as a single point of failure:** Ensure the message broker itself runs multi-AZ with monitoring on lag, disk/retention limits, and DLQ growth.

---

## Pairs With & Alternatives

- **Point-to-point work buffering:** [Queue-Based Load Leveling](./queue-based-load-leveling.md)
- **Large event payloads:** [Claim-Check](./claim-check.md)
- **Multi-step workflows requiring rollback:** [Compensating Transaction & Saga](./compensating-transaction-and-saga.md)
- **Observability & correlation IDs:** `prr` skill (distributed tracing across async boundaries)
