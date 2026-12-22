# Quality & Anti-Slop Rubric (SLM Harness)

Run this audit on any prompt change, context assembly design, document retrieval proposal, tool/MCP schema addition, loop-handling change, or streaming UI update targeting small local language models (3B–12B).

---

## Blockers (Must Fix)

1. **Silent KV-cache prefix invalidation?**
   - *Fail if:* Earlier document blocks are re-rendered/reordered, dynamic timestamps or conditional rules mutate the system prefix mid-conversation, or non-compaction edits change bytes already sent on previous turns.
2. **Unnecessary extra model calls or in-app embeddings for small working sets?**
   - *Fail if:* A design pre-summarizes attached documents via LLM, summarizes tool/MCP outputs with an extra model call, adds a local embedding/vector index for 1–10 user-chosen documents, or runs a concurrent side call against the same local server sharing one KV cache.
3. **Unbounded tool outputs, missing handles, or raw document stuffing?**
   - *Fail if:* Raw documents or MCP/tool responses enter the prompt without hard character/token ceilings and explicit truncation markers; multi-document tools leave the resource handle optional; or attached documents lack a compact outline handle + targeted read mode.
4. **Unbounded agent loops or LLM-powered loop detection?**
   - *Fail if:* Runs lack both hard step caps and wall-clock bounds (counted from first token), rely purely on prompt wording to stop loops, persist loop-guard state across sessions, or spend a second model/classifier call to detect repetition instead of zero-cost deterministic checks (hashes, Jaccard overlap, stagnation counters).
5. **Unrecoverable tool errors or hidden untrusted-data boundaries?**
   - *Fail if:* Tool/schema failures dump stack traces or bare error verdicts without returning valid IDs/examples so the next step can recover; or untrusted document/tool/MCP payloads lack explicit data labeling beside the content.
6. **Dishonest latency UX or indistinguishable wait states?**
   - *Fail if:* Internal harness bookkeeping leaks into a fake stepped progress bar; a run blocked on user approval/permission looks identical to a slow model spinner; or decode tok/s conflates model-loading and prefill wait time.

---

## Warnings (Execution Risks)

1. **Schema bloat from sibling tools:** Flag adding a brand-new tool when extending an existing tool with a narrow-first `mode` enum avoids extra per-turn schema tokens and tool-pick confusion.
2. **Blaming prompts before checking quantization, templates, or loaded context:** Flag schema/prompt rewrites triggered by tool-calling failures or "forgetting" without first checking quantization (`Q4` vs `Q8`), chat template tool/system blocks, loaded `--ctx-size`, and shared-server concurrency (hand off to **`local-runtimes`**).
3. **Tuning budgets against pre-flight char estimates:** Flag calibrating compaction or block budgets against `chars / 4` heuristics when provider-reported usage (`input_tokens`, `cache_read_tokens`) and a recording mock-server diff are available.
4. **Replaying finished reasoning traces:** Flag designs that feed prior `<think>` traces back into subsequent requests, multiplying prefill cost and context decay.
5. **Treating unreachable local servers as defects:** Flag logging expected server-down states as `warn`/`error` or caching sticky failure states that force users to reload or re-configure providers.

---

## Audit Output Format

1. **Harness Verdict:** `SLM-SAFE HARNESS` | `BLOCKED (N local-model regressions)` | `OVERENGINEERED (DETERMINISTIC ALTERNATIVE)`
2. **4-Cost Impact Summary:** Directional impact on **Prefill / KV Cache**, **Decode Latency**, **Effective Context Budget**, and **Tool-Call Reliability**.
3. **Blockers & Concrete Fixes:** Prefix-stability repairs, deterministic replacements (BM25/handles/clipping/loop guards), schema consolidations, and UX honesty fixes.
4. **Companion Handoffs:** Route to `local-runtimes` (server capability probing, GGUF templates, quantization/context diagnostics), `ai-systems-architecture` (Cloud vs. Edge topology & 30 patterns), `ai-security-and-firewall` (indirect injection & consent boundaries), or `multi-agent-reliability` (multi-agent watchdogs & evals).
