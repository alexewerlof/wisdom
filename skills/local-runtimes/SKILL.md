---
name: local-runtimes
description: >-
  Local model server integration guide (llama.cpp, LM Studio, Unsloth Studio,
  Ollama, vLLM, Jan). Use when probing /props, /api/v1/models, /v1/status, or
  /api/show, inspecting GGUF/Go chat templates, quantization, or loaded context
  (--ctx-size), wiring enable_thinking vs. reasoning_effort, or fixing autoload
  and 401/403 probe bugs.
---

# Local Runtimes: Probing, Capabilities, GGUF & Inference Servers

## Core Philosophy (The 5 Local-Runtime Pillars)

1. **Artifact → Engine → Façade & Detection Order:**
   - Separate **Artifact** (GGUF headers + `tokenizer.chat_template`: Jinja on llama.cpp/LM Studio/Unsloth/vLLM; **Go templates** on Ollama) → **Engine** (loaded `--ctx-size`/slots) → **Façade** (routes/auth/lifecycle).
   - Keep **one ordered adapter list** (**specific façade → engine → `none` sentinel**): (1) **LM Studio** `GET /api/v1/models` (1 GET, whole library) → (2) **Unsloth Studio** `GET /v1/status?model=` (fb `/api/inference/status` — **before `llama.cpp`**, as Unsloth answers `/props`; avoids admin `403`) → (3) **llama.cpp** `GET /props?model=<id>&autoload=false` → (4) **Ollama** `POST /api/show` + Go templates → (5) **`none`** sentinel (Jan/vLLM/unknown). Split pure JSON parsers (fixture-tested; mark unmeasured docs *believed*) from effectful readers.
2. **Safe Click-Driven Probing & HTTP Status Taxonomy:**
   - **Never omit `autoload=false`** on llama.cpp `/props?model=…` (prevents multi-min boot). Run a **keyless reachability gate** (`credentials:'omit'`, no `Authorization`, verify JSON) before sending keys over plain HTTP.
   - **Click-driven only** (picker open, Refresh, Detect again — **never boot/chat-open passive probes**); ~3s timeout + dedup.
   - **Classify HTTP status before JSON — NEVER persist transient/auth errors as `—`:** `401` (missing/bad key), `403` (**inference-only key** on Unsloth → need **full-access key**), `400 model is not loaded` / wrong `active_model`, and unreachable/unparseable yield `?` (never persisted). Only `200` `named-none` or `kind:'none'` persists `—`. Clear cache on **Base URL change**.
3. **5 Discovery Strategies (No Regexes for Live Controls):**
   - (1) Per-façade probe → (2) Static registry → (3) `~` ID estimate (**info-only, never live control**) → (4) Send-and-parse repair → (5) **User override** (wins over all). Precedence: `user override → server record → unknown (null + manual override)`. Ban model-ID regexes (`gemma|qwen|r1`) for live menus.
4. **Truthful Reasoning Wire Dialects (`Off` ≠ `Auto`):**
   - One wire resolver drives UI + HTTP body: **Boolean gate** (`chat_template_kwargs: { enable_thinking: true|false }` — check `chat_template` if absent from `chat_template_caps`), **Effort ladder** (`reasoning_effort: <verb>` strictly from server `options`; never unoffered verbs or `--reasoning-budget`), or **Combined** (`enable_thinking_effort`).
   - **`auto` is the ONLY silence** (omits params); **`off` MUST be explicit** (`enable_thinking: false` or off verb — omitting makes `Off` a no-op). Assert serialized HTTP bodies for `on`/`off`/`auto` on a recording fake server.
5. **4 Context Tiers & Quantization Ladder:**
   - Servers degrade silently past loaded ctx instead of `400` — trust **loaded/per-slot** (+ user override), never `/v1/models` `context_length` alone: **(1) Advertised** (card/`/v1/models`, e.g. 131k) → **(2) Trained** (GGUF `<arch>.context_length`; RoPE degrades past native) → **(3) Loaded** (`--ctx-size`/`meta.n_ctx`, `loaded_context_length`, `--max-model-len`) → **(4) Per-slot** (`ctx / --parallel`).
   - **Quantization breaks structure before prose:** **F16/Q8_0** (full fidelity) → **Q6_K/Q5_K_M** (minor JSON slips) → **Q4_K_M/Q4_K_XL** (erodes JSON validity → tool-name fidelity → schema) → **`<= Q3`** (format collapse, leaks raw `<|im_start|>` tokens).

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Ecosystem** | [ai-ecosystem.md](./references/ai-ecosystem.md) | ~802 tok | Handoffs across Pillar 6 skills. |
| **Principles** | [deterministic-harness-principles.md](./references/deterministic-harness-principles.md) | ~859 tok | Deterministic boundaries and endpoint hygiene. |
| **Runtimes** | [runtimes.md](./references/runtimes.md) | ~1,641 tok | Per-server routes, auth quirks, measured vs. believed, `curl`. |
| **Probing** | [capability-reads.md](./references/capability-reads.md) | ~1,397 tok | Pure-parser split, status table, wire dialects, fake-server tests. |
| **GGUF & Ctx** | [gguf-and-templates.md](./references/gguf-and-templates.md) | ~1,154 tok | Offline GGUF, Jinja/Go templates, Q8→Q3, 4 context tiers. |
| **Rubric** | [rubric.md](./references/rubric.md) | ~1,024 tok | Pre-ship blockers and verdict format. |

## Workflow: Diagnosing or Integrating a Local Runtime

Confirm server + version, Base URL/auth, model ID, quant, and launch flags (`--ctx-size`, `--parallel`); tag gaps `[DATA NEEDED]`.

1. **Audit Pillars 1–2 *(Deep dive: [runtimes.md](./references/runtimes.md), [capability-reads.md](./references/capability-reads.md))*:** Enforce façade-before-engine order, `autoload=false`, keyless gate, click-driven reads, and non-sticky error states.
2. **Audit Pillars 3–5 *(Deep dive: [gguf-and-templates.md](./references/gguf-and-templates.md), [rubric.md](./references/rubric.md))*:** Ban live regexes; test explicit `Off` vs. `Auto` wire bodies; check all 4 context tiers + quant before prompt edits. Verdict: `TRUTHFUL RUNTIME ADAPTER` | `BLOCKED (N capability/probe flaws)` | `UNVERIFIED (MEASURE LIVE SERVER FIRST)`; hand off KV/loop/UX to **`slm-harness`**.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
