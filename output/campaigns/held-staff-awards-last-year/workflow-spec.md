# Workflow spec: Staff awards, mid-December to January (W1, revision 2)

**Status:** COPY-APPROVED 2026-12-10 (structure revision 2)

Source idea: #6 "Held staff awards last year" in `output/campaigns/campaign-strategy.md` (Tier 1), widened by Timothy on 2026-12-10 to cover staff award events in mid-to-late December or January, award categories beyond long service, and employers with 50+ staff. Cell C1, signals S1h and S2 in `context/icp/signal-matrix.md`. System rules: `context/docs/gtm-system.md`. Facts: `context/messaging/facts.md` only.

Revision 1 (2026-12-10, 200+ staff, year-end = Nov/Dec/Jan, long-service router) is in git at commit 01d60a1.

---

## 1. Mother intent [ENGINE]

A Lagos employer with 50+ staff whose own staff awards event (long service, excellence, leadership, outstanding staff, year-end) falls in mid-to-late December or January: either announced for 15 Dec 2026 to 31 Jan 2027, or held in that window in a past season. Employers who held staff awards in another month stay in, as the wider net.

Catalog: Niche-specific play, named as a new intent "recurring internal awards event" (flagged as not in the catalog); the upcoming case also matches "Companies attending / hosting an event". Logic: a company that recognises staff in this window is buying awards now, or did last season and very likely will again.

## 2. Inclusion / exclusion [ICP]

