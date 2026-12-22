# Prefix Caching & Append-Only Context Stability

## 1. Prefix Caching on Local Servers

`llama.cpp`, Ollama, LM Studio, and vLLM retain recent KV caches and reuse the exact matching prefix of the next prompt. Hits skip prefill; misses recompute every token from first divergence — on a 12B laptop, **"instant" vs. "20 seconds of nothing."**

- **Byte/token-exact:** Mutating 1 early token (system edit, refreshed clock timestamp, reordered sections, mid-prompt insert, edited earlier doc block) invalidates everything after it.
- **Shared across every client:** No per-chat KV isolation; concurrent chats shrink per-session context or evict active prefixes.
- **Cloud APIs share the invariant:** Hosted prompt caching also rewards stable prefixes (above a min length); "cloud handles it" regresses locally and costs more cloud tokens.

## 2. Multi-Client KV Sharing Modes

Shared KV memory is the #1 latency driver invisible in code diffs:

| Mode | Mechanism | Symptom |
| --- | --- | --- |
| **Split** | Context divided by parallelism (`ctx / N` per slot) | Usable window shrinks; truncates/fails below model card |
| **Shared pool** | Dynamic unified buffer across active slots | One long chat starves pool; idle prefixes evict or runs abort |
| **Offload** | Evicted prefixes parked in host RAM or temp disk | Partial prefill + copy; wiped on model unload/restart |
| **Multiply** | Linear memory growth (`N × ctx`) | RAM/VRAM pressure, swapping, OOM eviction |

- **Aggregate throughput != single-user latency:** Continuous batching finishes 4 chats faster *together* while slowing each individual stream.
- **Every extra call bills waiting users:** Concurrent side calls, background summarizers, or parallel tool loops evict/delay the visible answer. Queue sequentially to protect prefix locality.

**Debug slowdowns in order (before touching prompts):** (1) active chats/clients, (2) concurrency/parallelism (`--parallel`, slots, batching), (3) KV sizing/quantization/RAM-disk offload flags, (4) model unload/reload wiping cached prefixes.

> **Defaults drift:** `llama-server` moved from per-slot split to unified shared pools + host-RAM caching; LM Studio MLX added disk LRU checkpoints cleared on unload; Ollama scaled with parallel count. Treat as dated snapshots — query live server (`--help`, `/props`, startup logs).

## 3. Append-Only Prompt Assembly Contract

- **Fixed closed order:** `system prompt → environment note → capability/skill catalogue → MCP instructions → cumulative summary → archived document blocks → conversation history → new turn`. Never insert mid-prompt; append at boundary.
- **Freeze doc blocks at capture:** Render once verbatim with static capture timestamp (distinguishes snapshots); never refresh stats, recompute outlines, or reorder later.
- **Attach live blocks to introducing turn:** Prefix that user turn, max once per resource.
- **Replay finished tool calls verbatim; drop unfinished:** Strip dangling calls with no result so providers neither reject them nor hallucinate completions.
- **Tail-only edits:** Regenerating the *last* assistant turn is cache-safe; editing earlier turns busts the prefix.

## 4. Pre-Flight Compaction (The One Sanctioned Rewrite)

Intentionally bust the prefix once to prevent overflow or chronic bloat:

1. **Pre-flight, never mid-stream:** Check estimated size against a calibrated threshold of the loaded window *before* the next request.
2. **Deterministic cheap pass first (zero model calls):** Drop finished reasoning traces and stub old tool outputs with explicit truncation markers (often reclaims enough window alone on read-heavy sessions).
3. **Single cumulative summary only if still over:** Keep recent turns raw; summarize older turns in 1 call merging prior summary (no drifting summary stacks/chains).
4. **Preserve resource handles:** Move summarized turns' frozen doc/outline blocks into the archived-blocks prefix so the model can re-read sources.

Accept 1 cache miss post-compaction; forbid cosmetic rewrites between turns.

## 5. Evaluating Proposed Prompt Edits

1. Changes *any* byte sent last turn?
2. Benefit justifies full prefix recomputation next turn?
3. Can it live *after* existing content (appended block, tool result, stable line at end of system section)?

Conditional rules toggled on/off in the system prompt mutate the prefix every turn and never hit cache.

## 6. Measuring Prefix Health

- **`cache_read_tokens` vs. `input_tokens`:** Ratio `~1.0` = hit; high input + `~0` cache reads = prefix miss.
- **TTFT vs. decode tok/s:** High TTFT + normal decode = **prefill miss** or slow tool; low decode = **generation / bandwidth / concurrency**.
- **Recording mock server tests:** Record consecutive HTTP bodies against a mock OpenAI-compatible server; assert turn $N$'s prefix is byte-identical to turn $N-1$.
- **Uncached providers:** All rules hold and bloated prefixes cost 2x — know the runtime before tuning.
