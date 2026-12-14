# Meta4 Outbound GTM System

**Created:** 2026-12-10. Status: DRAFT design, WORK IN PROGRESS. Owner: Timothy Aderogba (GTM Systems / Operations).
**Built from:** `context/icp/signal-matrix.md`, `context/icp/ready-made-awards-icp-draft.md`, `context/positioning/`, `context/messaging/facts.md`, `output/campaigns/campaign-strategy.md`, `CLAUDE.md`.
**Scope:** cold outbound for Ready Made Awards (Lagos first), email and LinkedIn. INFERRED = a design choice not yet proven by results. [TBD] = unknown, to fill after first runs. No volume or rate below is a measured result.

**Miro board:** [Meta4 Solutions GTM System](https://miro.com/app/board/uXjVEEX9WEM=/) (flow chart of the 12 steps below, drawn 2026-12-10; layout source in `diagrams/gtm-system.svg`).

## The flow at a glance

```
1 Context OS -> 2 Signals -> 3 Find companies -> 4 Enrich -> 5 ICP fit check -> 6 Route by segment
   -> 7 Find people -> 8 Find + verify emails -> 9 Sequence (email + LinkedIn) -> 10 Replies
   -> 11 CRM -> 12 Weekly feedback loop -> back to 1
```

## Tools

| Tool | Role | Status |
|---|---|---|
| Claude Code + this repo | Context OS, skills, specs, copy, QA | Live |
| Clay | Signal sourcing (HTTP, Find Jobs, Find People, Find Companies, Google Maps), enrichment, AI columns, routing | Live (workspace access via `tools/rex`) |
| Treg (MCP `treg`) | Pay-per-call data: LinkedIn, jobs, people, email find and verify | Connected in `.mcp.json`; sign-in and Nigeria coverage test pending |
| Google News RSS | Press signals (S1) | Free, no account |
| Leadash (MCP `leadash`) | Email sending, sequences, LinkedIn automation, reply inbox | Connected 2026-12-10. Meta4 sending pool: award.com.ng, metai.com.ng, creatv.com.ng |
| MailReach | Inbox placement tests (`leadash-inbox-placement-test`) | Needs API key in `.env` and Python |
| LinkedIn (Timothy's profile) | Connection requests and DMs | Connected in Leadash Prospector 2026-12-10 (warm-up week 1: 10 invites a day, 25 a week, 20 messages a day) |
| HubSpot | CRM of record: contacts, companies, deals, pipeline | Chosen 2026-12-10; setup pending (claude.ai HubSpot connector needs authorization) |
| Google Sheets | Stand-in CRM and reporting until HubSpot is set up | Live |

---

## 1. Context OS

**What happens:** every campaign reads the same source of truth before any list or copy is made: company facts, ICP, positioning, approved claims, signal matrix, learnings.
**Tool:** this repo (`CLAUDE.md`, `context/`, `knowledge-base/`), Claude Code skills.
**Files:** `context/messaging/facts.md` (only source of names, numbers, claims), `context/icp/signal-matrix.md`, `context/positioning/`, `knowledge-base/learnings/`, `weekly-priorities/`, `work-log/`.

| Decision | Answer leads to |
|---|---|
| Is the claim, client name or number in `facts.md` and APPROVED? | Yes: usable in copy. No: placeholder `[TBD]`, ask Timothy, add with source once approved. |
| Is the fact internal only (`context/docs/research/*internal*`)? | Yes: never in copy, never in the public repo, never in a Treg or Clay call. No: cite its source file. |
| Has a campaign result changed what we believe? | Yes: update `knowledge-base/learnings/` and the affected context file in step 12. No: no change. |

## 2. Buying signals

**What happens:** always-on jobs detect companies with a reason to buy now. Signals and scores are in `signal-matrix.md` Matrix 2.
**Tools:** Clay HTTP column on Google News RSS (S1h staff awards, S1o galas, distributor awards keyword set for H2); Treg or Apify for LinkedIn posts (S2); Clay "Find Jobs" or Treg job providers (S3); Clay "Find People" start date (S4); Clay lookalikes (S5); CIPM winner pages (S6).
**Cadence:** press and LinkedIn weekly; jobs weekly; new leaders monthly (workflow-anatomy periodicity). INFERRED until volumes are known.

| Decision | Answer leads to |
|---|---|
| Does the signal name a specific company and event? | Yes: write a signal row (company, event, date, URL, signal id). No: discard (no story, no timing). |
| Is the event date in the past 18 months (staff, distributor) or next 6 weeks (galas)? | Yes: keep. No: discard, or park in a "next year" list keyed to the month. |
| Is the source a sponsored or company-published piece? | Yes: keep but use only the event fact, not quoted figures. No: keep. |
| Signal type: S1/S2 (event) vs S3/S4 (people) vs S7 (TAM) | Event: signal-led campaign (C1, C2). People: secondary flag or W3. TAM: control campaign (C3, C4). |

## 3. Find companies

**What happens:** turn signal rows and TAM filters into one Companies table, deduplicated.
**Tool:** Clay Companies table (per `build-clay` skill); sources: signal rows, Clay "Find Companies" (Lagos, 201 to 5,000 staff, target industries), Google Maps (agencies, venues).

| Decision | Answer leads to |
|---|---|
| Can the company be matched to a domain and LinkedIn page? | Yes: continue. No: Claygent lookup once; still no: drop (cannot enrich or email). |
| Already in the table, CRM or a live sequence? | Yes: merge signal onto the existing row, do not re-add. No: add. |
| Existing client (UBA, Heirs, First Bank, Wema, Providus, Huawei, Red Bull, Carry1st, other past buyers)? | Yes: route to warm list (#19), not cold. No: continue. |
| Found by a signal and by the TAM search? | Signal wins (dedupe order C1 > C2 > C3 > C4). |

## 4. Enrichment

**What happens:** add the fields the fit check, routing and copy need, nothing more.
**Tool:** Clay enrichments and AI columns (prompts via `prompt-builder`); Treg for gaps.
**Fields:** HQ city, headcount, industry, website summary, signal details (event name, month, award categories, service bands), approved proof match by industry, last year's events (H2 calendar).

| Decision | Answer leads to |
|---|---|
| Does the field change a decision or a line of copy? | Yes: enrich. No: skip (cost control). |
| Paid column: has it been proven on one qualifying and one rejected row? | Yes: run on the batch within budget (`calculate-costs`). No: test first (`import-clay-table` rule). |
| AI column output empty or low confidence? | Route row to the fallback copy path, do not invent. |

## 5. ICP fit check

**What happens:** a pass/fail gate before any person is found, so no credits are spent on poor fits.
**Tool:** Clay formula columns.

| Check | Pass | Fail leads to |
|---|---|---|
| HQ or major office in Lagos (H1); Nigeria (H2) | Continue | Park in "later geographies" list |
| Headcount 200+ (HR cells; W1 from 51+ by LinkedIn size range, Timothy 2026-12-10); any size (organisers, agencies) | Continue | Drop from HR cells; agencies route to C4 |
| Industry in target list or organiser type | Continue | Drop, unless a strong event signal (then manual review) |
| Not a competitor or award vendor | Continue | Drop |
| Not on suppression list (unsubscribed, bounced, asked not to be contacted) | Continue | Drop permanently |

## 6. Routing by segment

**What happens:** each passing company gets one campaign cell, segment and angle, which decides persona, copy path and channel.
**Tool:** Clay routing columns, per the workflow spec from `/build-workflow-spec`.

| Decision | Answer leads to |
|---|---|
| Event signal (S1h/S2) on an employer | C1, W1: "held staff awards last year" angle, email + LinkedIn |
| Gala signal (S1o) | C2, W2: "your gala date" angle, email + LinkedIn |
| New HR leader (S4) and no event signal | W3: "first year-end in the role" angle |
| Distributor awards signal (H2) | W-H2 #13: P5 Sales / Trade Marketing, distributor angle |
| TAM only | C3 (HR) or C4 (agencies, associations), email only |
| Segment S-A1 to S-A5 | Pick approved proof by industry: banks/insurance UBA or Heirs; tech Huawei; brands Red Bull or Carry1st |
| A/B batch assignment | Alternate batches C1 vs C3 so the signal-led vs TAM test stays clean |

## 7. Find people

**What happens:** find 1 to 3 buyers per company by persona.
**Tool:** Clay "Find People" (People table); Treg people search as a gap fill.

| Decision | Answer leads to |
|---|---|
| Persona for the cell | HR cells: P1 first, P2 second. Organisers: P3, then P4. Distributor: P5. |
| More than 3 matches? | Keep the most senior P1 plus one P2; cap at 3 per company. |
| No match for the primary persona? | Try the secondary persona; none: route the company to a "find via LinkedIn" manual list for Timothy or drop. |
| Person is a past Meta4 buyer at a new company? | Route to #20 Champions (warm), not cold. |

## 8. Find and verify emails

**What happens:** get a deliverable work email for each person.
**Tool:** Clay email waterfall or Treg `treg.people.email.find` with `X-Treg-Route-Verify: true` and `X-Treg-Route-Domain-Match: strict`; verification by `treg.people.email.verify` or the Clay verifier.

| Decision | Answer leads to |
|---|---|
| Email found on the company's domain? | Yes: verify. Off-domain (likely former employer): discard. |
| Verify result `valid` | Load to Leadash. |
| `accept_all` / catch-all | Flag `catch_all = true` and hold for re-verification with a second verifier (Treg or Clay) before loading. Still catch-all after re-check: LinkedIn-only touch. (Timothy, 2026-12-10) |
| `invalid` or none found | LinkedIn-only touch, no email. |
| Batch spend above the agreed budget? | Stop and ask Timothy before continuing (Treg repo rule). |

## 9. Sequence (email and LinkedIn)

**What happens:** approved copy goes out in batches from warmed Leadash inboxes, with LinkedIn touches from Timothy.
**Tools:** `/build-workflow-spec` (structure) then `/campaign-copy` (copy), `campaign-qa` (Option L, Leadash checks), `leadash-inbox-placement-test`, Leadash for email sending and LinkedIn automation (Meta4 sending pool: award.com.ng, metai.com.ng, creatv.com.ng; 30 a day per inbox in Leadash).
**Copy rules:** Leadash syntax `{a|b}` and `{{custom:field}}`; facts from `facts.md` only; no em dashes; no competitor names; no discount framing in cold copy (custom quotes and 2027 offers may include discounts and bundles, Timothy 2026-12-14); sender Timothy Aderogba, GTM Systems / Operations Engineer, Meta4 Solutions.
**Shape (INFERRED, set per spec):** signal-led: email day 1, LinkedIn connect day 2, email day 4, LinkedIn DM after accept, final email day 8. TAM: 3 emails, no LinkedIn.

| Decision | Answer leads to |
|---|---|
| Is the workflow spec STRUCTURE-APPROVED and copy approved? | Yes: build in Leadash. No: back to `/build-workflow-spec` or `/campaign-copy`. |
| Did `campaign-qa` pass (variables filled, spintax valid, no banned words)? | Yes: ask Timothy to launch. No: fix and re-run QA. |
| Did the inbox placement test give KEEP for the sending pool? | KEEP: send. MARGINAL: send small batches and retest. KILL: pause pool, fix infrastructure. |
| Timothy approved launch? | Yes: launch batch. No: wait. (Ask before any create, launch or send.) |
| Holiday dates (25, 26 December, 1 January)? | Do not schedule sends on those days. INFERRED. |

## 10. Reply handling

**What happens:** every reply is classified the same day and gets a set next step.
**Tool:** Leadash inbox (reply features to confirm via the MCP); Timothy replies; Claude drafts replies from `facts.md` on request.

| Reply type | Next step |
|---|---|
| Positive (wants designs, price, mockup, call) | Reply within the working day with catalogue or mockup offer; log as opportunity in CRM; stop sequence. |
| Question (price, lead time, delivery, minimum) | Answer from `facts.md` only (NGN 20,000, branding included, 24 to 72 hours, no minimum, delivery extra or free VI pickup); stays an opportunity. |
| Custom request (statement trophy, unique design) | Hand to the custom track: 2 to 3 weeks, quoted per brief; log as custom opportunity. |
| Referral ("talk to X") | Add X as a person, send a short referral email naming the referrer; stop the original sequence. |
| Not now / next year | Tag the month; route to H2 (#11, #12) or next season's list. |
| Wrong person, no referral | Stop; try the secondary persona once. |
| Unsubscribe or "do not contact" | Suppress company-wide or person-only as asked, immediately. |
| Out of office | Let the sequence continue; adjust if the return date is after the last step. |
| Bounce | Suppress the address; log to the bounce count for the step 12 review. |

## 11. CRM

**What happens:** every opportunity and outcome is recorded once, so results feed back into targeting.
**Tool:** HubSpot is the CRM of record (companies, contacts, deals). Google Sheets (Pipeline tab) is the stand-in until HubSpot is set up; migrate the sheet into HubSpot when it is ready. Same fields and stages in both.
**Fields:** company, person, workflow (W#), cell (C1 to C4), segment, signal, first touch date, reply type, stage, order value, quantity, award type (Ready Made / custom), delivery or pickup, outcome date.
**Stages:** Replied > Designs sent > Quote / order sent > Deposit paid > Delivered > Repeat. (Deposit before production [WEB FAQ].)

| Decision | Answer leads to |
|---|---|
| Positive reply or question? | Create opportunity at "Replied". |
| Deposit paid? | Stage "Deposit paid"; production starts. |
| Delivered? | Stage "Delivered"; ask for permission to use their name as proof (adds to `facts.md` once approved). |
| No response 7 days after designs sent? | One follow-up; then "Closed, no decision", tagged with the reason if known. |

## 12. Weekly feedback loop

**What happens:** every Monday, results go back into the Context OS so the next week's lists and copy are better.
**Tool:** Google Sheets report, Claude Code (reads Leadash and Clay exports), `work-log/`, `knowledge-base/learnings/`.

**Weekly review (Monday):**
1. Per workflow and batch: sent, delivered, bounce rate, reply rate, positive reply rate, opportunities, orders, cost per lead (Clay + Treg).
2. Compare cells: C1 vs C3 (signal-led vs TAM), HR vs organisers.
3. Read every positive and negative reply for new objections, phrases and buyer titles.

| Decision | Answer leads to |
|---|---|
| Bounce rate above 5% on a batch or inbox (Timothy, 2026-12-10)? | Pause that batch or inbox the same day; check step 8 verification and catch-all handling; resume only after a clean re-verify. |
| A/B: after 100 delivered emails per cell, does one cell have more positive replies? | Yes: shift volume to the winner and keep the other as a smaller test. Tie or both zero: run a second batch of 100 per cell before deciding. (Timothy set 50 to 100; 100 chosen because at 50 a single reply can flip the result.) |
| A signal produced replies? | Raise its score in Matrix 2; build more on it. |
| A signal produced none after a full batch? | Lower the score; kill it after [TBD] batches and record why. |
| New objection or question in replies? | Add the answer to `context/messaging/` (objection handling) once Timothy approves. |
| Buyer title different from the persona? | Update personas in the signal matrix and ICP. |
| Customer agreed to be named? | Add to `facts.md` social proof with date and approver. |

Outputs each week: entry in `work-log/YYYY-Www.md`, updated `knowledge-base/learnings/`, updated Matrix 3 tracker, next week's `weekly-priorities/`.

---

## Four pillars check

| Pillar | How the system meets it | Gaps |
|---|---|---|
| **Clean data** | One Companies table with dedupe order; domain match required; ICP gate before people search; verified emails only; catch-all flagged and re-verified; 5% bounce ceiling; suppression list checked at steps 5 and 10; facts only from `facts.md`; HubSpot as single CRM record. | HubSpot setup pending; Nigeria coverage of Treg untested. |
| **Always-on signals** | S1 press and S2 LinkedIn run weekly; S3 jobs weekly; S4 new leaders monthly; H2 keyword sets (distributor awards, IWD) added to the same build. | Volumes [TBD]; S2 tool not confirmed (Treg vs Apify); signals run manually until Clay schedules are set. |
| **Composable workflows** | One S1 build serves W1, W2 and H2 #13 by keyword swap; routing picks angle and proof by segment; same People and email steps for every workflow; specs and copy via skills. | Only W1 will have a spec at first; Clay schema registry (`save-clay-schema`) to be filled as tables are approved. |
| **Tight feedback loops** | Same-day reply classification; Monday review with set thresholds (5% bounce, 100 delivered per A/B cell); results written back to Matrix 2 scores, personas, messaging and learnings. | No Leadash to HubSpot sync yet (manual export until both connectors are authorized); signal-kill threshold [TBD]. |

## Open items

1. Timothy: authorize Treg via `/mcp` (Leadash, LinkedIn and Miro are connected).
2. Set up HubSpot (pipeline stages and fields above); authorize the HubSpot connector; decide on a Leadash to HubSpot sync.
3. Add the MailReach key to `.env` for placement tests (Python installed 2026-12-11).
4. Number of batches before a silent signal is killed [TBD].

## Decisions log

- 2026-12-10 (Timothy): HubSpot as CRM, Google Sheets as stand-in; bounce ceiling 5%; catch-all flagged for re-verification; A/B winner after 50 to 100 emails (system uses 100 delivered per cell); LinkedIn automation inside Leadash; at least 5 warmed inboxes ready.
- 2026-12-10 (Timothy): Meta4 sends only from award.com.ng, metai.com.ng and creatv.com.ng inboxes in Leadash; chuks@ and manuella@ metai.com.ng are lower priority (overflow). Other workspace inboxes are not used for Meta4. Leadash MCP connected; no LinkedIn account in Leadash yet.
