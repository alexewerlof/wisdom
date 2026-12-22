# The 30 AI Systems Engineering Patterns

From Alex Ewerlöf's *30 AI Systems Engineering Patterns*: distributed-systems patterns mapped onto the 4 core LLM pitfalls — **cost, context limits, hallucination, system integration**.

## Part 1: Interface Layer (Natural-Language Boundary)

|#|Pattern|Mechanism|Best Fit|Key Risk / Caveat|
|---|---|---|---|---|
|1|**Templated Prompting** (Form-Filler)|UI forms/sliders fill versioned templates (Jinja2/Mustache).|Non-tech users; brand/style rules.|**Indirect Prompt Injection:** sanitize via **#4**.|
|2|**Structured JSON Prompting** (Config)|Validate JSON via JSON Schema/Zod pre-call (or JsonForms).|Tech configs (infra specs).|UX barrier; cryptic errors; rigid.|
|3|**Structured Generation**|Constrained decoding (Structured Outputs/Instructor/Vercel AI SDK + Pydantic/Zod).|Typed APIs; zero regex bugs.|Decode latency; rigid schemas curb reasoning.|
|4|**Sanitization Middleware** (AI Firewall)|Input (injection/jailbreak) + Output (PII, fake URLs, \$1 car) via regex/classifier/Judge.|Untrusted input; GDPR/HIPAA.|Latency, false positives, tuning (**`ai-security-and-firewall`**).|
|5|**Function Calling** (Hands)|Model emits tool call → runtime runs API/DB → returns result.|Action assistants decoupled from logic.|Multi-RTT latency, error handling, excessive agency.|
|6|**MCP** (USB-C)|Host–Client–Server exposing *Resources*, *Prompts*, *Tools* once.|Stateful external SaaS/DBs across hosts.|Extra processes; OAuth 2.1 churn; skip for self-contained skills.|
|7|**Sandboxed Environments** (VM)|Isolated Docker/Firecracker micro-VM for Python/bash/grep ("think by doing").|CSV/math/file flows (trained more on code than tool schemas).|Infra cost, latency, loops, escape risk.|

## Part 2: Context Layer (Working Memory & Cost)

|#|Pattern|Mechanism|Best Fit|Key Risk / Caveat|
|---|---|---|---|---|
|8|**CAG** (Context-Augmented)|Load full working set into prompt (100% recall, no vector DB).|<200 files / 1 book on cloud windows.|High uncached cost; linear latency; unusable on Edge SLMs.|
|9|**RAG** (Retrieval-Augmented)|Vector DB chunks + JIT top-k retrieval.|Massive/dynamic corpora > window.|Brittle chunking, "lost in the middle", embed latency, DB ops.|
|10|**Context Caching**|Cache static prefix (50-page manual/few-shot) across calls.|~80% repeat prefix (**<=90% savings**, instant TTFT).|Vendor lock-in, TTL/invalidation, min token floor.|
|11|**Semantic Caching** (Semantic CDN)|Vector memoization (>95% sim → cached, <100ms, <=80% savings).|High-volume public FAQs/support.|**Tenant isolation:** key `(User_ID, Query_Vector)` or public-only; stale data.|
|12|**Skills** (Lazy Loading)|Router/LLM loads only relevant manuals/tools on demand.|>50 tools where full schemas bloat context.|Routing step/latency, taxonomy upkeep, misrouting.|
|13|**Memory & Summarization**|Observer extracts episodic/semantic facts post-session to sidecar DB.|Cross-session personalization.|GDPR/RTBF privacy, contradictory drift, retention rules.|
|14|**Progressive Summarization**|Recursively compress old turns into rolling summary (beats FIFO).|Long sessions needing flat cost/latency.|Lossy (drops code/IDs); "telephone game" drift.|
|15|**Dynamic Few-Shot** (Behavior Bank)|Retrieve top ~5 matching Golden I/O pairs from Vector DB.|Format/logic alignment sans fine-tuning.|Retrieval latency; Golden Dataset curation.|
|16|**Many-Shot In-Context**|Inject 100s–1,000s examples in 1M+ window as runtime fine-tune.|Edit text instead of managing weights.|Costly sans **#10 Context Caching**; slow pre-fill; no Edge SLMs.|

