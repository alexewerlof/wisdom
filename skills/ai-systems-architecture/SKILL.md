---
name: ai-systems-architecture
description: >-
  Production AI systems architecture guide. Use when choosing Base, Instruct, or
  Thinking models, deciding between CAG, RAG, GraphRAG, SKILL, MCP, and RLM,
  comparing Cloud vs. Edge/Local Browser AI (Prompt API, WebLLM), applying the
  30 AI Systems Engineering Patterns, or enforcing Inversion of Control (IoC) in
  deterministic code.
---

# AI Systems Architecture: Models, Context, Topologies & 30 Patterns

Systems-engineering blueprint for turning stochastic LLMs into reliable, cost-effective production software via deterministic harnesses, explicit context topologies, and gateway resilience.

## Core Philosophy

- ***Can* vs. *should* first:** Skip LLMs whenever SQL, regex, standard code, or a small classifier solves the task faster, cheaper, and deterministically.
- **Inversion of Control (IoC) — logic in code, never prompts:** Deterministic code owns workflow state, business/policy caps (e.g., refund limits), auth, SQL/DB writes, JSON schema enforcement (**Structured Generation** via Zod/Pydantic — never regex-parse raw text), retries, and persistence. Scope the LLM strictly to natural-language HCI and bounded generation.
- **90 / 5 / 5 Model Rule:** **~90% Instruct** (default fast/cheap "app" + tools: extraction, RAG, routing), **~5% Thinking** (async "operator": math, vague specs, strict constraints — pay reasoning latency knowingly), **~5% Base fine-tuning** ("lib": novel DSLs). Cut costs via **Router** (Sparse/MoE for easy, Dense for hard) or **Model Cascading** (`try/catch`: cheap → deterministic check → frontier retry).
- **Context & Capability Topology (*best retrieval is no retrieval*):**
  - **CAG + Context Caching:** Static <200 files / single manual on Cloud windows → 100% recall, zero vector DB, ≤90% prefix savings.
  - **RAG:** Large/changing corpora > window (plan chunking, same embedder, retrieval evals).
  - **GraphRAG:** Multi-hop cross-doc "how/why" queries (skip for simple FAQs).
  - **SKILL:** Lazy-loaded manuals + deterministic scripts (beats **>50 tool ceiling**; prefer over self-contained MCPs).
  - **MCP:** OAuth 2.1 gateway to stateful external SaaS/DBs across hosts.
  - **RLM:** Offline/async MapReduce + Firecracker/Docker REPL — **never sync chat**.
- **Strong Emergence & LLM Gateway Resilience:** Classify **Resultant**, **Weak**, and **Strong Emergence**; contain strong emergence via IoC, Firecracker/Wasm sandboxes, tenant-scoped **Semantic Caching** `(User_ID, Query_Vector)`, and an **LLM Gateway** (auth, rate limits, spend caps, provider failover/fallback).
- **Cloud vs. Edge / Browser AI:** Local API (`Ollama`/`LM Studio`/`llama.cpp`), **WebLLM/ONNX** (multi-GB per-site download), or **Prompt API** (`window.LanguageModel`: zero egress/bill, vendor-locked SLM, **4K–9K token context**, 4–6GB footprint, VRAM floors, no Linux on Edge, cold GPU unload). Never dump CAG prompts onto Edge SLMs.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **AI Ecosystem** | [ai-ecosystem.md](./references/ai-ecosystem.md) | ~802 tok | Handoffs across Pillar 6 skills and `tdd`. |
| **Harness Principles** | [deterministic-harness-principles.md](./references/deterministic-harness-principles.md) | ~859 tok | IoC boundaries, anti-anthropomorphism, *can* vs. *should*. |
| **Models & Topology** | [model-and-context-topology.md](./references/model-and-context-topology.md) | ~1,238 tok | Base/Instruct/Thinking, CAG/RAG/GraphRAG/SKILL/MCP/RLM, Prompt API. |
| **30 AI Patterns** | [thirty-ai-patterns.md](./references/thirty-ai-patterns.md) | ~1,669 tok | Full 5-layer pattern catalog (*Interface→Observability*). |
| **Emergence & IoC** | [emergent-properties-and-ioc.md](./references/emergent-properties-and-ioc.md) | ~1,364 tok | Emergence classes, 5 traits/nuances, IoC vs. vibe flows. |
| **Quality Rubric** | [rubric.md](./references/rubric.md) | ~948 tok | Pre-build audit blockers and verdict format. |

## Workflow: Architecting & Auditing an AI System

Confirm task complexity, corpus size/freshness, latency SLO, privacy, and unit cost; tag unknowns `[DATA NEEDED]`.

1. **Select Model, Context & Runtime *(Deep dive: [model-and-context-topology.md](./references/model-and-context-topology.md))*:** Apply 90/5/5 + Router/Cascading, pick the simplest context/tool mechanism (CAG/RAG/GraphRAG/SKILL/MCP/RLM), and choose Cloud (+ **LLM Gateway**) vs. Edge/Browser (4K–9K limits; hand off 3B–12B harnesses to **`slm-harness`** and server probing to **`local-runtimes`**).
2. **Assemble 5-Layer Harness *(Deep dive: [thirty-ai-patterns.md](./references/thirty-ai-patterns.md), [emergent-properties-and-ioc.md](./references/emergent-properties-and-ioc.md))*:** Interface (1–7: Templated/JSON prompts, Structured Generation, Sanitization, Function Calling/MCP, Sandboxed VMs) → Context (8–16: Context/Semantic Caching, Progressive Summarization, Dynamic Few-Shot) → Control Flow (17–20: **Flow Engineering** state machines, Routers, Cascading, **LLM Gateway**) → Cognitive/Observability (21–30: Evals, Semantic Monitoring → **`multi-agent-reliability`**, **`ai-security-and-firewall`**, **`tdd`**).
3. **Audit *(Deep dive: [rubric.md](./references/rubric.md))*:** Block prompt-trapped policies/SQL, unjustified RAG/MCP/RLM, missing schemas/sandboxes/tenant-cache keys, or Edge context overruns. Verdict: `SOUND DETERMINISTIC HARNESS` | `BLOCKED (N design flaws)` | `OVERENGINEERED (SIMPLIFY)`.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
