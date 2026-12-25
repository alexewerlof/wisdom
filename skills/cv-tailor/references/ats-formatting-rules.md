# Workday & Modern ATS Parser-Safe CV Formatting Rules

Modern ATS parsers (Workday, Greenhouse, Lever, Taleo, Ashby) scramble fields or reject uploads when encountering non-standard delimiters, unescaped Unicode dashes, or prohibited characters. Apply every rule below unconditionally when generating a tailored CV.

---

## 1. Zero-Tolerance Prohibited Characters

The finished CV must contain **ZERO occurrences** of these 8 characters:
`<` `>` `[` `]` `"` `{` `}` `\`

- **No Markdown bracket links (`[text](url)`):** Format links cleanly in plain text:
  - `LinkedIn: linkedin.com/in/candidate-handle | Website: candidate.dev`
  - `Published: Zero-Downtime Broker Migration (candidate.dev/talks/broker)`
- **No angle brackets (`<`, `>`):** Never leave template tags or HTML.
- **No double quotes (`"`):** Use single quotes (`'...'`) or plain italics (`*...*`), e.g. `'You build it, you own it'`.
- **No curly braces (`{`, `}`) or backslashes (`\`):** Never escape symbols (write `$180k` or `180k USD`, never `\$180k`).

## 2. Zero Unicode Em-Dashes or En-Dashes

- **NEVER** use em-dash (`—`, U+2014) or en-dash (`–`, U+2013). PDF exports often map them to broken glyphs/ligatures that break ATS tokenization.
- **ONLY** use standard ASCII hyphen (` - `) or vertical pipe (` | `) surrounded by spaces.

## 3. Mandatory 2-Line Role Format (No Commas in Titles)

- **Never** combine Job Title and Company on one line (parsers guess the boundary wrong).
- **Never** put commas inside a Job Title (Workday splits on commas, turning `Staff Engineer, SRE` into company `'SRE'`). Use clean compound titles (`Staff SRE`, `Senior Staff Platform Engineer`).
- **Required format:**
  ```markdown
  ### Staff Backend Engineer
  **Northwind Cloud** | San Francisco, United States | Mar 2022 - Present

  ### Senior Software Engineer
  **Contoso Retail** | San Jose, United States | Jun 2021 - Feb 2022
  ```
  - Line 1: `### Standard Job Title`
  - Line 2: `**Company Name** | City, Country | Month YYYY - Month YYYY`

## 4. Clean Contact Header Isolation & Standard Section Headers

Isolate the contact block with `---` so contact details never bleed into the first role. Never merge `Profile & Key Skills` into one hybrid section. Use universally parsed H2 headings:

```markdown
# Candidate Full Name
City, Country | email@domain.tld | +1 555 010 0200
LinkedIn: linkedin.com/in/handle | Website: candidate.dev

---

## Professional Summary
3-4 sentence targeted executive summary grounded in candidate-profile.json.

## Core Competencies
* Category 1: Relevant skills using target JD vocabulary where accurate.
* Category 2: Relevant skills...

## Work Experience
...

## Education
* Degree Title | Institution Name | Sep 2010 - May 2014
```

## 5. Standardized Dates & Selective Links

- **Dates:** Always convert `YYYY-MM` from `candidate-profile.json` to `Month YYYY - Month YYYY` (e.g., `Mar 2022 - Feb 2026`) or `Month YYYY - Present` using ASCII hyphens. Never emit bare years (`2021 - 2022`) or seasons (`Fall 2021`).
- **Selective Links (`basics.links`):** Include `github` only when `include_when` matches hands-on coding/open-source roles; select at most 1–2 topic `blogs` whose `include_when` tags match the target JD.

## 6. Impact-First Bullet Discipline (1–2 Pages)

- Lead bullets with quantified outcomes from `candidate-profile.json` (`starls[].metrics` and `starls[].results`).
- Prioritize detailed coverage for recent, high-relevance roles/chapters from `experience[]`; as the presentation layer, condense or clamp together older (e.g., 10+ years old) or less-relevant roles into brief 1-line/compact summaries so the final CV fits cleanly on **1–2 pages**.
- Integrate JD keywords naturally inside genuine achievements — never keyword-stuff.

## 7. Pre-Delivery QA Audit Checklist

Before presenting the CV, verify and report briefly in chat:
1. **Groundedness:** Every role, title, date, tool, and metric matches `candidate-profile.json`.
2. **Zero Placeholders:** No `TBD`, `TODO`, `Date`, or missing fields.
3. **Zero Banned Characters:** Zero occurrences of `< > [ ] " { } \`, zero `—`/`–`.
4. **ATS Structure:** Strict 2-line role headers, no commas in titles, `Month YYYY` dates, isolated header above `---`.
5. **Strategic Highlights:** Top matched JD requirements + honest list of unrepresented JD requirements (with interview bridge notes).
