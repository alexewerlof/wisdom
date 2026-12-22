# TDD FAQ & Common Pitfalls

## Frequently Asked Questions

### How is a TDD different from a Decision Record (ADR)?
- A **Decision Record (`decision-record`)** zooms in on **one specific trade-off decision** by weighing explicit alternatives (Pros/Cons) and recording the final call.
- A **TDD** zooms out to present the **holistic target architecture** of a service or capability (purpose, dependencies, data model, APIs, data flows, failure modes, SLOs).
- In practice, they work together: a TDD often links to 1–3 key `decision-record`s that settled its biggest architectural forks (e.g., choosing a database or messaging pattern).

### How is a TDD different from a PRD or a PRR?
- **PRD (`prd`):** Defines the *user/business problem*, target audience, measurable outcomes, and non-goals (*why* and *what*).
- **TDD (`tdd`):** Defines the *technical architecture* fulfilling that need (*how*).
- **PRR (`prr`):** Verifies *operational readiness* (monitoring, runbooks, rollbacks, load testing, on-call) before and during production operation.

### Should a TDD stay updated forever after launch?
A TDD captures the *intended design and documented assumptions at the time the service was designed*. Once approved, minor implementation tweaks belong in code comments, OpenAPI specs, and runbooks — while major re-architectures warrant a new TDD (or a `decision-record` for targeted shifts) linked back to the original so historical context stays accurate.

### What if a TDD picks a technology outside the Tech Radar's "Adopt" ring?
Flag it explicitly in the **Technology Choices** table and justify it via a dedicated `decision-record` (which can propose incubating/trialing the technology on the `tech-radar`).

---

## Common Pitfalls & Mitigations

| Pitfall | How It Fails | Mitigation |
| --- | --- | --- |
| **Fantasy SLOs** | Claiming `99.99%` availability while synchronously depending on three `99.9%` services without caching, retries, or fallback. | Require explicit **Component Availability & SLO Math** showing serial/parallel dependency bounds. |
| **Happy-path-only design** | Beautiful architecture diagram that ignores duplicate messages, partial writes, downstream outages, or traffic bursts. | Make the **Failure Scenarios** table mandatory before `APPROVED`, covering at least DB/broker outage, idempotency, AZ loss, and backpressure. |
| **Hiding a contested choice inside a 10-page TDD** | Controversial tech choice gets buried in section 6 and sparks a derailment during review. | Extract major contested choices into a standalone `decision-record` first, then reference it from the TDD. |
| **Jargon soup / team-local assumptions** | External reviewers cannot understand what the service does or where it fits in the ecosystem. | Write **Purpose** for outsiders and maintain a concise **Glossary** (while minimizing acronyms overall). |
| **Reviewing without notes or decisions** | Great verbal discussion happens in the TDD session, then everyone forgets what was agreed two weeks later. | Always bring 2 people from the owning team so one records **Meeting Notes** and **Decisions** live. |
| **Big-Design-Up-Front (BDUF) bloat** | Writing a 30-page spec for a minor CRUD endpoint slows delivery to a crawl. | Match depth to Tier; keep the TDD focused on interfaces, boundaries, failure modes, and risks rather than class-level pseudocode. |
