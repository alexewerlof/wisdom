# SLM Constraints, Deployment Realities & Failure Modes

Small local models (3B–12B on laptops/edge hosts) fail differently from cloud APIs: minor cloud tweaks cause quiet local regressions (plausible answer, 4 min, half the context burned).

## 1. The Four-Cost Constraint Model

| Cost | User Impact | Lever |
| --- | --- | --- |
| **Prefill (prompt processing)** | Silence before token 1 | Byte-identical prefix; small static prompts |
| **Decode (generation speed)** | Slow word trickle | Concise output; 1 targeted call vs. 3 broad |
| **Context window** | "Forgot what I said", drift, failure | Spend tokens on structure/handles, not prose |
| **Tool-call reliability** | Wrong args, fake IDs, no-ops, JSON prose | Fewer tools, narrow-first schemas, recovery |

**12B laptop anchor:** Prefill ~100–300 tok/s (free on KV hit); decode ~10–25 tok/s. A 6k-tok prefix miss outlasts answer decode; a 3k-tok inline doc costs minutes across turns. Measure on target hardware — trade-off *shape* beats fixed numbers.

## 2. Seven Local Deployment Realities ("The Model on the Box")

1. **Advertised != usable context.** 131k specs are often native 32k + RoPE; servers enforce `--ctx-size`. Past effective window, SLMs attend wrongly (repetition, template leakage, wrong section) instead of erroring. Catalog = guesses; overrides & server loaded limits = facts. Require `--ctx-size` in bug reports.
2. **Local servers go up/down normally** (manual restarts; ~1 min load). Treat "unreachable" as normal: *never throw through host* (no unhandled rejections); *never look like a client defect* (no `console.warn`/`console.error` in extension consoles; `debug` only); *never be sticky* (1 sentence naming endpoint + temporary, end turn cleanly with composer active, auto-recover without reload, re-add, or cached failure).
3. **Thinking is generation, not free.** At 10–20 tok/s, 2,000 reasoning tok = 2 min before answer token 1. Treat as cost + feature flag, cap via `maxOutputTokens`/reasoning budgets, display-only — **never replay finished reasoning traces**.
4. **Quantization beats schemas.** Q8→`Q4_K_M` keeps prose while eroding (in order) JSON validity, tool-name fidelity, format compliance; `<=Q3` leaks repetition + raw template tokens. Require quantization in bugs before schema edits.
5. **Chat templates decide if tools exist.** Missing tool block/wrong template emits prose calls or ignores tools silently. Parallel calls are rare; forced tool selection widely unsupported. Early Gemma lacks `system` role (folds into turn 1). Check template first (`local-runtimes`).
6. **Shared KV cache:** Concurrent chats, background calls, or parallel loops split/compete for one pool, shrinking context or causing eviction stalls ([kv-cache.md](./kv-cache.md)).
7. **Stuck sounds like thinking.** SLMs repeat calls, re-read, or oscillate; prompts cannot stop loops. Bound every run by **step count + wall-clock time from first token** (weight load != work). Disabling either requires explicit warning.

**Invariant — It counts nothing:** Arithmetic, dates, totals, line/section counts are stochastic guesses. Compute trustworthy numbers deterministically in code/tools (`date`, `wc`, token estimators).

## 3. Recurring Harness Decisions

- **New tool?** Fit a `mode` enum on an existing tool first (higher accuracy, lower schema tax). Split only when *what it does* or *approval/risk boundary* differs — not *which slice*.
- **New prompt text?** Permanent per-turn tax. Shorten, move beside data, or return in tool output; cap/clip unbounded lists (notes, memories, hits).
- **Extra model call?** Default **no**. Sort/match/split/rank/measure in code. Only compaction + main tool loop justify calls; never run concurrent auxiliary calls against shared KV cache.
- **Prompt-mutating setting?** Migration + cache hazard; require safe default, strict bounds, clear reason. Prefer sound fixed design.
- **Estimating vs. measuring:** Heuristics (~1 tok/CJK char, ~4 chars/tok else, + per-message overhead) are pre-flight guards only; **provider-reported usage** is post-call truth.

## 4. Failure Modes & Deterministic Responses

| Symptom | Harness Response |
| --- | --- |
| Missing section/resource ID | Error **+ valid outline/ID list**; never fabricate |
| Re-reads fetched section | Replay finished calls/results verbatim + dup guards |
| Reads whole docs "to be safe" | Default `outline`, clip `all`, narrow modes standard |
| Ignores attached doc | Handle + read command in block footer; require readable tool |
| No tool support | Refuse attachment upfront clearly; no unexpandable outline |
| Malformed tool args | Retryable error (invalid param + 1 example); end step, not turn |
| Guesses across multiple docs | Require handle when >1 doc attached; ask on ambiguity |
| Loops within run | Deterministic guards + step & wall-clock bounds (partial progress) |
| Treats summary as truth | Label as summary + preserve doc handles for re-reads |
| Fast alone, slow beside chat | Check concurrent clients, parallelism, KV-cache pool first |

## 5. Anti-Patterns Checklist

Reject without written justification:
- Re-rendering, refreshing timestamps on, or reordering earlier doc blocks (busts prefix cache).
- Embeddings model, vector store, or background LLM worker for 1–3 user-selected docs.
- Pre-summarizing docs or LLM-summarizing tool/MCP output vs. deterministic clipping + outlines.
- Stuffing a whole raw doc inline "just this once".
- Removing step/wall-clock bounds on cap hit (raise cap; keep enabled).
- Whole-run spinner or fake stepped progress bar for internal bookkeeping.
- Opaque handle when model lacks tool/frozen-block access in-turn.
- Tightening a tool schema without actionable failure-recovery payload.
- Concurrent side calls to same local server to "save wall time" (starves KV cache).
- LLM/classifier/embedder loop detector vs. zero-cost hashes + 3-gram overlap.
- Persisting loop-guard state across runs (stale blocks) or retrying cut stream >1x.

## 6. Verification Discipline

- **Benchmark block footprints** across realistic shapes (articles, tables, dashboards, code pages) — 2 wasted tok/block multiply every turn.
- **Diff serialized request bodies** via recording mock OpenAI-compatible server; assert byte-exact prefix stability.
- **Calibrate vs. provider usage** (`input_tokens`, `cache_read_tokens`, `output_tokens`), not char estimates.
- **Pair static checks with prompt-size assertions:** green types/lint miss 1 KB/req regressions.
