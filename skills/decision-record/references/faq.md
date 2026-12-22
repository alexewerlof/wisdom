# ADR / DR FAQ & Pitfalls

Common DR questions and pitfalls. See [Governance & Process](./governance-and-process.md) and [Rollout & Forum](./rollout-and-forum.md).

## Scope & When to Write an ADR

### Why use ADRs — and what is / is NOT a DR?

- **Why:** Transparent alignment; institutional memory & onboarding; dated world snapshot showing *why* and *when* to revisit; async cross-timezone work; structured thinking over gut feel; surfacing larger issues; cross-org awareness; cheaper pre-prod course correction.
- **IS:** Architecture Decision Record or general **Decision Record (DR)** for *any* dept (eng, product, marketing, ops, business) comparing options async-first (+ [ADR Forum](./rollout-and-forum.md#adr-forum)) as durable human + AI context. Duplicate [template.md](./template.md) (unlock copy) in the central repo to crowdsource insight and avoid reinventing solved problems.
- **NOT:** (1) No decision → no DR (except [retrospective ADRs](#what-is-a-retrospective-adr)); (2) not a living doc (no live incidents); (3) not a catch-all — use `poc`, `tdd`, `prd`, or `six-pager` ([Document Ecosystem](./document-ecosystem.md)).

### When should I create an ADR? When is an ADR unnecessary?

ADRs are **not free**: **2–10 hrs** to write/approve plus **5–10 person-hrs** for a Forum. Skip trivial, short-term, reversible choices. Apply the **impact heuristic**:
- **Blast radius:** Stops inside team with external APIs intact → [Tier 4](./governance-and-process.md#tiers) or skip. Forces other teams to adapt/absorb trade-offs → ADR.
- **Time:** Days-long workaround vs. "temporary" fix surviving years in prod.
- **Reversibility:** Cost to change course later if wrong.

### Splitting a wide problem (multiple decisions)

**One ADR per decision** unless **tightly coupled**:
- **Tightly coupled (1 ADR):** Tech A requires X while B and C stand alone → compare A(+X), B, C in one ADR/channel.
- **Independent / chained:** F/G/H solve part 1; F works with R/S while G/H work with R/S/T → **two ADRs**; second links first (no copy-paste), running in parallel. Different owners/stakeholders → split (avoid bloated RFCs).
- **Multi-team scope:** **Small enough** to decide, **large enough** to help peers facing the same problem.

### Single alternative — is it still an ADR?

Yes. Any proposed change has **≥2 alternatives**: (1) **Status quo (do nothing)** vs. (2) **Proposed change** — tests if effort pays off and invites unconsidered options.

## Collaboration & Unblocking

### Authoring, WIP drafts, public channels & async vs. meetings

- **Share `DRAFT` early:** Reviewers critique rough drafts far more willingly than polished docs *(brief private scratchpad OK; never judge WIP harshly)*.
- **Focused & standalone:** Bound scope via *Constraints*; skip speculative problems; write for outside-team readers (pull key chat Q&As into the doc); pre-fill recommended *Decision* at `PROPOSED`; no arbitrary word limits.
- **Public `#adr-XXX` only:** Never DMs/private channels (*"let colleagues ask a 'stupid' question rather than letting the team proceed on a stupid assumption"*). Check existing org solutions (*autonomy is good; anarchy is bad*); frame outreach around **WIIFM**.
- **Async > meetings:** Meetings exclude absentees/time zones, skew to attendees, trap low-relevance people, suffer unequal airtime/prep, artificially time-box depth, and lose video bandwidth.

### What if no one gives feedback? ("Cold ADR")

Silence usually signals **document ambiguity**, not unwillingness (catch-22: unclear without feedback, no feedback until clear); calling a meeting is last resort. 6 causes: (1) **bloated scope** *(most common — split ADRs)*; (2) **unclear writing**; (3) **wrong audience**; (4) **poor timing** (PI/quarterly planning, major releases); (5) **unfamiliarity** with async ADR review; (6) **low motivation** (missing WIIFM). Ask `#adr` if stuck.

### Urgent, blocked, skipped, reopened & archived ADRs

- **Urgent:** Set Comment/Decision due dates; log time pressure in **Constraints** if it drives a faster choice; lightweight ADR beats retrospective/none. Accelerate via **down-scoping** (internal-only) or **early Approver alignment** — never skip Forum/approvals if other teams are impacted.
- **Blocked/stalled:** Never decide unilaterally. Ping `#adr-XXX`; short Owner+Approver sync; objective `poc` for leading option (never a fait accompli); carve smaller blocking ADR; or co-own/take over.
- **Skipping:** *"A few weeks of implementation can really save a few hours of design."* Causes rework and broken-windows drift — fix friction instead of bypassing.
- **Central architect & archives:** Doesn't scale; ADRs **crowdsource** architecture (architects join per [Tiers](./governance-and-process.md#tiers)). Keep `CLOSED`/`REJECTED` ADRs as head starts; reopen `CLOSED` like a PR (notify channel) or recycle into a new ADR.

## Format, Sections & Related Artifacts

### Risk Assessment vs. Consequences

- **Risk Assessment:** **Compliance, security, privacy, legal** threats (public test endpoint → VPN/auth gateway; prod PII violating GDPR/least privilege → synthetic/golden data).
- **Consequences:** Technical/operational trade-offs (latency, maintenance, complexity).

### Numbering, length, sub-pages & diagrams

- **Sequential IDs:** IETF RFC style — no ranged IDs (`1XX`/`2XX` break on ownership shifts); group via **labels/tags** (domain, team, status, tier).
- **Length & sub-pages:** No hard limit; serve 4 audiences (implementers, approvers, surrounding teams, future hires). Split sprawling topics into separate ADRs, not nested sub-pages.
- **Diagrams:** Platform-dependent (Mermaid.js in Git, editable embeds in wikis/whiteboards — [Tooling](./tooling.md)).

### ADR vs. RFC vs. TDD

- **ADR:** Explicit **alternatives** (pros/cons), single/tightly-coupled choice, formal lifecycle (`DRAFT`→`PROPOSED`→`APPROVED`/`REJECTED`/`CLOSED`).
- **RFC:** Linear, detailed, overloaded (values, initiatives, career ladders), often abandoned. Can coexist; ADRs are sharper for decisions.
- **TDD:** Cohesive service blueprint (architecture, APIs, flows, failure modes, SLOs) often after/alongside ADRs (`tdd` — [Document Ecosystem](./document-ecosystem.md)).

### What is a retrospective ADR?

Captures already-made decisions from pre-rollout history, vague problems crystallized mid-work, or *(anti-patterns)* extreme urgency / bypassing poor process (flag friction in `#adr`). Same template, historical dates, no Forum, supersedable later.

### Tech Radar & new technology incubation

Evaluate hyped tech inside a **real problem with concrete constraints** (e.g., accepted Observability Platform X vs. new Platform Y → Forum decides: **stay with X**, **replace with Y**, or **incubate Y** in limited scope). Pairs with **Tech Radar** rings: **Incubation** (*Trial/Assess*), **Adoption** (*Adopt*), **Deprecated** (*Hold* — no new usage; migrate away).
