# CLAUDE.md: Meta4 Solutions GTM Context OS

## Company
Meta4 Solutions (createyourmeta-iv.com): Lagos product design studio that designs and manufactures awards, trophies and corporate gifts in Nigeria; launching Ready Made Awards (standardised, modular awards) for the -ember season. Sources: context/docs/research/2026-12-04-*.md

## How this folder works
- `.claude/skills/`: reusable Claude skills for this GTM work. Read when a task matches a skill.
- `context/icp/`: ideal customer profiles and buyer personas. Read before any targeting, list building or copy.
- `context/positioning/`: positioning, category, differentiators, competitors. Read before writing any messaging.
- `context/messaging/`: approved messaging, value props, objection handling. Read before writing copy.
- `context/brand-kit/`: logos, colors, fonts, tone of voice. Read before producing any visual or written asset.
- `context/docs/research/`: raw research with sources. Read when you need a fact; add here when you find one.
- `knowledge-base/playbooks/`: repeatable GTM processes. Read before running a campaign or motion.
- `knowledge-base/learnings/`: what worked and what did not. Read before planning; add after each result.
- `meetings/`: meeting notes, named YYYY-MM-DD-topic.md. Read for decisions and context from calls.
- `output/campaigns/`: finished campaign assets, one folder per campaign. Write final deliverables here.
- `tools/`: scripts and tool configs. Read before automating anything.
- `weekly-priorities/`: one file per ISO week (YYYY-Www.md). Read at the start of every session.
- `work-log/`: one file per ISO week, matching weekly-priorities. Append an entry after every change.

## File index (update when a file is added, renamed or removed)

Root
- `CLAUDE.md`: this file. `README.md`: repo overview. `THIRD-PARTY.md`: licenses and credits (gtm-starter-kit, treg).
- `.mcp.json`: MCP connectors (leadash, treg). `.gitignore`: keeps `.env`, internal research and Clay sessions out of Git.
- `.env`: local secrets, gitignored, never committed.

context/
- `icp/ready-made-awards-icp-draft.md`: ICP hypotheses and the two-cell test (HR vs organisers).
- `icp/signal-matrix.md`: segments x personas, buying signals with scores, workflow tracker (W1 to W6).
- `positioning/positioning.md`: category, target customer, alternative, unique value, proof, positioning statement.
- `positioning/value-proposition.md`: job, pain, gain and proof per persona.
- `positioning/competitors.md`: competitor table, where Meta4 wins and loses, how to respond.
- `positioning/ready-made-awards-positioning.md`: Ready Made Awards product detail (offer rows, custom vs Ready Made).
- `messaging/messaging.md`: core message, four pillars with proof, persona angles, words to use and avoid.
- `messaging/facts.md`: the only approved source of names, numbers and claims for copy.
- `docs/case-studies.md`: every customer story found (cleared, public-not-cleared, unattributed quotes).
- `docs/gtm-system.md`: end-to-end outbound system (12 steps, tools, decisions, four pillars).
- `docs/research/2026-12-04-timothy-answers.md`: Timothy's answers on price, lead time, MOQ, sender, proof (cite as [TA-2026-12-04]).
- `docs/research/2026-12-04-website-and-blog.md`: public site and blog capture ([WEB], [BLOG]).
- `docs/research/2026-12-04-internal-context-doc.md`: internal doc, LOCAL ONLY (gitignored, never commit or send).
- `brand-kit/brand.md`: tone of voice and key phrases from Meta4's own copy (logos, colours, fonts not collected yet).

