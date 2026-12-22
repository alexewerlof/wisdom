# Local Inference Runtimes Reference Matrix

Routes, fields, auth quirks, and traps for local OpenAI-compatible servers (all expose `/v1/models`, `/v1/chat/completions`). **†** = measured live; unmarked = **believed** (verify live; fields rename often).

## 1. Quick-Selection Matrix

|Server|Capability Route|Scope|Cost / Side Effects|Auth|
|---|---|---|---|---|
|**LM Studio**|`GET /api/v1/models`|Library|1 GET, no load|Optional bearer|
|**Unsloth Studio**|`GET /v1/status?model=` (fb `/api/inference/status`)|Active loaded|1 call/model; full-access key|**Required**|
|**llama.cpp**|`GET /props?model=&autoload=false`|1 **loaded**|Loads if `autoload=false` omitted|Optional `--api-key`|
|**Ollama**|`POST /api/show` (`{"model":"..."}`)|1 model|Cheap; POST + JSON|None default|
|**Jan**|None|—|—|Declared, unenforced|
|**vLLM**|None structured|—|—|Optional `--api-key`|

Check 5 points: (1) root (`/props`) vs `/v1` (`/v1/status`), (2) library vs per-model, (3) creds/`?model=`/POST/loaded prereqs, (4) engine-route overlap, (5) absent vs retryable codes.

## 2. Per-Server Profiles

- **llama.cpp (`llama-server`/Router, †, port `8080`/custom, `--api-key`):** Also `GET /props`, `/slots`, `/tokenize`, `/metrics`.
  - Bare `GET /props` yields `role`, `models_autoload`, `build_info` unloaded (no default model → `default_generation_settings.n_ctx: 0`, not a ctx cap).
  - `GET /props?model=<id>&autoload=false` yields `chat_template_caps` (`supports_reasoning_effort`, `reasoning_effort_levels[]`, `supports_preserve_reasoning`, newer `supports_enable_thinking`) + `chat_template`. **NEVER omit `autoload=false`** (boots model on GET, 4+ min stall). Unloaded returns `400 {"error":{"message":"model is not loaded"}}` in ms → `?`, never "no reasoning."
  - **Gates in `chat_template`:** Inspect if missing from `chat_template_caps` (Gemma 4: `supports_reasoning_effort: false`, template used `enable_thinking`).
  - `/v1/models` drifts (`context_length` + `status.args` `--ctx-size` vs older `meta.n_ctx`): prefer loaded `--ctx-size`/`meta.n_ctx` over trained `context_length` (`65536` vs `262144`). Routers expose `architecture.input_modalities` (`["text","image","audio"]`) unloaded. Ignore `--reasoning-budget` in `status.args` (cap, not ladder).
- **LM Studio (believed, port `1234`, JIT load):** `GET /api/v1/models` (static library), `POST /api/v1/chat`. Fields: `capabilities.reasoning` (`{allowed_options: string[], default: string}`; `["off","on"]` = gate, else ladder), `capabilities.vision`, `capabilities.trained_for_tool_use`; `max_context_length` vs binding `loaded_context_length`. Server default ≠ template default (Gemma 4 GGUF `enable_thinking=false` vs LM Studio `on` → trust server).
- **Unsloth Studio (†, port `8888`):** Unauth: `GET /api/health` (no reasoning), `/openapi.json`, `/docs`. Auth: `GET /v1/status?model=<id>` (OAI), fb `GET /api/inference/status?model=<id>` (admin), `/api/models/cached-gguf`, `/api/hub/cached-gguf`.
  - **`401` ≠ `403`:** Unauth `/v1/models`, `/v1/status`, `/api/inference/status`, `/props` → `401`. Inference-only key passes `/v1/models` + chat, hits `403 permission_error` on status → needs *full-access* key.
  - **Detect BEFORE llama.cpp:** Answers `200`/`401` on `/props` (`build_info`, `endpoint_props`, `endpoint_slots`; no `chat_template_caps`). Probe `/v1/status` before `/api/inference/status` (avoids session `403`) and `/props`.
  - **Loaded-only status:** Unloaded (`active_model: null`, `loaded: []`, `serving: []`) reports `false` for `supports_reasoning`/`is_vision` — check `active_model`/served lists before trusting `false`.
  - **Modalities & reasoning:** Union `/api/models/cached-gguf` (`has_vision`, ~28 ms) + `/api/hub/cached-gguf` (audio/video); skip `/api/models/check-vision/<repo>` (1–4 s, false on bare names) & all-false `/api/models/list`. Reasoning: `supports_reasoning`, `reasoning_style` (`reasoning_effort`|`reasoning`|`thinking`|`chat_template_kwargs.enable_thinking`), `reasoning_effort_levels[]`, `reasoning_always_on`. Ignore `reasoning_budget` & OpenAPI `ProviderModelReasoningInfo`.
