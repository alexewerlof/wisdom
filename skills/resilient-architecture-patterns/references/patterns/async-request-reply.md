# Asynchronous Request-Reply

**Essence:** Decouple slow, variable, or unreliable backend operations (report generation, media transcoding, batch imports, multi-step AI/LLM workflows) from brittle synchronous HTTP connections by **immediately returning `202 Accepted` with a job status handle** and delivering the result via polling or webhook callbacks.

---

## How It Works

```mermaid
sequenceDiagram
    participant C as Client
    participant A as API Gateway / Endpoint
    participant Q as Durable Queue & Workers
    participant S as Job Status Store
    C->>A: POST /jobs (with Idempotency-Key)
    A->>Q: Enqueue job
    A->>S: Record status = PENDING
    A-->>C: 202 Accepted + Location: /jobs/{id} + Retry-After
    Q->>S: Worker completes → status = SUCCEEDED + result URI
    C->>A: GET /jobs/{id} (poll or await webhook)
    A-->>C: 200 OK / 303 See Other → Result
```

1. The client submits work (ideally with an **idempotency key** so submitting twice doesn't launch duplicate expensive jobs).
2. The API validates the request, persists a job record, enqueues the work ([Queue-Based Load Leveling](./queue-based-load-leveling.md)), and immediately responds **`202 Accepted`** with a status endpoint (`Location: /jobs/{id}`) and suggested `Retry-After` interval.
3. Background workers execute the long operation under a [worker watchdog](./watchdog-timeouts.md) and update the status store (`PENDING → RUNNING → SUCCEEDED | FAILED`).
4. The client checks `/jobs/{id}` (polling with backoff, Server-Sent Events/WebSockets, or receiving a signed webhook callback) and retrieves the final artifact (often via [Claim-Check](./claim-check.md) / pre-signed object URL).

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - Identify endpoints constantly hitting gateway/CDN 30–60s HTTP timeouts (exports, bulk edits, payment reconciliations, slow third-party/LLM orchestrations). Converting just those 1–2 endpoints to `202 Accepted` + status polling eliminates timeout-induced client retries and frees web worker threads immediately.
  - Pair with UX patterns (progress state / skeleton UI) so consumers perceive responsiveness even when backend processing takes seconds or minutes.
- **Designing a new system:**
  - Set a clear architectural rule: any operation whose P99 exceeds your interactive HTTP budget (e.g., `> 2–5 seconds`) or depends on slow/flaky third parties uses **Asynchronous Request-Reply** from day one.
  - Store explicit job timestamps (`created_at`, `started_at`, `completed_at`) so you can measure **end-to-end job freshness SLIs** (`service-level-modeling`) rather than measuring only the fast `202` acknowledgement!

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Skip Async Request-Reply when:**
  - The operation completes reliably in well under a second — adding job tables, queues, and polling state machines to fast CRUD calls creates unnecessary complexity for both server and client.
  - Real-time bidirectional streaming is actually required (use streaming/SSE directly instead of polling).

---

## Practical Traps

- **Measuring the wrong SLI (Vanity `202` Availability):** Reporting `99.99%` availability because `POST /jobs` returned `202` quickly while 20% of queued jobs failed silently or sat stuck for 2 hours. Always tie your SLI to **end-to-end job completion within consumer freshness bounds**.
- **Polling DDoS:** Returning `202` without `Retry-After` guidance leads clients to poll `/jobs/{id}` every 100ms, crushing the status database. Enforce `Retry-After`, rate-limit status polling, or use push/SSE where practical.
- **Zombie `RUNNING` jobs forever:** A worker crashes mid-job without updating status, leaving the client polling `RUNNING` until eternity. Pair with a [Watchdog timeout](./watchdog-timeouts.md) / heartbeat lease that marks abandoned jobs `FAILED` or retries them safely.
- **Unauthenticated or guessable job IDs:** Use unguessable UUIDs and enforce tenant/user authorization on `GET /jobs/{id}` so callers can't read another tenant's job outputs.

---

## Pairs With & Alternatives

- **Underlying execution buffer:** [Queue-Based Load Leveling](./queue-based-load-leveling.md)
- **Storing large job outputs:** [Claim-Check](./claim-check.md)
- **Detecting stuck jobs:** [Watchdog Timeouts](./watchdog-timeouts.md)
- **Multi-step async orchestration with rollback:** [Compensating Transaction & Saga](./compensating-transaction-and-saga.md)
