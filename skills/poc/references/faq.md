# PoC FAQ & Common Pitfalls

## Frequently Asked Questions

### When should I run a PoC instead of just deciding?
Run a PoC when **empirical uncertainty** prevents choosing between viable alternatives — for example, unknown API throughput, third-party integration quirks, customer willingness to engage with a new flow, or cross-team operational friction. Do *not* run a PoC if the answer is already clear from documentation, prior experience, or quick math.

### Can non-engineering teams use this PoC format?
Yes. Product managers testing a pricing or onboarding flow, marketing teams piloting a new acquisition channel, and business development teams running a partner trial all benefit from explicit hypotheses, out-of-scope lists, cohort safety limits, prerequisites, and a hard stop date.

### How is a PoC different from an MVP or a Prototype?
- **PoC (Proof of Concept):** Tests *whether a core assumption or mechanism works* — disposable by design, strictly time-boxed, not built for scale or polish.
- **Prototype:** Demonstrates look, feel, or user flow to gather qualitative feedback (often mocked/non-functional underneath).
- **MVP (Minimum Viable Product):** Production-grade smallest slice shipped to real users to deliver value and learn in market (governed by a `prd`, `tdd`, and `prr`).

### Can a PoC be used to unblock a stalled Decision Record?
Yes — this is one of its highest-value uses. However, never use a PoC to force a suboptimal decision as a *fait accompli* ("we already built it, so approve it!"). Agree up front with the Decision Approver on what data the PoC needs to produce.

### What if the PoC uncovers new questions mid-flight?
Record them under **Open Questions**, keep the current PoC tightly bound to its original **In Scope** list, and spin off follow-up concerns into **PoC 2 / PoC 3** rather than letting PoC 1 drag on indefinitely.

---

## Common Pitfalls & Mitigations

| Pitfall | How It Fails | Mitigation |
| --- | --- | --- |
| **PoC sneaks into production** | "Since it already works in the PoC, just ship it!" — leaving behind shortcuts, missing security/monitoring, and unreviewed architecture. | Put the **non-production disclaimer** at the top, enforce a named **Kill/Teardown Owner**, and require a proper `decision-record` / `tdd` / `prr` before productionizing. |
| **Confirmation bias** | Team designs an experiment that can only "succeed" to validate a pet idea. | Require explicit **Falsification Criteria** before starting — define upfront what result kills the option. |
| **Mega-PoC scope creep** | Trying to validate 5 unknowns at once turns a 1-week spike into a 3-month project. | Force an explicit **Out of Scope** list and split independent unknowns into separate numbered PoCs. |
| **Hidden cross-team delays** | Waiting 3 weeks for credentials, legal sign-off, or a team on regional vacation burns the entire time-box. | List all **Prerequisites & Providers** plus calendar/vacation constraints in **When?** before activating the PoC. |
| **Orphaned results** | Experiment finishes, people move on, and nobody writes down what was learned — so another team repeats the exact same spike 6 months later. | Require filling in **Outcome & Recommendation** and linking it back to the parent Decision Record / public channel before closing. |
