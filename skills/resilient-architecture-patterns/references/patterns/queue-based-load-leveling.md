# Queue-Based Load Leveling (with Competing Consumers & Priority Queues)

**Essence:** Insert a durable **message queue** between bursty producers and slower/fragile workers so traffic spikes are absorbed cleanly, producers keep accepting writes even when workers are down, and multiple independent workers process work reliably in parallel.

---

## How It Works

```mermaid
flowchart LR
    P["Producers<br/>(Bursty Traffic)"] --> Q1["High-Priority Queue<br/>(e.g. OTP / Checkout)"]
    P --> Q2["Standard Queue<br/>(e.g. Batch / Exports)"]
    Q1 --> W1["Competing Worker 1"]
    Q1 --> W2["Competing Worker 2"]
    Q2 --> W3["Competing Worker 3"]
    W1 -.->|"Poison pill (after max attempts)"| DLQ["Dead-Letter Queue (DLQ)<br/>+ Alert & Replay Playbook"]
```

### Three Tightly Linked Queue Patterns

1. **Queue-Based Load Leveling:** Smooths sharp arrival spikes into a steady consumption rate the downstream database or third-party API can safely sustain — breaking synchronous write coupling in [Composite SLO math](../composite-slo-and-tradeoffs.md#1-composite-slo-serial-vs-parallel-dependencies).
2. **Competing Consumers:** Multiple stateless worker instances pull concurrently from the same queue. If Worker 1 crashes mid-job, its visibility lease expires and Worker 2 picks up the message automatically — giving horizontal scale and built-in worker fault tolerance.
3. **Priority Queue:** When critical work (password resets, payment webhooks) and low-priority bulk jobs (monthly invoices, CSV exports) share one FIFO queue, a bulk spike starves urgent consumers. Separate into distinct **High / Standard / Low queues** (or broker priority lanes) with dedicated worker pools ([Bulkhead](./bulkhead.md)) so urgent tasks keep meeting freshness SLOs.

### Non-Negotiable Operational Mechanics

- **Idempotent consumers:** Almost all reliable queues deliver **at-least-once** — duplicate deliveries *will* happen on worker crashes or lease timeouts. Track processed message IDs or use idempotent upserts so reprocessing is safe.
- **Poison-pill protection (Dead-Letter Queue, DLQ):** Cap redelivery attempts (e.g., 3–5× with backoff) and route unprocessable messages to a monitored **DLQ** with a documented replay playbook — otherwise one corrupt message loops forever and stalls the whole queue.
- **Visibility timeout > processing watchdog:** Set message visibility/lock timeout slightly longer than your [worker watchdog timeout](./watchdog-timeouts.md) so a slow job isn't redelivered to a second worker while still running.

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - Identify synchronous endpoints doing heavy side-effect work inline (sending emails, generating PDFs, syncing CRM/ERP, calling flaky third-party APIs). Move the side effect onto a durable queue and return immediately (or pair with [Async Request-Reply](./async-request-reply.md)).
  - Split one overloaded "everything queue" into **Fast/Critical** vs. **Slow/Bulk** queues to stop background backfills from wrecking user-facing freshness SLOs.
  - Add a **DLQ depth alert** and **queue age (oldest message) SLI** — queue length alone lies if workers are completely stuck!
- **Designing a new system:**
  - Use queues by default wherever consumers don't need an immediate synchronous result from a downstream dependency.
  - Size queue depth/age limits explicitly and wire backpressure or [Load Shedding](./load-shedding.md) if backlog exceeds consumer freshness tolerance.

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Skip queues when:**
  - The user genuinely needs a synchronous answer right now (e.g., *"is my password valid?"* or *"is this username taken?"*) — shoving a synchronous RPC over a queue adds latency, operational moving parts, and debugging pain for zero gain.
  - Ordering across *all* messages must be strictly global (competing consumers weaken strict global FIFO; use per-key partitioning / *Sequential Convoy* only if per-entity ordering is actually required).

---

## Practical Traps

- **Unbounded queue masking a dead consumer:** Producers happily enqueue 2 million jobs while workers have been crashing for 6 hours — always alert on **oldest unacked message age**, not just HTTP 200s at the producer!
- **Forgetting the DLQ ("write-only graveyard"):** Messages pile up in a DLQ nobody monitors or replays, silently losing customer work.
- **Giant payloads in the queue:** Stuffing 20MB PDFs or raw images directly into queue messages exhausts broker memory — use [Claim-Check](./claim-check.md) instead.
- **Dual-write inconsistency:** Writing to the database and then publishing to the queue without a transactional outbox can lose the message if the process crashes between the two calls (see [Publisher-Subscriber](./publisher-subscriber.md)).

---

## Pairs With & Alternatives

- **Event fan-out to multiple independent services:** [Publisher-Subscriber](./publisher-subscriber.md)
- **Large message payloads:** [Claim-Check](./claim-check.md)
- **Keeping HTTP clients informed of async work:** [Asynchronous Request-Reply](./async-request-reply.md)
- **Cleaning up stuck workers:** [Watchdog Timeouts](./watchdog-timeouts.md)
- **Isolating priority workers:** [Bulkhead](./bulkhead.md)
