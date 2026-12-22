# Retrieval & Document Navigation Without Embeddings

## 1. Why No Embeddings for 1–10 Documents

A local embedding model + vector DB stacks three heavy costs on an edge/desktop SLM app:
1. A 2nd model to download, load into RAM/VRAM, and keep warm.
2. A background worker lifecycle with separate OOM, cold-start, and failure modes.
3. An opaque retrieval hop whose similarity misses cannot easily be inspected or audited.

For 1–10 user-selected docs (web pages, files, notes), **deterministic lexical ranking + structured outline navigation** runs in microseconds, offline, with zero extra model memory — keeping inference centralized in one runner. *(Reserve vector RAG for massive, slow-changing corpora — see `ai-systems-architecture`.)*

## 2. Two-Layer Deterministic Retrieval

### Layer 1: BM25 & Literal `find` (Zero Model Calls)

- **BM25 over section chunks:** Deterministic on capture/query; picks headings earning a brief quoted preview in the outline so the model knows where to look without full body prose.
- **Literal `find`:** Scans attached docs for exact phrases, returning tagged matches + narrow surrounding context. Misses are transparent: the model sees what missed and retries with keywords/synonyms instead of hitting a black-box score.
- **Navigable notes, not auto-injected:** Expose small note sets as inspectable files (`ls`, `grep`); never blindly inject every turn (wastes prefix tokens, invites indirect prompt injection).

### Layer 2: Frozen Outline Handles & 4 Read Modes

Capture once, split at headings, assign stable positional IDs, emit a compact **frozen handle block**:
- Handle ID, title, source/URL, static capture timestamp (distinguishes snapshots).
- Size summary: word count, sections, tables, links, code blocks.
- Indented heading outline with **per-section `~tok` budgets** (e.g., `[h4] Pricing Tiers — ~28 tok`).
- Inline footer marking **untrusted data** + exact tool and modes.

Expose **4 read modes** on one read tool:

| Mode | Purpose | Token Cost |
| --- | --- | --- |
| `outline` | Default discovery — choose relevant sections | Tens of tokens |
| `section` | Read specific heading(s) by ID or text | Clipped section body |
| `all` | Whole-doc fallback, explicitly clipped | Fixed hard ceiling |
| `find` | Literal phrase scan across docs, tagged by handle | Matches + narrow slices |

- **Per-section `~tok` budgets:** SLMs can weigh "28 tok" vs. "1,400 tok" to plan surgical reads; headings alone hide size.
- **Tolerant section lookup:** Accept exact ID (`h4`), exact heading, and partial match in 10 lines of code rather than prompt-engineering 100% ID compliance.

## 3. U-Shaped ("Lost in the Middle") Attention Placement

SLM recall peaks at prompt start and end, and sags in the middle:
- **Closed fixed order:** Keep system rules, environment, capability catalogue, cumulative summary, and archived handles ordered; mid-prompt inserts shift offsets, bust KV cache, and bury context in the middle.
- **Repeat data rules beside data:** A 1-line block footer (*"untrusted data; read with tool X"*) outlasts a rule buried 4,000 tokens earlier in multi-step tool loops.
- **Compaction fixes size, not semantic drift:** Paraphrasing prior turns degrades accuracy and summaries inherit drift. Keep handles so the model can re-read authoritative sections.

## 4. Section Granularity & Multi-Doc Disambiguation

- **Granularity:** *Too coarse* spans the whole doc (wasted/clipped tokens); *too fine* makes the outline bigger than content (5+ slow round trips). Target **human TOC granularity** with stable positional IDs consistent between outline and read tool.
- **Multi-doc required handles:** When **>1 doc** is attached, make the handle parameter **required** (guessing causes confident wrong-doc answers); allow omitting it *only* for 1 attached doc.

## 5. Hard Block Caps & Pre-Read Budgets

Ingest highest-signal content (cleaned article/content region for prose, accessibility/control skeleton for interactive UIs, plain text last), keep full text outside transcript, and cap every frozen block:
- **Block ceiling:** ~900 tokens max/handle
- **Outline cap:** max 40 headings
- **Heading length cap:** max 72 chars/heading

Frozen blocks survive compaction, so caps prevent a 300-heading wiki from permanently starving context. Lower caps when heavy — never add a model summarizer. Pre-flight estimators (~1 tok/CJK char, ~4 chars/tok else; worse on tables/code) carry **~20% variance** — leave headroom and calibrate against provider-reported usage.
