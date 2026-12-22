# Verifier Boxes, Evals & AI Observability Patterns

Traditional APM telemetry (HTTP 200s, latency, TTFT, tokens/sec, tokens/response) tells you *whether* the model responded — not whether the output was hallucinated, drifted off-topic, or regressed after a prompt tweak. Build these **7 Observability & Verification Patterns** (Patterns 24–30 from *30 AI Systems Engineering Patterns*) deliberately by ROI:

---

## 1. The 7 AI Observability & Verification Patterns

| # | Pattern | How It Works | Strengths | Risks & Guardrails |
| --- | --- | --- | --- | --- |
| **24** | **Evals (Regression Testing)** | Run a **Golden Dataset** (e.g., 100+ real inputs + expected outputs/criteria) on every prompt, model, retrieval, or tool change; grade via deterministic assertions first and **LLM-as-a-Judge** second. | Deployment confidence, catches silent regressions across unrelated use cases. | Building quality Golden Datasets is tedious manual work; Judge LLMs cost money; open-ended creativity remains hard to grade. **Use a different model family for Judge vs. System.** |
| **25** | **Semantic Monitoring (Drift Detection)** | Embed production inputs/outputs into vector space and alert when live traffic drifts away from baseline topic clusters. | Catches **"Unknown Unknowns"** (new jailbreak waves, competitor spikes, topic drift) that latency/HTTP metrics miss. | Requires a separate embedding pipeline; poorly tuned drift thresholds cause alert fatigue. |
| **26** | **Synthetic Data Pipelines (Data Factory)** | Use a strong **Teacher** model to generate 1,000s of diverse edge-case test or distillation examples for a smaller **Student** model or eval suite. | Solves cold-start problem, scales edge-case hardening cheaply, avoids real-user PII compliance traps. | **Prevent Model Collapse:** Never train a model purely on its own synthetic outputs (echo-chamber degradation). Anchor with human-verified examples and entropy-based diversity filtering; audit for baked-in teacher hallucinations. |
| **27** | **The Data Flywheel (Feedback Loops)** | Systematically capture explicit (👍/👎) and implicit signals (prompt rewrites, accepted vs. edited code/text) into Preference (DPO) or Fix datasets. | **Compounding moat:** the dataset — not the commodity model — becomes your defensible advantage. | **Vulnerable to data poisoning** (spam/malicious feedback); feedback is often sparse; demands automated cleaning & provenance validation before entering fine-tuning or few-shot banks. |
| **28** | **Side-by-Side Evaluation (The Arena)** | Run `v1.0` vs. `v1.1` in parallel on real queries and ask users/evaluators to pick the better response. | Gold standard for measuring subjective reasoning improvements (where CTR fails) and building RLHF/DPO preference pairs. | **2× inference cost**, latency bound by the slower model, UX friction if overused on regular users. Scope to opt-in/sampled traffic or internal raters. |
| **29** | **Granular Feedback Collection** | Replace binary thumbs-down with categorized failure tags: **Factuality** (hallucination), **Safety** (harm), **Reasoning** (logic), **Style** (tone). | Pre-sorts defects straight to the owning workflow (*Factuality → Knowledge Base/RAG*, *Reasoning/Style → Prompt/Model*, *Safety → Firewall/Policy*). | Slightly higher UX friction; users occasionally miscategorize — pair with sampled human audits. |
| **30** | **Interactive Cognitive Mapping (Glass Box)** | Render the model's structured world model, retrieved graph, artifacts, or code diffs visually in real time so humans can inspect and CRUD-edit mid-turn (e.g., interactive graph UI, Canvas/Artifacts, side-by-side diffs). | Leverages human visual pattern recognition to spot errors instantaneously, builds user trust, and cuts final hallucinations via active HITL. | High frontend engineering complexity; risk of cognitive overload for non-technical users if raw internals aren't abstracted cleanly. |

---

## 2. Building the Verifier Box (Hierarchy of Checks)

Whenever a multi-agent pattern (Hierarchy Validator, Model Cascading grader, Tree-of-Thoughts fitness function) needs a **Verifier**, cascade from cheapest/most deterministic to costliest:

1. **Deterministic Verifiers (Always First):** JSON Schema / Zod / Pydantic validation, compiler/linter exit codes, unit/integration tests, SQL dry-run, regex/format checks, math verification in sandbox.
2. **Retrieval / Grounding Verifiers:** Citation presence check against retrieved chunk IDs, embedding similarity against source docs.
3. **Cross-Model LLM-as-a-Judge:** Rubric-graded evaluation using a distinct model family with low temperature and structured verdict JSON.
4. **Human-in-the-Loop (HITL) / Glass Box:** Reserved for irreversible state mutations, high-liability outputs, or calibrating automated eval judges — watch for **approval fatigue** (`ai-fluency-and-adoption`).
