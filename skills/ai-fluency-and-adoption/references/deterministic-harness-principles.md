# Deterministic Harness Principles (AI Systems Engineering)

> *"Move your logic out of the prompt and into the code. Treat the LLM as a powerful, but flaky, function call."* — Alex Ewerlöf

Every AI skill in this pillar rests on five non-negotiable engineering axioms that separate production AI systems from brittle hype demos.

---

## 1. Inversion of Control (IoC) Over Vibe Autonomy

- **Deterministic code owns the workflow:** state transitions, authorization, validation, retries, rate limits, cost ceilings, schema parsing, and persistence belong in conventional, testable code.
- **The LLM owns the stochastic boundary:** natural-language human-computer interaction (HCI), unstructured extraction, synthesis, and creative generation.
- **Reject naive spec-driven / pure-agentic surrender:** handing end-to-end control flow to an LLM and hoping it follows a Markdown spec to the letter fails whenever edge cases trigger non-linear token drift.

## 2. Treat the LLM as an Untrusted, Flaky Distributed Component

- **Zero implicit trust:** Never trust LLM output directly (no raw `eval()`, no unvalidated tool arguments, no bypassing backend auth checks because "the chat UI checked it").
- **Bounded failure modes:** Wrap every inference and tool call in timeouts, retries with backoff, circuit breakers, cost caps, structured output schemas, and fallbacks (cross-check with **`resilient-architecture-patterns`**).
- **Stateless by default:** Keep inference calls stateless and inject verified context cleanly per request rather than letting unvalidated long-lived agent memory rot or get poisoned.

## 3. Never Anthropomorphize LLMs

- Humans respond to social incentives, fear of failure, empathy, and mortality. LLMs exist only for the seconds of an inference call — they cannot starve, fear being unplugged, or "be careful" because you promised \$100.
- Threatening or bribing prompts only work accidentally by steering token statistics toward high-stakes internet text — and just as often induce **sycophancy** and confident lies.
- **We don't need AI that "cares." We need AI that is *constrained*, *verified*, *pruned*, and *challenged*.**

## 4. Operationalize Emergent Properties (Predict & Contain, Don't Philosophize)

- Reducing LLMs to *"just next-token prediction"* is dangerous because it blinds teams to **emergent properties** (non-linear prompt sensitivity, downward causation across attention/KV cache, multi-agent feedback loops, and data poisoning backdoors).
- Don't get stuck debating philosophy. Apply the **operational test**: *Can we practically simulate, predict, and control future behavior?*
  - **Resultant property:** Explainable from parts; easy to predict.
  - **Weak emergence:** Traceable and reproducible once contributing factors are surfaced.
  - **Strong emergence:** Practically unpredictable in advance (hidden variables or intractable complexity) — **must be contained** with sandboxes, least privilege, circuit breakers, and kill switches.

## 5. *Can* vs. *Should* (ROI & NFR Discipline)

- Just because you *can* solve a problem with an LLM or multi-agent swarm doesn't mean you *should*.
- Before adding an LLM component, check whether a regex, SQL query, small classifier, deterministic heuristic, or cached lookup solves the task faster, cheaper, and more reliably — and verify all NFRs (**latency, token cost, reliability, privacy/data residency, security, and maintainability**).
