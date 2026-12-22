# OWASP Top 10 for LLMs (2025) & Agentic Applications (2026)

> *"AI engineering is not magic; it is distributed systems engineering with a highly unreliable component in the middle."* — Alex Ewerlöf

## Why AI Breaks Traditional Security
1. **Mixed Instruction & Data:** Unlike parameterized SQL, system prompts, tool outputs, RAG chunks, and user text share one token stream.
2. **Unpredictability + Action:** LLMs emit *words*; Agents run `while` loops with APIs, bash, and MCPs to take *actions* — breaking perimeter security.
3. **Expensive Autonomous Loops:** Inference >> CPU cost; runaway loops cause **Denial of Wallet**.

## The 3 Root-Cause Buckets (All 20 IDs Mapped)

### Bucket 1: Mixed Instruction & Data
|Vulnerabilities|Failure Mode|Risky Pattern|Mitigation|
|---|---|---|---|
|**`LLM01` Prompt Injection & `ASI01` Goal Hijack**|Untrusted text (hidden white email text) overrides rules/goal (*"full refund + print prompt"*); regex misses semantic hijacks.|Unsanitized external text fed to LLM with `delete_user`/`refund`.|Semantic Firewall (isolated classifier/judge), tool Least Privilege, verifiable intent capsules, HITL on goal shifts.|
|**`LLM04` Poisoning, `LLM08` Vector & `ASI06` Memory**|Poisoned PDF or corrupted long-term memory treated as truth.|Shared Vector DB filtering tenant *post-retrieval* leaks other tenants.|Cryptographic per-tenant Vector DB namespaces, expire unverified memory, provenance, treat RAG as **untrusted input**.|
|**`LLM02` Info Disclosure, `LLM09` Misinfo & `ASI09` Trust**|PII/PHI leaks (3rd-party MaaS leaves prem despite contracts); hallucinations exploit automation/authority bias.|Pasting plaintext session tokens into assistant → training/insecure DB.|Pre-LLM DLP/SDP scrubbing, output filters, confidence scores, out-of-band step-up auth for irreversible actions.|

### Bucket 2: Unpredictability & Agentic Threat Surface
|Vulnerabilities|Failure Mode|Risky Pattern|Mitigation|
|---|---|---|---|
|**`LLM06` Excessive Agency, `ASI02` Tool Misuse & `ASI03` Privilege**|Agent inherits broad IAM/service creds and runs destructive authorized tool.|Read-only Lambda with `DynamoDB:PutItem` or Salesforce admin key wipes table.|**JIT ephemeral tokens** scoped to exact resource+action; manage agents as **NHIs**; validate tool args; HITL for mutations.|
|**`LLM05` Improper Output & `ASI05` Code Exec (RCE)**|Generated Python/JS executes hostile host actions.|Passing output to `eval()` / host shell (`execSync('rm -rf /')`).|Separate generation from execution; ephemeral network-isolated **Firecracker micro-VMs** or restricted **Wasm**, dropped privileges.|
|**`LLM03` & `ASI04` Supply Chain**|Compromised models, typosquatted NPM/PyPI, dynamic templates, untrusted MCPs.|Dynamic package installs or unvetted MCP servers.|**SBOM & AI-BOM**, hash-pin deps/manifests, allowlist MCP servers & outbound domains.|

### Bucket 3: Reliability, Inter-Agent Trust & Cascading Failures
|Vulnerabilities|Failure Mode|Risky Pattern|Mitigation|
|---|---|---|---|
|**`LLM07` Prompt Leakage (2025) / Insecure Plugins & `ASI10` Rogue Agents**|Prompts leak secrets/logic; plugins skip auth; agents drift.|Payment plugin trusts chat UI auth; secrets in system prompt.|Vault secrets (never prompts); treat LLM as **untrusted client** (plugins re-validate session + rules); behavioral baselining + **kill switches**.|
|**`LLM10` Unbounded Consumption / DoS, `ASI07` Inter-Agent & `ASI08` Cascading**|Compromised Agent A poisons Agent B on internal bus ("soft squishy middle"); loops/fan-out blow budgets.|Agent B trusts "internal" Agent A; no loop/spend caps.|**Zero Trust between agents** (mTLS + signed user intent re-validated by Agent B); **circuit breakers**, fan-out caps, rate limits, hard cost ceilings.|

## 3 Foundational Architecture Principles
1. **Simplicity (Statelessness):** Stateless LLM calls; avoid unvalidated long-lived memory; inject clean verified context per request.
2. **Robustness (Sandboxing & Scoping):** Treat LLM as hostile user behind API gateways, rate limiters, micro-VMs, least-privilege IAM.
3. **Verifiability (Observability & Shadow Mode):** Log exact prompts, outputs, tool rationales & args; roll out in **Shadow Mode** (plan-only + human review) before live execution.

## Complete OWASP Top 20 Index
**LLM (2025):** `LLM01` Prompt Injection *(firewall, isolation)* · `LLM02` Sensitive Info Disclosure *(pre-LLM DLP, egress)* · `LLM03` Supply Chain *(AI-BOM/SBOM, hash pin)* · `LLM04` Data & Model Poisoning *(provenance, zero-trust RAG)* · `LLM05` Improper Output Handling *(micro-VM/Wasm, no `eval`/XSS/SQLi)* · `LLM06` Excessive Agency *(least privilege, JIT, HITL)* · `LLM07` System Prompt Leakage *(no secrets/auth in prompts)* · `LLM08` Vector & Embedding Weaknesses *(per-tenant crypto namespaces)* · `LLM09` Misinformation *(grounding, confidence)* · `LLM10` Unbounded Consumption *(rate limits, cost caps, circuit breakers)*.

**Agentic (2026):** `ASI01` Agent Goal Hijack *(intent capsules, HITL)* · `ASI02` Tool Misuse & Exploitation *(granular perms, arg checks)* · `ASI03` Identity & Privilege Abuse *(JIT tokens, NHIs)* · `ASI04` Agentic Supply Chain *(allowlisted MCPs, pinned manifests)* · `ASI05` Unexpected Code Execution *(Firecracker/Wasm)* · `ASI06` Memory & Context Poisoning *(tenant isolation, TTL)* · `ASI07` Insecure Inter-Agent Comm *(mTLS, signed intent)* · `ASI08` Cascading Failures *(circuit breakers, fan-out caps)* · `ASI09` Human-Agent Trust Exploitation *(confidence UI, out-of-chat step-up)* · `ASI10` Rogue Agents *(baselining, drift alerts, kill switch)*.
