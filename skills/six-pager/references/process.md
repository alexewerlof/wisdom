# Six-Pager Process & Silent-Read Review

Working Backwards is an **iterative discovery discipline** — strong PR/FAQs commonly go through 3–10 drafts before ever being greenlit, and stopping a weak idea after 4 pages of writing is considered a major success (saving months of wasted engineering).

## Lifecycle & Statuses

```mermaid
stateDiagram-v2
    direction LR
    [*] --> DRAFT
    DRAFT --> REVIEW : Single-threaded author ready for Study Hall
    REVIEW --> ITERATE : Core gaps or weak assumptions found
    ITERATE --> REVIEW : Revised narrative
    REVIEW --> GREENLIT : Vision & economics approved -> proceed to PoC / PRD / TDD
    REVIEW --> STOPPED : Bet not compelling enough to fund
    DRAFT --> STOPPED : Invalidated during drafting
    GREENLIT --> [*]
    STOPPED --> [*]
```

| Status | Meaning |
| --- | --- |
| `DRAFT` | Author is researching data, shaping the customer narrative, and pre-testing tough Internal FAQs with peers. |
| `REVIEW` | Ready for a formal Study Hall silent-read review with leadership and cross-functional stakeholders. |
| `ITERATE` | Promising direction, but major questions (unit economics, customer pain, feasibility, scope) need sharper answers before funding. |
| `GREENLIT` | Initiative approved to proceed — typically handing off to a `poc` (to validate top risk), `prd` (scoped execution), `decision-record` (major trade-offs), and `tdd`. |
| `STOPPED` | Explicitly declined; archived so future teams can see why the bet was not pursued. |

## Running the "Study Hall" Silent-Read Meeting

1. **No slides, no presenting, no pre-read assumptions:** Distribute the document at the start of the meeting. Never assume busy executives read it beforehand.
2. **Silent reading block (15–20 minutes):** Everyone reads quietly from top to bottom and writes questions/comments in the margins (or inline comments). Check in with *"Does anyone need another 2 minutes?"* rather than *"Is everyone done?"*
3. **Structured critique (remaining 40 minutes):**
   - Start with **high-level strategic reactions** (is the customer problem real? is the bet compelling?) before diving into paragraph-level details.
   - Challenge **every ungrounded number, weasel word, and missing Internal FAQ**.
   - Keep tone intellectually rigorous and focused on the *idea*, never personal toward the author.
4. **Clear exit verdict:** End the session with an explicit status (`GREENLIT`, `ITERATE` with specific questions to resolve, or `STOPPED`) and publish notes back to the initiative's channel.
