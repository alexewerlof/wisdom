# Tool Calling & MCP Under Small Language Models

Frontier models treat descriptions as specs and schemas as contracts; SLMs treat them as hints and guess high-probability tokens. Design tools to **eliminate guessing** and make bad calls cheap to recover.

## 1. Runtime Realities Before Schema Tweaks

- **Quantization sets the ceiling:** Q8→`Q4_K_M` keeps prose while degrading JSON validity, tool-name fidelity, and arg format first; `<=Q3` leaks repetition + raw template tokens. Don't over-complicate schemas for 3-bit weights.
- **Chat template decides if tools exist:** Missing tool blocks/wrong boot templates emit prose calls or ignore tools silently. Parallel calls are rare and forced `tool_choice` widely unsupported — design for **1 tool call/step**.
- **Names pick the tool; descriptions fill args:** Familiar command grammars (`ls`, `cat`, `grep`, `toc`) sit in weights and beat bespoke multi-word names.

## 2. Schema Token Budget & Consolidation

Every tool's name, description, and JSON Schema resend every request; uncurated MCP servers dwarf prompts.

- **One tool/job with a `mode` enum:** Higher accuracy than 4 overlapping siblings at a fraction of schema tokens.
- **Split by *what it does*, not *which slice*:** Resource views go in `mode`; distinct actions, side effects, failure modes, or approval tiers get separate tools.
- **Never hide privileged side effects in auto-approved modes:** Modes opening tabs, writing files, or calling external URLs must be gated or isolated into an action tool.
- **Beware optional targets:** Optional params (`document_id`) are safe *only* with 1 candidate; require ID whenever ambiguity exists.
- **Narrow-first descriptions:** Cheapest targeted mode first, state relative cost, mark `all` as clipped expensive fallback.

## 3. Bounded Output & Truncation Contracts

Enforce a **2,000–4,000 char ceiling** + explicit truncation marker on every tool/MCP payload:
- **Never truncate silently:** Mark the cut (head + tail when conclusions sit at end) and state how to fetch a narrower slice.
- **Predictable budgets:** Hard ceilings stop 1 verbose API/MCP response from overflowing context.
- **Never LLM-summarize tool output:** Slow decode, KV-cache contention, non-deterministic loss, hides exact strings/IDs. Clip deterministically; let the model narrow its query.
- **Mid-run captures return clipped text immediately:** Frozen blocks stay immutable mid-turn, so fetching a new resource must return readable clipped text right away, not an unreadable handle.

## 4. Approval & Consent UI

- **Read-only vs. acting:** Read-only local tools run auto; state mutation, opening URLs/tabs, remote endpoints, or third-party MCP actions need explicit user approval (unless per-tool/per-server auto-approval opt-in).
- **Unmistakable consent wait:** Inline `Allow`/`Deny` buttons on the action row — never a generic spinner. Consent wait and slow decode must never look alike.
- **Denial is normal flow, not crash:** Report `"denied"` cleanly to UI and model so it offers an alternative instead of retrying.

## 5. MCP Operational Rules for Local Clients

- **Match transport to host:** Browser/sandboxed clients cannot spawn `stdio` — support HTTP/SSE; reject unsupported transports upfront in UI/config.
- **Scoped connections:** Connect, list, execute, close cleanly per turn (or explicit lifecycle outside fragile background workers).
- **Server-down = warning, not failed chat:** Warn clearly; continue with remaining tools.
- **Namespace external tools:** Prefix MCP names by server ID so remote servers cannot shadow built-ins regardless of load order.
- **MCP output is untrusted data:** Display, clip, and label as data (never system instructions), even if copied into notes/memory.
- **Structured auth headers:** Validated Key/Value pairs, never free-form blobs.
- **Browser `Origin` `403`:** Local MCP servers enforcing DNS-rebinding protection return `403` to browser `Origin`; if stripping `Origin` for a user-configured local endpoint, scope per endpoint and rebuild rules per session.
- **Fake MCP server tests:** Deterministically verify header forwarding, `403` origin rejections, payload clipping, and server-down degradation.

## 6. Recoverable Tool Errors (One Step, Not the Turn)

Tool errors are SLM prompt text — never dump stack traces. Bare "failed" triggers verbatim retries; **change the model's input**:

| Failure | Actionable Payload |
| --- | --- |
| **Schema validation** | Exact offending field + 1 valid minimal JSON arg example |
| **Unknown section / doc ID** | Error **+ list of valid IDs/headings** |
| **Empty result** | 1 line stating nothing matched + next move (list/broaden); never `""` |
| **Repeated identical call** | Replay prior results verbatim + duplicate guards ([loop-guards.md](./loop-guards.md)) |
| **User denied approval** | State user declined; ask for alternative or answer without it |
