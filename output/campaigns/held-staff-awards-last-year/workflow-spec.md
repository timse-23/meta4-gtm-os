# Workflow spec: Held staff awards last year (W1)

**Status:** STRUCTURE-APPROVED 2026-12-10 · copy pending

Source idea: #6 in `output/campaigns/campaign-strategy.md` (Tier 1). Cell C1, signals S1h and S2 in `context/icp/signal-matrix.md`. System rules: `context/docs/gtm-system.md`. Facts: `context/messaging/facts.md` only.

---

## 1. Mother intent [ENGINE]

A Lagos employer with 200+ staff that publicly held its own staff, long-service or end-of-year awards event in the last 18 months.

Catalog: Niche-specific play, named as a new intent "recurring internal awards event" (flagged as not in the catalog). Logic: a company that recognised staff last year very likely does it again.

## 2. Inclusion / exclusion [ICP]

**Include**
- ICP box: HQ or major office in Lagos; 200+ staff (LinkedIn headcount); segments S-A1 to S-A5 (banks, insurance and fintech; telcos and tech; FMCG and manufacturing; energy; professional services and mid-size groups).
- Trigger: a press article or LinkedIn post dated within the last 18 months about the company's own internal staff recognition event (long service, employee of the year, best staff or manager, end-of-year awards night).
- Recipient: primary P1 (Head of HR / People, HR Manager, HR Business Partner); secondary P2 (Internal Comms or Admin Manager). Maximum 3 people per company.

**Exclude**

