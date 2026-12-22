# Capability Reads, Adapter Architecture & Wire Dialects

Client architecture so UI controls, settings, and HTTP bodies agree on verified local-runtime facts — without leaking keys, booting models, or console spam.

## 1. Pure Parser vs. Effectful Reader Split
- **Pure parsers (no fetch/store):** Raw JSON → typed capability record or `null` (never fabricated defaults). Cannot leak keys; unit-tested on captured live fixtures.
- **Effectful reader (I/O + persistence):** Owns reachability gate, auth headers, timeouts, in-flight dedup, bounded concurrency, store writes. Keep out of restricted/background contexts lacking permission prompts.

## 2. Canonical Record, 5 Discovery Strategies & Precedence
```ts
interface ModelReasoning {
  style: 'enable_thinking' | 'reasoning_effort' | 'enable_thinking_effort'
  options: string[]  // exact server verbs & order
  default?: string   // server policy default, never template-inferred
  alwaysOn?: boolean
}
```
- **5 ordered discovery strategies (never invent a 6th):** (1) per-façade probe, (2) static registry, (3) `~` ID estimate (read-only info only — **never** a live control), (4) send-and-parse error repair, (5) **user override** (wins over all).
- **3-tier precedence:** `user override → server capability record → unknown (null)` (no control + manual override).
- **Store beside `/v1/models` metadata:** List refreshes replace rows wholesale; erase lazy records only on explicit `named-none` for *that* model or **Base URL change**.
- **Active draft config:** Probe active unsaved form fields (Base URL, key, model IDs); persist only when draft matches saved provider.

## 3. Façade-Before-Engine Detection Order
Use **one ordered adapter registry** (`probe` URLs, `claims` validator, per-model URL builder + parser, optional artifact reader, `limits`: `wholeLibrary`, `perLoadedModelOnly`, `noRoute`). Never split detection/per-model tables or scatter `kind ===` switches.

Order (**specific → generic → none**):
1. **LM Studio** (`GET /api/v1/models`) — whole library in 1 GET; `404` rules nothing else out.
2. **Unsloth Studio** (`GET /v1/status`, fb `GET /api/inference/status`) — **before `llama.cpp`** (also answers `/props`); `/v1/status` before admin avoids session `403`.
3. **llama.cpp** (`GET /props` detect; `GET /props?model=<id>&autoload=false` per model) — last concrete adapter.
4. **`none` sentinel** — "probed & unsupported" vs "never probed."

**`capabilityRoot`:** Strip trailing `/v\d+` preserving proxy prefixes (`https://host/llama/v1` → `https://host/llama`); base-relative routes (`/v1/status`) resolve off base URL.

## 4. HTTP Status Classification (Before JSON) & Gap Taxonomy
Classify HTTP status **before** JSON; never conflate `—` (confirmed none) with `?` (unanswered):

|Status / Condition|Gap / Outcome|UI|Persist?|Erases?|Action / Copy|
|---|---|---|---|---|---|
|`200` + valid capability|`answered`|Control|**Yes**|Updates|Control strictly from server `options`|
|`200` model has no control|`named-none`|`—`|**Yes**|**Yes**|Confirmed no reasoning control|
|No route (`kind: 'none'`)|`no-route`|`—`|**Yes**|No|`—` unknown runtime|
|`404`/`405`/`501` (`400` walk)|`absent`|`?`|**Yes** (route)|No|`—` on walk / `?` per-model|
|`400` (`model is not loaded`) / wrong `active_model`|`not-loaded`|`?`|**No**|No|Load model, then re-detect|
|`401`|`credentials`|`?`|**No**|No|Enter/verify API key, re-detect|
|`403`|`credentials` (`forbidden`)|`?`|**No**|No|Need full-access key|
|Network error / timeout|`unreachable`|`?`|**No**|No|Transient — retry next trigger|
|`200` unparseable / empty lists|`unknown`|`?`|**No**|No|Never persist negative|

If **every** model in a sweep hits `credentials`/`unreachable`, write nothing.

## 5. Execution Sequence, Cost Bounds & Click Triggers
Order: (1) await config hydration, (2) **keyless reachability gate** on plain-HTTP non-loopback (`credentials:'omit'`, no `Authorization`, `redirect:'manual'`, verify JSON — stops captive portals stealing keys), (3) walk façade adapters (skip if `kind` known) with auth, (4) read artifact library once (e.g., Unsloth cached-GGUF), (5) lazy bounded per-model sweep.

**Bounds:** in-flight dedup per `(provider, baseURL, model)`; memory-only per-session settled set (cleared on reload/Refresh); ~3 s timeout (`AbortSignal.timeout(3000)`); bounded concurrency (max 8 across 40 models). **Click-driven only:** picker open, Refresh, Detect again — **never** app boot or chat open (`404` spam).

## 6. Wire Dialects (`on`/`off`/`auto`) & Fake-Server Tests
One resolver feeds both UI menu and HTTP builder:

|`style`|Wire Representation|
|---|---|
|`reasoning_effort`|`reasoning_effort: <verb>` (SDK `reasoningEffort`)|
|`enable_thinking`|`chat_template_kwargs: { enable_thinking: <boolean> }`|
|`enable_thinking_effort`|`reasoning_effort: <verb>` + derived `enable_thinking` (off verbs → `false`)|

- **`auto` is the only silence** (omits params); **`off` is explicit** (`enable_thinking: false` or server off verb) — conflating them makes Off a no-op.
- **No unoffered verbs:** Snap stale levels to `record.options` or `auto` (avoids `400`). Generic OpenAI SDKs omit `chat_template_kwargs`, drop LM Studio `on`/`off`, and lack discovery — own both discovery and wire mapping.
- **Tests:** Unit-test pure parsers on captured real bodies (gate, ladder, combined, `401`/`403`, `400 model is not loaded`, empty `active_model`, llama.cpp rejecting Unsloth `/props`). E2E **recording fake server** per façade (studio stubs ignore `?model=` by default): assert serialized HTTP bodies for `on`, `off`, `auto` — never only UI labels.
