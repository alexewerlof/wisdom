# ADR Tooling Evaluation

ADRs are a format, but tooling determines whether they scale org-wide.

> **Rollout tip:** Never bikeshed tooling during a single-team pilot. Prove the format with an accessible tool first; evaluate formally when scaling (even as an early ADR).

## Core Assumptions

1. Single sub-org tools — or costly per-seat licenses / manual provisioning for thousands of staff — won't scale company-wide.
2. Maximizing exposure **during discussion (`DRAFT`/`PROPOSED`)** drives stronger decisions.
3. Async collaboration on the doc cuts meetings and protects focused work.

## 18 Weighted Requirements (Priority Order)

1. **Async collaboration** during discussion.
2. **Access control:** Corporate SSO (never accidentally public → prevent IP leaks); org-wide read & comment; Owner/Contributor write control.
3. **Templates:** Consistent layout (*"seen one ADR, seen them all"*).
4. **Grouping (labels/tags):** Filter 100s of ADRs by team, cluster, tier, status regardless of ID.
5. **Search & filter:** By product, tech, owner/role, date, status, tier.
6. **WYSIWYG editing:** Non-engineers (PM, EM, UX, business) contribute without raw Markdown.
7. **Inline images** between paragraphs.
8. **In-place editable diagrams:** Avoid static screenshot re-export loops.
9. **Tables** for comparisons and risk matrices.
10. **Inline section commenting** (not bottom-of-page dumps).
11. **Resolvable comments** to keep feedback legible.
12. **Document locking / immutability** once commenced (`APPROVED`/`REJECTED`/`CLOSED`).
13. **Automation hooks:** Auto-create `#adr-XXX`, invite contributors, sync status tags, lint.
14. **Auditability / version history:** Track *who changed what/when*.
15. **Mobile / phone support** away from desk.
16. **Offline editing** for long docs.
17. **Implementation status & driver tracking** post-approval.
18. **Multi-form-factor support:** Reading (diagram zoom/pan), editing, commenting across phone/tablet/laptop/monitors.

## 7-Platform Comparison

| Platform | Pros | Cons |
| --- | --- | --- |
| **1. Notion** | Snappy UX on small docs; good search; database/table views for filterable master catalog (status/tier/owner). | Block-mover UX lags on long structured docs at scale; weak cross-workspace tags; login glitches; costly enterprise SAML SSO (~\$20/user/mo → prohibitive at 15,000+ staff) + manual provisioning; no native approval flow (live edits). |
| **2. GitHub (Markdown + PRs)** | Easy CI automation (auto-channels, spellcheck, lint, checks); scoped PR suggestions reviewed by coordinator vs. 20+ live editors; [Mermaid.js](https://mermaid.js.org/) diagrams; atomic Tech Radar + ADR merges. | Code-line PR UX clunky for long prose; Git/Markdown barrier for non-engineers (PM/UX/business); repo-local Tier 4 ADRs lose longevity/discovery when app repos split, archive, or rewrite. |
| **3. Confluence** *(Self-Hosted / SaaS)* | Proven at ~1,700-engineer scale with disciplined labels; strong cross-space tags; rich macros (status dashboards, global ADR archive, initiative views); strong diff/revert/watch history; editable diagram plugins + auto-resolving Jira/ADR links. | Weak native search at volume; org stigma around stale/siloed spaces creates resistance. |
| **4. Microsoft Word** *(Standalone / OneDrive)* | Mature WYSIWYG; smooth native Windows/macOS/iOS/Android clients; pairs with OneDrive/SharePoint. | Bloated unrelated formatting; **no native Linux client** (alienates Linux engineers); weak browser UX on Linux. |
| **5. Google Docs** *(Workspace)* | Strong real-time editing & inline comments (incl. mobile); inline diagrams (Google Drawings + admin add-ons). | License fragmentation if not on Workspace; *"Request access"* friction blocks open discovery; weak folder catalog (no dynamic label views); weaker diff/revert/watch; lighter Jira/diagram integration. |
| **6. SharePoint + Word Libraries** | \$0 extra cost in M365 orgs (universal access); templates, sort/filter, mandatory metadata content types; auto-IDs + hooks (`#adr-N` channels); Track Changes controls edits; avoids nested sub-pages. | Clunkier commenting than web-first tools; poor web Word UX & no native Linux client; templates drift structurally over time. |
| **7. Discourse** *(Forum)* | Built for deep, long-lived transparent async debate (anti-silo); surfaces active ADRs in regular reading flow; low/no per-seat cost self-hosted. | "Wiki post" thread, not standard doc; no inline section comments (replies only); hard to keep sensitive drafts private; VPN friction self-hosted. |

## Key Trade-Offs & AI-Agent Discoverability

- **Pre-decision collaboration > archiving:** Highest ROI is discovering and collaborating on active `DRAFT`/`PROPOSED` ADRs, not archiving settled ones.
- **Suggestion flow > open live editing:** Reviewable edits (PRs, Track Changes, Suggestion Mode) scale better than 20 simultaneous WYSIWYG writers.
- **Separate media by bandwidth:** Whiteboards (Miro) + sync for brainstorming; dedicated chat (Slack/Teams) for async debate; ADR tool anchors the written artifact.
- **Public-by-default vs. draft anxiety:** Early visibility feels scary initially, yet engineers already work openly in PRs and Tier 4 has low exposure.
- **Security / IP leak risk:** Treat accidental external exposure as a first-class threat in tooling risk assessment.
- **AI & coding-agent discoverability (dual audience):** Keep finalized DRs accessible as **plain Markdown** (synced to Git or exposed via internal MCP/search index) so historical decisions act as live guardrails stopping humans and AI agents from undoing deliberate architectural choices.
