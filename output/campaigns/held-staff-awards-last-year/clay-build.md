# W1 Clay build log: Staff Awards

**Status:** BUILT 2026-12-15 (structure, lists and signals). Email waterfall created, NOT run. No copy columns yet.

Spec: [workflow-spec.md](workflow-spec.md). Clay workspace 1378457 (Free plan: 100 credits, 500 actions a month; Claygent disabled). Folder "Meta4 GTM" (`f_0tq34b5nBPswayHJsi9`).

Workbook: **Meta4 | W1 Staff Awards | 2026-12-15** (`wb_0tq3ese9pmjYFdVvpAS`). Auto-run is off on every table. The workbook description in Clay holds the operator guide.

Spend for the whole build: **0 credits, 0 actions** (balance read before and after: 30,700 / 50,500 in API units).

## Tables, in flow order

| # | Table | Id | Rows | How rows get there |
|---|---|---|---|---|
| 1 | Signal Items | `t_0tq3f0sXj6sgVoHY3a9` | 27 | Written over the API from `tools/signals/w1_google_news.py` (Google News RSS, 0 Clay actions). Event fields read by Claude from titles: [signals/2026-12-15-event-readings.json](signals/2026-12-15-event-readings.json). Raw fetch: [signals/2026-12-15-google-news.json](signals/2026-12-15-google-news.json) (436 items, 297 in the last 24 months, 27 are a company's own staff awards). |
| 2 | Companies | `t_0tq3eshnwc3cSVeXWGC` | 2,449 | Search source 1: Lagos HQ, 51+ staff, W1 industries (2,438). Search source 2: 11 signal companies by domain, Nigeria, 51+ staff. Deduped on LinkedIn URL. |
| 3 | People Source (Find People) | `t_0tq3fe6cvCpbz6AYvhN` | 80 | Search: current role at the 12 qualified domains, located in Nigeria, title contains HR / human resource / people / talent / HRBP / internal or corporate communication / admin / managing director / general manager / founder / chief executive, max 10 per company. |
| 4 | People | `t_0tq3ffqpdf7Xn2VSafz` | 80 | Send table data ("Send to People") from table 3, deduped on LinkedIn Profile. |

## What each table decides

**Signal Items.** `Name Key`, `Categories Named` (spec regex, only next to "award"), `Award Categories` (labels, max 3, "A, B and C"), `Service Bands`, `Event Timing` (spec section 4 rule), `Awards Event Found`, `Event Month`, `Event Year`, `Route` (R0 to R6). `Company Domain` is the join key (verified by free domain previews).

**Companies.** `Company` (legal suffixes removed), `Name Key`, `Size Band` (51-200 = mid, else large), `Proof Name` (banks, financial services, insurance, investment management = "UBA"; else "Red Bull, UBA and Carry1st"), `Made Where` (City or State is Lagos = "here in Lagos"), `Existing Client` (UBA, Heirs, First Bank, Wema, Providus, Huawei, Red Bull, Carry1st: 9 rows flagged). `Duplicate Entity` (written by hand: Julius Berger Services Nigeria and the second NTIC entity share their parent's domain) and `Lookup Key` (domain, blank for duplicates). `Signal Items Lookup` (lookup multiple, Domain = Signal Items.Company Domain) feeds `Signal Count`, `Route` (best in batch order R1, R2, R3, R4, R0, R5, R6), `Event Month`, `Event Year`, `Award Categories`, `Service Bands`, `Event Name`, `Event Date`, `Signal Source`, `Source URL`, `Qualified`. View **Qualified (W1 signal)**: 14 rows.

**People.** `Company Lookup` (Company Domain = Companies.Lookup Key, so duplicates never match) brings `Company Route`, `Size Band`, `Proof Name`, `Made Where`, event fields, `Source URL`, `Company Qualified`, `Company Name`. `Normalized First Name`, `Junior Title`, `Persona` (P1 HR / People / Talent lead, P2 Comms or Admin manager, P4 MD / CEO / founder / GM), `Recipient Priority` (large: P1, P2; mid: P1, P4, P2; blank if junior or company not qualified; 21 people), `Seniority` (a head / director / chief / GM, b manager / lead / business partner, c other), `Person Key` (first two name words + domain), `Colleagues Lookup` (self lookup by Company Domain, free), `Rank In Company` (priority, then seniority, then LinkedIn; one per Person Key, so the same person under two LinkedIn URLs counts once), `W1 Send` (rank within 3 for large, 2 for mid). View **W1 Recipients** = W1 Send true: **16 people at 9 companies**.

**Work Email waterfall** (People, group `gr_0tq3flxh769MouauHh3`, merged column "Work Email"): Prospeo, LeadMagic, Icypeas, Findymail on Clay-managed accounts, LeadMagic validation, conservative, no catch-all, run as button. Condition: `Recipient Priority` and `Company Domain` not empty; run it only on the W1 Recipients view. **Not run.** Each step that runs costs 1 action plus the provider's Clay credits; price it on 1 row before any batch.

## Signal results (2026-12-15)

| Route | Companies |
|---|---|
| R3 (past in window, categories named) | TheCable |
| R4 (past in window) | Aero Contractors, Nigerdock |
| R5 (other month, categories named) | BUA Group, Julius Berger (2 entities), Okomu Oil Palm |
| R6 (other month) | Parallex Bank, LAPO Microfinance, Egbin Power, Premium Times, Nigerian Tulip International Colleges (2 entities) |
| R0 (date unreadable) | Corona Schools Trust |
| Not in Clay | Highbridge Group, Sedabuk Oil & Gas (no entity found), Maton Engineering (no location, dropped by the Nigeria filter), UFAM Holdings (11-50 staff) |

No upcoming-in-window (R1, R2) events were found in press. The spec expects those mostly from LinkedIn (S2, not built yet).

## Open items

1. ~~Industry fit~~ Decided 2026-12-15 (Timothy): signal companies outside the W1 industry list (newspapers, schools, aviation, farming, construction) stay in.
2. ~~Duplicate entities~~ Done: flagged, excluded from Qualified and from the People join.
3. ~~Per-company cap~~ Done in Clay: `W1 Send` (3 for 201+, 2 for 51-200).
4. **5-day rule** for upcoming events needs the planned E1 date; not in the formula yet (no upcoming rows today).
5. **Mockup gate** (`mockup_url`) and the Leadash export are not built.
6. **Treg not run yet** (balance USD 1.00): LinkedIn post search for S2 is about USD 0.002 to 0.004 a call (price varies), so the 11 W1 queries are about USD 0.02 to 0.05; routed email find is USD 0.00095 to 0.22 a call (varies by provider).
7. **Re-runs:** re-run the fetch script twice a week until 15 Jan 2027, append new Signal Items, add new signal companies by domain, then re-run both lookups (free).
