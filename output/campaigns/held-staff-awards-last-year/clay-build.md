# W1 Clay build log: Staff Awards

**Status:** BUILT 2026-12-15 (structure, lists, press and LinkedIn signals). Email waterfall run on W1 Recipients: 13 of 25 have a validated work email. No copy columns yet.

Spec: [workflow-spec.md](workflow-spec.md). Clay workspace 1378457 (Free plan boosted by the Clay GTME Cohort through Treford Academy: 30,700 credits and 50,500 actions on 2026-12-15; Claygent disabled). Folder "Meta4 GTM" (`f_0tq34b5nBPswayHJsi9`).

Workbook: **Meta4 | W1 Staff Awards | 2026-12-15** (`wb_0tq3ese9pmjYFdVvpAS`). Auto-run is off on every table. The workbook description in Clay holds the operator guide.

Spend for the whole build: the structure, lists, lookups and routing cost **0 credits, 0 actions**. The email waterfall on 25 rows cost **6.9 credits and 32 actions** (balances 30,700 to 30,693.1 credits and 50,500 to 50,468 actions; whole units, confirmed by Timothy 2026-12-16). That is about 0.28 credits and 1.3 actions a row, or about 0.53 credits and 2.5 actions per valid email. Treg (LinkedIn post search, outside Clay): 11 calls, **USD 0.0144** of the USD 1.00 balance.

## Tables, in flow order

