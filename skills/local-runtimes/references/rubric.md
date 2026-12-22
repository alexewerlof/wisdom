# Quality & Anti-Slop Rubric (Local Runtimes)

Run this audit on any local LLM server integration, capability discovery change, Thinking/Reasoning toggle, or context-window reporting implementation before shipping.

---

## Blockers (Must Fix)

1. **Model-ID regexes driving live capability controls?**
   - *Fail if:* A Thinking/Reasoning menu, tool-support gate, or modality badge is derived from model-name string matching instead of server capability probes, chat template inspection, or explicit user override (estimates are allowed *only* when clearly marked `~` and non-binding).
2. **Probes capable of loading models or leaking credentials?**
   - *Fail if:* `llama.cpp` `/props?model=…` omits `autoload=false`; per-model probes run eagerly across an entire library without laziness/bounds; or a plain-HTTP reachability probe sends API keys / `Authorization` headers before verifying a real endpoint answered.
3. **Refused credentials or transient states persisted as "no capability"?**
   - *Fail if:* HTTP `401`, `403` (including inference-only key errors), `400 model is not loaded`, unreachable transport errors, or unparseable `200` / empty-served-list status documents are persisted as negative capability records (`—`) instead of transient/unknown (`?`).
4. **Wrong façade-vs-engine detection order or duplicated route tables?**
   - *Fail if:* Generic `llama.cpp` (`/props`) is probed before specific façades that wrap it (like Unsloth Studio); admin routes are probed before versioned API routes; or detection and per-model probing maintain separate route lists that can drift.
5. **Broken `off` vs. `auto` wire semantics or unoffered verbs?**
   - *Fail if:* Selecting `off` omits the reasoning parameter (behaving identically to `auto`); the request sends an effort verb outside the server's reported `options`; or `--reasoning-budget` / `/v1/models` is treated as a portable reasoning effort spec.
6. **Passive boot-time capability probing?**
   - *Fail if:* Capability requests fire automatically on app launch or chat open (generating persistent `404` console noise on servers like Jan/vLLM) instead of being triggered lazily by user actions (picker open, Refresh, Detect again).

---

## Warnings (Execution Risks)

1. **Treating documentation claims as measured facts:** Flag adding a new server parser (e.g., Ollama, Lemonade, vLLM) from docs alone without capturing a real response fixture and explicitly separating verified vs. believed fields.
2. **Ignoring non-Jinja template dialects or non-GET routes:** Flag template inspectors or probers that silently fail on Ollama's `POST /api/show` and Go templates, or assume model IDs are unique across multi-recipe servers like Lemonade.
3. **Confusing advertised/trained context with loaded/per-slot context:** Flag UI or compaction budgets that trust `/v1/models` `context_length` over loaded `--ctx-size` / `loaded_context_length` and user overrides.
4. **Testing only UI labels instead of serialized wire bodies:** Flag e2e tests that assert dropdown text without asserting the exact HTTP request body (`enable_thinking: false`, `reasoning_effort`, omitted on `auto`) on a recording fake server.
5. **Stale records after Base URL edits:** Flag provider editors that keep cached capability records when the user changes a provider's Base URL.

---

## Audit Output Format

1. **Runtime Integration Verdict:** `TRUTHFUL RUNTIME ADAPTER` | `BLOCKED (N capability/probe flaws)` | `UNVERIFIED (MEASURE LIVE SERVER FIRST)`
2. **Layer & Dialect Check:** Verified separation of **Artifact** (GGUF/template), **Engine** (loaded context/slots), and **Façade** (route order, auth, `401` vs. `403`, `autoload=false`, `off` ≠ `auto`).
3. **Blockers & Concrete Repairs:** Specific fixes for status classification, probe triggers, parser fixtures, and wire-body tests.
4. **Companion Handoffs:** Route to `slm-harness` (KV-cache prefix stability, loop guards, tool budgets, latency UX), `ai-systems-architecture` (Cloud vs. Edge/Local topology), or `ai-security-and-firewall` (endpoint credential hygiene and untrusted data boundaries).