**Include**
- ICP box: HQ or major office in Lagos; LinkedIn company size range 51-200 or above (LinkedIn's bands start at 51); segments S-A1 to S-A5 (banks, insurance and fintech; telcos and tech; FMCG and manufacturing; energy; professional services and mid-size groups). Companies with a staff-awards signal are included even outside these segments (newspapers, schools, aviation, farming, construction; Timothy, 2026-12-15), one row per domain.
- Trigger: a press article or LinkedIn post about the company's own internal staff recognition event, either:
  - **upcoming:** event dated 15 Dec 2026 to 31 Jan 2027 AND at least 5 days after the planned E1 send date (72 hours of production plus reply and delivery time); or
  - **past:** event held within the last **24 months** (covers the 2024/25 and 2025/26 December to January seasons).
  - **Past events stay targetable next year** (Timothy, 2026-12-17): a company whose staff awards are already done this season is not dropped. It stays in the list and is contacted again before next year's edition, 1 to 3 months ahead of its `{{event_month}}` (tentative, Timothy 2026-12-17). The routes and angles above are unchanged; a separate next-year follow-up step (timing and copy) still needs to be specced and approved.
- Recipient by size band:

| Size band | Primary | Secondary | Max per company |
|---|---|---|---|
| 201+ (`large`) | P1 Head of HR / People, HR Manager, HRBP | P2 Internal Comms or Admin Manager | 3 |
| 51-200 (`mid`) | P1 HR lead if an HR title exists | else P4 Founder / MD / GM, then P2 Admin Manager | 2 |

Cap confirmed by Timothy 2026-12-15: 3 per company for 201+, 2 for 51-200. Within a company: priority, then seniority, one row per person.

Persona use for the 51-200 band is INFERRED (many firms that size have no HR head and the owner signs off).

**Exclude**

| Excluded | Why |
|---|---|
| Existing clients (UBA, Heirs, First Bank, Wema, Providus, Huawei, Red Bull, Carry1st, other past buyers) | Warm route (#19) |
| Articles about receiving an external award | Not an internal event; route to #21 |
| Upcoming events dated less than 5 days after planned E1, or after 31 Jan 2027 | Cannot be served in time, or belongs to the Q1 plan (on hold) |
| Upcoming announcements with no readable date | Window and 5-day rule cannot be checked |
| Government and public-sector bodies | Separate segment, procurement rules |
| Award vendors and competitors | Not buyers |
| Open deal in HubSpot or Sheets, or in a live sequence | No double contact |
| Suppression list; LinkedIn size under 51; outside Nigeria | Fails fit check |

## 3. Sources [ENGINE]

- Trigger S1h: Google News RSS via Clay HTTP column, `hl=en-NG&gl=NG&ceid=NG:en`.
  - Past keywords: "long service award", "staff awards", "employee of the year", "end of year party" awards, "awards night" staff, "excellence award" staff, "leadership award" staff.
  - Upcoming keywords: "nominations open" staff awards, staff awards "2026", "end of year party" 2026, "awards night" January 2027.
- Trigger S2: LinkedIn company and HR-staff posts, same keywords, via Treg (after sign-in and test) or Apify post-search actor (fallback). Upcoming events are expected to surface mostly here (nomination calls, countdowns); INFERRED.
- Enrichment:
  - AI column on the item text: `host_is_company`, `event_type`, `event_date` + `date_precision` (day / month / none), `event_tense` (past / upcoming / unknown), `event_name`.
  - Regex columns on the item text: award categories, service bands (section 4).
  - Clay Find Company: domain, LinkedIn URL, **LinkedIn size range**, industry, HQ.
  - Clay Find People per the size-band recipient rules.
  - Email find and verify via Clay waterfall or Treg; catch-all flagged and re-verified (gtm-system step 8).
  - Exclusion lookup against HubSpot / Google Sheets.

## 4. Signals table [ENGINE]

| # | Signal | Role | How it's read | Output |
|---|---|---|---|---|
| 1 | `awards_event_found` | trigger | (past event within 24 months OR upcoming event inside the section 2 window) AND AI `event_type` in {long_service, staff_awards, year_end_awards} AND AI `host_is_company` = true | true / false |
| 2 | `event_timing` | router | Formula on AI `event_date`, `date_precision`, `event_tense` and the item publish date. Upcoming and dated inside the window = `upcoming_in_window`. Past with a known day from 15 Dec to 31 Jan, or any January date = `past_in_window`. Past, December, no day: publish date on or after 15 Dec = `past_in_window`, else `other`. Any other past date = `other`. No date and no publish date, or tense unknown with no date = `unreadable` | upcoming_in_window / past_in_window / other / unreadable |
| 3 | `categories_named` | router | Regex on item text, case-insensitive (rule below). At least one match = true; text present, no match = false | true / false / unreadable |
| 4 | `size_band` | context-clause (sets recipient and A/B reporting split; never routes the angle) | LinkedIn size range: 51-200 = `mid`; 201+ = `large` | mid / large |
| 5 | `event_name` | context-clause | AI extraction, blank allowed | text or blank |
| 6 | `award_categories` | context-clause (only when #3 true) | Matches from #3 normalised to labels (Long Service, Excellence, Leadership, Outstanding [X], Employee of the Year, Best [X]), deduped, first 3 kept, joined "A, B and C" | list |
| 7 | `service_bands` | context-clause (only when Long Service is in #6) | Numbers matched by `\b(5\|10\|15\|20\|25\|30\|35)\s*years`, sorted, joined | list |
| 8 | `proof_name` | context-clause | Lookup: banks, insurance, fintech = "UBA"; all others = "Red Bull, UBA and Carry1st" | text |
| 9 | `signal_source` | context-clause | Set by source | press / linkedin |
| 10 | `hq_in_lagos` | context-clause (picks "here in Lagos" vs "in Nigeria"; never routes) | Clay Find Company HQ city = Lagos | true / false |
| 11 | `mockup_ready` | send gate (not a router) | Mockup file for the company exists (`mockup_url` not empty). Email 1 is held until true, because the copy says the design already exists | true / false |

**Category regex (#3).** A category counts only next to the word "award", so "under the leadership of our MD" never matches:
- `(long[- ]service|excellence|leadership|outstanding \w+|employee of the (year|quarter|month)|staff of the year|best \w+( \w+)?|most valuable \w+)\s+awards?`
- `awards? (for|of) (excellence|leadership|outstanding \w+)`
- `years of service` (counts as Long Service)
- Never matches "Excellence Awards International" (competitor name).
- The category list is editable; add client-specific names (e.g. Innovation, Team Player, Lifetime Achievement) when approved.

"Unreadable" = item text missing or truncated (common on LinkedIn), or the AI returns unknown with no usable date. Known risk: a December event with no day, reported on or after 15 Dec, can occasionally be an early-December event classed as `past_in_window`.

## 5. Routing matrix with angles [ENGINE]

Axis 1 `event_timing` (3 values) x Axis 2 `categories_named` (2 values) = 6 routes, plus fallback R0 when either router is unreadable or a route-required variable is empty. `size_band` never routes.

| Cell | Deterministic read | What it tells us (inferred situation) | The angle it earns |
|---|---|---|---|
| R1 | event_timing = upcoming_in_window AND categories_named = true | They have announced a mid-December to January ceremony with named categories (e.g. Excellence, Leadership, Long Service); honourees per category are being chosen now, and their date is the order deadline. | One design, a version for every category, by their date: one Meta4 design system with a version per category ({{award_categories}}, plus tenure tiers when long service is among them), their branding, personalised once names are final, ready in 24 to 72 hours ahead of their {{event_month}} ceremony. No minimum per category. |
| R2 | event_timing = upcoming_in_window AND categories_named = false | They have announced a staff awards event in the window but not the categories; winners are confirmed close to the date (INFERRED). | Awards made after the winners are named: once names are confirmed, branded and personalised awards are ready in 24 to 72 hours, ahead of their {{event_month}} event. Exactly as many as they have winners, from one. |
| R3 | event_timing = past_in_window AND categories_named = true | They held a ceremony with named categories in the window last season; this year's likely falls in the same window with the same categories, not yet announced publicly (or not found). | Last season's categories, this season's winners: anchored on their {{event_month}} {{event_year}} ceremony and its categories ({{award_categories}}); one design system covers every category this year, their branding, ready in 24 to 72 hours. No design project for a ceremony they hold every year. |
| R4 | event_timing = past_in_window AND categories_named = false | They held a year-end awards night in the window last season; it very likely repeats in the coming weeks. | Last season's awards night, this season's winners: anchored on their {{event_month}} {{event_year}} awards night; branded awards made after the names are in, 24 to 72 hours, no minimum. |
| R5 | event_timing = other AND categories_named = true | They honour named categories on their own calendar outside the window (mid-year, or November and early December events that may already be done this year). | A year-end round in categories they already use: they award {{award_categories}} in {{event_month}}; a small year-end round for this year's standouts uses the same category idea, branded, ready in 24 to 72 hours. Copy never implies their own ceremony is coming up. |
| R6 | event_timing = other AND categories_named = false | They run staff awards at another point in the year: a recognition habit, nothing timed for now. | Close the year for a team that already recognises people: they run staff awards in {{event_month}}; a few year-end awards in Meta4's design with their branding need no design project, from one award, 24 to 72 hours. Weakest cell: last in batch order. |
| R0 (fallback) | awards_event_found = true AND (event_timing = unreadable OR categories_named = unreadable OR a variable its route needs is empty) | We know they publicly recognised staff in the last 24 months, but not when or how. | Recognition they already practise, made faster this year: year-end awards with their branding need no design project, NGN 20,000 each, 24 to 72 hours, no minimum. Uses only {{first_name}}, {{company}}, {{proof_name}}; no event details. Safe default for any row that fails enrichment. |

Branch coverage: `{{award_categories}}` exists only in R1, R3, R5. `{{service_bands}}` is optional inside R1, R3, R5 (only when Long Service is a category); no angle depends on it. `{{event_month}}` exists in R1 to R6 (upcoming month in R1 and R2; event month or publish-month fallback in R3 to R6), never in R0. `{{event_year}}` exists only in R3 to R6. `{{event_name}}` may be blank anywhere, so no angle depends on it. `{{proof_name}}` exists in every cell. `size_band` never changes the angle; "no minimum" and "from one award" matter most to the 51-200 band.

Niche-native: every route hinges on the company's own ceremony (upcoming date, last season's window, or their own calendar); the category cells also mirror how they structure their awards. R0 hinges on their public recognition.

Proof caveat: named clients are custom work; copy never implies they prove Ready Made timing or pricing (`facts.md`).

## 6. Variables contract [ENGINE]

Spec syntax `{{snake_case}}`; at export to Leadash each becomes `{{custom:<name>}}`.

| Variable | Source field | Exists in branches |
|---|---|---|
| `{{first_name}}` | People table `normalized_first_name` | All |
| `{{company}}` | Companies table `normalized_company` (legal suffixes stripped) | All |
| `{{event_month}}` | AI `event_date` month; fallback item publish month (past events only) | R1 to R6 |
| `{{event_year}}` | Year of past event date or publish date | R3 to R6 |
| `{{award_categories}}` | Signal #6 (labels, max 3, joined "A, B and C") | R1, R3, R5 |
| `{{service_bands}}` | Signal #7 | R1, R3, R5 (optional) |
| `{{event_name}}` | AI `event_name` (blank allowed) | R1 to R6 (optional) |
| `{{proof_name}}` | Signal #8 | All |
| `{{signal_source}}` | Signal #9 | R1 to R6 (context only) |
| `{{route}}` | Routing column (R0 to R6) | All (internal, never in copy) |
| `{{event_date}}` | AI `event_date` (upcoming rows) | R1, R2 (internal, drives step suppression, never in copy) |
| `{{size_band}}` | Signal #4 | All (internal, recipient rules and reporting, never in copy) |
| `{{source_url}}` | Article or post URL | All (internal, QA only, never in copy) |
| `{{made_where}}` | Signal #10: true = "here in Lagos", false = "in Nigeria" | All |
| `{{mockup_url}}` | Link to the company's mockup (logo on a Meta4 design, no recipient names) | All (internal, send gate and reply follow-up, never in cold copy) |

Fixed offer facts (price, lead time, minimum, branding, delivery, made in Nigeria) come from `facts.md`, not from variables.

## 7. Cadence and channel [ENGINE]

- **Periodicity:** always-on through the window. Signal run twice weekly until 15 Jan 2027 (upcoming rows lose value fast), then weekly until 31 Jan 2027. Batches released as rows qualify. The workflow stops after 31 Jan 2027; reuse in 2027 is re-specced (Q1 plan on hold).
- **Channel:** email + LinkedIn, both through Leadash (LinkedIn automation inside Leadash; steps to confirm once the MCP is authorized). Catch-all after re-verification: LinkedIn only.
- **Sequence shape:** E1 day 1; LinkedIn connect day 2 (empty, no note); E2 day 4; LinkedIn DM 1 after the connection is accepted; E3 day 8; LinkedIn DM 2 three to five days after DM 1 (no DM 3). A reply on either channel pauses the other.
- **Event-date rule (R1, R2):** a step is sent only if `event_date` minus the step's send date is at least 3 days (72 hours of production). Later steps are dropped, not delayed.
- **Holidays:** no sends on 25 and 26 December or 1 January; a step due on those days moves to the next working day, subject to the event-date rule.
- **Sending pool (Timothy, 2026-12-10):** Meta4 domains only. Priority 1 (signed Timothy): timothy@award.com.ng, tim@award.com.ng, create@award.com.ng, timothy@metai.com.ng, timothy@creatv.com.ng, tim@creatv.com.ng (6 inboxes, 30 a day each in Leadash). Priority 2, overflow only: chuks@metai.com.ng, manuella@metai.com.ng; the signature must match the inbox owner, so these need their own approved sender line in facts.md before use. No other Leadash inboxes for Meta4.
- **Batches and test:** sent from the pool above (at least 5 warmed inboxes). A/B: W1 `large` (201+) rows vs W4 control (201 to 5,000 staff), winner called at 100 delivered per cell; W1 `mid` (51-200) rows reported as a separate result. Bounce above 5% pauses the batch.
- **Batch order:** R1, R2, R3, R4, R0, R5, R6.

## Definition of done

- [x] Mother intent: one sentence, signal-led, matched to the catalog (new intent flagged)
- [x] Inclusion: ICP box + trigger definition + recipient, tagged [ICP]
- [x] Exclusion: who's out and why
- [x] Sources: trigger + every enrichment
- [x] Signals table: every read deterministic, every role declared
- [x] Count clusters: no count routes (n/a)
- [x] Routing matrix with the angle column complete
- [x] Branch coverage checked per cell
- [x] Variables contract: every variable mapped to its source field
- [x] Engine/ICP markers on every section
- [x] Cadence and channel declared

---

## Copy (APPROVED Timothy 2026-12-10)

Register: signal play. Facts: `context/messaging/facts.md` only (price, lead time "usually ready within 3 days", no minimum, same quality, pickup and delivery, "here in Lagos", UBA, Red Bull, Carry1st, pre-made design claim). Variables: from section 6 only. Send gate: Email 1 is held until `mockup_ready` = true for the company (a mockup takes under 10 minutes; studio confirmed it can keep up, Timothy 2026-12-10). Signature: name, company, website (title left off; layout to confirm in facts.md).

### Email 1 (day 1, new thread)

Subject: `{{{company}} staff awards|staff awards at {{company}}|this year's staff awards}`

```
{{first_name}},

{{e1l1}}

{We make|We design and make} awards {{made_where}} with your {branding|logo}, usually ready within 3 days, so {the order can wait|you can hold the order} until your list is final.

{{social_proof}}

I've designed an award for {{company}}. {Open to seeing it?|Want to see it?|Shall I send it over?}

Timothy Aderogba
Meta4 Solutions
createyourmeta-iv.com
```

`{{e1l1}}` (no spintax; one variant per route):
+ R1: {{company}}'s {{award_categories}} awards are set for {{event_month}}, so I'd guess the winners are being chosen about now.
+ R2: {{company}}'s staff awards are set for {{event_month}}, and my guess is the winners get confirmed close to the day.
+ R3: If {{company}}'s {{award_categories}} awards fall in {{event_month}} again, this year's winners are probably being picked now.
+ R4: If {{company}}'s awards night falls in {{event_month}} again, it could be only a few weeks away.
+ R5: {{company}} already runs {{award_categories}} awards in {{event_month}}, so a small year-end round for this year's standouts may be on someone's list.
+ R6: Staff awards at {{company}} seem to come in {{event_month}}, so year end might call for something smaller, like a few awards for this year's standouts.
FALLBACK (R0): {{company}} has recognised its people publicly before, so year-end awards may already be on your list.

`{{made_where}}`:
+ hq_in_lagos = true: here in Lagos
FALLBACK: in Nigeria

`{{social_proof}}` (by `proof_name`):
+ Banks, insurance, fintech: We made the Map of Africa awards for UBA's 75th anniversary.
FALLBACK: We've made awards and trophies for Red Bull, UBA and Carry1st.

### Email 2 (day 4, same thread)

```
{{first_name}},

Each award is NGN 20,000 with your branding included, and there's no minimum order, so {one award or a hundred|a short list or a long one} gets the same quality.

Pickup from our Victoria Island showroom {costs nothing|is at no charge}; delivery is priced by address.

{Would seeing the design help with sign-off?|Could the design help with sign-off?}

Timothy
```

### Email 3 (day 8, same thread)

```
{{first_name}},

{If someone else handles|If another team runs} the awards at {{company}}, who would be the right person?

{Happy to send them the design instead.|I can send the design to them instead.}

Timothy
```

### LinkedIn (via Leadash)

- Connection request (day 2): empty, no note.
- DM 1 (after the connection is accepted):
  + R1, R2: {{first_name}}, are the awards for {{company}}'s {{event_month}} ceremony sorted, or still in planning?
  + R3, R4: {{first_name}}, is {{company}}'s awards night happening in {{event_month}} again this year?
  + R5, R6: {{first_name}}, is {{company}} doing anything for staff recognition before the year closes?
  FALLBACK (R0): {{first_name}}, any plans for staff awards at {{company}} this year end?
- DM 2 (3 to 5 days after DM 1): Asking because I've designed an award for {{company}}, made {{made_where}} and usually ready within 3 days. {Want to see it?|Happy to share it if useful.}

### Sample (R1, Lagos-HQ bank; illustrative company and name)

> Subject: Kestrel Bank staff awards
>
> Ngozi,
>
> Kestrel Bank's Long Service, Excellence and Leadership awards are set for January, so I'd guess the winners are being chosen about now.
>
> We make awards here in Lagos with your branding, usually ready within 3 days, so the order can wait until your list is final.
>
> We made the Map of Africa awards for UBA's 75th anniversary.
>
> I've designed an award for Kestrel Bank. Open to seeing it?
>
> Timothy Aderogba
> Meta4 Solutions
> createyourmeta-iv.com

Before launch: final manual read against `knowledge-base/playbooks/copy-iron-laws.md`; at export, variables become `{{custom:<name>}}` in Leadash.
