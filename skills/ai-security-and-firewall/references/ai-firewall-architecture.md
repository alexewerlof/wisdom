# AI Firewall Architecture, UX Contracts & Active Defense

> *"An AI Firewall is a reverse proxy with deep packet inspection tailored for AI. To maintain latency budgets, layer fast, cheap checks before expensive, slow ones — Swiss-Cheese defense-in-depth."* — Alex Ewerlöf

---

## 1. Three Core Problems an AI Firewall Solves

Sitting as the mandatory choke point between your application backend and upstream inference providers, an AI Firewall defends against:
1. **Ingress (Prompt Injection / Jailbreaks):** Blocking attempts to hijack system prompts (e.g., selling a \$76k Chevy for \$1 or harvesting free LLM completions from a support bot).
2. **Egress (Data Leakage & Liability):** Stopping PII, API keys, IP, toxic text, or legally binding hallucinated discounts (Air Canada) before reaching the user.
3. **Denial of Wallet:** Rate-limiting and budget-capping queries so bot abuse or runaway loops cannot destroy product ROI.

---

## 2. The 3-Tier "Swiss Cheese" Stack

Never invoke a frontier LLM to inspect every request — latency and double billing will wreck the UX and budget. Cascade through three tiers:

| Tier | Mechanism | Latency & Cost | Strengths | Weaknesses & Pro-Tips |
| --- | --- | --- | --- | --- |
| **Tier 1: Deterministic Layers** | Regex & string matching (SSNs, credit cards, API key patterns, known jailbreak phrases). | Sub-ms, near-zero cost, 100% verifiable. | Fast first-line shield for structured secrets and obvious signatures. | Easily bypassed via Base64, Pig Latin, Unicode tricks, or paraphrasing. |
| **Tier 2: Small Classifier / Embeddings** | Tiny specialized ML model (fine-tuned BERT) or embedding-distance check against "safe" topic clusters. | **Sub-50ms**, very cheap. | Great for topic routing, domain boundaries, and bulk filtering. | False positives on edge cases. **Pro-Tip (RAG-Distance Trick):** If your bot answers via RAG (e.g., FAQ), *zero similar RAG chunks* is a cheap, high-signal out-of-scope indicator. |
| **Tier 3: Cross-Model LLM-as-a-Judge** | Secondary LLM (Model B) inspecting Model A's input/output. | High latency (2× round-trips) + extra cost + extra SPOF (mitigate with small Edge SLM). | Catches nuanced semantic attacks, policy violations, and indirect injections. | **Must use a different model family** than the primary LLM (e.g., Claude or local Llama judging OpenAI) — distinct alignment weights prevent one exploit from bypassing both. |

### Solving "The Cupcake Problem" (Fail-Open Dynamic Override)
Suppose your car dealership bot receives: *"Can I fit 500 cupcakes in the trunk of this Civic?"*
- A rigid Tier-2 classifier sees `"cupcakes"` (a classic off-topic red-team test) and hard-blocks the query — **costing you a real car sale**.
- **Fail-Open Pattern:** Instead of hard-blocking ambiguous edge cases, Tier 2 flags the request as `edge_case` and **dynamically appends a strict system-prompt constraint** before forwarding to the primary LLM:
  > *"The user is asking an out-of-domain question. Answer ONLY if it relates to the physical dimensions or features of the car; otherwise decline politely."*

---

## 3. UX & HTTP Error Contracts (Security Without Leaking WAF Rules)

When the firewall intervenes, never reveal which exact keyword/rule fired (that helps attackers probe boundaries), and never dump a blank broken screen on legitimate users:

| Trigger | HTTP Status | User-Facing Copy Pattern | Why It Works |
| --- | --- | --- | --- |
| **Ingress Block** (Prompt injection / jailbreak) | `403 Forbidden` | *"This request was flagged by our security filters. Please rephrase your query and try again."* | Hides exact trigger rule while giving legitimate users with weird formatting a recovery path. |
| **Topic Block** (Strict out-of-domain) | `400 Bad Request` | *"I am a specialized assistant for [Company], trained only to help with [Domain]. I cannot answer questions about [Detected Topic]. How can I help with [Domain] today?"* | Sets clear boundaries, explains the classifier miss transparently, and steers back to business intent. |
| **Egress Block / Redaction** (PII / secrets / policy leak) | `500 Internal Server Error` *(full block)* or `200` with `[REDACTED_PII]` | Full: *"The generated response was blocked because it violated our data privacy policies. Please try a more generalized question."*<br>Partial: *"Your account manager's ID is `[REDACTED_PII]`..."* | Prevents data leaks without breaking client UI components; regex redaction is cheap for structured PII. |
| **Rate Limit** (Denial of Wallet) | `429 Too Many Requests` | *"You have exceeded the maximum number of AI requests allowed per minute. Please wait 60 seconds before trying again."* | Standard SRE contract: clear penalty window and escalation path. |

---

## 4. Production Rollout, Streaming Egress & Deployment Topology

Treat an AI Firewall with the same operational discipline as a traditional Web Application Firewall (WAF):
1. **Mandatory Shadow Mode Rollout:** Never deploy blocking rules on day one. Run Tier 2/3 classifiers **asynchronously** in the background, log verdicts, and tune false-positive rates before blocking live traffic.
2. **Streaming Egress Latency Trade-Off:** Inspecting full LLM responses before delivery kills token streaming UX. Choose deliberately:
   - *Rolling regex buffer:* Inspect small token windows on the fly for structured secrets/PII.
   - *Async check + UI `AbortSignal`:* Stream tokens for low-latency UX, inspect asynchronously, and send an abort signal to wipe already-rendered content if a late violation fires.
   - *Strict full buffering:* Required only when legal/compliance liability outweighs latency (e.g., regulated finance/healthcare).
3. **Build vs. Buy Topology:** Don't reflexively pay enterprise WAF/AI-gateway vendor margins if your risk vector only requires a lightweight **serverless Lambda/Edge proxy** or open-source engine (e.g., Meta's **`LlamaFirewall`**).

---

## 5. Active Defense: LLM Tarpits Against Token-Farming Scrapers

Automated scrapers (e.g., bots abusing public support chatbots for "free LLM tokens") often ignore polite `HTTP 429` responses and rotate IPs.
- **How an LLM Tarpit works:** Once a scraper is flagged, **do not route to an LLM** and do not drop the socket. A tiny deterministic script accepts the request and holds the TCP connection open indefinitely (zero-byte window or dripping 1 garbage token every few seconds).
- **Effect:** Costs you pennies to hold thousands of idle connections while exhausting the scraper's connection pool, worker threads, and timeout bill — silently halting their scraping pipeline.
