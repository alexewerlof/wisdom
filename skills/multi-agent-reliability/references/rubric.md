# Quality & Anti-Slop Rubric (Multi-Agent Reliability)

Run this audit on any multi-agent design, verification harness, or AI observability/eval proposal before moving to implementation or production.

---

## Blockers (Must Fix)

1. **Unbounded agent loops with no deterministic Watchdog?**
   - *Fail if:* Adversarial Debate, Planner–Worker–Validator, or self-healing agent loops lack hard deterministic limits on max iterations, wall-clock timeout, token/cost budget, and fallback exit state.
2. **Anthropomorphic "prompt-harder" reliability?**
   - *Fail if:* System reliability depends on begging, bribing, or threatening the LLM (*"be very careful"*, *"don't hallucinate"*) rather than structural verification, constraints, or deterministic checks.
3. **Homogeneous or non-blind Consensus voting?**
   - *Fail if:* Voting agents share crosstalk/feedback loops (inducing groupthink/bandwagon bias) or assume independent $p^N$ error reduction while running identical prompts on the exact same model without verifying failure correlation.
4. **Zero pre-deploy Golden Evals?**
   - *Fail if:* Prompts, tools, RAG chunks, or models are shipped to production based on "vibes" (2–3 manual chat checks) without an automated regression eval suite.
5. **Tree of Thoughts / Knock-out or heavy MoA placed blindly on live low-latency user traffic?**
   - *Fail if:* Massive parallel branch elimination or multi-layer MoA ($N+1$ cost + slowest-proposer tail latency) is put in front of synchronous user requests without proving latency SLO and unit-economics ROI.
6. **Unprotected Synthetic Data or Data Flywheel pipelines?**
   - *Fail if:* A model is recursively fine-tuned purely on its own synthetic outputs (**model collapse** risk) or raw user feedback enters training/few-shot banks without data-poisoning validation.

---

## Warnings (Execution Risks)

1. **Unnecessary multi-agent complexity:** Check whether a single Instruct model + **Flow Engineering** state machine or **Model Cascading** hits the reliability bar at a fraction of the cost and debugging pain.
2. **Same-model Validator / Judge:** Flag Hierarchy Validators, Debate Critics/Judges, or Eval Judges using the exact same model family as the Generator — recommend model diversity.
3. **APM-only monitoring (blind to semantic drift):** Flag AI services tracking only HTTP 200 / TTFT / TPS with no Semantic Monitoring or Granular Categorized Feedback (`Factuality`/`Safety`/`Reasoning`/`Style`).
4. **Human approval fatigue:** Flag HITL designs that dump raw unformatted agent logs onto reviewers instead of using structured confidence scores or **Glass Box** visual artifacts.

---

## Audit Output Format

1. **Reliability Verdict:** `PRODUCTION-READY TOPOLOGY` | `BLOCKED (N reliability risks)` | `OVERENGINEERED (USE FLOW ENGINEERING / CASCADING)`
2. **Blockers:** Missing Watchdogs, groupthink/diversity flaws, absent Golden Evals, cost/latency cliffs, or model-collapse/poisoning risks.
3. **Verifier & Observability Plan:** Recommended deterministic-first verifier cascade, eval size, semantic drift check, and feedback routing.
4. **Companion Handoffs:** Point to `ai-systems-architecture` (core 30 patterns & IoC), `ai-security-and-firewall` (inter-agent zero trust & cost circuit breakers), `resilient-architecture-patterns` (Composite SLOs & fallbacks), or `service-level-modeling` (consumer AI SLIs).
