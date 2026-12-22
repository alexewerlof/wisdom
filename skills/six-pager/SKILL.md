---
name: six-pager
description: >-
  Amazon Working Backwards Six-Pager narratives and PR/FAQ (Press Release plus
  External and Internal FAQs). Use when pitching a major new product, strategic
  bet, or org proposal from the future customer backwards, running a silent-read
  Study Hall review instead of slide decks, or stress-testing drafts for weasel
  words and AI slop.
---

# Six-Pager & PR/FAQ (Working Backwards)

The **Six-Pager** and **PR/FAQ** replace superficial slide decks with rigorous written narratives that test the **customer end-state and business mechanics** *before* funding or implementation begins.

- **PR/FAQ (Working Backwards):** For a **new product, service, or customer-facing bet** — a ≤ 1-page future **Press Release** + ≤ 5 pages of brutally honest **External (Customer) & Internal (Leadership) FAQs**.
- **General Six-Pager Narrative:** For a **strategic plan, business review, or org proposal** — ≤ 6 pages of causal prose across Context/Objective, Tenets, Current State, Future Plan, Metrics/Economics/Trade-offs, and Risks.

## Core Philosophy

### Hard Review Gates

- **Work backwards from the customer.** Start with concrete launch-day customer pain eliminated and measurable before/after outcome — never from *"we have cool tech X"*.
- **Hard ceiling ≤ 6 pages prose + Silent-Read Study Hall (NO PowerPoint slides).** Reject slide decks and bullet dumps; narrative sentences expose fuzzy logic. Push financial models, raw tables, and wireframes to the **Appendix** (the main ≤ 6-page body must stand alone; shorter is better). Start every review meeting with **15–20 minutes of silent reading ("Study Hall")** and margin notes — zero slide presentations, zero relying on pre-reads — then spend the remaining time grilling the hardest assumptions.
- **Ruthlessly cut weasel words & marketing fluff.** Ban empty hype: *"thrilled to announce"*, *"revolutionary"*, *"next-generation"*, *"seamlessly"*, *"synergy"*, *"best-in-class"*, *"significantly"*, *"unprecedented"*, *"empower"*, *"unlock"*, *"delightful"*, *"soon"*. Demand concrete customer behaviors, dates, and bottom-up numbers (tag unverified figures `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]`).
- **Both External AND Internal FAQs (zero softballs):**
  - **External (Customer) FAQs:** Pricing/value vs. top alternatives, workflow/data migration friction, explicit limitations/where it will *not* work, and security/privacy/data ownership.
  - **Internal (Skeptical CFO/CTO) FAQs:** Bottom-up addressable impact, unit economics/P&L and ongoing ops cost, *why now & why us* (vs. buy/partner/do nothing), top 3 failure modes + early detection, opportunity cost (what we explicitly won't do), and smallest irreversible de-risking step (`poc`).
- **Single-threaded author & explicit Ask.** One named author owns the argument and states the exact funding/decision requested. When auditing a draft, **always include a concrete tightened prose rewrite** showing how to replace fluff with specificity.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Document Ecosystem** | [document-ecosystem.md](./references/document-ecosystem.md) | `~881 tok` | Choosing between `six-pager`, `prd` (incremental feature), `decision-record`, or `poc`. |
| **AI-Era Guidelines** | [ai-era-guidelines.md](./references/ai-era-guidelines.md) | `~722 tok` | Preventing AI-generated PR hype and enforcing falsifiable prose. |
| **Templates (PR/FAQ & 6-Pager)** | [template.md](./references/template.md) | `~1,372 tok` | Drafting a full Working Backwards PR/FAQ or General Six-Pager with 30s Initiative Card. |
| **Process & Study Hall** | [process.md](./references/process.md) | `~631 tok` | Running `DRAFT` → `REVIEW` → `GREENLIT` \| `ITERATE` \| `STOPPED` and facilitating Study Hall. |
| **FAQ & Pitfalls** | [faq.md](./references/faq.md) | `~875 tok` | Handling weasel words, softball FAQs, executive pushback, and post-greenlight handoffs. |
| **Quality Rubric** | [rubric.md](./references/rubric.md) | `~674 tok` | Auditing a PR/FAQ or Six-Pager objectively before Study Hall review. |

## Workflow: Drafting or Stress-Testing a Six-Pager / PR/FAQ

1. **Verify format fit & variant.** Route incremental features on existing products to `prd` and single architectural trade-offs to `decision-record` *(Ecosystem map: [document-ecosystem.md](./references/document-ecosystem.md))*. Pick **PR/FAQ** for new products or **General Six-Pager** for strategic/org plans.
2. **Audit or interview against hard gates:**
   - Quote every weasel word / buzzword and demand concrete customer segment, pain, and before/after metric (`[DATA NEEDED]` where absent).
   - Enforce **≤ 6 pages narrative prose** (PR ≤ 1 page) and reject slide decks in favor of the **15–20 min silent-read Study Hall** protocol *(Facilitation guide: [process.md](./references/process.md))*.
   - Demand tough **External (customer)** AND **Internal (leadership)** FAQs covering pricing, limitations, unit economics, opportunity cost, and top 3 failure modes.
3. **Deliver verdict, tightened rewrite & hard Q&A.**
   - *When auditing:* Lead with verdict (`READY FOR STUDY HALL REVIEW` | `NEEDS REVISION` | `WRONG FORMAT`), flag blockers & weasel words, provide a **concrete tightened prose rewrite** with `[DATA NEEDED]` slots, specify the Study Hall meeting format, and list 3–5 toughest executive questions.
   - *When drafting:* Follow the 30-Second Initiative Card + PR/FAQ or 6-section narrative *(Full template: [template.md](./references/template.md))*. Once `GREENLIT`, hand off execution to `poc`, `prd`, `decision-record`, and `tdd`.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
