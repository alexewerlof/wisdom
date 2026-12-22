# Model Classes, Context Specialization & Edge/Browser AI Topology

## 1. Base vs. Instruct vs. Thinking (`lib` vs. `app` vs. `operator`)

|Type|Metaphor|Under the Hood|When to Use (**90 / 5 / 5 Rule**)|
|---|---|---|---|
|**Base** (`Llama-3-8b`)|**Raw lib (`libc`)** — patterns, no `main()`.|Pre-trained next-token predictor; *"Capital of France?"* may autocomplete more quiz questions.|**~5%:** Code autocomplete, raw few-shot, **fine-tuning novel formats** (COBOL, custom DSLs) where assistant alignment hurts.|
|**Instruct / Chat** (`-Instruct`, `-it`, `-Chat`)|**Compiled App** — executes tasks.|Base + role markers (`<\|im_start\|>system/user/assistant`): (1) **SFT** ("unit testing" via loss) → follows prompts; (2) **RLHF** ("UAT") → human preference *(adds **sycophancy**)*.|**~90% (Default):** Assistants, extraction, RAG, tool/MCP/Skill calling — fast, cheap, *lagom*.|
|**Thinking** (`o1`, `DeepSeek-R1`)|**App + Operator** — plans step-by-step.|Large-Scale RL (final reward), CoT (`<think>`), **PRMs** grading steps. Simulates reasoning in context; no true abstract thought.|**~5%:** Vague complex specs, math, strict constraints, hard arch/coding — when latency & reasoning-token bill fit.|

## 2. Specialization: CAG vs. RAG vs. GraphRAG vs. SKILL vs. MCP vs. RLM

**CAG/RAG/GraphRAG/RLM** expand *knowledge/context*; **SKILL/MCP** expand *capabilities/tools*.

|Pattern|Analogy|Mechanism|Use When|Avoid When|
|---|---|---|---|---|
|**CAG**|Static Working Set|Load full corpus + **Context Caching**. *Best retrieval is no retrieval.*|<200 files / 1 manual in 128K–2M cloud window; **100% recall**, no vector DB.|Corpus > window, uncached cost, or **Edge/Browser SLMs** (4K–9K).|
|**RAG**|**JIT DI**|Offline: Ingest→Chunk→Embed→Vector DB (`pgvector`,`sqlite-vector`,Pinecone). Online: embed query (same model!) → cosine → top chunks.|Large, slowly changing corpora > window. *(Alt: **PageIndex** ToC nav, no embeddings.)*|Real-time transactions, procedural logic, global multi-hop.|
|**GraphRAG**|Graph Traversal|Extract entities/relations; traverse hops (`Copper→Supplier A→Battery→Product`).|Global "how/why" cross-doc links vector search misses.|Fast-changing simple FAQs (extraction cost, latency, graph DB ops).|
|**SKILL**|**DLLs**|`{name,description}` index in system prompt; lazy-load manual + **deterministic scripts** (Python/Node); test with golden routing evals.|>50 tools (**LLMs degrade >~50 tools**), procedural flows, deterministic math/formatting. **Prefer over self-contained MCPs.**|Ultra-low-latency sync APIs, trivial Q&A, weak routers.|
|**MCP**|**POSIX / Gateway** ("USB-C")|Client–Server JSON-RPC (*Prompts*, *Tools*, *Resources*, OAuth 2.1) for SaaS/DBs/Chrome DevTools MCP/WebMCP.|Multi-host **stateful external systems** needing standard auth/reuse. *(Also weigh direct **CLI** in sandboxes.)*|Self-contained prompt+script utilities (use **SKILL** to avoid server/context bloat).|
|**RLM**|**FFI + MapReduce + REPL**|Stage dataset on disk in Firecracker/Docker REPL; LLM writes code to peek/slice, **recursively spawns copies** in parallel, aggregates up.|Massive offline global reasoning (monorepo refactors, 10k-page legal dumps).|Sync chat, simple summaries, strict cost/latency caps (runaway recursion).|

## 3. Cloud vs. Edge / On-Device / Local Browser AI

Choose **Cloud** (MaaS + LLM Gateway), **Edge** (On-Device/On-Prem), or **Hybrid** (Edge = privacy/fast filter/classify; Cloud = complex synthesis).

|Edge Web Option|Examples|Pros|Cons & Reality|
|---|---|---|---|
|**1. Local Server**|`Ollama`, `LM Studio`, `Jan`, `llamafile`|1 shared download; OpenAI API; model choice.|Install friction: native daemon + hardware.|
|**2. In-Browser**|`WebLLM`, `WebNN`, `ONNX Runtime Web` + Service Workers|Zero install; local GPU/CPU/NPU; responsive UI.|**Bandwidth/disk bloat:** every site downloads multi-GB weights.|
|**3. Prompt API**|`window.LanguageModel` (Chrome Gemini Nano, Edge Phi-4-mini)|Single browser-managed cache/GPU; `for await` + `AbortController`; zero egress/tracking/bill.|Experimental (extensions first, no Firefox/Safari); vendor-locked SLM; **4K–9K ctx** (Chrome ~9K, Edge ~4K on 12GB VRAM); floor: Chrome 4GB RAM/22GB disk, Edge 5.5GB VRAM/20GB disk/no Linux; CPU ~1 tok/s.|

### Prompt API Quirks & Handoffs
- **Stateful & immutable:** Append-only history isn't readable (keep UI array); system prompt/`temperature`/`topK` immutable mid-session — `session.clone()` resets history keeping config, or create new session to change params.
- **Cold GPU & broken downloads:** GC unloads ~3GB VRAM SLM after ~1 min idle (cold stalls); interrupted downloads wedge state (`chrome://on-device-internals/`) — never delete model files manually.
- **Handoffs:** 3B–12B KV-cache prefix stability, outline/BM25 retrieval, loop guards, latency UX → **`slm-harness`**; server probing (`llama.cpp`, LM Studio, Unsloth Studio, Ollama, vLLM, Jan), GGUF templates, quant diagnostics → **`local-runtimes`**.
