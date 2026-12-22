# The VSI Cargo Cult Audit Model

**Cargo culting** is imitating the superficial rituals of a successful practice without grasping the underlying causality, constraints, and trade-offs that made it work.

---

## 1. The VSI Framework (Three Elements & Their Accelerators)

| Element | What It Is | Accelerators (Red Flags) | How to Dismantle It |
| --- | --- | --- | --- |
| **V — Value Dominance** | Judging your org exclusively through another company's value system (*halo effect* / *authority bias*, e.g., worshipping ex-Google/Spotify/Amazon pedigrees). | Name-dropping (*"At Google we did…"*), slick decks, charismatic demonstration of high status. | Explicitly ban name-dropping in debates. Ask: *"What trade-offs did that company make? Where are they worse than us, and what unique advantages do we have?"* |
| **S — Shallow Understanding** | Copying the **WHAT** while skipping **WHY** and **HOW**; treating idealized conference talks, blog posts, or books as universal truth. | Charismatic leaders, lazy practitioners, blocked feedback loops, **Law of the Instrument** (*golden hammer* from prior employer). | Demand concrete causality in *your* context. Gather **multiple opposing views** (*Perspective* over *Perception*). Separate presentation/confidence from substance/competence. |
| **I — Imitation & Rituals** | Going through superficial ceremonies, roles, and processes — especially commercialized prepackaged frameworks. | False hope, lack of education, populist leadership manufacturing **fake alignment**, punishing dissent. | Protect **organizational truth-tellers** who call out dumb rituals. Test any borrowed idea via a small, falsifiable pilot in one corner of the org before scaling. |

---

## 2. Common Engineering & Organizational Cargo Cults

- **Design-Pattern & Rewrite Cults:** Blindly forcing SOLID, DRY, functional programming, or a 6-month Rust rewrite onto a simple CRUD app after an inspiring meetup/talk → adds complexity, raises hiring bar, creates new bugs.
- **Infrastructure Hype Cults:** Migrating small workloads to Kubernetes (ignoring cluster babysitting toil) or rushing all-in/all-out of cloud without measuring real TCO and lock-in.
- **Commercial "Agile" & Org Cults:** Buying **SAFe** (waterfall repackaged for profit) or copying the **"Spotify Model"** (which Spotify itself evolved past) expecting Google/Spotify outcomes under totally different margins and talent bars.
- **Governance Cults:** Copying ADRs, Tech Radars, OKRs, DORA dashboards, or Technical Committees as bureaucratic checkboxes without shifting ownership, trust, or feedback loops.
- **Book-as-Bible & Infocrastination Cults *(Slow Reading check)*:** Reading one bestseller (e.g., Marty Cagan, OKR books) and immediately declaring *"our org is too immature"* — or endlessly reading books as a safe buffer to avoid taking hard, contextual action. Ask two grounding questions:
  1. *Is our org/tech objectively broken, or did I just discover one author's subjective lens?*
  2. *Even if valid, does the book's exact prescription fit our business model, budget, and talent bar?*

---

## 3. Healthy Remix vs. Cargo Cult

Everything in software engineering is a remix — borrowing ideas (like ADRs or SLOs) is smart **when** you:
1. Diagnose *your* root problem first (`tech-strategy`).
2. Adapt the mechanism to *your* constraints (Fit Practice, not copy-paste).
3. Vet assumptions transparently in a **`decision-record`** where dissenters can punch holes.
4. Pilot incrementally on one willing team and measure honest ROI before expanding.
