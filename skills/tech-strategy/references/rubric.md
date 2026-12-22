# Technical Strategy Pre-Review Audit Rubric

Run this audit on any technical or engineering strategy document before circulating it for leadership sign-off or org-wide rollout.

---

## Blockers (Must Fix)

1. **Missing or shallow Diagnosis (`WHY`)?**
   - *Fail if:* Document jumps straight into a roadmap/solution/tool list, merely restates the status quo without separating symptoms from root causes, or lacks empirical evidence/FAB tags.
2. **Guiding Policy makes zero real choices (Mom-and-Apple-Pie)?**
   - *Fail if:* Policy reads like universal platitudes everyone can applaud (*"increase quality, speed, and innovation"*) without explicitly naming what gets deprioritized, stopped, or traded off.
3. **Actions are incoherent or disconnected from the Diagnosis?**
   - *Fail if:* Action items read like a laundry list of unrelated team pet projects, omit accountable owners/DoD, or contradict each other across silos.
4. **Fluff / jargon masking weak thinking?**
   - *Fail if:* Filled with buzzwords, unexplained acronyms, or synthetic AI filler that fails the *"plain-language explanation"* test.
5. **Ignores culture or plans a big-bang rollout?**
   - *Fail if:* Assumes top-down mandate will override existing WoW/incentives without starting in a small, mature pilot sub-org and defining course-correction loops.

---

## Warnings (Execution Risks)

1. **Written behind closed doors (Hidden Strategy risk)?** Flag strategies authored in isolation without early review from leaf-node engineers and the EMs/PMs who must execute them.
2. **Vocabulary conflation?** Flag documents mixing up Vision, Goals, OKRs, Roadmaps, Plans, and Policies (e.g., locking 3-year quarter-by-quarter plans into an unpredictable market).
3. **Missing War-Time expiration date?** If this is an efficiency/FinOps/cost-cutting strategy, verify it prioritizes largest-impact cuts via data *and* states an exit condition before talent attrition accelerates.
4. **Metrics-only monitoring?** Flag rollout plans lacking qualitative human feedback loops with teams executing the work.

---

## Audit Output Format

1. **Strategy Verdict:** `COHERENT KERNEL — READY TO PILOT` | `PSEUDO-STRATEGY — BLOCKED (N issues)` | `NEEDS SHARPER CHOICES`
2. **Kernel Score:** Diagnosis (`Strong/Weak/Missing`), Guiding Policy (`Decisive/Fluffy/Missing`), Coherent Actions (`Aligned/Scattered/Missing`).
3. **Blockers & Specific Cuts/Rewrites:** Exact fluff to strip, hard choices to force, and pilot scope to carve out.
4. **Companion Handoffs:** Point to **`landscape-mapping`** (if market/evolution context is missing), **`anti-cargo-cult-transformation`** (if borrowing external rituals), or **`ephemeral-taskforce`** (for cross-org execution).
