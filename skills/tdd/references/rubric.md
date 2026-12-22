# Pre-Review Quality & Anti-Slop Rubric (TDD)

Run this audit **before** moving a TDD from `DRAFT` to `PROPOSED` (or when reviewing an existing design).

---

## Blockers (Must Fix Before `PROPOSED`)

1. **Purpose & business value clear to outsiders?**
   - *Fail if:* Jumps straight into microservices/tables without explaining *why* this service exists or linking the product need (`prd` / `six-pager`).
2. **All upstream & downstream dependencies + AuthN/AuthZ mapped?**
   - *Fail if:* Dependencies, deployment targets, or authentication/authorization boundaries are hand-waved.
3. **Architecture & Data Flow illustrated clearly?**
   - *Fail if:* Missing component boundaries, data stores, interfaces, or critical sequence flows.
4. **Failure Scenarios concrete and non-trivial?**
   - *Fail if:* Only describes the happy path, or lists vague mitigations like *"handle errors gracefully"* without specifying retries, idempotency, circuit breakers, or fallbacks.
5. **SLO math holds against dependencies?**
   - *Fail if:* Target SLO exceeds critical serial dependency availability without explaining active-active, caching, or graceful degradation — or traffic/burst estimates are completely absent without `[UNVERIFIED ASSUMPTION]`.
6. **Non-Adopt Tech Radar choices flagged & motivated?**
   - *Fail if:* Introduces unfamiliar languages, databases, or frameworks outside the organization's *Adopt* ring without explicit justification or a linked `decision-record`.
7. **Major contested trade-offs properly handled?**
   - *Fail if:* A major unresolved multi-option architectural choice is buried inside the TDD without alternatives analysis (recommend extracting a `decision-record`).

---

## Warnings (Should Improve)

1. **30-Second Architecture Card complete?** Purpose, tier, SLO, peak load, non-Adopt tech, and related docs scannable at the top.
2. **Objectives of the TDD session explicit?** Reviewers know exactly what sign-off or open questions need resolution.
3. **API draft linked?** OpenAPI/GraphQL/Protobuf contract linked if already drafted.
4. **Anti-slop check:** Flag generic AI filler (*"highly scalable microservices architecture"*, *"cloud-native resilience"*) lacking concrete numbers, bounds, or failure mechanisms.
5. **Early PRR handoff noted?** Operational readiness considerations flagged early if launching a Tier 1–3 production service.

---

## Audit Output Format

1. **Readiness Verdict:** `READY FOR PROPOSED` | `NEEDS REVISION (N blockers)` | `WRONG FORMAT (recommend <skill>)`
2. **Blockers:** Numbered architectural, SLO, or failure-mode gaps to fix before review.
3. **Slop & Vagueness Flags:** Exact places where prose should be replaced with concrete limits, failure behaviors, or diagrams.
4. **Companion Skill Suggestions:** Whether a buried choice needs a `decision-record`, an unknown needs a `poc`, or launch prep needs a `prr`.
