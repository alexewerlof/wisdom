# Backups & Stateful Recovery

**Essence:** Maintain isolated, point-in-time restoration checkpoints for stateful systems (databases, filesystems, object stores, configuration stores, and agentic memory) so you can recover from **data deletion, corruption, bad migrations, or security compromise** within explicit RPO and RTO targets.

---

## How It Works

```mermaid
flowchart LR
    DB["Primary Stateful Store<br/>(DB / Files / Agent Memory)"] -->|"Replicates every write<br/>(incl. DROP TABLE!)"| REP["Live Replica<br/>(Availability / Failover)"]
    DB -->|"Scheduled snapshots<br/>+ WAL / PITR"| BK["Isolated Immutable Backup<br/>(Separate Account / Region)"]
    BK -.->|"Tested Restore Drill"| REC["Restored Clean State<br/>(Meets RPO & RTO)"]
```

### Why Failover & Replication Are NOT Backups

Live database replicas protect against **hardware or Availability Zone failure** — they do **not** protect against logical corruption. Replication faithfully copies `DROP TABLE`, `DELETE` without `WHERE`, buggy schema/data migrations, ransomware, or corrupted AI agent memory to every replica within milliseconds. Only an **isolated, point-in-time backup** lets you rewind state.

### Core Metrics & Mechanisms

- **RPO (Recovery Point Objective):** Maximum acceptable data loss measured in time (e.g., `5 minutes` vs. `24 hours`). Drives backup cadence:
  - Daily/hourly **full + incremental snapshots** for relaxed RPOs.
  - Continuous transaction-log / WAL archiving (**Point-In-Time Recovery, PITR**) for tight RPOs.
- **RTO (Recovery Time Objective):** Maximum acceptable time to restore the system to usable service. Drives restore automation, snapshot format, and pre-warmed restore pipelines.
- **Fault & Security Isolation:** Keep backups in an isolated fault and credential domain (separate account/project/region, immutable/WORM retention) so compromised production credentials or a regional outage cannot destroy production and backups together.
- **Agentic / AI Systems:** Periodically checkpoint persistent **agentic memory**, vector indexes, and curated knowledge stores so prompt injection or memory poisoning can be rolled back cleanly.

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - **Run a restore drill into a clean staging environment this sprint.** Measure the *actual* restore duration and compare it against what leadership assumes the RTO is — teams routinely discover "5-minute backups" take 14 hours to restore and re-index.
  - Check whether production credentials have `DeleteBackup` permissions; separate backup retention privileges and enable immutability locks.
  - Audit overlooked stateful stores beyond the primary SQL DB (Redis persistence, object buckets, KMS keys, secrets metadata, agent memory stores).
- **Designing a new system:**
  - Define explicit **RPO and RTO** in the `tdd` based on business impact before picking storage engines.
  - Automate backup verification (periodic automated restore + integrity checksum query) as part of infrastructure-as-code from day one.
  - Design backward-compatible migrations so code rollbacks don't require full database restores.

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Right-size RPO/RTO to real business loss:** Paying for sub-second cross-region continuous replication + instant hot restore makes sense for financial ledgers, not for ephemeral caches or regeneratable search indexes.
- **Skip backups for truly derived/ephemeral state:** If a cache, materialized projection, or search index can be deterministically rebuilt from the source of truth faster than maintaining backups, invest in a fast, tested rebuild pipeline instead.

---

## Practical Traps

- **Untested backups do not count:** Expired KMS encryption keys, missing secondary tables, corrupt dumps, or undocumented restore commands stay invisible until the worst day of the year.
- **Confusing backup completion with restore speed:** A huge logical SQL dump (`pg_dump`) may finish in 20 minutes yet take 12 hours to replay indexes during an outage.
- **Forgetting cross-store consistency:** Restoring Database A to `14:00` while Object Storage B or Queue C stays at `14:35` leaves dangling references unless reconciliation is planned.

---

## Pairs With & Alternatives

- **Hardware/AZ availability (not corruption):** [Failover](./failover.md)
- **Distributed state recovery:** [Compensating Transaction & Saga](./compensating-transaction-and-saga.md)
- **Production verification:** `prr` skill (requires evidence of an executed restore drill)
