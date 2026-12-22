# Deterministic Loop Guards for SLMs

At 15 tok/s on a 12B model, a stuck loop looks like careful work, and prompts fail to stop it. Deterministic per-run guards end five SLM loop shapes at **zero extra model calls**.

## 1. Five SLM Loop Shapes

| Loop Shape | Symptom | Countermeasure |
| --- | --- | --- |
| **Narrow attention (duplicate calls)** | Re-reads chunks; forgets goal past ~6k–8k tok | Handles, targeted reads, dup cache, `[SESSION_STATE]` |
| **Tool-call desync (leaked markup)** | Raw `<tool_call>` XML or fenced JSON prose | Stop guard rejects stop once, re-asks valid tool usage |
| **Read-only paralysis** | Chains `ls`, `grep`, `toc`, `read` endlessly | Prune discovery/read-only tools after `STAGNATION_LIMIT` (4) |
| **No-op oscillation (2-step cycles)** | `A→B→A` on target or paraphrased repeats | Result hash + 3-gram Jaccard (`>=0.90`) → `[CYCLE_DETECTED]`/`[NO_OP]`, tool-free turn |
| **Reasoning spiral** | `<think>` outgrows budget, no answer | Client cap cuts step, re-asks once demanding answer |

## 2. Safety Rules, Hard Bounds & Reachability

1. **Per-run, in memory, discarded on exit:** Closure state (maps, hashes, counters) only; never persist to disk/DB/settings (no stale grudges/2nd transcript).
2. **Nudge, never crash:** Adjust *next* request (withhold tools, synthesis note) or prefix 1 directive line; fail open on error. **Hard step + wall-clock bounds (counted from first token, excluding weight load)** are the final backstop, ending with partial progress.
3. **One actionable sentence:** State *what happened* + *what to do next*.
4. **Client reachability (OpenAI-compatible HTTP):** No server flags, samplers, logits, or GBNF control — cap reasoning on streaming deltas (`<think>`/reasoning events; don't assume `--reasoning-budget`) and detect stutter on text (`>=24` chars × 3+; don't assume logprobs).

## 3. Four Deterministic Hook Points

| Hook | Responsibility | Cache Impact |
| --- | --- | --- |
| **1. Tool wrapper** | Dup cache; hash results; cycle/Jaccard/empty/error prefixes | Zero (tail result) |
| **2. Step transform** | Withdraw `activeTools` on stagnation/cycle, synthesis note, prune >ceiling | Zero unless tripped |
| **3. Stream reader** | Watch `THINK_MAX_CHARS` & `STUTTER_MIN_CHARS × 3`; abort + max 1 retry | Max 1 retry |
| **4. Stop guard** | Catch `< MIN_ANSWER_CHARS` or `<tool_call>`; re-ask (`MAX_STOP_REJECTIONS`) or 1 tool-free turn | Tail append only |

## 4. Budget Constants (Calibrate vs. Real Captures, Not Model Cards)

| Constant | Start | Rationale |
| --- | --- | --- |
| `STAGNATION_LIMIT` | `4` read-only | 5+ reads without action/synthesis = paralysis |
| `DUPLICATE_ATTEMPTS` | `2` (3rd withdraws) | 2nd cached + directive; 3rd drops tool 1 step |
| `CYCLE_WINDOW` | `6` entries | `A→B→A`=3; 6 catches interleaved 2-step cycles |
| `NEAR_DUPLICATE_RATIO` | `0.90` (3-gram Jaccard) | Paraphrased re-reads `>=0.90` |
| `NEAR_DUPLICATE_STREAK` | `3` | 3 near-identical on 1 target = loop |
| `EMPTY_RESULT_STREAK` | `2` | 2 consecutive misses = broken plan |
| `PROMPT_CHAR_CEILING` | `24,000` (~6k tok) | Effective SLM attention, not 131k spec |
| `TOOL_RESULT_MAX_CHARS` | `2,500` (head+tail) | Bounds openings + conclusions |
| `STUTTER_MIN_CHARS` / `REPEATS` | `24` / `3` | Catches stuck samplers, spares rhetoric |
| `THINK_MAX_CHARS` | `6,000` (~1.5k tok) | Latency beats gain past ~1.5k thinking |
| `MAX_STOP_REJECTIONS` | `2` | Recovers leaked calls without arguing |
| `MIN_ANSWER_CHARS` | `12` | Allows greetings; rejects blanks |

## 5. Tool-Path Order & Directives

1. **Duplicate:** `fnv1a(tool_name + stableStringify(args))`. Cached in-run → skip execution, return prior result + `[DUPLICATE_BLOCKED: …]`; 3rd drops tool 1 step. *Acting-tool exemption:* live/mutable/side-effect tools (web search, URL fetch, DOM/selection) run fresh, still count toward stagnation.
2. **Execute tool.**
3. **`callTarget`:** Logical place (doc handle, URL, path, dir) so `toc`+`head` match; stable arg JSON fallback for opaque MCP.
4. **Cycle:** Hash result; `(tool, target, result_hash)` matching 2 back in `CYCLE_WINDOW` → `[CYCLE_DETECTED: …]` + 1 tool-free step.
5. **Near-duplicate:** Word 3-gram Jaccard vs. recent `target` results; `>0.90` → `[NO_OP: …]`; 3 streak → tool-free synthesis.
6. **Stagnation:** Increment `readSteps` on read-only (reset on write; don't guess opaque MCP polarity); at `STAGNATION_LIMIT`, withhold discovery tools 1 step.
7. **Empty/error streak (2):** `[EMPTY_RESULT: …]` or `[TOOL_ERROR: …]` + recovery.

**Directives:**
- `[DUPLICATE_BLOCKED: identical call already executed on step N. Choose a different action or answer the user.]`
- `[CYCLE_DETECTED: your last call returned a result you already had. Answer now from what you have.]`
- `[NO_OP: this result is nearly identical to recent calls on the same target. Try a different target or answer the user.]`
- `[EMPTY_RESULT: two calls in a row found nothing. List available items first, then broaden your query.]`
- `[TOOL_ERROR: two calls in a row failed. Check arguments against the example or pick a different tool.]`
- **Synthesis:** `"You have reached the tool budget. Answer now from what you have already read. Do not request more tools."`
- **`[SESSION_STATE]`:** 1 line (goal, inspected targets, writes) after stubbing old outputs.

## 6. Zero-Cost Rules & Limits

- **Zero model calls for loop detection:** No classifier/summarizer/embedder (shares KV cache).
- **Max 1 retry on cut stream:** 2nd retry = meta-loop.
- **Limits:** Client reasoning caps stop attending even if server finishes the aborted socket; stripped `<think>` falls back to stutter + wall-clock bounds; opaque MCP side effects cannot safely be marked read-only.
