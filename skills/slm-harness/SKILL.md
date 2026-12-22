---
name: slm-harness
description: >-
  Harness guide for small local language models (3B–12B). Use when designing
  append-only KV-cache prefixes, pre-flight compaction, BM25/outline handles over
  embeddings, clipped tool/MCP schemas, deterministic per-run loop guards
  (duplicates, cycles, paralysis), or honest streaming latency UX, or debugging
  slow/looping SLMs.
---

# SLM Harness: Designing for Small Local Language Models (3B–12B)

## Core Philosophy (The 5 SLM Harness Pillars)

1. **4 Hard Costs & Local Realities:**
   - **(1) Prefill/KV cache** (free on hit; 20s+ silence on miss), **(2) Decode** (**10–25 tok/s** stalls extra calls/`<think>`), **(3) Effective ctx** (degrades far below 131k card; check `--ctx-size`), **(4) Tool brittleness** (schemas = hints; 1 call/step; **"it counts nothing"** — compute math/dates/counts in code).
   - Check quant (`Q4` erodes JSON/tools; `<=Q3` leaks tokens) & template (**`local-runtimes`**) first; unreachable local servers are normal (never crash/stick).
2. **Append-Only Prefix KV Cache & Pre-Flight Compaction:**
   - Keep turn $N$'s prefix **byte-identical** to turn $N-1$ (`system→env→skills→MCP→summary→archived handles→history→turn`). **Never** re-render/reorder doc blocks, refresh timestamps, toggle system rules, or run **concurrent side calls** on a shared KV cache.
   - **Pre-flight compaction** is the sole rewrite: cheap pass first (drop finished `<think>`, stub old tool outputs) → single cumulative summary only if still over, keeping frozen handles. Verify via `cache_read_tokens/input_tokens`, TTFT vs. decode tok/s, and mock-server diffs.
3. **BM25 + Frozen Outline Handles & Clipped Tools/MCP:**
   - For **1–10 docs**, ban local embeddings & LLM pre-summaries (RAM/OOM, slow decode, opaque misses). Capture once into a **frozen outline handle** (~900 tok, ≤40 headings) with **per-section `~tok` budgets** + **BM25**/literal `find` and one narrow-first `mode` enum (`outline`/`section`/`all`/`find`); require handle for >1 doc.
   - Enforce **2–4K char clipping** + truncation markers (never LLM-summarize tool outputs), repeat **untrusted-data labels** beside payloads, namespace MCPs, and return recovery hints (valid IDs/JSON example) on errors.
4. **5 Zero-Cost Ephemeral Per-Run Loop Guards (NEVER an LLM Judge):**
   - In-memory closure state discarded on exit (never persisted, never a 2nd model sharing KV cache) + **step & wall-clock bounds from first token** (excl. weight load):
   - **Duplicates:** `fnv1a(tool+stableArgs)` cache → `[DUPLICATE_BLOCKED]` (2nd), drop tool 1 step (3rd).
   - **Cycles / no-op oscillation:** Result hash (`CYCLE_WINDOW=6`) + **3-gram Jaccard ≥0.90** → `[CYCLE_DETECTED]`/`[NO_OP]` + tool-free turn.
   - **Read-only paralysis:** Stagnation (`STAGNATION_LIMIT=4`) → prune discovery/read tools 1 step.
   - **Leaked tool markup** (`<tool_call>`/JSON): Stop guard rejects (`MAX_STOP_REJECTIONS=2`) & re-asks once.
   - **Reasoning spiral / stutter:** Stream cap (`THINK_MAX_CHARS` ~6k) + stutter (`>=24` ch ×3) → abort + max 1 retry.
5. **Honest Latency UX:**
   - Hide **internal bookkeeping** (ban fake stepped progress bars like *"Compressing memory → Ranking → Almost done"* — only live context meter for compaction).
   - Show **collapsed `"Thinking…"` → `"Thought process"`** (elapsed + reasoning tok), **prose action rows** (*"Reading section"*, `waiting`/`running`/`done`/`failed`/`denied`, no raw tool names), inline **`Allow`/`Deny` consent wait ≠ slow decode**, truncation marks, and separate **Wait/TTFT** vs. **Decode tok/s** (counting reasoning tok).

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Ecosystem** | [ai-ecosystem.md](./references/ai-ecosystem.md) | ~802 tok | Routing across Pillar 6 skills. |
| **Principles** | [deterministic-harness-principles.md](./references/deterministic-harness-principles.md) | ~859 tok | IoC and *can* vs. *should*. |
| **Constraints** | [slm-constraints-and-failure-modes.md](./references/slm-constraints-and-failure-modes.md) | ~1,620 tok | 4 costs, 7 realities, anti-patterns. |
| **KV Cache** | [kv-cache.md](./references/kv-cache.md) | ~1,233 tok | Prefix contract, sharing modes, compaction. |
| **Retrieval** | [retrieval.md](./references/retrieval.md) | ~1,130 tok | BM25, outline handles, U-shaped placement. |
| **Tools & MCP** | [tools-and-mcp.md](./references/tools-and-mcp.md) | ~1,225 tok | `mode` enums, clipping, consent, recovery. |
| **Loop Guards** | [loop-guards.md](./references/loop-guards.md) | ~1,431 tok | 4 hooks, constants, FNV-1a/Jaccard, directives. |
| **Latency UX** | [latency-ux.md](./references/latency-ux.md) | ~1,006 tok | Thinking/action rows, decode tok/s, UI check. |
| **Rubric** | [rubric.md](./references/rubric.md) | ~1,058 tok | Pre-merge blockers and verdict format. |

## Workflow: Auditing or Debugging an SLM Harness

Confirm model size/quant, hardware, runtime, doc/tool count, and SLO; tag gaps `[DATA NEEDED]`.

1. **Audit Pillars 1–3 *(Deep dive: [kv-cache.md](./references/kv-cache.md), [retrieval.md](./references/retrieval.md), [tools-and-mcp.md](./references/tools-and-mcp.md))*:** Kill prefix mutations, concurrent/extra LLM calls, and 1–10 doc embeddings/pre-summaries; check `--ctx-size`/quant/template (**`local-runtimes`**).
2. **Audit Pillars 4–5 *(Deep dive: [loop-guards.md](./references/loop-guards.md), [latency-ux.md](./references/latency-ux.md), [rubric.md](./references/rubric.md))*:** Replace LLM loop judges with Pillar 4 zero-cost guards + bounds, and fake progress bars with Pillar 5 honest UX. Verdict: `SLM-SAFE HARNESS` | `BLOCKED (N local-model regressions)` | `OVERENGINEERED (DETERMINISTIC ALTERNATIVE)`.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
