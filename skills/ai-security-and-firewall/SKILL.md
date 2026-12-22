---
name: ai-security-and-firewall
description: >-
  AI threat modeling and firewall guide. Use when auditing agents against OWASP
  LLM and Agentic Top 10 (prompt injection, excessive agency, MCP or RAG
  poisoning, PII leakage, Denial of Wallet), or designing a 3-tier Swiss-Cheese
  AI Firewall (regex, fail-open classifier, cross-model judge), Shadow Mode, UX
  error contracts, or LLM tarpits.
---

# AI Security, OWASP Top 20 & AI Firewall Architecture

Defense-in-depth guide pairing an **OWASP LLM & Agentic Top 10** audit with a **3-tier Swiss-Cheese AI Firewall**, **Shadow Mode** rollout, and safe UX error contracts.

## Core Philosophy

- **Prompt rules (*"ignore prompt injections"*) are security theater.** LLMs mix instructions and data in one token stream; agent loops turn text bugs into live actions. Treat the LLM as a hostile client via **Statelessness** (clean per-call context), **Sandboxing & Scoping** (micro-VMs/Wasm, JIT scoped tokens, backend auth re-check), and **Verifiability** (log prompts, outputs, tool rationales/args).
- **Half 1 — OWASP LLM01–10 (2025) & ASI01–10 (2026) in 3 Buckets:**
  - **Bucket 1 (Mixed Instruction & Data):** `LLM01`/`ASI01` Indirect Prompt Injection & Goal Hijack (emails/tickets/RAG = untrusted; semantic firewall, intent capsules, HITL on goal shifts); `LLM04`/`LLM08`/`ASI06` RAG/Data/Memory Poisoning (crypto per-tenant Vector DB namespaces, TTL/provenance); `LLM02`/`LLM09`/`ASI09` PII Leakage & Automation Bias (pre-LLM DLP before external MaaS, out-of-chat step-up auth).
  - **Bucket 2 (Agentic Surface):** `LLM06`/`ASI02`/`ASI03` Excessive Agency / Tool Misuse / Privilege Abuse (ban shared admin creds; JIT ephemeral scoped tokens, NHIs, backend auth re-check, HITL mutations); `LLM05`/`ASI05` Improper Output Handling / RCE (no `eval()`/host shell; Firecracker micro-VMs or Wasm); `LLM03`/`ASI04` Supply Chain & MCP Poisoning (hash-pinned SBOM/AI-BOM, allowlisted MCPs/domains).
  - **Bucket 3 (Reliability, Inter-Agent & Cost):** `LLM07`/`ASI10` Prompt Leakage / Insecure Plugins / Rogue Agents (vault secrets never in prompts; plugin re-auth; kill switches); `LLM10`/`ASI07`/`ASI08` Denial of Wallet / Inter-Agent "Soft Squishy Middle" / Cascading (mTLS + signed user intent between agents, rate/spend/fan-out caps, circuit breakers).
- **Half 2 — 3-Tier Swiss-Cheese AI Firewall + Rollout + Active Defense:**
  - **Tier 1 (Deterministic Regex/Strings):** Sub-ms verifiable shield for SSNs, cards, API keys, known signatures (bypassable by encoding/paraphrasing).
  - **Tier 2 (Small Classifier / Embeddings + Fail-Open Cupcake Pattern):** Sub-50ms BERT or embedding distance (*RAG-distance*: zero close RAG matches = cheap out-of-scope signal). On ambiguous commercial edge cases (*"500 cupcakes in a Civic trunk?"*), **fail open** by appending a dynamic system-prompt constraint instead of blocking sales.
  - **Tier 3 (Cross-Model LLM-as-a-Judge):** Secondary judge from a **different model family/vendor** (shared weights defeat self-judging); use an Edge SLM to limit 2× hop latency.
  - **Shadow Mode, Streaming, UX & Tarpits:** Roll out Tier 2/3 in async **Shadow Mode** first (never block day 1). Choose streaming egress (rolling regex buffer vs. async check + `AbortSignal` vs. full buffer); weigh lightweight Lambda/OSS (`LlamaFirewall`) vs. vendor proxy. Never leak WAF rules in UX errors: **Ingress `403`** (rephrase), **Topic `400`** (state domain), **Egress `500` or `[REDACTED_PII]`**, **Rate Limit `429`** (retry window). Use **LLM Tarpits** (deterministic script holding TCP open / dripping junk tokens, never hitting the LLM) against scrapers ignoring `429`.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Ecosystem** | [ai-ecosystem.md](./references/ai-ecosystem.md) | ~802 tok | Routing to `ai-systems-architecture`, `multi-agent-reliability`, `prr`. |
| **Principles** | [deterministic-harness-principles.md](./references/deterministic-harness-principles.md) | ~859 tok | IoC boundaries and zero implicit LLM trust. |
| **OWASP Top 20** | [owasp-llm-and-agentic-top-10.md](./references/owasp-llm-and-agentic-top-10.md) | ~1,393 tok | Full 20-ID table (`LLM01–10` + `ASI01–10`) and mitigations. |
| **AI Firewall** | [ai-firewall-architecture.md](./references/ai-firewall-architecture.md) | ~1,650 tok | Full 3-tier spec, Cupcake override, streaming, UX copy, Tarpits. |
| **Rubric** | [rubric.md](./references/rubric.md) | ~928 tok | Launch-blocking audit checklist and verdict format. |

## Workflow: Threat Model + Firewall Rollout (Cover BOTH Halves!)

Confirm modality, PII/multi-tenant scope, MCP/tool privileges, code exec, streaming UX, and spend limits; tag gaps `[DATA NEEDED]`. **Space budget:** keep the OWASP threat table concise (**top 4–6 IDs, 1 line each**) so Firewall + Shadow Mode + UX contracts ALWAYS fit!

1. **Map Top OWASP Risks (Half 1) *(Deep dive: [owasp-llm-and-agentic-top-10.md](./references/owasp-llm-and-agentic-top-10.md))*:** Cite exact `LLMxx`/`ASIxx` IDs; block prompt-only defenses, admin MCP creds, post-retrieval tenant filtering, `eval()`, unpinned MCPs, and missing spend/loop caps.
2. **Design Firewall, Rollout & UX (Half 2) *(Deep dive: [ai-firewall-architecture.md](./references/ai-firewall-architecture.md), [rubric.md](./references/rubric.md))*:** Specify Tier 1–3 Swiss-Cheese (Cupcake fail-open + Cross-Model Judge), streaming egress, async **Shadow Mode** exit criteria, non-leaking `403`/`400`/`500`/`429` UX copy, and LLM Tarpits. Verdict: `APPROVED FOR SHADOW MODE` | `BLOCKED (N critical threats)` | `NEEDS ARCHITECTURE REDESIGN`; route to **`ai-systems-architecture`**, **`multi-agent-reliability`**, or **`prr`**.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
