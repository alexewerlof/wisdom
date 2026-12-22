# AI Coding Tool Selection & Cognitive Hygiene

---

## 1. The 2D AI Coding Tool Selection Matrix

Do not pick coding tools by social-media hype or vendor branding. Map your users along two axes (distilled from *GitHub Copilot vs. Google Antigravity*):

1. **Comfort reading & writing code:** Do you care deeply about **HOW** it is built (security, privacy, reliability, long-term maintainability), or are you fine stopping at **WHY** (problem) and **WHAT** (behavior)?
2. **Trust in AI:** Higher technical depth usually lowers blind trust (less looks like "magic") and demands tight inspection loops.

| User Profile | Best-Fit Tool Category | Examples | Watch Out For |
| --- | --- | --- | --- |
| **Low code comfort / High AI trust** *(Non-coders, PMs, quick throwaway demos)* | **Vibe-Coding Platforms** (code hidden as side-artifact) | Lovable, Bolt | Shipping unmaintained vibe code straight into regulated or long-lived production systems. |
| **High code comfort / High automation appetite** *(Terminal-first devs, async batching)* | **Agentic CLI Tools** | Claude Code, Copilot CLI, Gemini CLI | Runaway edits or destructive shell actions — run autonomous agents inside **VMs or isolated sandboxes**. |
| **High code comfort / Pragmatic verification** *(Professional software engineers)* | **IDE-Native AI Assistants** | VS Code + GitHub Copilot | Tools that bolt an agent manager onto an IDE and accelerate generation faster than a human can meaningfully review (**identity-crisis tools**). |

---

## 2. Six Production Criteria for Evaluating AI Coding Tools

Before standardizing an engineering org on any AI coding tool, score all 6 criteria:

1. **Clear Target Audience & Reviewable Cadence:** Does the UX support careful code diffs and human comprehension, or does it flood changes too fast to verify?
2. **Model-Agnosticism & Local SLM Support:** Can engineers switch freely across frontier models, use cost-saving "Auto" routing, and connect **local private models (e.g., Ollama / Qwen on internal GPUs)** when working on sensitive code?
3. **Transparent, Outcome-Aligned Billing:** Prefer clear per-request/outcome pricing (`premium requests` + explicit currency budget caps) over opaque credit pools shared with unrelated consumer apps (e.g., video generation draining your coding quota).
4. **Mechanically Enforced Mode Boundaries:** Verify distinct **Ask** (mechanically read-only — tool access to edit files/run shell is stripped, not just "politely prompted"), **Plan** (reviewable/commentable specs before coding), and **Agent** modes.
5. **Repo-Native, Version-Controlled Context:** Insist that plans, instructions, and skills live **inside the repository** (`AGENTS.md`, `SKILL.md`, markdown docs) rather than hidden in unsynced local dotfiles outside the repo/VM.
6. **Blast-Radius Isolation:** Any tool capable of autonomous terminal execution must support containerized/VM sandboxing (preventing accidental host filesystem wipes).

---

## 3. Cognitive Hygiene in the Age of AI (Anti-Brain-Rot Rules)

Distilled from *3 Levels of Writing*: *"In a world where everyone is busy rubbing AI all over their work, be the one who uses your brain."*

- **The immediate risk of AI isn't losing your job — it's cognitive atrophy.** Brains work like muscles; outsourcing all thinking is the cognitive equivalent of an ultra-processed food diet.
- **Take the stairs deliberately:** Regularly turn off autocomplete/copilot to force first-principles thinking and debugging. Use traditional search and read books/blogs to discover broader mental models than an LLM's averaged summary spoon-feeds you.
- **AI is a commodity and a bar-raiser:** When a tool becomes a commodity, **your human judgment is the differentiator**. If AI shrinks a 2-hour task to 10 minutes, don't coast for 1h 50m demanding 2-hour credit — reinvest the savings into deeper verification, sharper design, or cleaner architecture.
- **Never sell unedited synthetic output as your work:** Critical thinkers spot generic, sycophantic, insight-free AI prose instantly — destroying your credibility and creating negative writing productivity ($R > W$).
- **Protect human accountability and neurodivergent perspective:** AI cannot be held accountable; humans are. As RLHF pushes synthetic content toward bland statistical "normal," diverse and neurodivergent human perspectives become *more* valuable, not less.