output/campaigns/
- `campaign-strategy.md`: first list of 22 ideas (#1 to #22, January on hold), then v2: 19 ranked ideas (V2-01 to V2-19).
- `2027-q1-brief.md`: Q1 2027 decisions and open questions.
- `held-staff-awards-last-year/workflow-spec.md`: W1 spec, revision 2 (staff awards mid-December to January).
- `held-staff-awards-last-year/week2b-audience-build.md`: Week 2B Audience segments and Workflow build guide and log. `held-staff-awards-last-year/clay-build.md`: W1 Clay build log (workbook, tables, views, waterfall, signal results, open items); `signals/`: Google News fetch, Claude's event readings and LinkedIn (Treg) readings, 2026-12-15.

knowledge-base/
- `playbooks/signal-matrix-framework.md`, `playbooks/workflow-anatomy.md`: targeting and workflow method (Mother Intent Catalog).
- `playbooks/copy-frameworks.md`, `playbooks/copy-iron-laws.md`, `playbooks/linkedin-dm-frameworks.md`, `playbooks/copy-bans.yaml`: copy rules and frameworks.
- `playbooks/clay/actions-data-credits.md`, `clay/expert.md`, `clay/formulas.md`, `clay/iron-laws.md`, `clay/prompts.md`: Clay reference.
- `playbooks/templates/facts-template.md`: template behind facts.md.
- `learnings/`: empty (`.gitkeep`); add after each result.

diagrams/
- `gtm-system.svg`: layout of the Miro board "Meta4 Solutions GTM System" (https://miro.com/app/board/uXjVEEX9WEM=/), drawn from `context/docs/gtm-system.md`.

meetings/: empty (`.gitkeep`).

weekly-priorities/ and work-log/: `2026-W46.md`, `2026-W47.md`, `2026-W49.md`, `2026-W50.md` (no W48); work-log also has `2026-W51.md`. Week 1 summary is at the top of `work-log/2026-W50.md`.

.claude/skills/: one folder per skill listed under Skills below; each folder's `SKILL.md` lists its own scripts and references.

tools/
- `rex/`: Clay API client (`clay_*.py`), ClayLens extension (`claylens/`), table registry (`registry/INDEX.md`), templates, tests and setup docs (README, GETTING_STARTED, COOKIE_SETUP). Session files stay out of Git.
- `signals/w1_google_news.py`: W1 Google News RSS fetch (signal S1h), runs outside Clay.
- `crawl4ai/README.md`, `agent-browser/README.md`: setup notes.

## Rules
- Cite a source for every company fact (link or file path in context/docs/research/).
- Never invent numbers. If a number is unknown, write [TBD] and flag it.
- No em dashes in any copy.
- Ask before sending or publishing anything.
- Log every change in this week's work log (work-log/YYYY-Www.md).

## Skills (.claude/skills/, from bolaji-ships/gtm-starter-kit; credits in THIRD-PARTY.md)
- Strategy: `signal-matrix` (ICP/signal matrix), `campaign-strategy` (15-25 campaign ideas), `build-workflow-spec` (approved workflow spec, no copy).
- Copy: `campaign-copy` (cold email and LinkedIn DM copy, gated on an approved spec), `prompt-builder` (per-row AI prompts).
- Clay build: `campaign-contract` -> `design-clay-table-json` -> `import-clay-table` -> `save-clay-schema`; `build-clay` (build or audit a full workbook).
- Clay cost and data: `calculate-costs`, `workspace-cost-audit`, `export-tables` (to local CSV, gitignored).
- QA and deliverability: `campaign-qa` (Leadash via exports, Option L), `leadash-inbox-placement-test` (Leadash + MailReach; use this), `inbox-placement-test` (Bison original, reference only).
- Research and visuals: `crawl4ai` (crawl sites to Markdown), `agent-browser` (drive a browser), `miro-gtm-flowchart` (needs Miro connected), `treg` (data and signal tools via the treg connector).

## Tools
- Clay: enrichment, list building and AI columns. Most skills above run on it.
- Leadash: cold email sending. MCP connector `leadash` (.mcp.json, https://www.leadash.com/api/mcp); authorize via /mcp. Syntax: `{a|b}` spintax, `{{custom:field}}` variables. Ask before any create, launch or send.
- Treg: pay-per-call gateway to 4,300+ data tools (signals, enrichment, email find/verify). MCP connector `treg` (.mcp.json, https://treg.to/mcp/); authorize via /mcp. Skill: `treg`. No CLI install. Ask before any batch spend.
- Google Sheets: shared lists and reporting.
- Claude Docs: "Meta4 GTM OS" (https://claude.ai/artifact/HQ2Zh5ibVXjE3jBj67btfs), a read copy of every file in `context/` and `output/` (research excluded), one tab per file, as of commit 361af58 (re-synced 2026-12-14). GitHub stays the source of truth; re-sync after edits. Notion and Google Docs were not connected on 2026-12-14.
- `tools/rex/`: unofficial Clay API client (uses your browser session) plus the ClayLens cost extension. Keep session files out of Git.
- `tools/crawl4ai/`, `tools/agent-browser/`: setup notes for the local crawler and browser tools.
