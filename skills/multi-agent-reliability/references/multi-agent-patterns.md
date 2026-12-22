# Multi-Agent Reliability & Control-Flow Patterns

> *"We don't trust Dave from Accounting to launch a rocket by himself. We wrap Dave in checklists, peer reviews, and managers. We don't need AI that 'cares' — we need AI that is constrained, verified, pruned, and challenged."* — Alex Ewerlöf

---

## 1. Anti-Anthropomorphism: Why Threats & Bribes Fail

Prompts like *"I will give you \$100 if you answer correctly"* or *"If you fail, I'll unplug you"* appear to work only because high-stakes internet text correlates with careful wording. They fail reliably in production because:
- LLMs have no biological survival drive, empathy, or mortality — they only exist for the seconds of one inference call.
- Pushing a model with threats often triggers **sycophancy** (confidently fabricating what it predicts you want to hear) instead of truth-seeking.
- **Engineering rule:** Replace emotional persuasion with **structural verification, isolation, diversity, and deterministic bounds**.

---

## 2. Start Simpler First: Flow Engineering & Model Cascading

Before introducing autonomous multi-agent loops (high cost, high latency, hard debugging), check whether deterministic control flow solves the problem:

- **Flow Engineering (State Machines, e.g., LangGraph):** Replace one mega-prompt (*"write code, test it, fix errors"*) with deterministic code-controlled states (`Write Code → Run Tests → Loop with exact stderr if failed`). Easy to debug, deterministic routing, predictable failure points.
- **Model Cascading (`try/catch` for intelligence):** Attempt the task first with a cheap, fast model → run a deterministic unit test, schema check, or confidence check → escalate to an expensive frontier model *only* on failure. Guarantees a quality floor at low average cost *(trade-off: worst-case latency = Model A + Model B)*.

---

## 3. The 4 Multi-Agent Reliability Patterns

| Pattern | Core Shift | Architecture | Critical Guardrails | Best For / Avoid For |
| --- | --- | --- | --- | --- |
| **1. Hierarchy** | *"Do it all yourself"* → *"Plan, delegate, validate"* | **Planner** (smart model) decomposes goal → **Specialized Workers** (smaller/tuned models with isolated contexts) execute atomic tasks → **Validator** checks each worker or final aggregate. | **Dependency Graph forces collaboration** (workers cannot bypass planner or validator). Use **deterministic checks** (schemas, unit tests) or a **different model** for the Validator. | **Best for:** Multi-step workflows needing context separation (don't pollute Writer with Researcher's raw logs).<br>**Avoid for:** Low-latency sync paths (sequential latency + tokens). |
| **2. Consensus (Voting)** | *"Trust first thought"* → *"Trust majority"* | Fan out identical task to $N$ parallel LLMs → Fan in and pick majority answer. | **Composite SLO math:** If 1 model hallucinates $20\%$ ($p=0.2$), 3 *independent* models agreeing on the same lie drops toward $p^3 = 0.8\%$. **Must use diverse models** (same model amplifies shared bias) and run **strictly blind** (no cross-agent feedback loop → prevents groupthink/bandwagon). | **Best for:** High-stakes classification, extraction, fact-checking.<br>**Avoid for:** Low-margin tasks ($N\times$ token cost) or open-ended creative prose. |
| **3. Adversarial Debate (Courtroom)** | *"Alignment hope"* → *"Checks & balances"* | **Generator** proposes → **Critic** (*designated hater / devil's advocate*) attacks → **Judge** moderates and mandates revisions. | LLMs are natural yes-men; use **3 different models** (or distinct fine-tunes/prompts) for Generator, Critic, and Judge. **Mandatory Deterministic Watchdog** between Critic and Judge enforcing max turns, wall-clock timeout, and spend ceiling to break infinite debates. | **Best for:** Security analysis, code review, high-stakes policy/content moderation.<br>**Avoid for:** Real-time interactive chat (very slow sequential loops). |
| **4. Tree of Thoughts (Knock-out)** | *"Fear of death"* → *"Survival of fittest"* | Lean Genetic Algorithm: spawn $N$ branches → fast **Fitness Function** kills failing branches → optionally mutate/combine winning prompts into open slots. | **Cattle, not pets:** spin up, verify, kill losers. Requires a **fast automated verifier** (unit test / eval script); human verification across 10 branches collapses throughput. | **Best for:** Offline iterative prompt/agent development, debugging, and eval exploration.<br>**Avoid for:** Production live user load. |

---

## 4. Mixture of Agents (MoA) vs. Mixture of Experts (MoE)

Do not confuse these two acronyms in architecture reviews:
- **MoE (Mixture of Experts):** An *internal model architecture* (sparse weights, e.g., Mixtral) where an internal router activates only a subset of parameters per token for **inference efficiency**.
- **MoA (Mixture of Agents):** A *system-level multi-agent architecture* ("Wisdom of Crowds") with layers of parallel **Worker/Proposer** agents across distinct models (e.g., GPT, Claude, Llama) whose outputs concatenate into the next layer and synthesize via a singleton **Orchestrator/Aggregator**.
  - **Pros:** Can exceed any single SOTA model's quality ceiling and dampen single-vendor bias.
  - **Cons:** $N+1$ (or layered) token cost, latency bound by the **slowest proposer**, complex async orchestration, and **still fails if all models share the same polluted training corpus**.

---

## 5. Multi-Agent Maintenance Warning

Autonomous multi-agent coding/orchestration loops carry hidden operational debt:
- They require heavy upfront planning (replacing incremental engineering discovery loops).
- Handing full control to agents reduces developer ownership and makes resulting codebases harder to debug and maintain unless humans actively inspect, constrain, and own the architecture (cross-check **`ai-fluency-and-adoption`**).
