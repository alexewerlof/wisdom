# Quality & Threat Rubric (AI Security & Firewall)

Run this audit on any LLM application, autonomous agent, MCP integration, or AI gateway design before approving a `tdd` or `prr`.

---

## Blockers (Must Fix Before Production)

1. **Broad/static credentials or missing least privilege on agent tools (`LLM06`/`ASI02`/`ASI03`)?**
   - *Fail if:* An agent executes with shared admin API keys, write-capable IAM roles for read-only tasks, or plugins that skip backend user-session authorization because "the chat UI checked it." Require JIT ephemeral task-scoped tokens and independent backend auth validation.
2. **Unsandboxed code execution or raw `eval()` on model output (`LLM05`/`ASI05`)?**
   - *Fail if:* LLM-generated Python/JS/shell runs on the host machine or shared container instead of an ephemeral, network-isolated micro-VM (Firecracker) or restricted Wasm sandbox.
3. **Unsegregated multi-tenant RAG/memory or raw PII sent to 3rd-party MaaS (`LLM02`/`LLM04`/`LLM08`/`ASI06`)?**
   - *Fail if:* Tenant isolation relies only on post-retrieval app filtering rather than cryptographic per-tenant namespaces, RAG chunks are treated as trusted instructions, or PII/secrets are sent to external LLM APIs without pre-LLM DLP/masking.
4. **No hard cost ceilings, rate limits, or loop circuit breakers (`LLM10`/`ASI08`)?**
   - *Fail if:* Public endpoints or autonomous agent loops lack per-user/org rate limits, hard token/spend caps, fan-out limits, and emergency kill switches against Denial of Wallet or cascading loops.
5. **Blind trust between internal agents ("soft squishy middle", `ASI07`)?**
   - *Fail if:* Multi-agent internal buses skip mTLS or allow Agent B to execute privileged actions on Agent A's word without re-validating cryptographically signed original user intent.
6. **Blocking AI Firewall deployed without Shadow Mode?**
   - *Fail if:* Non-deterministic classifier or Judge-LLM filters are pushed straight to blocking mode in production without asynchronous Shadow Mode false-positive tuning.
7. **Secrets stored in system prompts (`LLM07`) or unpinned external MCPs (`LLM03`/`ASI04`)?**
   - *Fail if:* Credentials or proprietary auth rules live inside prompts, or external MCP servers/tools are loaded without allowlisting, signed manifests, and hash-pinned SBOM/AI-BOMs.

---

## Warnings (Execution & UX Risks)

1. **Single-model self-judging:** Flag LLM-as-a-Judge firewalls that use the *same* model family as the primary LLM (shared alignment weaknesses defeat Swiss-Cheese defense).
2. **Rigid classifier killing valid edge-case revenue ("Cupcake Problem"):** Check whether ambiguous out-of-domain queries should fail open with a dynamic system-prompt constraint instead of hard-blocking (`400`).
3. **Leaking WAF rules or unaddressed streaming egress latency:** Verify `403`/`400`/`500`/`429` messages do not reveal internal trigger words, and confirm streaming UX trade-offs (rolling regex buffer + `AbortSignal` vs. full buffering).
4. **Missing full verifiability logging:** Confirm exact prompts, responses, tool rationales, and parameters are logged (with PII redaction) for incident forensics.

---

## Audit Output Format

1. **Security Verdict:** `APPROVED FOR SHADOW MODE` | `BLOCKED (N critical threats)` | `NEEDS ARCHITECTURE REDESIGN`
2. **OWASP Top 20 Blockers:** Exact `LLMxx`/`ASIxx` IDs violated, exploit scenario, and concrete architectural fix.
3. **AI Firewall & UX Spec:** Recommended Swiss-Cheese tiering, streaming egress choice, error contract, and Shadow Mode exit criteria.
4. **Companion Handoffs:** Route to `ai-systems-architecture` (sandboxes/IoC), `multi-agent-reliability` (Watchdogs/circuit breakers), or `prr` (production launch checklist).
