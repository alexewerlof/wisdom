# Tech Investment, Optimization & Tech Debt Audit Rubric

Run this audit on any proposed rewrite, platform migration, performance optimization, stack unification, or tech-debt paydown proposal before greenlighting engineering effort.

---

## Blockers (Must Fix)

1. **Undisguised Tech Bet (no postponement-cost analysis)?**
   - *Fail if:* Proposal pays heavy upfront engineering cost for hypothetical future scale/flexibility without evaluating how long it can be postponed and what postponing actually costs.
2. **Fails any of the 3T's (Thing, Time, or Trade-Offs)?**
   - *Fail if:* Optimizing without baseline profiling/data (wrong Thing), prematurely before PMF/stable problem (wrong Time), or without named **Control Metrics** and Concern Priority trade-offs (wrong Trade-Offs).
3. **Big-bang rewrite violating the 1-month demo / 3-month production rule?**
   - *Fail if:* Rewrite or migration runs >3 months in isolation with no incremental production slices, no realistic cost range, and no empirical **`poc`** validating the benefit.
4. **Vanity output metric instead of outcome metric?**
   - *Fail if:* Justification relies on lines of code, tech-radar count, or uncontextualized micro-benchmarks disconnected from consumer/business outcomes.
5. **Unfunded or ad-hoc tech-debt wish list?**
   - *Fail if:* Tech-debt proposal asks to "stop all feature work for 6 months" OR has zero protected recurring cadence, zero PR-paired tracking, and zero measurable hypothesis (CFR / LT / MTBF / TTFC).

---

## Warnings (Execution Risks)

1. **CV-driven / golden-hammer motivation?** Probe whether a trendy language/framework rewrite survives logical scrutiny vs. targeted incremental refactoring (e.g., Pareto 80/20 hot path).
2. **Premature single-stack unification?** Flag mandates forcing homogeneous tools across diverse workloads without proving the migration ROI and monoculture blast-radius trade-off.
3. **Missing diminishing-returns stop condition?** Flag optimization efforts with no explicit *"lagom / good enough"* threshold telling the team when to stop.
4. **Solo cleanup isolation?** In Tech Debt Day plans, flag assigning one unlucky engineer to grind debt alone instead of collaborative mob/pair sessions that prevent new debt and grow shared context.

---

## Audit Output Format

1. **Economics Verdict:** `SOUND INVESTMENT / MATURE OPTIMIZATION` | `TECH BET — BLOCKED (N flags)` | `NEEDS SMALLER POC FIRST`
2. **Classification:** Tech Debt (reactive) vs. Tech Bet (proactive) + 3T's score (`Thing / Time / Trade-Offs`).
3. **Blockers & Simplifications:** What to postpone, cut, simplify, or validate via a time-boxed **`poc`**.
4. **Companion Handoffs:** Point to **`poc`** (empirical validation), **`decision-record`** (capturing bet rationale), **`landscape-mapping`** (Wardley/Pace justification), or **`anti-cargo-cult-transformation`** (if driven by hype/halo effect).
