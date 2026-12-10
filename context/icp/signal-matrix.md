# Signal Matrix: Meta4 Solutions, Ready Made Awards (-ember push)

**Status:** WORK IN PROGRESS. Built 2026-12-08 with `/signal-matrix`, conformed to the GTM OS spec 2026-12-10. Validate in a strategy session before scaling.
**Method:** `knowledge-base/playbooks/signal-matrix-framework.md` and `knowledge-base/playbooks/workflow-anatomy.md`.
**Inputs read:** `context/icp/ready-made-awards-icp-draft.md` (no `icp.md` or `personas.md` exists yet; personas below are drawn from the ICP draft), `context/positioning/`, `context/messaging/facts.md`, all of `context/docs/research/`.

**Product:** Ready Made Awards: NGN 20,000 flat per award, branding included, ready in 24 to 72 hours, no minimum order, delivery extra or free pickup in Victoria Island. [TA-2026-12-04]
**Market:** Nigeria, Lagos first. Weak structured-data market: press, LinkedIn and Google Maps beat Crunchbase or BuiltWith. [framework]
**Campaign focus:** end-of-year staff recognition. [TA-2026-12-04]

**Source tags:** [TA-2026-12-04] = `context/docs/research/2026-12-04-timothy-answers.md`; [WEB]/[BLOG] = `context/docs/research/2026-12-04-website-and-blog.md`; [PRESS] = press links in this file (searched 2026-12-08); **INFERRED** = a judgement the research does not directly support. Volumes and credit costs are [TBD] until a first Clay or Treg run; none are invented.

---

## Matrix 1: Segments x personas (angle per cell)

Personas: **P1** HR / People lead (Head of HR, HR Manager, HRBP). **P2** Internal Comms / Admin Manager. **P3** Event lead / convener / secretariat. **P4** Founder / MD (owner-led firms and agencies).
Personas are INFERRED from the ICP draft ("Likely buyers: HR / People lead, Internal Comms, Admin"; event lead for organisers). No sales data confirms who signs off yet.

| Segment | P1 HR / People | P2 Internal Comms / Admin | P3 Event lead / convener | P4 Founder / MD |
|---|---|---|---|---|
| **S-A1 Banks, insurance, fintech** (Lagos HQ, 200+ staff) | "Year-end staff awards, branded, ready in 72 hours at NGN 20,000 each." Proof: UBA 75th anniversary awards [BLOG] | "Long-service and appreciation awards without a design project." INFERRED | n/a | n/a |
| **S-A2 Telcos and tech** | "Recognise this year's team with Meta4-designed awards, made in Nigeria." Proof: Huawei Day souvenirs [BLOG] | Same angle, framed around the year-end party. INFERRED | n/a | n/a |
| **S-A3 FMCG and manufacturing** (incl. groups like BUA, Dangote, Promasidor) | "Long-service awards for every tenure band, no minimum, same quality for one or a hundred." [WEB] | Same, plus site pickup or delivery. INFERRED | n/a | n/a |
| **S-A4 Energy, oil and gas** (e.g. CITA Energies, NIPCO) | "Your staff awards night, branded awards in 72 hours." [PRESS] | INFERRED | n/a | n/a |
| **S-A5 Professional services and mid-size groups** (e.g. NEM Group, Nosak, Nigerite) | "Fixed NGN 20,000 per award makes the year-end awards budget simple." INFERRED | INFERRED | n/a | "Recognise your people this year without waiting on a custom project." INFERRED |
| **S-B1 Industry awards and media galas** (NIPR Lagos LaPRIGA, Edge Awards, BusinessDay NBLA, NITA, MIPAD) [PRESS] | n/a | n/a | "Award plaques for your gala, branded and ready in 72 hours, no minimum." Proof: Red Bull trophies on a few days' notice [WEB] | "A Lagos-made alternative to imported plaques." INFERRED |
| **S-B2 Associations, chambers, professional bodies** | n/a | n/a | "Member and long-service recognition at your annual dinner." INFERRED | n/a |
| **S-B3 Event, PR and experiential agencies** | n/a | n/a | "A supply partner for your clients' award nights." INFERRED | "Fixed price per award you can quote to clients; resellers programme." [WEB] |

Existing clients (UBA, Heirs, First Bank, Wema, Providus, Huawei, Red Bull, Carry1st) are excluded from cold cells and handled as warm accounts.

