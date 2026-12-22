# Quality & Anti-Slop Audit Rubric (Tech Radar)

Run this audit when reviewing a proposed Tech Radar update (new blip or ring move) or auditing an organization's existing Tech Radar.

---

## Blockers (Must Fix Before Merging Update)

1. **Backed by a real problem or production experience (not hype)?**
   - *Fail if:* A new blip enters *Trial* or *Adopt* without a linked `decision-record` (or real internal production track record) explaining why existing *Adopt* options are insufficient.
2. **Clear operational owner named?**
   - *Fail if:* Nobody owns expertise, upgrades, or support guidance for a *Trial* or *Adopt* technology.
3. **Concrete, opinionated rationale written?**
   - *Fail if:* Blip description is copied vendor marketing copy (*"fast, scalable, next-gen platform"*) instead of stating **when to use it, when NOT to use it, and known internal trade-offs**.
4. **Clear migration target for every `Hold` / `Deprecated` blip?**
   - *Fail if:* Tells teams not to use X without pointing to what *Adopt* alternative they should use instead.
5. **`last_reviewed` date and movement status recorded?**
   - *Fail if:* Missing timestamps that allow catching stale entries.

---

## Warnings (Should Improve)

1. **Adopt-ring sprawl check:** Flag if multiple overlapping technologies sit in *Adopt* for the exact same niche without explicit disambiguation rules.
2. **Stale blips (> 12 months unreviewed) or perpetual Trials:** Flag items lingering in *Trial / Incubation* with no graduation decision.
3. **Machine-readability:** Ensure the radar is stored in structured CSV/JSON/Markdown so both visualizers and AI coding agents can parse it cleanly.
4. **Anti-slop check:** Cut generic industry descriptions anyone could Google; focus exclusively on *this organization's* actual experience, constraints, and links to internal docs/DRs.

---

## Audit Output Format

1. **Audit Verdict:** `READY TO PUBLISH` | `NEEDS REVISION (N blockers)`
2. **Blockers:** Missing DR links, missing owners, missing migration paths for *Hold* items, or hype-driven additions.
3. **Staleness & Sprawl Flags:** Overlapping *Adopt* choices or stalled *Trial* blips needing a graduation decision.
4. **Slop Cleanup:** Vendor-speak descriptions to replace with candid internal experience.
