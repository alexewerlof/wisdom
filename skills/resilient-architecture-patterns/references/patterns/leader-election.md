# Leader Election

**Essence:** Coordinate a group of redundant instances so **exactly one elected leader** executes a singleton task (scheduled cron jobs, partition assignment, cluster coordination) while standby instances wait to automatically take over if the leader fails — preventing duplicate execution, race conditions, and single-instance downtime.

---

## How It Works

```mermaid
flowchart LR
    I1["Instance 1 (Leader)<br/>Holds Lease #42"] <-->|"Renew lease<br/>before TTL expires"| L["Consensus / Lease Store<br/>(etcd / ZooKeeper / DB Advisory Lock)"]
    I2["Instance 2 (Standby)"] -.->|"Watches lease;<br/>acquires Lease #43 if #42 expires"| L
    I1 -->|"Writes with Fencing Token #42"| R["Shared Resource / Store<br/>(Rejects stale tokens < 43!)"]
```

1. **Lease Acquisition:** Multiple instances attempt an atomic compare-and-swap / distributed lock acquisition against a fault-tolerant lease store (e.g., Raft-backed store like etcd/Consul, Kubernetes Lease, or a DB lease row) with a bounded **TTL**.
2. **Heartbeat Renewal:** The winning leader periodically renews its lease before TTL expiration.
3. **Automatic Failover:** If the leader crashes or loses connectivity, the lease expires and a standby instance acquires leadership and resumes the singleton job.
4. **Fencing Tokens (Critical for Correctness!):** Because of GC pauses or network partitions, an old leader can *think* it still holds the lease after a new leader has been elected (**split-brain**). The lease store issues a **monotonically increasing fencing token** (`42`, `43`, ...), and the target resource rejects any write carrying an older token.

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - If you currently run a fragile **single-instance cron server** (a classic SPoF that breaks silently when the node reboots) or suffer duplicate billing runs whenever you scale a worker deployment from `1` to `2` replicas, add a **managed lease** (e.g., Kubernetes `Lease` / DB advisory lock with TTL) — never roll your own election protocol over raw UDP/TCP!
  - Better yet, check whether the singleton job can be redesigned as **stateless idempotent work items pushed onto a queue** ([Competing Consumers](./queue-based-load-leveling.md)) — eliminating leader election completely!
- **Designing a new system:**
  - **Prefer leaderless / stateless Competing Consumers first.** Use Leader Election *only* for tasks that are genuinely singleton (dispatching scheduled work into a queue, orchestrating cluster metadata).
  - Keep the leader's job **thin** (e.g., leader only enqueues work items; stateless workers do the heavy lifting) so leader failover is fast and clean.

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Never build custom Raft/Paxos or roll-your-own distributed locking:** Consensus protocols are notoriously subtle under partial network partitions. Always rely on an existing battle-tested lease mechanism already in your stack (`tech-radar`).
- **Skip Leader Election when:**
  - Tasks can be processed safely in parallel via [Competing Consumers](./queue-based-load-leveling.md) + idempotency.
  - A managed cloud scheduler / Kubernetes CronJob already triggers the job cleanly with built-in concurrency policy (`Forbid`) and idempotent execution.

---

## Practical Traps

- **Split-brain without fencing tokens:** Leader 1 freezes for 15 seconds in a stop-the-world GC pause → its 10s lease expires → Leader 2 takes over → Leader 1 wakes up still believing it is leader and overwrites Leader 2's work. Leases alone do *not* guarantee mutual exclusion without fencing tokens or idempotent state checks!
- **Lease TTL tuning dilemma:** Too short = constant leadership flapping on minor network/GC jitter; too long = slow recovery when the leader truly crashes.
- **Overloaded leader bottleneck:** Making the single elected leader execute heavy business data processing instead of delegating to parallel workers creates both a throughput bottleneck and slow failover.
- **Single-node lease store SPoF:** Running leader election against a single non-replicated Redis instance defeats the entire purpose of high availability (Redis replication is async — a failover can drop locks!).

---

## Pairs With & Alternatives

- **Preferred stateless alternative whenever possible:** [Queue-Based Load Leveling (Competing Consumers)](./queue-based-load-leveling.md)
- **Active-passive continuity:** [Failover](./failover.md)
- **Bounding lease/work execution:** [Watchdog Timeouts](./watchdog-timeouts.md)
- **Safe re-execution across handoffs:** [Retry (with Idempotency)](./retry.md)
