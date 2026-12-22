# Pre-Review Quality & Anti-Slop Rubric (Decision Record / ADR)

Run this objective audit **before** moving a Decision Record from `DRAFT` to `PROPOSED` (or whenever asked to review an existing ADR/DR). Report results as **Pass / Warn / Blocker** with exact line-level fixes.

---

## Blockers (Must Fix Before `PROPOSED`)

1. **Actually one decision (or tightly coupled set)?**
   - *Fail if:* Multiple independent questions with different stakeholders or timelines are crammed into one DR. Split into separate linked DRs.
2. **Worth a Decision Record?**
   - *Fail if:* Blast radius is tiny, duration is short-lived, and reversibility is trivial — advise skipping the DR instead of adding bureaucracy.
3. **Problem & evidence before solution:**
   - *Fail if:* *Status quo* jumps straight into advocating a favored tool/solution without stating *why* the current state hurts now or backing it with data/evidence.
4. **Status quo included as an alternative:**
   - *Fail if:* Only one proposed change is listed without explicitly comparing it against doing nothing.
5. **All constraints tested across alternatives:**
   - *Fail if:* Alternatives ignore stated Constraints, or pros/cons are untethered generic platitudes (*"better scalability"*, *"modern stack"*, *"seamless"*).
6. **Accountable Approver(s) named — no partial sign-off:**
   - *Fail if:* Approver is missing, or impacted implementing/consuming teams are excluded from approval.
7. **Unproven claims visibly tagged:**
   - *Fail if:* Speculative numbers, unverified behaviors, or AI-generated guesses are presented as fact instead of tagged `[UNVERIFIED ASSUMPTION]` or backed by a `poc`.
8. **30-second Decision Card complete:**
   - *Fail if:* A busy reviewer cannot grasp the core choice, biggest trade-off, tier, reversibility, and due dates within 30 seconds at the top of the document.

---

## Warnings (Should Improve)

1. **Owner recommendation pre-filled?** When proposing, the *Decision* section should state the owner's recommended alternative so reviewers react to a concrete proposal.
2. **Consequences vs. Risk Assessment separated?** Operational/engineering trade-offs belong in *Consequences*; security, privacy, legal, and compliance threats belong in *Risk Assessment*.
3. **Revisit Triggers defined?** Explicit conditions that would invalidate the decision help future humans and AI agents know when to supersede it.
4. **Standalone readability:** Could someone outside the immediate team understand the DR without booking a sync call or decoding unexplained acronyms?
5. **Anti-slop conciseness:** Flag padded paragraphs, symmetric 3-bullet filler, passive voice hiding accountability, or AI-sounding buzzwords.
6. **Tech Radar & companion alignment:** If adopting, incubating, or deprecating a technology, is a corresponding `tech-radar` update listed in *Action Points*? If this is a whole-service design, should it be paired with a `tdd`?

---

## Audit Output Format

When reviewing a Decision Record, output:
1. **Readiness Verdict:** `READY FOR PROPOSED` | `NEEDS REVISION (N blockers)` | `WRONG FORMAT (recommend <skill>)`
2. **Blockers:** Numbered list with exact section references and concrete rewrites/questions for the author.
3. **Slop & Clarity Fixes:** Specific sentences to cut, tighten, or ground in metrics.
4. **Missing Perspectives:** Stakeholders, failure modes, or unconsidered alternatives to challenge the author on.