| Excluded | Why |
|---|---|
| Existing clients (UBA, Heirs, First Bank, Wema, Providus, Huawei, Red Bull, Carry1st, other past buyers) | Warm route (#19) |
| Articles about receiving an external award | Not an internal event; route to #21 |
| Government and public-sector bodies | Separate segment, procurement rules |
| Award vendors and competitors | Not buyers |
| Open deal in HubSpot or Sheets, or in a live sequence | No double contact |
| Suppression list; under 200 staff; outside Nigeria | Fails fit check |

## 3. Sources [ENGINE]

- Trigger S1h: Google News RSS via Clay HTTP column, `gl=NG`, keywords "long service award", "staff awards", "employee of the year", "end of year party" awards, "awards night" staff.
- Trigger S2: LinkedIn company and HR-staff posts, same keywords, via Treg (after sign-in and test) or Apify post-search actor (fallback).
- Enrichment: AI column on the article or post text (company, host check, event type, event month, event name, service bands); Clay Find Company (domain, LinkedIn, headcount, industry, HQ); Clay Find People; email find and verify via Clay waterfall or Treg (catch-all flagged for re-verification); exclusion lookup against HubSpot / Google Sheets.

## 4. Signals table [ENGINE]

| # | Signal | Role | How it's read | Output |
|---|---|---|---|---|
| 1 | `awards_event_found` | trigger | true if item date within 18 months AND AI classification `event_type` in {long_service, staff_awards, year_end_awards} AND AI `host_is_company` = true | true / false |
| 2 | `year_end_event` | router | event month in {Nov, Dec, Jan}; AI extracts month or "unknown"; unknown falls back to the item's publish month | true / false / unreadable |
| 3 | `long_service_mentioned` | router | regex on item text: `long[- ]service`, `years of service`, or `\b(5|10|15|20|25|30|35)\s*years` | true / false / unreadable |
| 4 | `event_name` | context-clause | AI extraction, blank allowed | text or blank |
| 5 | `service_bands` | context-clause (only when #3 true) | numbers matched by the #3 regex, sorted, joined | list |
| 6 | `proof_name` | context-clause | lookup: banks, insurance, fintech = "UBA"; all others = "Red Bull, UBA and Carry1st" | text |
| 7 | `signal_source` | context-clause | set by source | press / linkedin |

"Unreadable" = item text missing or truncated (common on LinkedIn), or the AI returns "unknown" and no publish date exists.

## 5. Routing matrix with angles [ENGINE]

Axis 1 `year_end_event` (2 values) x Axis 2 `long_service_mentioned` (2 values) = 4 routes, plus fallback R0 when either router is unreadable or a route-required variable is empty.

| Cell | Deterministic read | What it tells us (inferred situation) | The angle it earns |
|---|---|---|---|
| R1 | year_end_event = true AND long_service_mentioned = true | They hold a year-end ceremony that honours staff by years of service; this year's honourees are being listed now for a ceremony due around the same time. | One design system for every service tier: a single Meta4 design with an insert per band (e.g. {{service_bands}} years), branded, any quantity, ready in 24 to 72 hours at a flat NGN 20,000 each. Anchored on last year's ceremony. |
| R2 | year_end_event = true AND long_service_mentioned = false | They run a year-end awards night for performance (employee of the year, best manager); winners are chosen close to the event (INFERRED). | Awards for this year's winners, made after the names are in: branded and personalised once winners are confirmed, ready in 24 to 72 hours. Anchored on last year's awards night. |
| R3 | year_end_event = false AND long_service_mentioned = true | They honour tenure every year on their own calendar (e.g. a mid-year long-service day); December is not their ceremony. | Year-end recognition beside their long-service tradition: they honour service in {{event_month}}; a December moment for this year's standouts uses the same tiered design idea, no minimum, ready in 72 hours. |
| R4 | year_end_event = false AND long_service_mentioned = false | They run staff awards at another point in the year: a recognition habit, nothing timed for now. | A year-end moment for a team that already recognises people: they run staff awards in {{event_month}}; closing the year with a few awards needs no design project. Meta4 designs, their branding, from one award, 24 to 72 hours. Weakest cell: last in batch order. |
| R0 (fallback) | awards_event_found = true AND (year_end_event = unreadable OR long_service_mentioned = unreadable OR a variable its route needs is empty) | We know they publicly recognised staff in the last 18 months, but not when or how. | Recognition they already practise, made faster this year: they celebrated their people last year; year-end awards with their branding need no design project, NGN 20,000 each, 24 to 72 hours, no minimum. Uses only {{first_name}}, {{company}}, {{proof_name}}; no event details. Safe default for any row that fails enrichment. |

Branch coverage: `{{service_bands}}` exists only in R1 and R3. `{{event_month}}` exists in R1 to R4 (publish-month fallback), never in R0. `{{event_name}}` may be blank in R1 to R4, so no angle depends on it. `{{proof_name}}` exists in every cell. R0 uses no event data.

Niche-native: R1 to R4 each hinge on the company's own ceremony (timing, tiers or winners); R0 still hinges on their public recognition last year.

## 6. Variables contract [ENGINE]

Spec syntax `{{snake_case}}`; at export to Leadash each becomes `{{custom:<name>}}`.

| Variable | Source field | Exists in branches |
|---|---|---|
| `{{first_name}}` | People table `normalized_first_name` (normalised) | All |
| `{{company}}` | Companies table `normalized_company` (legal suffixes stripped) | All |
| `{{event_name}}` | AI column `event_name` (blank allowed) | R1 to R4 (optional) |
| `{{event_month}}` | AI column `event_month`, fallback item publish month | R1 to R4 |
| `{{event_year}}` | Year of event or publish date | R1 to R4 |
| `{{service_bands}}` | Regex output from signal #3 | R1, R3 |
| `{{proof_name}}` | Industry lookup (signal #6) | All |
| `{{signal_source}}` | Source flag | R1 to R4 (context only) |
| `{{route}}` | Routing column (R0 to R4) | All (internal, never in copy) |
| `{{source_url}}` | Article or post URL | All (internal, QA only, never in copy) |

Fixed offer facts (price, lead time, minimum, branding, delivery) come from `facts.md`, not from variables.

## 7. Cadence and channel [ENGINE]

- **Periodicity:** signal run weekly (always-on). December 2026: batches released as rows qualify, through the first week of January. In 2027 the year-end framing is re-specced before reuse (Q1 plan on hold).
- **Channel:** email + LinkedIn, both through Leadash (LinkedIn automation inside Leadash; steps to confirm once the MCP is authorized). Catch-all after re-verification: LinkedIn only.
- **Sequence shape:** E1 day 1; LinkedIn connect day 2; E2 day 4; LinkedIn DM after the connection is accepted; E3 day 8. No sends on 25 and 26 December or 1 January.
- **Batches and test:** sent from at least 5 warmed inboxes; batches sized so each A/B cell (W1 vs W4 control) reaches 100 delivered before a winner is called. Bounce above 5% pauses the batch.
- **Batch order:** R1, R2, R0, R3, R4.
