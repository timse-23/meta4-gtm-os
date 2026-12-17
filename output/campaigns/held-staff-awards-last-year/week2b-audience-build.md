# Week 2B build: W1 Audience segments and Workflow

**Status:** PLAN 2026-12-17, approved by Timothy. Built in the Clay web app (route 3), checked by Claude through the API. Nothing built yet.

Course brief: Treford GTM Engineering Bootcamp, Week 2B (Sandra Uche): one Audience segment connected to a Workflow that enriches and routes records. Workspace 1378457 (Tim's Workspace). W1 tables: [clay-build.md](clay-build.md). Spec: [workflow-spec.md](workflow-spec.md).

## Why the web app

The Clay CLI and plugin do not run here. `/plugin` is not available in the VS Code extension, and the CLI package (`@clay-run/cli` 1.37.0) only installs on macOS and Linux (npm `EBADPLATFORM` on win32, 2026-12-17). Blocker recorded for faculty.

## Audience criteria (one sentence each)

- **Companies:** Nigerian companies with 51+ staff that held their own staff awards (long service, staff awards or year-end awards) in the last 24 months, found in the press (Google News) or on LinkedIn. Excluded: existing Meta4 clients (`Existing Client`) and duplicate entities that share a parent's domain (`Duplicate Entity`).
- **People:** HR, People and Talent leads (and, at 51-200 staff companies, the MD or Admin Manager) at those companies, located in Nigeria, at most 3 per large company and 2 per mid-size company. Excluded: junior titles, and people past the per-company cap.

Past events stay in: companies are contacted again 1 to 3 months before next year's event month (Timothy, 2026-12-17, tentative).

## How it maps to the frameworks

| Step | FETE / Jigsaw | SEA | What it is here |
|---|---|---|---|
| Find | Corner pieces: company domain, person LinkedIn URL | | W1 tables: Companies (Qualified view), People (W1 Recipients view) |
| Load | | | Table column "Create or update Audiences record" writes each row into Audiences |
| Segment | Edges: size, location, signal fields | Segment | Saved Audience segments filtered on the W1 fields |
| Enrich | Fill the gap the decision needs | Enrich | People: work email; Companies: an HR lead |
| Route | Transform into a status | Act | Audience field `W1 Status` = Ready for review / Needs research, one segment per value |

## Part A: load W1 records into Audiences (Clay table columns)

Audience fields to create (Audiences, Fields; or "create new field" inside the column's mapping):

| Entity | Field | Type | From W1 column |
|---|---|---|---|
| Companies | W1 Route | text | Route |
| Companies | W1 Event Month | text | Event Month |
| Companies | W1 Event Date | text | Event Date |
| Companies | W1 Signal Source | text | Signal Source |
| Companies | W1 Size Band | text | Size Band |
| Companies | W1 Qualified | boolean or text | Qualified |
| Companies | W1 Status | text | written by the Workflow |
| People | W1 Recipient | boolean or text | W1 Send |
| People | W1 Company Route | text | Company Route |
| People | W1 Persona | text | Persona |
| People | W1 Status | text | written by the Workflow |

A1. **Companies** table, view "Qualified (W1 signal)": add column **Create or update Audiences record**. Record type Companies. Lookup: domain (`Domain`), then LinkedIn URL. Fields: name, domain, LinkedIn URL and the Companies fields above (not W1 Status). Run on **1 row**; Claude checks the record and the cost, then you run the rest of the view.

A2. **People** table, view "W1 Recipients": same column, record type People. Lookup: LinkedIn URL (`LinkedIn Profile`). Fields: first name, last name, job title, LinkedIn URL, company domain, email (from `Work Email`, only where valid) and the People fields above. Run on 1 row, check, then the rest.

## Part B: segments

| Segment | Entity | Filter | Expected today |
|---|---|---|---|
| W1: Staff-awards signal companies | Companies | W1 Qualified is true | 24 |
| W1: HR leads at signal companies | People | W1 Recipient is true | 25 |
| W1: Ready for review (people) | People | W1 Recipient is true AND W1 Status = Ready for review | after the workflow |
| W1: Needs research (people) | People | W1 Recipient is true AND W1 Status = Needs research | after the workflow |

Check a sample of 5 records in each of the first two segments against the W1 tables.

## Part C: the Workflow (People segment first)

Trigger: Audience segment "W1: HR leads at signal companies" (People).

1. **Condition:** email is filled. Yes: go to step 4 with "Ready for review". No: step 2.
2. **Enrichment:** find work email (the providers on offer; Prospeo and LeadMagic found 12 of 13 in the table run), from first name, last name and company domain. Keep the Audiences record id from the trigger.
3. **Condition:** an email came back and its validation is "valid". Yes: "Ready for review". No: "Needs research".
4. **Write to Audiences** (update the triggering record by its record id): `W1 Status`, and `email` when found.

Expected from the table run: 13 Ready for review without spend; 12 enter step 2.

Company workflow (second, if time allows): trigger "W1: Staff-awards signal companies"; enrichment: find an HR or People lead at the company domain; lead found: Ready for review; none: Needs research; write `W1 Status`.

## Part D: test and evidence

- Cost before test: the table run cost 6.9 credits and 32 actions for 25 people (about 0.28 credits and 1.3 actions a row). The 12 rows needing step 2 are about 3.4 credits and 16 actions; Clay's own estimate in the workflow is the one to trust.
- Test on **1 record** first (one without an email), then the segment. Keep the workflow unpublished until the test is checked.
- Evidence: segment links, workflow link, the test run, and one record before and after (its W1 Status). Screenshots go in the course Build Log.

## Log

| Date | Step | Result |
|---|---|---|
| 2026-12-17 | Route | Plugin and CLI unavailable on Windows; web app chosen |