| # | Table | Id | Rows | How rows get there |
|---|---|---|---|---|
| 1 | Signal Items | `t_0tq3f0sXj6sgVoHY3a9` | 49 | Press (27, Signal Source "press"): written over the API from `tools/signals/w1_google_news.py` (Google News RSS, 0 Clay actions). Event fields read by Claude from titles: [signals/2026-12-15-event-readings.json](signals/2026-12-15-event-readings.json). Raw fetch: [signals/2026-12-15-google-news.json](signals/2026-12-15-google-news.json) (436 items, 297 in the last 24 months, 27 are a company's own staff awards). LinkedIn (22, Signal Source "linkedin"): Treg `anyapi.linkedin.search.posts`, 11 queries with "Nigeria" added (the endpoint has no location filter), 105 unique posts, 22 show a company's own staff awards: [signals/2026-12-15-linkedin-readings.json](signals/2026-12-15-linkedin-readings.json). |
| 2 | Companies | `t_0tq3eshnwc3cSVeXWGC` | 2,460 | Search source 1: Lagos HQ, 51+ staff, W1 industries (2,438). Search source 2: 11 press-signal companies by domain, Nigeria, 51+ staff. Source 3 (`s_0tq3gvpzm5TjKACvnw8`): LinkedIn-signal domains, Nigeria, 51+ staff. Source 4 (`s_0tq3gvrydfwbMNDhy69`): frieslandcampina.com.ng and futureconcerns.com, Nigeria, no size filter (Clay has no size for either). Deduped on LinkedIn URL. |
| 3 | People Source (Find People) | `t_0tq3fe6cvCpbz6AYvhN` | 108 | Search 1 (80): current role at the 12 press-qualified domains, located in Nigeria, title contains HR / human resource / people / talent / HRBP / internal or corporate communication / admin / managing director / general manager / founder / chief executive, max 10 per company. Search 2 (`s_0tq3h00PnYJs3ZUqqYS`, 28): same filter on the 12 LinkedIn-qualified domains. |
| 4 | People | `t_0tq3ffqpdf7Xn2VSafz` | 108 | Send table data ("Send to People") from table 3, deduped on LinkedIn Profile. |

## What each table decides

**Signal Items.** `Name Key`, `Categories Named` (spec regex, only next to "award"), `Award Categories` (labels, max 3, "A, B and C"), `Service Bands`, `Event Timing` (spec section 4 rule), `Awards Event Found`, `Event Month`, `Event Year`, `Route` (R0 to R6). `Company Domain` is the join key (verified by free domain previews).

**Companies.** `Company` (legal suffixes removed), `Name Key`, `Size Band` (51-200 = mid, else large), `Proof Name` (banks, financial services, insurance, investment management = "UBA"; else "Red Bull, UBA and Carry1st"), `Made Where` (City or State is Lagos = "here in Lagos"), `Existing Client` (UBA, Heirs, First Bank, Wema, Providus, Huawei, Red Bull, Carry1st: 9 rows flagged). `Duplicate Entity` (written by hand: Julius Berger Services Nigeria and the second NTIC entity share their parent's domain) and `Lookup Key` (domain, blank for duplicates). `Signal Items Lookup` (lookup multiple, Domain = Signal Items.Company Domain) feeds `Signal Count`, `Route` (best in batch order R1, R2, R3, R4, R0, R5, R6), `Event Month`, `Event Year`, `Award Categories`, `Service Bands`, `Event Name`, `Event Date`, `Signal Source`, `Source URL`, `Qualified`. View **Qualified (W1 signal)**: 14 rows.

**People.** `Company Lookup` (Company Domain = Companies.Lookup Key, so duplicates never match) brings `Company Route`, `Size Band`, `Proof Name`, `Made Where`, event fields, `Source URL`, `Company Qualified`, `Company Name`. `Normalized First Name`, `Junior Title`, `Persona` (P1 HR / People / Talent lead, P2 Comms or Admin manager, P4 MD / CEO / founder / GM), `Recipient Priority` (large: P1, P2; mid: P1, P4, P2; blank if junior or company not qualified; 21 people), `Seniority` (a head / director / chief / GM, b manager / lead / business partner, c other), `Person Key` (first two name words + domain), `Colleagues Lookup` (self lookup by Company Domain, free), `Rank In Company` (priority, then seniority, then LinkedIn; one per Person Key, so the same person under two LinkedIn URLs counts once), `W1 Send` (rank within 3 for large, 2 for mid). View **W1 Recipients** = W1 Send true: **25 people at 15 companies** (16 from press signals, 9 from LinkedIn signals). `Clean Full Name` (`f_0tq3gckQRPfTczekZmM`): Full Name before the first comma, bracketed text and credential tokens (ACIPM, MBA, PMP®) removed; it feeds the waterfall.

**Work Email waterfall** (People, group `gr_0tq3flxh769MouauHh3`, merged column "Work Email" `f_0tq3flysR76MAVSVhZF`): Prospeo, LeadMagic, Icypeas, Findymail on Clay-managed accounts, LeadMagic validation, conservative, no catch-all, run as button. Inputs: `Clean Full Name` and `Company Domain`. Condition: `Recipient Priority` and `Company Domain` not empty, `W1 Send` is "true" (a text value, so the condition compares strings), and `Clean Full Name` has at least two words. A button press outside the W1 view cannot spend.

**Waterfall results (2026-12-15):** proven on 1 row first (Egbin: Prospeo no match, LeadMagic found, LeadMagic valid), then run on the other 24.

| Result | Rows |
|---|---|
| Valid work email | 13: Aero 1, Egbin 2, Julius Berger 2, Parallex 1, BUA 1, LAPO 1, Corona Schools 1, Airtel 1, NEM 2, NCC 1 |
| Found, failed validation | 3 (LAPO, Egbin, TheCable) |
| Not found by any step | 6 (Aero, BUA, LAPO, Nigerdock, Lumos, Grimaldi) |
| Not run: one-word or blank name on LinkedIn | 3 (Airtel 2, Rubber Estates 1) |

Check before sending: the Corona Schools address uses a different surname from the person's LinkedIn name (see the row in Clay); LeadMagic marked it valid. Steps that found an email: Prospeo 8, LeadMagic 4, Icypeas 0 valid (1 invalid), Findymail 1.

## Signal results (2026-12-15)

| Route | Companies |
|---|---|
| R3 (past in window, categories named) | TheCable |
| R4 (past in window) | Aero Contractors, Nigerdock |
| R5 (other month, categories named) | BUA Group, Julius Berger (2 entities), Okomu Oil Palm |
| R6 (other month) | Parallex Bank, LAPO Microfinance, Egbin Power, Premium Times, Nigerian Tulip International Colleges (2 entities) |
| R0 (date unreadable) | Corona Schools Trust |
| Not in Clay | Highbridge Group, Sedabuk Oil & Gas (no entity found), Maton Engineering (no location, dropped by the Nigeria filter), UFAM Holdings (11-50 staff) |

No upcoming-in-window (R1, R2) events were found in press.

**LinkedIn (S2, Treg, 2026-12-15).** 13 new qualified companies:

| Route | Companies |
|---|---|
| R3 | FrieslandCampina WAMCO Nigeria |
| R4 | NEM Insurance, Future Concerns |
| R5 | Rubber Estates Nigeria, Grimaldi Agency Nigeria, ICSAN |
| R6 | Airtel Nigeria, DKT Nigeria, Hayat Kimya Nigeria, Ponticelli Nigeria, Nigerian Communications Commission, Lumos Nigeria |
| Also matched | Julius Berger (now 5 signal items) |
| Left out | YASIF Nigeria and Digital Jewels Africa (11-50 staff); ICSAN Rivers State Chapter (flagged Duplicate Entity, shares icsan.org) |
| No Clay entity found by domain | Mantrac Nigeria, Sinoma New Material Nigeria, Massilia Motors, ZIINGO Nigeria, Bon Voyage Travel Nigeria, Innovations for Poverty Action Nigeria, Pierrine Consulting, NancyBest Legacy (kept in Signal Items with a blank domain) |

LinkedIn returned no upcoming staff-award events either; every reading is past. Grimaldi (grimaldi.napoli.it), Hayat Kimya (hayat.com) and Ponticelli (ponticelli.com) share a global group domain. The Companies sources keep only the Nigerian entity and Find People filters people to Nigeria, so the join holds. The post search also surfaced two competitors selling into this signal: Dugo Limited (custom wooden award plaques) and Misthrad Enterprise (branded corporate gifts for staff and awards); not yet in [competitors.md](../../../context/positioning/competitors.md).

## Open items

1. ~~Industry fit~~ Decided 2026-12-15 (Timothy): signal companies outside the W1 industry list (newspapers, schools, aviation, farming, construction) stay in.
2. ~~Duplicate entities~~ Done: flagged, excluded from Qualified and from the People join.
3. ~~Per-company cap~~ Done in Clay: `W1 Send` (3 for 201+, 2 for 51-200).
4. **5-day rule** for upcoming events needs the planned E1 date; not in the formula yet (no upcoming rows today).
5. **Mockup gate** (`mockup_url`) and the Leadash export are not built.
6. ~~Treg~~ Done 2026-12-15: 11 LinkedIn post searches, USD 0.0144 (USD 0.0012 a call, first call 0.00242). Two queries returned nothing ("end of year party" 2026, "long service award" 2026, last month); one failed on the provider side ("nominations open", still charged).
7. **Re-runs:** re-run the fetch script and the Treg post searches twice a week until 15 Jan 2027, append new Signal Items, add new signal companies by domain, then re-run both lookups and Find People (free), then the waterfall on new W1 rows only.
8. **12 W1 recipients without a valid email** (table above). Options: a second verifier on the 3 invalid finds, or a different person at the same company (the next rank). Not done.
9. **Email check before export:** a second verifier on the 13 found emails is still to do (the build-clay rule: one validator in the waterfall, a second on the results).
10. **Next-year targeting** (Timothy, 2026-12-17): companies whose staff awards are past stay in the list for next year's edition. Keep `Event Month` and `Event Date` on every company; send 1 to 3 months before the event month (tentative, Timothy 2026-12-17); the follow-up copy and exact send date are not specced yet.
