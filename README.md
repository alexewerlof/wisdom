# wisdom

<a href="https://alexewerlof.com"><img src="./assets/logo.png" alt="Alex Ewerlöf logo" width="128" align="right" /></a>

**Practical software engineering judgment for your AI workflows** — an Agent Skills monorepo (**35 skills across 7 pillars**) by **[Alex Ewerlöf](https://alexewerlof.com)**.

[Website](https://alexewerlof.com) · [Blog](https://blog.alexewerlof.com) · [AI Reliability (`ai5nines.com`)](https://ai5nines.com) · [Book: *Reliability Engineering Mindset*](https://blog.alexewerlof.com/p/rem) · [Service Level Toolbox (`srvlvl.com`)](https://srvlvl.com) · [License (Apache-2.0)](#license--terms-of-use)

Hi, I'm Alex. I've been working with computers since 1999 — mostly as a Senior Staff Engineer across the application layer, platforms, and operations, helping hundreds of teams at different companies and advising CTOs and senior leadership along the way. These days I focus on AI system reliability, which I cover in the [ai5nines.com](https://ai5nines.com) newsletter. You can find my podcasts, products, and book on [alexewerlof.com](https://alexewerlof.com), essays on [blog.alexewerlof.com](https://blog.alexewerlof.com), and interactive service-level tools on [srvlvl.com](https://srvlvl.com).

I built this repo to share the practical models, templates, and pre-review checklists I use myself — so your AI workflows behave more like a skeptical peer reviewer and less like a slop generator.

If you find these skills useful, please consider **giving the repo a ⭐ star** and sharing it within your circles — it helps lift our community.

<br clear="right" />

---

## Why This Repo Exists

LLMs know textbook definitions. Left on their own, they default to generic advice, Big-Tech cargo culting, and confident walls of AI slop.

`wisdom` distills **25+ years of hands-on software engineering** — from coding and UX through Staff/Senior Staff SRE, rolling out ADRs, SLOs, and internal platforms across mid-sized (~1,700 engineers) and enterprise (~15,000 engineers) organizations, and shipping production AI systems — into modular **Agent Skills** you can plug straight into your coding and architecture workflows.

Instead of prompting your agent from scratch every time you write a TDD, negotiate an SLO, audit broken ownership, or build a local LLM harness, install the exact mental models, templates, and pre-review rubrics once:

- **Sparring partner, not slop generator:** Skills instruct agents to challenge missing constraints, interview before drafting, and tag unknowns (`[DATA NEEDED]` / `[UNVERIFIED ASSUMPTION]`) instead of inventing context.
- **Progressive disclosure:** Every skill uses a compact `SKILL.md` entrypoint and loads deep playbooks, checklists, and specs only when relevant — keeping your context window clean.
- **Built-in quality gates:** Every skill ships with a `references/rubric.md` to catch anti-patterns, vanity metrics, and cargo-cult traps before a human reviewer spends a minute on your work.
- **100% self-contained & cross-platform:** Zero symlinks under `skills/` — install one skill or the entire suite cleanly on macOS, Linux, and Windows.

---

## Quick Install

Works with any [Agent Skills](https://skills.sh)–compatible coding agent (Codex, Cursor, Antigravity, Gemini CLI, OpenCode, Copilot, Pi, etc.).

### Claude Code

```text
/plugin marketplace add alexewerlof/wisdom
/plugin install reliability-engineering@wisdom
```

There is one plugin per pillar (see below). Get updates with `/plugin marketplace update wisdom`.

### Antigravity

Clone directly into Antigravity's plugins folder (works in the Antigravity App, IDE, and CLI with no extra tools — every skill installs and toggles together as one `wisdom` plugin):

```bash
# Global (all workspaces)
git clone https://github.com/alexewerlof/wisdom.git ~/.gemini/config/plugins/wisdom

# Or project-scoped (current repository only)
git clone https://github.com/alexewerlof/wisdom.git .agents/plugins/wisdom
```

Update anytime with `git -C ~/.gemini/config/plugins/wisdom pull` (or restart/refresh Plugins if the UI hasn't picked up the new folder yet).

If you use the Antigravity CLI (`agy`), you can install directly from GitHub instead:

```bash
agy plugin install https://github.com/alexewerlof/wisdom
```

Want only specific skills instead of the full bundle? Use `npx skills add alexewerlof/wisdom --skill <name> -a antigravity`.

### Any other agent (`npx skills`)

```bash
npx skills add alexewerlof/wisdom                          # all skills
npx skills add alexewerlof/wisdom --skill decision-record  # just one
npx skills add alexewerlof/wisdom -a antigravity           # target a specific agent
```

Prefer to do it by hand? Copy a `skills/<skill-name>/` folder into `.agents/skills/` (project) or `~/.agents/skills/` (global).

---

## What's Inside (35 skills across 7 pillars)

Jump to a pillar:
[1. Written Collaboration](#pillar-1-written-collaboration-work-in-writing) ·
[2. Reliability Engineering](#pillar-2-reliability-engineering-reliability-engineering-mindset) ·
[3. Technical Leadership](#pillar-3-technical-leadership-tech-leadership) ·
[4. Technical Strategy](#pillar-4-technical-strategy-tech-strategy) ·
[5. Organizational Architecture](#pillar-5-organizational-architecture-org-architecture) ·
[6. AI Systems Engineering](#pillar-6-ai-systems-engineering-ai-engineering) ·
[7. Job Hunting](#pillar-7-job-hunting-job-hunting) ·
[How They Fit Together](#how-the-skills-fit-together)

---

### Pillar 1: Written Collaboration (`work-in-writing`)

Written collaboration formats (ADRs, PoCs, TDDs, PRDs, Six-Pagers, PRRs) were invented when both writing and reading were expensive. LLMs made generating 2,000 words of plausible prose nearly free, turning verification and human attention into the real bottleneck — while crisp, dated written records matter more than ever because AI coding agents cannot read tribal knowledge.

These skills enforce purpose-built formats, 30-second scanability cards, `[UNVERIFIED ASSUMPTION]` tagging, and anti-slop pre-review rubrics.

| Skill | Format / Focus | Primary Purpose | Best For |
| --- | --- | --- | --- |
| [`decision-record`](./skills/decision-record/SKILL.md) | **ADR / DR** *(Decision Record)* | Compare explicit alternatives (including status quo), run tiered reviews & ADR Forums, evaluate tooling, and record significant trade-offs. | Engineering & company-wide |
| [`poc`](./skills/poc/SKILL.md) | **PoC** *(Proof of Concept)* | Scope a time-boxed, reversible experiment with falsifiable hypotheses, out-of-scope borders, and teardown ownership. | Engineering, Product, Business |
| [`tdd`](./skills/tdd/SKILL.md) | **TDD** *(Technical Design Document)* | Align on holistic service architecture, dependencies, APIs, data flows, failure modes, Tech Radar compliance, and SLOs before coding. | Engineers & tech stakeholders |
| [`prd`](./skills/prd/SKILL.md) | **PRD** *(Product Requirements Document)* | Connect a validated user/business problem and measurable outcomes (plus Non-Goals & Four Risks) to a lean product solution. | Product, Design, Engineering |
| [`six-pager`](./skills/six-pager/SKILL.md) | **Six-Pager & PR/FAQ** *(Working Backwards)* | Work backwards from the customer experience in ≤ 6 pages of rigorous prose + silent-read Study Hall reviews. | Leadership & cross-functional bets |
| [`prr`](./skills/prr/SKILL.md) | **PRR** *(Production Readiness Review)* | Operational governance checklist & Google SRE engagement model for launching new services or auditing production quality. | Service owners, SRE, Platform, Security |
| [`tech-radar`](./skills/tech-radar/SKILL.md) | **Tech Radar** *(Live Governance)* | Set up and govern a living technology stance map (*Adopt / Trial / Assess / Hold*) linked with DRs, TDDs, and PRRs. | Engineering organizations |
| [`rfc`](./skills/rfc/SKILL.md) | **RFC** *(Unpreferred Fallback)* | Purpose-driven fallback *only* when none of the specialized formats above apply (redirects to sharper skills first). | Broad org policies & values |
| [`alex-voice`](./skills/alex-voice/SKILL.md) | **Editorial Voice & De-AI** | Turn notes into articles, rewrite AI-generated drafts & technical docs to cut manual editing, and write direct, cool-headed peer reviews in plain-spoken engineering prose (adaptable to your own voice). | Senior engineers & technical authors |

---

### Pillar 2: Reliability Engineering (*Reliability Engineering Mindset*)

Google's SRE books introduced indispensable ideas — SLIs, SLOs, SLAs, error budgets, and burn-rate alerting — yet there is a wide gap between how Google pitches them and what teams without Google's budget, scale, and talent bar can actually run.

Distilled from Alex's online book [*Reliability Engineering Mindset*](https://blog.alexewerlof.com/p/rem) and designed to pair with the interactive calculators and architecture assessment tools at **[srvlvl.com](https://srvlvl.com)**, these skills walk from **consumer-perceived failure symptoms** → **meaningful SLIs** → **realistic SLOs & SLAs** → **actionable error-budget alerts** → **sustainable SRE culture**.

| Skill | Focus | Primary Purpose | Best For |
| --- | --- | --- | --- |
| [`service-level-modeling`](./skills/service-level-modeling/SKILL.md) | **Service Modeling & SLIs** | Model providers, services, consumers, tasks (JTBD), ownership, and risk-sorted failure symptoms (degradation vs. disruption), then specify SLIs with the SLI Compass, 4 Evolution Stages, 6 Measurement Locations, bimodal percentile slicing, valid vs. total budgeting, and YAML `Indicator` specs. | Service owners, Engineers, PMs, SRE |
| [`slo-error-budgets`](./skills/slo-error-budgets/SKILL.md) | **SLOs, SLAs, Budgets & Alerts** | Choose realistic SLO targets (10× cost per nine), Multi-Tiered SLOs, compliance windows, and cross-team budget splits, separate internal SLOs from legal SLAs, size error budgets, design multi-window burn-rate alerts, audit observability vendors, and document SLDs. | Service owners, SRE, Product, Legal |
| [`resilient-architecture-patterns`](./skills/resilient-architecture-patterns/SKILL.md) | **Resilient Architecture** | Apply Composite SLO math and *lagom* 10×/9 trade-offs across 19 vendor-neutral pattern guides (Failover, Fallback, Watchdogs, Circuit Breakers, Retries, Health Endpoints, Rate Limiting, Load Shedding, Bulkheads, Deployment Stamps, Queues, Pub/Sub, Claim-Check, Cache-Aside, Async Request-Reply, Ambassador/Sidecar, Sagas, Leader Election, Backups). | Architects, Staff/Senior Engineers, SRE |
| [`sre-practices`](./skills/sre-practices/SKILL.md) | **SRE Culture & Operations** | Scope the 4 SRE Archetypes, overcome the 7 Service Level Adoption Obstacles, build stakeholder buy-in, fix delegated on-call with real service ownership, reduce toil (< 50%), and build incident playbooks (~3× MTTR gain), operational docs, and on-call training. | Engineering leadership, SRE, Service teams |

---

### Pillar 3: Technical Leadership (`tech-leadership`)

Scaling senior individual contributors (Staff, Senior Staff, Principal, Distinguished) without creating hands-off **Ivory Tower Architects**, glue-role band-aids for non-technical managers, or stagnant committees. Grounded in **T-POP** (*Tech, Product, Organization, People*), **3L** (*Lead, Learn, Leverage*), and the **Ownership Trio**.

| Skill | Focus | Primary Purpose | Best For |
| --- | --- | --- | --- |
| [`staff-plus-role-design`](./skills/staff-plus-role-design/SKILL.md) | **Role Boundaries & Anti-Patterns** | Separate Staff vs. Senior Staff vs. Principal vs. EM vs. TPM via T-POP, audit Ivory Tower Architects and the 4 Staff Archetype anti-patterns, calibrate business acumen, and run Staff+ hiring/promotion loops. | Engineering leaders, Staff+ ICs, Hiring |
| [`staff-onboarding`](./skills/staff-onboarding/SKILL.md) | **3L & 100-Day Onboarding** | Run structured self-onboarding and manager/buddy onboarding using 3L (*Lead, Learn, Leverage*), Anchor Teams, curated Meet & Greets, Access to the Room, and 4-quadrant discovery questions. | New Staff+ ICs, Hiring Managers, Buddies |
| [`reaching-clarity-and-influence`](./skills/reaching-clarity-and-influence/SKILL.md) | **6 Ways to Clarity & Leverage** | Cut through organizational ambiguity systematically across the 6 Ways Staffs Reach Clarity, scale impact beyond heroic personal coding, and exert influence without authority. | Staff+ Engineers, Tech Leads, TPMs |
| [`ephemeral-taskforce`](./skills/ephemeral-taskforce/SKILL.md) | **Ephemeral Task Forces (ETFs)** | Replace stagnant Technical Committees (TCLC decay) with time-boxed, cross-cutting Ephemeral Task Forces that preserve the Ownership Trio, avoid 8 common pitfalls, and disband cleanly after adoption handoff. | Staff+ Engineers, Directors, TPMs |
| [`focus-and-async-communication`](./skills/focus-and-async-communication/SKILL.md) | **Focus, Meetings & Async Ops** | Reclaim deep work via Meeting Budgets, Meeting-Free Days, Calendar Defragmentation, and Async Meetings; scale written clarity via the 3 Levels of Writing and Writing Productivity Equation (`W`, `R`, `N`). | All Engineers, Staff+ ICs, Managers |

---

### Pillar 4: Technical Strategy (`tech-strategy`)

Practical, fluff-free strategy formulation and investment discipline — replacing wish-lists, slide-deck theater, premature platformization, and Big-Tech cargo culting with **Rumelt's Kernel**, **Wardley Maps & Pace Layering**, **Tech Bet vs. Tech Debt** discipline, and **Point A→D** grounded transformation.

| Skill | Focus | Primary Purpose | Best For |
| --- | --- | --- | --- |
| [`tech-strategy`](./skills/tech-strategy/SKILL.md) | **Rumelt's Kernel & Strategy Audit** | Draft and stress-test real technical strategies (*Diagnosis → Guiding Policy → Coherent Actions*) using the FAB framework, clear Vision/Mission/Goals/Roadmap/Policy hierarchy, and hard bans on the 5 Bad Strategy archetypes. | CTOs, VPs, Principal/Staff Engineers |
| [`landscape-mapping`](./skills/landscape-mapping/SKILL.md) | **Wardley Maps & Pace Layering** | Map systems by User Visibility × Evolution (*Genesis → Custom → Product → Commodity*) and Pace Layers (*SOI / SOD / SOR*) to drive Build-vs-Buy decisions, align NFRs/SLOs per layer, and stop uniform-process traps. | Architects, Staff+ ICs, Product & Eng Leaders |
| [`tech-investment-and-debt`](./skills/tech-investment-and-debt/SKILL.md) | **Tech Bets, Debt & Optimization** | Separate true **Tech Debt** from speculative **Tech Bets**, filter **Premature Optimization** via the 3T's and 8 Mature Optimization rules, and run high-ROI **Tech Debt Days** without begging PMs for permission. | Engineering Leaders, Staff+ ICs, Service Teams |
| [`anti-cargo-cult-transformation`](./skills/anti-cargo-cult-transformation/SKILL.md) | **Cargo Cult & Change Audits** | Audit org transformations, process mandates, and tool adoptions via the **VSI** triad (*Value Dominance, Shallow Understanding, Imitation*), fix **Point A→D** skipping, and match practices to real org maturity. | Executives, Directors, Principal/Staff Engineers |

---

### Pillar 5: Organizational Architecture (`org-architecture`)

Chronic reliability issues, slow delivery, and finger-pointing are rarely "people maturity" problems — they are structural symptoms of **broken ownership** and **misaligned organizational topology**. These skills diagnose and redesign team boundaries, reporting depth, and internal platform strategy.

| Skill | Focus | Primary Purpose | Best For |
| --- | --- | --- | --- |
| [`ownership-audit`](./skills/ownership-audit/SKILL.md) | **Ownership Trio & 6 Archetypes** | Audit fractured accountability across *Knowledge × Mandate × Responsibility*, pinpoint the 6 Archetypes of Broken Ownership, align Responsibility to Control, and unwind dysfunctional Role-to-Title splits. | Engineering Leaders, Staff+ ICs, SRE |
| [`org-topology-design`](./skills/org-topology-design/SKILL.md) | **Kebab vs. Cake, VOD & Team Size** | Shape teams around Consumer Journeys (Kebab vs. Cake), quantify hierarchy information loss (*VOD / HOD / MAX DTT*), fix overgrown specialist teams via generalist transition, and detect org bloat before reorgs. | CTOs, VPs, Directors, Principal Engineers |
| [`platform-strategy`](./skills/platform-strategy/SKILL.md) | **Washing Machine vs. Laundry Room** | Arbitrate Central Platform vs. Bespoke / Shadow IT across the 7-variable matrix and 4 triggers, eliminate ticketing walls and Babysitting, and run **Platform-as-a-Product** to earn voluntary adoption without mandates. | Platform Leaders, CTOs, Staff/SRE Engineers |

---

### Pillar 6: AI Systems Engineering (`ai-engineering`)

AI systems engineering is **distributed systems engineering with a powerful, stochastic, flaky component in the middle**. Move logic out of the prompt and into deterministic code — treating LLMs as untrusted dependencies that must be constrained, isolated, verified, and metered.

| Skill | Focus | Primary Purpose | Best For |
| --- | --- | --- | --- |
| [`ai-systems-architecture`](./skills/ai-systems-architecture/SKILL.md) | **Models, Context, 30 Patterns & IoC** | Pick Base/Instruct/Thinking models (90/5/5), choose CAG/RAG/GraphRAG/SKILL/MCP/RLM and Cloud vs. Edge/Browser AI, apply all 30 AI Systems Engineering Patterns, and enforce **Inversion of Control (IoC)** over emergent properties. | AI Engineers, Architects, Staff+ ICs |
| [`slm-harness`](./skills/slm-harness/SKILL.md) | **Small Local Model Harnesses** | Engineer harnesses around 3B–12B local models: prefix-exact KV caching & shared-cache concurrency, 10–25 tok/s generation budgets, lexical/outline handles over embeddings, tight tool/MCP schema budgets, deterministic per-run loop guards, and honest latency UX. | AI Engineers, Edge/Local App Devs, Staff+ ICs |
| [`local-runtimes`](./skills/local-runtimes/SKILL.md) | **Local Inference Servers & GGUF** | Integrate and debug `llama.cpp`, LM Studio, Unsloth Studio, Ollama, vLLM, Jan, and Lemonade across Artifact (GGUF/Jinja/Go templates/quantization) → Engine (loaded context/slots) → Façade layers, with safe capability probing (`autoload=false`, `401`/`403` hygiene) and truthful reasoning controls. | AI Engineers, Local Tooling Devs, Platform/SRE |
| [`ai-security-and-firewall`](./skills/ai-security-and-firewall/SKILL.md) | **OWASP Top 20 & AI Firewall** | Threat-model all 20 OWASP vulnerabilities (`LLM01–10` & `ASI01–10`), build a 3-tier Swiss-Cheese AI Firewall (Regex → Classifier/Cupcake Fail-Open → Cross-Model Judge), design UX error contracts, roll out in Shadow Mode, and deploy LLM Tarpits. | Security, AI Engineers, Platform/SRE |
| [`multi-agent-reliability`](./skills/multi-agent-reliability/SKILL.md) | **Multi-Agent Patterns & Evals** | Harden multi-agent systems without anthropomorphism (*Hierarchy, Blind Consensus, Adversarial Debate + Watchdog, Knock-out*), Flow Engineering, Model Cascading, MoA, and 7 AI Observability & Eval patterns (Golden Evals, Semantic Drift, Flywheels, Glass Box). | AI Engineers, Staff+ ICs, SRE |
| [`ai-fluency-and-adoption`](./skills/ai-fluency-and-adoption/SKILL.md) | **7 Levels, Hiring & Coding Tools** | Assess individual/team/org fluency across the 7 Levels of AI Fluency, build level-matched hiring loops, select coding tools via the Comfort × Trust matrix + 6 criteria, and enforce cognitive hygiene against AI slop. | Engineering Leaders, Hiring Managers, All ICs |

---

### Pillar 7: Job Hunting (`job-hunting`)

Separates **career knowledge capture** from **application execution** using one user-owned, machine-readable `candidate-profile.json` (never bundled inside the skills) validated by a zero-dependency Python 3 script. Every downstream skill enforces strict input gates — refusing to hallucinate missing profile facts, missing job descriptions, severe role mismatches, or wrong privacy laws.

| Skill | Focus | Primary Purpose | Best For |
| --- | --- | --- | --- |
| [`candidate-profiler`](./skills/candidate-profiler/SKILL.md) | **Career Profile & Validator** | Conduct a one-question-at-a-time STARL career interview, split multi-year tenures into chapters, capture legal privacy jurisdiction, and validate `candidate-profile.json` with a zero-dependency Python 3 validator (`scripts/validate_profile.py`). | Job seekers building/enriching a profile |
| [`cv-tailor`](./skills/cv-tailor/SKILL.md) | **ATS-Safe Tailored CV** | Generate a grounded 1–2 page Workday/ATS-safe CV from `candidate-profile.json` + a target JD; refuse incomplete/malformed inputs (routing to `candidate-profiler`) and halt honestly on severe profile-to-JD mismatches. | Job seekers tailoring applications |
| [`interview-prep`](./skills/interview-prep/SKILL.md) | **Recon, Briefing & Mock Drills** | Run 4-stream web reconnaissance (financials, news, Glassdoor/Blind/Levels.fyi/Reddit, interviewer dossiers) and deliver stage-specific briefings (screening, coding, system design, executive, negotiation) + live mock drills using the JD and profile in context. | Candidates preparing for any interview stage |
| [`candidate-data-erasure`](./skills/candidate-data-erasure/SKILL.md) | **Jurisdiction-Aware Erasure** | Draft statutory post-rejection data erasure notices matching the candidate's verified jurisdiction (GDPR, UK GDPR, CCPA/CPRA, LGPD, India DPDP Act, PIPEDA/Law 25, etc.) across employers, ATS, AI interview recorders, and assessment sub-processors. | Rejected candidates exercising privacy rights |

---

## How the Skills Fit Together

Real engineering problems rarely stay inside one silo. Technical strategy feeds six-pagers and decision records; TDDs depend on realistic SLOs, resilient patterns, and deterministic AI harnesses; PRRs verify alerts, playbooks, and AI firewalls; and stubborn delivery or reliability pain often traces back to broken ownership, org topology, or platform friction.

```mermaid
flowchart TD
    subgraph P4["Pillar 4: Technical Strategy"]
        TS["tech-strategy<br/>(Rumelt Kernel)"]
        LM["landscape-mapping<br/>(Wardley & Pace Layers)"]
        TID["tech-investment-and-debt<br/>(Bets vs. Debt)"]
        ACC["anti-cargo-cult-transformation<br/>(VSI & Point A-D)"]
        LM --> TS --> TID
        ACC -.-> TS
    end

    subgraph P5["Pillar 5: Org Architecture"]
        OA["ownership-audit<br/>(Trio & 6 Archetypes)"]
        OTD["org-topology-design<br/>(Kebab vs. Cake & VOD)"]
        PS["platform-strategy<br/>(Central vs. Bespoke)"]
        OA --> OTD --> PS
    end

    subgraph P3["Pillar 3: Tech Leadership"]
        SPR["staff-plus-role-design<br/>(T-POP & Anti-Patterns)"]
        SO["staff-onboarding<br/>(3L & 100-Day)"]
        RCI["reaching-clarity-and-influence<br/>(6 Ways to Clarity)"]
        ETF["ephemeral-taskforce<br/>(Time-Boxed ETFs)"]
        FAC["focus-and-async-communication<br/>(Meetings & Writing)"]
        SPR --> SO --> RCI --> ETF
        FAC -.-> RCI
    end

    subgraph P1["Pillar 1: Written Collaboration"]
        SP["six-pager / prd"]
        DR["decision-record / poc / tech-radar"]
        TDD["tdd"]
        PRR["prr"]
        AV["alex-voice<br/>(Voice, De-AI & Reviews)"]
        SP --> DR --> TDD --> PRR
        AV -.->|"Polishes prose & reviews"| DR
    end

    subgraph P2["Pillar 2: Reliability Engineering"]
        SM["service-level-modeling<br/>(SLI Compass & Spec)"]
        SEB["slo-error-budgets<br/>(SLOs, Budgets & Alerts)"]
        RAP["resilient-architecture-patterns<br/>(Composite SLO & Patterns)"]
        SRE["sre-practices<br/>(Archetypes, Obstacles & Ops)"]
        SM --> SEB --> RAP
        SEB --> SRE
    end

    subgraph P6["Pillar 6: AI Systems Engineering"]
        ASA["ai-systems-architecture<br/>(30 Patterns, RAG/SKILL/MCP/RLM)"]
        SLH["slm-harness<br/>(KV Cache, Loop Guards & Latency UX)"]
        LR["local-runtimes<br/>(llama.cpp/LM Studio/Unsloth, GGUF)"]
        ASF["ai-security-and-firewall<br/>(OWASP 20 & AI Firewall)"]
        MAR["multi-agent-reliability<br/>(4 Patterns, Watchdogs & Evals)"]
        AFA["ai-fluency-and-adoption<br/>(7 Levels & Coding Tools)"]
        AFA -.-> ASA
        ASA --> SLH
        SLH <--> LR
        ASA --> ASF
        ASA --> MAR
    end

    subgraph P7["Pillar 7: Job Hunting"]
        CP["candidate-profiler<br/>(STARL & candidate-profile.json)"]
        CVT["cv-tailor<br/>(ATS-Safe Tailored CV)"]
        IP["interview-prep<br/>(Recon, Briefing & Mock)"]
        CDE["candidate-data-erasure<br/>(Jurisdiction-Aware Erasure)"]
        CP --> CVT
        CVT -.->|"Missing/gap"| CP
        CVT --> IP
        CVT --> CDE
        IP --> CDE
    end

    TS -.->|"Feeds vision & bets"| SP
    LM -.->|"Platformizes Commodity/SOR"| PS
    RCI -.->|"Clarifies decisions & designs"| DR
    OA -.->|"Fixes service ownership"| SRE
    SM -.->|"Failure modes & SLIs"| TDD
    RAP -.->|"Resilience & gateways"| TDD
    ASA -.->|"AI harness specs"| TDD
    ASF -.->|"Security & Shadow Mode gate"| PRR
    SEB -.->|"SLOs, alerts & playbooks"| PRR
```

---

## Go Deeper & About the Author

Created and maintained by **[Alex Ewerlöf](https://alexewerlof.com)** — Senior Staff Engineer, author, and advisor focused on practical reliability engineering, technical leadership, and production AI systems.

- **Website:** [alexewerlof.com](https://alexewerlof.com) — background, talks, podcasts, products, book, and advisory availability.
- **Book:** [*Reliability Engineering Mindset*](https://blog.alexewerlof.com/p/rem) — free online book bridging big-tech SRE theory and everyday engineering reality.
- **Blog & Newsletter:** [Alex Ewerlöf Notes](https://blog.alexewerlof.com) — long-form essays on SRE, Staff+ leadership, technical strategy, org architecture, and AI systems engineering.
- **AI Reliability Newsletter:** [ai5nines.com](https://ai5nines.com) — notes and lessons on building reliable production AI systems.
- **Interactive Tools:** [srvlvl.com](https://srvlvl.com) — the **Service Level Toolbox** (AI architecture assessment for finding SLIs, SLO-to-alert calculator, and uptime/error-budget calculator).
- **Code & Social:** [GitHub](https://github.com/alexewerlof) · [LinkedIn](https://www.linkedin.com/in/alexewerlof/)

---

## Contributing

Issues and PRs are welcome. Maintenance rules, quality gates and the release process live in **[`AGENTS.md`](./AGENTS.md)**.

---

## License & Terms of Use

Copyright © 2026 **Alex Ewerlöf**. Licensed under the **[Apache License, Version 2.0](./LICENSE)** (see also **[NOTICE](./NOTICE)**).

Under the Apache 2.0 terms:

- **You may** freely use, copy, modify, adapt, and distribute these skills — internally within your organization, in open-source projects, or in commercial products — with an express patent license grant.
- **You must** include a copy of the **[LICENSE](./LICENSE)** and retain attribution to **Alex Ewerlöf** (including the contents of **[NOTICE](./NOTICE)** and copyright headers) in any redistribution or derivative work.
- **You must** clearly state significant changes made to any modified files when redistributing derivative works.
- **No trademarks:** This license does not grant permission to use Alex Ewerlöf's name, brands, or product names beyond reasonable, customary attribution of origin.
- **No warranty or liability:** All skills, templates, and rubrics are provided **"AS IS", without warranty or liability of any kind**. You are solely responsible for how you evaluate, adapt, and apply them in your systems and organization.
