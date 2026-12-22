# Quality & Anti-Slop Rubric (AI Systems Architecture)

Run this audit on any AI feature architecture, model/context selection, or `tdd` before building infrastructure or writing production code.

---

## Blockers (Must Fix)

1. **"AI-for-everything" without a *can* vs. *should* ROI check?**
   - *Fail if:* An LLM or multi-agent pipeline is proposed for a task solvable faster, cheaper, and deterministically via SQL, regex, standard business logic, or a tiny classifier.
2. **Logic trapped inside mega-prompts instead of Inversion of Control (IoC)?**
   - *Fail if:* Core workflow state, business rules, authorization, or error recovery rely on natural-language prompt instructions rather than deterministic code (`Flow Engineering`, schemas, and middleware).
3. **Unjustified specialization architecture (mismatched CAG/RAG/SKILL/MCP/RLM)?**
   - *Fail if:* A vector DB/RAG stack is spun up for a small working set that fits in **CAG + Context Caching**; >50 tools are dumped flat into one prompt without **Skills** lazy-loading; a self-contained script is overengineered as an **MCP** server; or **RLM** is placed on synchronous low-latency chat traffic.
4. **Missing Structured Generation / Sanitization / Sandbox boundaries?**
   - *Fail if:* Raw text output is regex-parsed into deterministic APIs instead of schema-constrained **Structured Generation**; user form fields are interpolated directly into prompts without sanitization (indirect injection); or generated code executes outside an isolated micro-VM/Wasm sandbox.
5. **Unsafe Semantic Caching (missing tenant isolation)?**
   - *Fail if:* Semantic caching is proposed for user-specific/PII data without scoping cache keys strictly to `(User_ID, Query_Vector)`.
6. **Edge / Browser AI designed with Cloud-AI assumptions?**
   - *Fail if:* An Edge/Browser SLM design assumes large CAG prompts, custom model selection on native Prompt API, Linux Edge support, or zero cold-start/download-failure handling despite 4K–9K context ceilings and multi-GB model footprints.

---

## Warnings (Execution Risks)

1. **Wrong model tier (ignoring 90/5/5 default):** Flag paying Thinking-model latency/cost for routine assistant/tool calls (use Instruct), or fine-tuning a Base model when Dynamic Few-Shot / RAG / Skills suffice.
2. **Single MaaS vendor with no LLM Gateway resilience:** Flag direct app-to-OpenAI/Anthropic calls on critical paths without centralized rate-limit handling, cost tracking, failover, or fallback.
3. **Uncached heavy prefixes or runaway conversation histories:** Check for missing **Context Caching** on static manuals/many-shot prompts or missing **Progressive Summarization** / memory bounds on long chat threads.
4. **Unclassified emergent risks:** Confirm the design explicitly identifies strongly emergent failure modes (hallucination, non-linear prompt sensitivity, RAG poisoning) and specifies containment before handoff to `ai-security-and-firewall`.

---

## Audit Output Format

1. **Architecture Verdict:** `SOUND DETERMINISTIC HARNESS` | `BLOCKED (N design flaws)` | `OVERENGINEERED (SIMPLIFY)`
2. **Chosen Stack Summary:** Model class (Base/Instruct/Thinking), Context/Tool layer (CAG/RAG/GraphRAG/SKILL/MCP/RLM), Runtime Topology (Cloud+Gateway vs. Edge/Hybrid), and selected patterns from the 30-Pattern catalog.
3. **Blockers & Simplifications:** Concrete IoC, security-boundary, caching, or topology fixes.
4. **Companion Handoffs:** Route to `slm-harness` (local 3B–12B KV-cache, loop guards, and latency UX), `local-runtimes` (local server probing, GGUF templates, and quantization), `ai-security-and-firewall` (OWASP Top 20 + AI Firewall), `multi-agent-reliability` (verifier loops & evals), `resilient-architecture-patterns` (LLM Gateway failover/fallback), or `tdd` (formal design doc).