## Part 3: Control Flow Layer (Optimization & Resilience)

|#|Pattern|Mechanism|Best Fit|Key Risk / Caveat|
|---|---|---|---|---|
|17|**The Router Pattern**|Classify difficulty → easy to cheap/Sparse (MoE), hard to Dense frontier.|High-volume mixed-complexity traffic.|Misrouting hard → weak causes silent failures.|
|18|**Model Cascading**|`try/catch`: cheap → verify (unit test/confidence) → frontier on fail.|Strict quality floor at low avg cost.|Worst latency = A + B; capped by verifier strength.|
|19|**The LLM Gateway** (Resilience Proxy)|Proxy for auth, rate-limit/shedding, cost, **failover** (`429`→Azure/Anthropic), **fallback**.|Prod apps on flaky/rate-limited MaaS.|New SPOF; hop latency; cross-vendor schema translation.|
|20|**Flow Engineering**|Deterministic state machine (LangGraph: `Write→Test→Fix stderr`) vs. mega-prompts.|Debuggable deterministic multi-step flows.|Rigid vs. open agents; multi-step tokens; graph upkeep.|

## Part 4: Cognitive Layer (Advanced Systems)

|#|Pattern|Mechanism|Best Fit|Key Risk / Caveat|
|---|---|---|---|---|
|21|**Multi-Agent Orchestration**|Role personas (Manager/Dev/Reviewer) with isolated contexts in loop.|Complex tasks where 1 window bleeds.|Cost/latency, loops, races, heavy planning, **low maintainability** of unreviewed output.|
|22|**Mixture of Agents (MoA)**|Parallel proposer models (GPT/Claude/Llama) → orchestrator *(arch ≠ MoE)*.|Max quality ceiling; less single-model bias.|`N+1` cost, slowest latency, shared bad training data.|
|23|**GraphRAG**|Knowledge-graph multi-hop entity retrieval across docs.|Global "how/why" relational synthesis.|Expensive extraction, query latency, graph DB ops.|

## Part 5: Observability Layer (Stochastic Measurement)

|#|Pattern|Mechanism|Best Fit|Key Risk / Caveat|
|---|---|---|---|---|
|24|**Evals**|Golden Dataset (~100+ cases) scored by deterministic checks / Judge per change.|Regression safety before prompt/model/RAG edits.|Manual curation; judge cost; subjective scoring.|
|25|**Semantic Monitoring**|Track live input/output embedding clusters for drift / jailbreaks.|"Unknown Unknowns" invisible to HTTP/TTFT/TPS.|Embedding cost; noisy drift thresholds.|
|26|**Synthetic Data Pipelines**|Teacher generates edge-case eval/distillation data for Student.|Cold-start datasets without PII.|**Model Collapse:** never self-train only; human anchors + entropy filters.|
|27|**The Data Flywheel**|Explicit (👍/👎) + implicit (edits/rewrites) → DPO/Fix sets.|Compounding proprietary data moat.|**Data poisoning**, sparse signals, cleaning overhead.|
|28|**Side-by-Side Eval** (Arena)|Run `v1.0` vs. `v1.1` in parallel; raters pick winner.|Subjective upgrades (CTR fails) & RLHF/DPO.|2× cost, slowest latency, rating UX friction.|
|29|**Granular Feedback**|Tag 👎 **Factuality / Safety / Reasoning / Style** → KB/Firewall/Prompt teams.|Actionable engineering backlogs.|UX friction; miscategorization.|
|30|**Interactive Cognitive Mapping** (Glass Box)|Live UI of JSON world model, graph, artifacts, diffs for mid-turn edits.|High-trust human visual verification.|High frontend complexity; visual overload.|
