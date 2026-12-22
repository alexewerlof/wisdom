# Honest Latency UX for Slow Local Models

When local runs take 20–60s to prefill, reason, call tools, and decode, the UI is primary reliability work. Core principle: **honesty** — answering three questions without hover or settings:
1. **What is happening right now?**
2. **Is the run actually making progress?**
3. **Waiting on the model, or waiting on the user?**

## 1. Two Surfaces: Thinking vs. Acting

Never blend reasoning traces, tool calls, and internal logs:

- **Collapsed thinking line:** `"Thinking…"` while streaming → transitions in-place to `"Thought process"` + elapsed time + reasoning token count, expandable on demand. Always shown when reasoning occurs, never expanded by default (avoids drowning in 1,500-tok raw CoT).
- **Prose action rows (not debug logs):** Human-readable rows (*"Reading section"*, *"Searching the web"*, *"Listing notes"*, *"Checking the clock"*) carrying:
  - Plain state badge: `waiting`, `running`, `done`, `failed`, or `denied`.
  - Concise arg summary (*"Reading section (Pricing Tiers)"* — never internal names like `read_page`).
  - Collapsible I/O payload disclosure.
  - Inline `Allow` / `Deny` controls when consent is required.
  - Remote server name for external/MCP tools so egress is obvious.

## 2. What to Hide vs. Surface

### Hide Internal Bookkeeping
Never narrate token estimation, context assembly, outline parsing, BM25 ranking, or KV-cache bookkeeping in the transcript — non-actionable plumbing trains users to ignore real status.

**Sole exception — Compaction:** Alters visible history, so expose a live **context window meter** (segmented by contributor, compaction threshold marked, manual compact trigger).

### Surface the Ugly Truth
- **Truncation:** Mark clipped rows and show cut location (*"why did it miss the last paragraph?"*).
- **Consent wait vs. slow decode:** When blocked on host permission or tool approval, show inline controls + 1-sentence reason on the row — visually unmistakable from slow generation.
- **Failures:** Show `"Action failed"` + plain reason + next step on row; never leave stuck in `"running"`, never raw provider JSON alone.
- **Honest stats:** Show live context breakdown + per-answer TTFT, total duration, and output tokens without settings detours. Caveat: client metrics alone cannot see a prefix miss caused by *another* shared-server client ([kv-cache.md](./kv-cache.md)).
- **Separate decode tok/s from turn wait:** Mixing weight loading, prefill, and tool time into one `tokens/sec` ruins it. Show both:
  - **Wait / TTFT:** explains pre-token silence.
  - **Decode tok/s:** strictly active token emission — **counting reasoning tokens in output numerator** even when collapsed — for honest model comparison.

## 3. Wording, Safety & Layout Discipline

- **Wording:** Present tense + consistent user vocabulary (*"Reading page"* → *"done"*).
- **Reject fake progress bars:** No synthetic % bars, timer fills, or stepped *"Compressing memory → Analyzing → Almost done"* theater claiming unmeasured certainty.
- **Actionable empty states:** State nothing is here yet + single next step.
- **Separate `denied` from `failed`:** Refusal is a valid control choice, not an error (distinct copy/next steps).
- **Safe rendering:** Inert text / safe markdown only — never raw HTML, scripts, or unsolicited remote images.
- **Layout & motion:** Pin composer + stop button; grow active stream downward without token-by-token panel reflow; prefer inline rows over blocking modals (narrow sidebars); preserve expansion state and scroll anchor while streaming below.

## 4. Five-Question UI Review Checklist

1. On screen 40s, is it immediately clear the app is working rather than frozen?
2. Does every in-progress row show clear status without hovering?
3. Can *any* state wait on user consent/input without visibly saying so?
4. Did internal bookkeeping (token estimation, cache lookup, prompt assembly) leak into the transcript?
5. Does any spinner, bar, or label claim progress or certainty the harness cannot measure?
