# Tech Bets vs. Tech Debt, Mature Optimization & Fitting Parts

## 1. Tech Debt vs. Tech Bet (5-Axis Diagnostic)

| Axis | Tech Debt | Tech Bet |
| --- | --- | --- |
| **Payment Intent** | Postponed to the future to ship faster today. | Paid upfront today hoping for future savings/scale. |
| **Justification** | Tactical: *"Cut corners to hit a deadline"* (often artificial). | Strategic: *"Do this now to be future-proof"* (often subjective guess). |
| **Symptom** | Tech capabilities **lag behind** product requirements. | Product requirements **lag behind** tech capabilities (too much tech). |
| **Root Cause** | Poor engineering + ambitious product management. | Ambitious engineering + poor product management. |
| **Mitigation** | Start a disciplined payment plan (**Tech Debt Day**). | **Simplify and delete cruft**; stop over-building. |

### 5 Heuristics to Have "Enough Tech" (Steer Clear of Tech Bets)
1. **Ask the Cost of Postponing:** Demand concrete data on what happens if you do this 6–12 months later. Promoters love quoting rosy future savings — forcing the *postponement cost* exposes speculative bets immediately.
2. **Enforce FAB Separation:** Strip out assumptions and beliefs masquerading as facts (`fab-and-tradeoffs.md`).
3. **Protect Organizational Truth-Tellers:** Involve candid skeptics *with psychological safety* early — they act as canaries in the coal mine before million-dollar rewrites sink.
4. **Enforce the 1-Month Demo / 3-Month Production Ceiling:** Any greenfield project or rewrite that takes >3 months to hit production is an excessive bet. Ship an imperfect, incremental slice now rather than promising perfection later.
5. **Write Decision Records & Retrospectives (`decision-record`):** Capture the original bet rationale so when a bet fails, the org extracts maximum learning instead of burying it.

---

## 2. The 3T's of Optimization (Mature vs. Premature)

An optimization is **premature** whenever *at least one* of the three Ts fails:
1. **Wrong Thing:** Rewriting Java → Rust for 6 months when cross-region network calls dominate latency; or gaming DORA Lead Time with pointless comment PRs.
2. **Wrong Time:** Building Google-scale infra before Product-Market Fit; or panicking mid-reorg during the inevitable **J-curve** productivity dip.
3. **Wrong Trade-Offs:** Migrating observability vendors to cut license spend only to lose data fidelity/support; or rewriting C++ into Assembly for +20% speed while doubling multi-platform maintenance cost.

### 8 Rules of Mature Optimization
1. **First rule: Don't.** Apply 5 Whys (*can* vs. *should*); check cheap workarounds (e.g., UX tweaks) before re-architecting.
2. **Optimize an Outcome Metric, Not Vanity Output:** Tie system metrics directly to consumer/business outcomes (e.g., purchase availability, not isolated CPU).
3. **Focus on the Pareto Subset (80/20):** Profile first; optimize the tiny hot path (e.g., 100 lines of Rust inside Python, not rewriting the whole codebase). Define *"good enough" (lagom)*.
4. **Always Track Control Metrics:** Pair every target metric with guardrails (e.g., RAM vs. CPU, latency vs. cost, velocity vs. CFR) to find the safe operating sweet spot.
5. **Experiment Small Before Big Bang:** Formulate a falsifiable hypothesis, verify cheaply, and stay immune to the **sunk cost fallacy**.
6. **Define the Point of Diminishing Returns:** Know upfront when further gains stop justifying cost/complexity — and stop there.
7. **Apply Your Ranked Concern Priority:** Default order: `1. Security → 2. Reliability → 3. Usability → 4. Maintainability (DX) → 5. Runtime Cost → 6. Performance` (adjust explicitly per product).
8. **Respect Timing & Discovery Phase:** Even good engineering habits (heavy TDD, rigid standardization) become premature optimization if they suffocate early product discovery.

---

## 3. Fitting Parts & The 3-Question Rewrite / Unification Gate

From Russ Ackoff: assembling the "best" car parts from 457 models doesn't even produce a working car — **the parts don't fit**. Similarly:
- **Forced Single-Stack Upfront** shrinks hiring pools, forces golden-hammer mismatches, and creates catastrophic monoculture blast radii (e.g., 100% Java during Log4Shell).
- **Forced Single-Stack Retroactively** triggers risky, costly migrations with zero guarantee of behavioral parity.
- **Fit ≠ Sameness:** True fit (in architecture *and* "culture add" hiring) means parts **complement** each other for exponential yield rather than merely duplicating sameness.

Before approving *any* major refactoring, rewrite, or stack unification, force honest answers to three questions:
1. **What is the realistic cost *range*?** (Reject optimistic single-point minimums — hidden complications always emerge mid-migration.)
2. **What is the real motivation?** (Filter out CV-driven rewrites attaching trendy frameworks to legitimate frustration.)
3. **What is the verifiable benefit?** (If there is no empirical baseline metric, reject the big-bang pitch and mandate a small time-boxed **`poc`** first.)
