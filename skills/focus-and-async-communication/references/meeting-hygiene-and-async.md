# Meeting Hygiene, Meeting Budgets & Async Meetings

## 1. The Hidden Cost of Synchronous Meetings

Human time is finite; quality time is rare; **undivided attention** is rarest.
- Unproductive meetings burn ~15% of org-wide paid time (~35% for middle management, ~50% for upper management).
- Programmers and knowledge workers lose **10–15 minutes of recovery time** after every interruption — and planned meetings are interrupts too.
- Meetings are **not** inherently bad: they provide unmatched bandwidth for rapid back-and-forth dialogue, kickoffs, and resolving stuck disagreements. The dysfunction is defaulting to sync meetings for status updates, broadcasts, and linear reviews.

---

## 2. Meeting Budget (Borrowed from Frontend Performance Budgets)

Just as a 60 FPS animation caps computation at `16.6 ms` per frame (and `33 ms` on average CPUs), a **Meeting Budget** forces trade-offs: *to add a meeting, you must cut or shorten another*.

### Team / Organization Setup (2-Week Sprint Example)
Ask one concrete retrospective question: *"How much time can we spend in meetings per sprint and still deliver what we promised?"* Inspect calendars from past "good sprints" to calibrate by role (out of 80h / 2 weeks):
- **Engineers:** ~12h (**15%**, ~72 min/day)
- **Product Manager:** ~40h (**50%**)
- **Engineering Manager:** ~55h (**~70%**)

**Hard-Won Operational Rules:**
1. **Normalize guilt-free declines:** Make *"Sorry, that doesn't fit my meeting budget"* socially safe.
2. **Leave buffer for unpredictable meetings:** Shrink recurring ceremonies (standups, planning, retros) so incident postmortems, all-hands, and urgent cross-team calls don't blow the budget.
3. **Use ruthless timers:** Cap standups at `N × 2 minutes` (use a playful hand-raise signal when time expires); time-box every retro segment.
4. **Pilot org-wide if possible:** A team-only budget stops internal bloat (and spontaneously drives better async habits), but cannot repel external invites unless leadership sponsors the norm.
5. **Never police individuals like spreadsheets:** Use the budget as a shared diagnostic when someone feels overwhelmed — not a surveillance metric.

### Personal Level (Start Today Without Waiting for Permission)
When calendar cramming threatens sleep, health, or after-hours spillover:
- Set hard personal caps (e.g., **max 4 hours/day** and **max 10 hours/week**).
- Keep your calendar open ahead of time, and the moment a day hits its cap, block remaining hours with: **`Focus time: please don't interrupt with meetings`**.
- Explicitly block lunch and pre-/post-work boundaries to protect against cross-time-zone bookings.

---

## 3. Async Meetings (Borrowed from Message Queues)

Synchronous meetings suffer from **tight coupling** (like two services failing in cascade): everyone must focus simultaneously even during irrelevant agenda items, absent members fall out of the loop, loudmouths dominate airtime, and introverts/non-native speakers get squeezed out.

**Decouple collaboration with a queue — the Hybrid Async Meeting Protocol:**
1. **Optional Sync Kickoff:** Use high-bandwidth face time once to frame the mission and build rapport.
2. **Live Shared Document:** Move ongoing design, questions, and trade-offs into a structured live doc where people think, research, and comment asynchronously.
3. **Dedicated Async Channel:** Pair the doc with a focused Slack/Teams channel for quick unblocking dialogue.
4. **Meeting Strictly as Escalation:** Call a focused sync session *only* when comment threads stall or a contested decision needs rapid resolution — then **publish outcomes back to the channel and doc**.

**Honest Trade-Off:** Async yields **higher-thought-quality, more inclusive** input, but **takes longer to reach closure** in cultures that don't treat written channels as seriously as meetings. Expect deliberate nudging and clear deadlines until async habits mature.
