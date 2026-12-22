# The Portable Substrate: GGUF, Chat Templates, Quantization & Context

When no capability route exists (or the server is offline), the **GGUF header** and **chat template** remain portable evidence across local engines.

## 1. Key GGUF Metadata Headers
GGUF opens with a binary key/value header readable instantly without loading GBs of tensors:

|GGUF Key|Harness Signal|
|---|---|
|`general.architecture`|Model family (`gemma4`, `qwen3`, `llama`, …)|
|`general.name`|Human label|
|`<arch>.context_length`|**Trained** max context — *not* server allocation|
|`<arch>.embedding_length`, `block_count`|Geometry for rough RAM/VRAM sizing|
|`tokenizer.ggml.model`, `.tokens`, `.merges`|Tokenizer family (token-count variance)|
|`tokenizer.chat_template`|**Jinja template** — portable tool & thinking knobs|
|`general.quantization_version` / tensor suffix|Quant tier (often in filename too)|

**Cautions:** (1) `context_length` is trained max, not runtime (`--ctx-size`, `max_model_len`, preset). (2) Per-file, not per-deployment — `--chat-template` (llama.cpp/vLLM) or custom Ollama `template` overrides it. (3) Missing keys = *unknown*, never `false`.

## 2. Chat Templates as Portable Capability Signals
Engines expose templates (`llama.cpp /props → chat_template`, LM Studio details, Ollama `/api/show → model_info["tokenizer.chat_template"]`, Unsloth status):

|Template Pattern|Capability Signal|
|---|---|
|`enable_thinking` in vars / `{% if %}`|Boolean thinking **gate**|
|`reasoning_effort` in template / kwargs|**Effort ladder** (accepted verbs in branches)|
|Both `enable_thinking` & `reasoning_effort`|Combined `enable_thinking_effort` dialect|
|Neither present|Reasoning **unknown** — invent no UI control|
|Hard-coded thought-channel prefix when off|Structural "off" enforcement, not omission|
|Tool block (`tools` / `<tool_call>`)|Encodes tool definitions & calls|
|Missing `system` branch (folds into `user`)|Silently weakens system-prompt contracts|

**Limits:** (1) Variable names ≠ valid verbs (`none`/`off`/`minimal`). (2) **Template default ≠ server policy** (GGUF `enable_thinking=false` vs. LM Studio `on` → trust server). (3) **Two dialects:** **Jinja** (llama.cpp, LM Studio, Unsloth, vLLM) vs. **Go templates** (Ollama) — Jinja-only inspectors return *unknown* on Ollama. (4) `llama-server` without `--jinja` may bypass embedded Jinja templates.

## 3. Quantization Degradation Ladder
Structured reliability degrades before prose sounds broken:

|Quant Tier|Usually Survives|Breaks First|
|---|---|---|
|**F16 / Q8_0**|Prose, complex JSON, strict tools|No measurable quant degradation|
|**Q6_K / Q5_K_M**|Prose, most tools|Occasional edge-case JSON formatting|
|**Q4_K_M / Q4_K_XL**|Fluent prose, simple tools|**JSON validity** → **tool-name fidelity** → schema compliance|
|**<= Q3** (`Q3` & below)|Basic prose + repetition risk|Format collapse; **raw template tokens** leak|

*"Can't call tools"* is often quantization, not architecture. Log quant tier + loaded context; don't over-engineer schemas for `<= Q3` weights.

## 4. Four Context Window Tiers
1. **Advertised:** Model card or `/v1/models` `context_length` (131k/262k).
2. **Trained:** GGUF `<arch>.context_length`; RoPE past native degrades attention silently.
3. **Loaded:** Boot allocation (`--ctx-size`/`meta.n_ctx` llama.cpp, `loaded_context_length` LM Studio, `--max-model-len` vLLM).
4. **Per-slot:** Split-context `ctx / --parallel` (64k / 4 slots = 16k/chat).

Local servers silently degrade past loaded context instead of HTTP `400` — trust **loaded / per-slot** (+ user overrides) and check launch flags before rewriting prompts.

## 5. Symptom-to-Cause Diagnostics

|Symptom|Likely Cause|
|---|---|
|Loops / leaks `<\|im_start\|>` or raw tokens|Exceeded loaded/per-slot ctx, template mismatch, or `<= Q3`|
|Tool call as prose or fenced JSON|Missing/wrong tool block or low quant|
|`400` naming `reasoning_effort`|Verb outside accepted list|
|`400` naming `chat_template_kwargs` key|Wrong dialect (gate vs. ladder)|
|Ignores 60k prompt on "131k" model|Loaded window 32k or RoPE degradation|
|Sharp turn 1, degrades turn 2+|KV-cache pressure (slot split, concurrency, bloated prefix)|
|Response `model` is a local file path|Façade echoes artifact path (e.g., Jan)|

## 6. Offline GGUF Inspection (Skips Tensors on 20+ GB Files)

```bash
gguf-dump --no-tensors model.gguf | head -60
strings -n 8 model.gguf | grep -m1 -o 'tokenizer.chat_template.\{0,400\}'
python3 -c "from gguf import GGUFReader as R; r=R('model.gguf'); \
print({k:v for k,v in ((f.name,f.parts[-1]) for f in r.fields.values()) if 'chat_template' in k})"
```