### Campaign grid (delivery view, Timothy 2026-12-08)

The A/B test runs on this grid. Each segment above feeds one or more campaign cells.

| | HR / People (Cell A: S-A1 to S-A5, personas P1, P2) | Organisers (Cell B: S-B1 to S-B3, personas P3, P4) |
|---|---|---|
| **Signal-led** (LinkedIn + multi-touch email) | **C1.** Companies with a public staff, long-service or year-end awards event in the last 18 months. Examples [PRESS]: BUA Group, NEM Group, CITA Energies, Nosak Group, ipNX, Promasidor Nigeria, Dangote Industries, Nigerite, NIPCO; CIPM HR Oscars winners Nestlé Nigeria, AXA Mansard, Cadbury Nigeria | **C2.** Organisers of an upcoming or recurring December Lagos gala. Examples [PRESS]: NIPR Lagos (LaPRIGA, 11 Dec 2026), Marketing Edge, BusinessDay, Nigeria Technology Awards, MIPAD. Low volume (dozens) INFERRED |
| **TAM-based** (mass email by industry, headcount) | **C3.** Lagos HQ, 201 to 5,000 staff, segments S-A1 to S-A5. Requires Clay research (no hand list) | **C4.** Lagos event, PR and experiential agencies, associations and chambers. Requires Clay and Google Maps research |

Priority: C1 > C2 > C3 > C4. Dedupe in that order. Confirmed 2026-12-08: build all four.

---

## Matrix 2: Buying signals

Four tests, each scored 1 (weak) to 5 (strong): **Reason** = clear buying reason; **Volume** = enough volume; **Data** = data you can get; **Story** = a natural story for the first line. Scores are assessments; the basis column says what supports them.

| # | Signal | Segments | Mother intent (catalog) | Data source | Tool | Reason | Volume | Data | Story | Total /20 | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1h | Press report of a staff, long-service or year-end awards event (last 18 months) | S-A1 to S-A5 | Niche-specific play: recurring awards event | Nigerian press via Google News RSS (`news.google.com/rss/search?q=...&gl=NG`) | Clay HTTP column | 5 | 2 | 4 | 5 | 16 | 12+ examples found in one search session [PRESS]; volume INFERRED |
| S1o | Press report of an upcoming gala or "call for nominations" (next 6 weeks) | S-B1, S-B2 | Companies attending / hosting an event | Same RSS, organiser keywords | Clay HTTP column | 5 | 1 | 4 | 5 | 15 | 5 galas found [PRESS]; low volume INFERRED |
| S2 | LinkedIn post about a staff awards event or gala | All | LinkedIn content engagement / content mentions | LinkedIn posts | Treg (pending sign-in and test) or Apify post-search actor | 4 | 3 | 3 | 5 | 15 | Treg "LinkedIn posts" is partner-only; other LinkedIn endpoints untested. Volume and Nigeria coverage INFERRED |
| S3 | Hiring HR, engagement, internal comms or events roles in Lagos (last 60 days) | All | Hiring specific roles | LinkedIn Jobs, job boards | Clay "Find Jobs"; Treg job providers (Hirebase, JobsPipe, TheirStack) untested | 2 | 3 | 4 | 2 | 11 | Link to awards buying is INFERRED; works as a secondary flag |
| S4 | New HR / People or events leader in last 90 days | S-A1 to S-A5, S-B1 | New leadership (past 90 days) | LinkedIn profiles | Clay "Find People" with start date; Treg People Data Labs untested | 3 | 2 | 4 | 4 | 13 | "First year-end awards in the role" angle INFERRED |
| S5 | Lookalikes of past clients (Red Bull, UBA, Carry1st, Heirs, Huawei) | S-A1 to S-A5 | Lookalike of customers | Company firmographics | Clay lookalike search | 2 | 3 | 3 | 3 | 11 | Past clients bought custom, not Ready Made [facts.md]; fit INFERRED |
| S6 | CIPM HR Oscars / HR best-practice winners | S-A1 to S-A5 | Niche-specific play | cipmnigeria.org/hroscars and press winner lists | Clay HTTP scrape | 2 | 1 | 4 | 3 | 10 | Winners confirmed [PRESS]; yearly list, not a timing trigger |
| S7 | Firmographic TAM (Lagos, 201 to 5,000 staff, target industries) | S-A1 to S-A5, S-B3 | Mass sending campaigns | LinkedIn company data | Clay "Find Companies" | 2 | 5 | 4 | 2 | 13 | Seasonal timing only; reply rate INFERRED lower than C1 |
| S8 | Lagos event businesses on Google Maps | S-B3 | Niche-specific play (physical world) | Google Maps listings | Clay Google Maps search | 1 | 3 | 4 | 1 | 9 | List source, no timing |

