# Tech Radar Process & Operating Cadence

The real value of a Tech Radar is **not** the circular graphic — it is the honest cross-team engineering conversation required to curate it and keep it aligned with reality.

## 1. Bootstrapping Your First Radar (4 Steps)

1. **Inventory reality, not aspirations:** Start by listing what teams *actually* run in production today (including painful legacy tech that belongs in *Hold/Deprecated*). Never publish a fantasy radar full of buzzwords nobody operates.
2. **Keep v1 small (25–50 blips):** Focus on high-leverage choices where teams frequently ask *"what should we use?"* Skip obvious universal basics (e.g., "Git" or "HTTP") unless there is a specific organizational stance to clarify.
3. **Hold one cross-org curation workshop:** Bring together Staff+ engineers, platform/SRE leads, and product-team engineers to debate ring placements and write concise, honest descriptions.
4. **Publish openly & link into workflows:** Embed the radar in onboarding docs, internal developer portals, `tdd` templates, and AI coding-agent workspace rules.

## 2. Ongoing Maintenance (Two Loops)

- **Event-driven updates (Continuous):** Whenever an approved `decision-record` selects a new technology for incubation, promotes a proven tool to *Adopt*, or deprecates an older tool to *Hold*, update the radar file as part of the DR's Action Points.
- **Periodic review workshop (Quarterly or Bi-annually):**
  - Review every blip whose `last_reviewed` date is older than 6–12 months.
  - Check every *Trial / Incubation* blip: **promote to `Adopt`**, **demote to `Hold`**, or explicitly extend the trial with a `poc` / `decision-record`. (Never let trials linger forever!)
  - Prune blips that are completely retired from production or so ubiquitous they no longer guide decisions.
