# Watchdog (Timeouts & Loop Bounds)

**Essence:** Enforce a hard **upper bound on time or iterations** for every I/O operation, queue job, lock, and agentic loop so stalled work fails cleanly and gets cleaned up before exhausting resources or wrecking latency SLOs.

> **SLO Commitment vs. Operational Failure:** Keep a deliberate separation between your **SLO commitment** (what consumers expect) and your **watchdog cutoff** (the operational failure boundary where the system kills/cleans up stuck work).

---

## How It Works

```mermaid
sequenceDiagram
    participant C as Caller / Supervisor
    participant W as Watchdog Timer / Counter
    participant D as Worker / Remote Service
    C->>W: Start deadline (e.g., 4m) / max steps
    C->>D: Invoke operation (SLO target: < 2m)
    alt Finishes within deadline
        D-->>C: Result
        C->>W: Cancel watchdog
    else Exceeds watchdog limit
        W-->>C: Abort & trigger cleanup
        C->>D: Cancel / kill stuck worker / drop stale job
    end
```

### Three Critical Contexts

1. **Transactional services (REST APIs, RPCs, DB queries):** High latency either makes data useless (real-time dashboards) or destroys UX (video streaming). Set explicit **connect**, **read/idle**, and **overall request** timeouts — never trust language/library defaults (many default to infinite or 60–300s).
2. **Asynchronous workloads (worker queues):** Tie the watchdog to consumer freshness guarantees with cleanup headroom. Example: if the SLO requires queued items to finish in **`< 2 minutes`** (after which results are stale), set a **watchdog at `4 minutes`**. Passing `2m` already counts as an SLO failure; passing `4m` triggers active cleanup (removing the stale item or killing the wedged worker).
3. **Agentic & LLM loops:** Always put a deterministic watchdog on **maximum tool-call wait time** and **maximum reasoning/debate iterations** (e.g., breaking an adversarial Critic–Judge loop that would otherwise argue indefinitely burning tokens and budget).

### Deadline Propagation Across Call Chains

In multi-hop chains (`Gateway → Service A → Service B → DB`), propagate the **remaining request deadline** downstream rather than applying independent static timeouts at each hop. Otherwise `Service B` keeps burning CPU and DB locks for 10 seconds on a request that `Gateway` already timed out after 2 seconds.

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - Grep the codebase for every HTTP client, DB driver, RPC client, and lock acquisition that lacks an explicit timeout — this is one of the cheapest, highest-ROI reliability fixes you can make to an existing service.
  - Set initial timeouts from **observed P99.9 latency + safety margin** (not guesses), then tighten iteratively as tail latency improves.
  - Add a process/job-level watchdog to background workers that currently hang silently on zombie sockets or stuck third-party calls.
- **Designing a new system:**
  - Bake deadline propagation (`context.Context` / gRPC deadlines / deadline headers) into the standard service middleware from day one.
  - Pair every external call timeout with an explicit failure policy ([Retry](./retry.md), [Circuit Breaker](./circuit-breaker.md), or [Fallback](./fallback.md)).

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Always set *some* bound:** Unlike heavy distributed patterns, setting explicit timeouts has near-zero infrastructure cost — there is almost never a good reason for an unbounded I/O call or infinite loop.
- **Don't set timeouts aggressively tight without data:** Overly tight timeouts abort slow-but-healthy requests right before they finish, triggering unnecessary [retries](./retry.md) that double load and worsen latency.

---

## Practical Traps

- **Timeout inversion (caller timeout < downstream timeout):** Caller times out at 2s and retries while the downstream keeps working for 30s — amplifying server load with zero consumer benefit.
- **Forgetting that timeout ≠ failure to execute:** On a write/mutation, a timeout only means you didn't receive the response; the server may still have committed the change. Pair write timeouts with idempotency before retrying.
- **Idle/keep-alive vs. total request timeout confusion:** A trickle-response server sending 1 byte per second bypasses a read-idle timeout unless you also enforce a **total request deadline**.

---

## Pairs With & Alternatives

- **Stopping repeated timeouts:** [Circuit Breaker](./circuit-breaker.md)
- **Recovering from brief blips:** [Retry (Backoff, Jitter & Idempotency)](./retry.md)
- **Legitimately long operations:** [Asynchronous Request-Reply](./async-request-reply.md)
- **Legacy retrofit without editing app code:** [Ambassador & Sidecar](./ambassador-and-sidecar.md)