### Killed signals

| Signal | Why |
|---|---|
| Fundraising (Crunchbase) | Buyers are established employers and organisers; funding has no link to awards timing |
| Technographics (BuiltWith) | No web-facing tool indicates an awards purchase |
| Website visitors (RB2B) | US-only individual identification |
| Ticket listings (Eventbrite, Selar, Tix.africa) | No verified programmatic search; a one-time list build, not a workflow |
| Headcount growth > 20% | No timing link to year-end awards |
| Treg "Company news & signals" / "Hiring & headcount" | Marked enterprise-only on treg.to; Google News RSS and Clay cover the same jobs |

**Compounding insight:** S1 is one build with two keyword sets (HR vs organisers). S2, S3 and S4 are universal across HR and organiser segments with keyword swaps. Only S6 and S8 are segment-specific.

---

## Top signals to build first

| Rank | Signal | Workflow | Why first |
|---|---|---|---|
| 1 | **S1h** Press: staff awards last year | W1 | Highest score (16). A company that held awards last December very likely holds them this December (INFERRED from the recurring annual pattern in [PRESS]). Free data, one Clay HTTP build, and the story writes itself: "saw your long-service awards last year". |
| 2 | **S2** LinkedIn awards posts | W1 (coverage) | Catches companies the press missed, with the same story. Blocked on Treg sign-in and a test call; Apify is the fallback. |
| 3 | **S1o** Press: upcoming galas | W2 | Same build as S1h with organiser keywords; fixed ceremony dates make 24 to 72 hours a strong reason. Small volume, so treat as quick wins. |
| 4 | **S4** New HR leader | W3 | Adds volume to C1 with a natural "first year-end in the role" story. Standard Clay action. |
| 5 | **S7** TAM list | W4 | Not a timing signal, but needed as the control batch for the signal-led vs TAM test (C1 vs C3). |

---

## Matrix 3: Workflow tracker

| W # | Status | Workflow name | Mother intent | Signals | Cell | Persona | Industry | Company size | Channel | Launch date | Total leads | Clay URL | Copy URL |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W1 | Spec approved (rev 2) | Staff awards, mid-December to January | Niche-specific: recurring awards event (+ hosting an event) | S1h, S2 (+S6 flag) | C1 | P1, P2 (P4 for 51-200) | S-A1 to S-A5 | 51+ | Email + LinkedIn | | | | |
| W2 | Planned | Upcoming Lagos awards gala | Hosting an event | S1o, S2 | C2 | P3, P4 | S-B1, S-B2 | Any | Email + LinkedIn | | | | |
| W3 | Planned | New HR leader before year-end | New leadership | S4 (+S3 flag) | C1 / C3 | P1 | S-A1 to S-A5 | 200+ | Email + LinkedIn | | | | |
| W4 | Planned | Lagos HR TAM: end-of-year awards | Mass sending | S7 | C3 | P1, P2 | S-A1 to S-A5 | 201-5,000 | Email | | | | |
| W5 | Planned | Past-client lookalikes | Lookalike of customers | S5 | C1 / C3 | P1 | S-A1 to S-A5 | 200+ | Email | | | | |
| W6 | Planned | Lagos event agencies and associations | Niche-specific (physical world) | S7, S8 | C4 | P3, P4 | S-B2, S-B3 | Any | Email | | | | |

Columns added at launch: Campaigns, Enrichment 1-5, # Iteration, Changelog, Steps, Total Emails, Progress, Bounce.

## Gaps to close

- No `context/icp/icp.md` or `context/icp/personas.md`. Personas here are INFERRED; confirm who signs off on award purchases (HR, Internal Comms, procurement).
- Treg coverage of Nigerian LinkedIn posts, jobs and people data is untested.
- Volumes and Clay credit costs per signal: [TBD] after the first runs.
