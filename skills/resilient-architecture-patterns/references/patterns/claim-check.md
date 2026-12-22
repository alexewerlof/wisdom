# Claim-Check

**Essence:** Split oversized message payloads from the messaging channel by **storing the heavy payload in external object/blob storage** and sending only a tiny **reference token ("claim check")** through the message broker — protecting messaging infrastructure from memory exhaustion, latency spikes, and hard broker size limits.

---

## How It Works

```mermaid
flowchart LR
    P["Producer"] -->|"1. Store large payload<br/>(PDF / video / batch JSON)"| S["Object / Blob Storage"]
    S -->|"2. Return URI / Token"| P
    P -->|"3. Publish tiny message<br/>with claim-check pointer"| Q["Message Queue / Topic"]
    Q -->|"4. Consume pointer"| C["Consumer Worker"]
    C -->|"5. Fetch payload via pointer"| S
```

1. Instead of pushing a 10MB document, video, ML artifact, or huge batch JSON directly onto a queue/topic, the producer writes the payload to durable object storage (with a content hash/checksum if integrity matters).
2. The producer sends a lightweight message containing only metadata and the storage key/URI ("claim check") over the broker.
3. The consumer reads the small message, fetches the payload from object storage (bounded by a [watchdog timeout](./watchdog-timeouts.md)), processes it, and lets storage lifecycle TTL clean up the payload once expired.

---

## Existing Systems vs. New Designs

- **Improving an existing system:**
  - If your message broker suffers unexplained latency spikes, GC pauses, broker OOMs, or rejected oversized messages (`MessageTooLarge`), inspect message size distributions (P99 bytes). Apply Claim-Check **selectively** only to message types or messages exceeding a clean threshold (e.g., `> 64 KB`).
  - Use object storage **lifecycle expiration rules (TTL)** (longer than max queue retention + DLQ replay window!) so you don't have to build manual garbage-collection jobs.
- **Designing a new system:**
  - Keep message brokers strictly for **lightweight control/event metadata** (`< 64 KB`) and put binary/document/media payloads into object storage from day one.
  - Enforce **least-privilege scoped access** and encryption on the payload bucket (avoid leaking sensitive PII across shared broker logs while keeping payloads tightly access-controlled in storage).

---

## Lagom / 10×/9 Cost Lens & When NOT to Use It

- **Skip Claim-Check for normal small messages (`< 64 KB`):** Adding an extra storage write + storage read on every tiny JSON event adds latency, failure points (two dependencies instead of one in [Composite SLO math](../composite-slo-and-tradeoffs.md#1-composite-slo-serial-vs-parallel-dependencies)), and storage API costs for zero benefit.
- **Use only when payloads are genuinely large or unbounded** (uploads, exports, LLM transcripts/attachments, media, batch dumps).

---

## Practical Traps

- **Premature TTL deletion breaking DLQ replays:** Object storage deletes the payload after 24 hours, but a failed message sits in the Dead-Letter Queue for 3 days — when engineers replay the DLQ, every message fails with `404 Not Found`. Always set storage TTL > maximum DLQ retention window.
- **Orphaned payloads on producer crash:** Producer uploads the blob, then crashes before publishing the queue message — mitigated automatically by bucket lifecycle TTLs rather than fragile delete logic.
- **Mutable overwrite bugs:** Overwriting the same storage key for updated versions causes older queued messages to read newer state unexpectedly — always write **immutable versioned/UUID keys**.

---

## Pairs With & Alternatives

- **Primary messaging companions:** [Queue-Based Load Leveling](./queue-based-load-leveling.md), [Publisher-Subscriber](./publisher-subscriber.md)
- **Async large-result delivery to users:** [Asynchronous Request-Reply](./async-request-reply.md)
- **Payload fetch bounds:** [Watchdog Timeouts](./watchdog-timeouts.md), [Retry](./retry.md)
