# Organizational Topology Audit Rubric

Run this audit on any engineering org chart, proposed reorganization, team split, or cross-team operating model before announcing changes.

---

## Blockers (Must Fix)

1. **Consumer journeys shredded across >3 handover silos (unexamined Kebab)?**
   - *Fail if:* Completing a core customer or developer journey requires orchestrating multiple component teams with separate backlogs, patched by central *Keb-UX, QA-bab, KebOps,* or waterfall project chasers.
2. **>3 internal abstraction layers beneath consumer-facing teams?**
   - *Fail if:* Cake/platform layering stacks 4+ disconnected internal tiers where bottom-layer teams have zero visibility into end-user outcomes.
3. **High MAX DTT / VOD with zero direct two-way channels?**
   - *Fail if:* 4+ management layers sit between executives and leaf-node builders with no tiered **`decision-record`** delegation, skip-levels, report-downs, or stay-interviews.
4. **Reorg launched without explicit trade-offs or J-curve commitment?**
   - *Fail if:* Leadership pitches a reorg as a painless silver bullet without naming what will get *harder*, planning for the temporary productivity dip, or fixing underlying ownership/bloat root causes.
5. **Overgrown team split by tool/specialty (FE vs. BE vs. Ops) creating new handovers?**
   - *Fail if:* Team splitting mirrors tech layers instead of user/product sub-journeys, leaving ops/on-call dumped unevenly on one side.

---

## Warnings (Execution Risks)

1. **Generalist transition with zero WIP / burnout guardrails?** Flag moves to full-stack generalist ownership that omit WIP limits, mob-programming/upskilling investment, or learning time.
2. **Strongest engineers trapped far from leverage points?** Verify top talent anchors either (a) high-revenue consumer teams or (b) foundational lower-layer dependencies.
3. **Conflicting NFR regimes crammed into one tightly coupled Cake codebase?** Flag mixing high-compliance/high-security core (Auth/Payments) directly with rapid-iteration UI without clean boundaries.
4. **Unaddressed "work around the work" bloat?** Flag growing coordinator/ceremonial headcount outpacing monetizable product throughput.

---

## Audit Output Format

1. **Topology Verdict:** `CONSUMER-ALIGNED & LEAN` | `STRUCTURAL SILO RISK — BLOCKED (N issues)` | `NEEDS LAYER / VOD TUNING`
2. **Structural Diagnosis:** Kebab vs. Cake profile, handover count per key consumer journey, MAX DTT/VOD risk, and any band-aid central teams.
3. **Recommended Adjustments:** Concrete team-boundary shifts, non-reorg VOD mitigations, or generalist/abstraction-layer plans (plus explicit J-curve expectations).
4. **Companion Handoffs:** Point to **`ownership-audit`** (K/M/R repair), **`platform-strategy`** (lower-layer platform design), or **`focus-and-async-communication`** (async comms & VOD rituals).