- **Jan (†, port `1337`):** `POST /v1/messages`, `/v1/orchestrations`, `/v1/openapi.json`; auth unenforced. Unknown server: no capability route; forwards `chat_template_kwargs` to llama.cpp, strips `reasoning_content`/channel markers from SSE, echoes absolute GGUF path as `model`. Use override.
- **Ollama (believed, port `11434`):** `GET /api/tags`, `POST /api/show` (`{"model":"..."}`), `GET /api/ps`. Returns `capabilities` (`completion`,`tools`,`thinking`,`vision`), `model_info` (GGUF keys), `details` (`family`,`parameter_size`,`quantization_level`). `/api/show` is **POST**; **Go templates**, not Jinja.
- **vLLM (believed, port `8000`):** `/v1/models` returns `max_model_len` (launch cap, not per-slot). Reasoning uses `--reasoning-parser`/`--chat-template` (unstructured → unknown).
- **Lemonade (believed):** `/api/v1/models` tags `recipe` (`llamacpp`,`ryzenai`,`onnx`) — ID repeats per backend (**not unique**); no reasoning route.
- **KoboldCpp, oobabooga, LocalAI (believed):** Divergent private routes (`/api/v1/info`, `/api/v1/model`, `/v1/internal/model/*`) → unknown until measured; user override.

## 3. Safe Probe Snippets

```bash
# llama.cpp (NEVER drop autoload=false)
curl -s localhost:8080/props | jq '{role,models_autoload,build_info}'
curl -s "localhost:8080/props?model=$(printf %s 'gemma-4-E4B-it'|jq -sRr @uri)&autoload=false" | jq '{caps:.chat_template_caps,gate:(.chat_template|test("enable_thinking"))}'
# LM Studio
curl -s localhost:1234/api/v1/models | jq '.models[]|{key,quant:.quantization,max:.max_context_length,loaded:.loaded_context_length,reasoning:.capabilities.reasoning}'
# Unsloth Studio (silent key read)
read -rs KEY && curl -s -H "Authorization: Bearer $KEY" "http://127.0.0.1:8888/v1/status?model=$(printf %s 'unsloth/Qwen3.6-35B-A3B-MTP-GGUF:Q4_K_XL'|jq -sRr @uri)" | jq '{active_model,supports_reasoning,reasoning_style,reasoning_effort_levels,reasoning_always_on}'
```

## 4. Error Signals

|Error / Signal|Action|
|---|---|
|`model is not loaded` (llama.cpp `400`)|`?` (*unknown now*) — never persist "no reasoning."|
|`reasoning_effort_rejected` / `invalid_request_error`|Unoffered verb — snap to server list; don't retry.|
|`Not authenticated` / `authentication_error` (`401`)|Route exists, bad/missing key — never persist absent.|
|`permission_error` (`403`, inference-only key)|Authed, low scope — prompt for full-access key.|
|`400` naming template kwarg (`enable_thinking`)|Wrong dialect (gate vs ladder) — check `style`.|
