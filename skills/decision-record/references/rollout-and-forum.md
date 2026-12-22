# Organizational Rollout & ADR Forum

ADR adoption is as much culture and ergonomics as templates. Pair incremental rollout with a tight sync escalation protocol.

## Organizational Rollout

### Pilot First & Calibrate

- **One pilot team, organic expansion:** Adapt the thin process to org culture, size, leadership style, and communication norms. **Avoid cargo-culting** external playbooks.
- **Strong examples before mandate:** Publish a handful of high-signal ADRs in the pilot to build organic pull before org-wide rollout.
- **No upfront tooling bikeshedding:** Don't spend months picking an enterprise tool before proving the format. Use an already-accessible tool in the pilot; evaluate formally when scaling (even as an early ADR — [Tooling Evaluation](./tooling.md)).
- **Calibrate *X* months / *Y* teams:** Start with **large *X* and *Y*** ([Policy](./governance-and-process.md#policy)) so early ADRs are obviously high-value without paperwork fatigue. Lower gradually as async writing maturity grows while guarding against over-documentation.

### Five Rollout Risks & Mitigations

| Risk | Failure Mode | Mitigation |
| --- | --- | --- |
| **1. Making ADRs too expensive** | Effort outweighs problem value; adoption collapses. | Enforce [when-to-use heuristics](./faq.md#when-should-i-create-an-adr-when-is-an-adr-unnecessary) + [tiered approvals](./governance-and-process.md#tiers). |
| **2. Weaponized transparency** | Open review stalls/kills initiatives; teams hide choices until coding. | Set explicit **Comment due dates** and **Decision due dates** in metadata. |
| **3. Async friction ("cold ADRs")** | Reviewers ignore/forget docs; progress stalls. | Practice async review as an org skill; diagnose [cold ADRs](./faq.md#what-if-no-one-gives-feedback-cold-adr). |
| **4. False sense of safety** | Leadership assumes all key choices are visible while critical ones bypass ADRs. | Enforce [Policy](./governance-and-process.md#policy) at decision discovery + capture bypassed/prior choices via [retrospective ADRs](./faq.md#what-is-a-retrospective-adr). |
| **5. Broken window effect** | Routine skipping signals optional theater. | Stay disciplined while continuously removing process friction. |

## ADR Forum

Focused sync escalation for a `PROPOSED` ADR with one goal: **make a decision** (`APPROVED`, `REJECTED`, `CLOSED`) or **write enough clarity into the ADR** to move decisively closer.

### Timing & Participants

- **When:** Schedule once initial async feedback slows and status reaches `PROPOSED`. Anyone may suggest it; **Owner** schedules and convenes participants. *(Heated `DRAFT` threads may use a smaller working meeting — not the Forum — if outcomes are written back to the ADR and channel.)*
- **Who:** **Approver(s)** (mandatory), **Owner(s)** (mandatory), **Contributors** (optional, by relevance only).
- **No spectators / curiosity attendees:** Meeting quality falls inversely with headcount (worse on video in distributed orgs) while cost rises. Async work and transparency mean nobody needs the meeting just to stay informed — the ADR and public channel serve that role (if transparency lapses, flag it in-channel and ping Owner).

### 10-Minute Silent-Read Protocol

1. **Silent read (10 min):** Everyone reads the ADR and comments at start (prior async commenting encouraged). Close early if done: *"Let's take 10 minutes to read, and let me know if you finish sooner."*
2. **Check-in prompt:** Ask ***"Is there anyone who needs more time?"*** — never *"Has everyone read it?"* (avoids peer pressure and universal affirmation).
3. **Recap & debate:** Owner summarizes briefly and drives unresolved trade-offs, conflicting views, and heated debates.
4. **Defer async-friendly items:** Push anything answerable in chat without long threads back to the channel.

### Deadlock Handling

Most prepared ADRs pass with minor tweaks. If stalled:
- **No clear winner:** Problem is under-defined or lacks empirical data → run a time-boxed Proof of Concept (`poc` skill — [Document Ecosystem](./document-ecosystem.md); see [6 ways Staff Engineers help reach clarity](https://alexewerlof.medium.com/6-ways-staff-engineers-help-reach-clarity-963c1878accb)).
- **Deep technical argument hijacks Forum:** Park out-of-scope debates to async or a working session; if decision-critical, resolve offline with concerned parties and book a follow-up Forum.

### Moderator Rules

- **Attach Forum guide to calendar invite** so attendees arrive aligned on protocol.
- **Most controversial questions first** — spend sync bandwidth on real disagreements.
- **Strong opening prompts:** *"Are there any alternatives missing from this ADR?"* and *"What is the most important thing to discuss to get closer to a decision?"*
- **Balance airtime:** Invite quieter voices; block loudest voice from dominating.
- **Edit ADR live — lightly:** Record clarity in real time without letting wordsmithing hijack discussion.
- **Hard fights live, easy ones async:** Return low-friction comments to chat.
- **Don't force premature calls:** Follow-up Forums are fine unless time is a documented constraint.
- **Publish outcomes immediately to `#adr-XXX`:** Post decision + highlights right after the Forum so non-attendees never feel left out (preventing defensive meeting bloat).
