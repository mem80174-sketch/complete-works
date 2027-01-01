# Group 1 DataPlex Campus Builders - Savings, Timeline and Profit Breakdown (PRIVATE)

Prepared Mon Dec 21, 2026, early morning PT, for the project. Private working file. Nothing has been sent, and no Gmail draft was created.

## Bottom line

- the saved DataPlex records hold modeled operating numbers (water capture and PUE) but no CapEx savings %, no cost-per-MW for the build, and no build-time or schedule figure. So price savings on construction and time to finish cannot be stated from the files, and no such number is invented here.
- Operating savings that CAN be modeled from the files, per 100 MW of IT load per year: recovered cooling water $1.08M to $2.38M; facility power $23.8M to $39.0M against the Uptime Institute 2025 industry-average PUE of 1.54, but only -$11.6M to $3.65M against the hyperscale fleet average PUE of 1.09 (negative means the modeled PUE is higher than that bar).
- Early revenue from faster delivery: Hut 8 is the only target with a published figure, about $37.8M of NOI per month on its 245 MW lease. Months saved is not established, so this is a per-month value, not a total.
- Every figure is a model estimate, not benched. Nothing has been built or measured.

## What was checked

- 12-business-and-licensing/outreach: the 17-company contacts and teasers file, the 3-state contacts file, the licensing teaser template, and the one-page mutual NDA draft.
- DataPlex records: the earth-sheltered data-center packet (JX-PPA-050, named Dataplex by project on Dec 11, 2026) and its Dec 10-11 run notes, and MYSTERIUM-BUNDLE-001 Part III (earth-sheltered computing halls, farm, mound city and regular versions).
- The Dec 20, 2026 day-one full audit folder and its Bundles 1-4 filing record. The DataPlex material is in MYSTERIUM-BUNDLE-001; the Bundles 1-4 specs filed Dec 20-21 do not contain it. No file named ACIS-251 or ACIS-5 with DataPlex numbers was found; the ACIS-5 note on file is a Dec 1 outreach record.
- Public campus figures were checked on company, state, SEC and news pages on Dec 21, 2026.

## the portfolio figures used (modeled, private)

| Figure | Value | Label and source |
|---|---|---|
| Share of evaporated cooling water captured | 0.165 (cover only) and 0.3655 (cover plus water store plus night coil), desert case, 100 MW | MODELED, ASSUMED sizes. Dataplex packet spec section 6.23 |
| Water evaporated at 100 MW | 180.0 m3/h; captured 260,172.0 m3/yr and 576,320.0 m3/yr | DERIVED from LBNL 2016 1.8 L per kWh. Section 6.23 |
| PUE, best / mid / worst | 1.04355 / 1.10043 / 1.23726 | MODELED. Section 6.26 |
| PUE Monte Carlo | P05 1.08742, P50 1.11409, P95 1.1455 | MODELED. Section 6.26 |
| Reference PUE bars | best hyperscale campus 1.04; hyperscale fleet average 1.09; Uptime Institute 2025 average 1.54 | PUBLISHED, as quoted in section 6.26 |
| Own excavation as share of mound fill | 0.3646 fully buried under a raised mound; 0.1571 half buried | DERIVED. MYSTERIUM-BUNDLE-001 [0128]. A fill share, not a cost saving |
| Build time or construction cost saving | none in the files | The Dec 1 numbers review also recorded no build-time or cost-reduction figure for buildings or factory builds |

## Public price inputs

| Input | Value | Source |
|---|---|---|
| Industrial electricity price, rolling 12 months ending Sept 2026 | 8.96 cents/kWh | EIA Electric Power Monthly Table 5.3, https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_5_03 |
| Commercial water plus sewer, historical sample average, 50 cities | $15.66 per 1,000 gal = $4.137 per m3 | https://www.thesmartwatervalve.com/water-rates (34 of 50 schedules expired; site-specific rates will differ) |
| U.S. and Canada all-in greenfield data-center development cost | $17.6M per MW average, excluding chips and GPUs | Cushman & Wakefield 2026 Development Cost Guide, Sept 3, 2026, https://ir.cushmanwakefield.com/news/press-release-details/2026/Cushman--Wakefield-Releases-2026-Data-Center-Development-Cost-Guide-Citing-21-Rise-in-Per-MW-Construction-Costs/default.aspx . Shown as a market baseline only; the files give no % saving against it |

## Formulas

- Water saved per year (m3) = MW / 100 x captured volume per 100 MW (260,172.0 or 576,320.0 m3/yr).
- Water $ saved per year = water saved (m3) x $4.137 per m3.
- Facility energy difference per year (kWh) = MW x 1,000 x 8,760 h x (reference PUE - modeled PUE). Assumes full IT load all year.
- Power $ saved per year = energy difference x $0.0896 per kWh.
- Early revenue = months saved x monthly revenue or NOI. Months saved is not established in the files, so only the per-month value is shown.
- CapEx savings = not computed: the files hold no construction cost or % saving.

## Summary comparison

| Company | Campus scale (public) | Conventional time to finish (public) | DataPlex time to finish | Time saved | Modeled yearly water + power savings | Early-revenue value |
|---|---|---|---|---|---|---|
| Hut 8 | 245 MW IT leased (15-year lease, $7.0B base-term value); 330 MW IT commercialized; up to 1,000 MW potential expansion; Phase 1 capital investment up to $10B | Initial data hall scheduled for completion and commissioning in Q2 2027, more halls over the rest of 2027 | Not established (no build-time figure in the files) | Not established | Water $2.64M-$5.84M; power vs 1.54 $58.2M-$95.5M; vs 1.09 -$28.3M to $8.93M | About $37.8M NOI per month earlier |
| QTS Data Centers / Blackstone | $14.5B campus investment; MW not published in the sources checked | Buildout expected over the next five to seven years, in phases (ABC 33/40, Oct 27, 2026) | Not established (no build-time figure in the files) | Not established | Per 100 MW: water $1.08M-$2.38M; power vs 1.54 $23.8M-$39.0M; vs 1.09 -$11.6M to $3.65M | Not priceable (no public revenue figure; months saved not established) |
| Starwood Digital Ventures | $12B planned investment; about 2.16 GW of power; about 1,500 jobs (Governor's office) | No public construction or completion timeline found | Not established (no build-time figure in the files) | Not established | Water $23.2M-$51.5M; power vs 1.54 $513.3M-$841.7M; vs 1.09 -$249.7M to $78.8M | Not priceable (no public revenue figure; months saved not established) |
| Google | $1.5B expansion investment across 2026 and 2027; campus MW not published in the sources checked | Expansion investment spread across 2026 and 2027 | Not established (no build-time figure in the files) | Not established | Per 100 MW: water $1.08M-$2.38M; power vs 1.54 $23.8M-$39.0M; vs 1.09 -$11.6M to $3.65M | Not priceable (no public revenue figure; months saved not established) |
| Meta | Richland Parish: 5 GW compute capacity, more than $50B investment; Alabama: Montgomery more than $1.5B, Alabama total more than $3B with Huntsville | Construction expected to run through 2030 (American Buildout tracker, citing the Dec 2024 announcement) | Not established (no build-time figure in the files) | Not established | Water $53.8M-$119.2M; power vs 1.54 $1.19B-$1.95B; vs 1.09 -$577.9M to $182.3M | Not priceable (no public revenue figure; months saved not established) |
| Amazon / AWS | $18B planned investment across three campuses; MW not published in the sources checked | No public completion timeline found | Not established (no build-time figure in the files) | Not established | Per 100 MW: water $1.08M-$2.38M; power vs 1.54 $23.8M-$39.0M; vs 1.09 -$11.6M to $3.65M | Not priceable (no public revenue figure; months saved not established) |

The water and power columns are modeled operating ranges from the files scaled to each campus. They are not quotes, and they assume the campus uses evaporative cooling at the LBNL baseline. Where a company already runs closed-loop or mostly air cooling, the real water saving is smaller.

## 1. Hut 8 - River Bend campus, West Feliciana Parish (St. Francisville), Louisiana

- Public scale: 245 MW IT leased (15-year lease, $7.0B base-term value); 330 MW IT commercialized; up to 1,000 MW potential expansion; Phase 1 capital investment up to $10B.
- Public timeline: Initial data hall scheduled for completion and commissioning in Q2 2027, more halls over the rest of 2027.
- Note: Hut 8 committed $16M to local water infrastructure (May 19, 2026 news item on its River Bend page).
- Outreach route: info@hut8.com (Hut 8 contact page and site footer, general inquiries). Attn: Victor Semah, Chief Legal Officer, or Asher Genoot, CEO.

Price savings breakdown by category:

| Category | Figure | Basis |
|---|---|---|
| Construction / CapEx | Not established | No construction cost or % saving in the files |
| Site fill | Own dig supplies 0.1571 to 0.3646 of mound fill | DERIVED fill share; no dollar value attached in the files |
| Cooling water (OpEx) | $2.64M to $5.84M per year | Scaled to 245 MW IT leased |
| Facility power vs industry-average PUE 1.54 | $58.2M to $95.5M per year (650 to 1,065 GWh) | Modeled PUE 1.23726 to 1.04355 |
| Facility power vs hyperscale fleet PUE 1.09 | -$28.3M to $8.93M per year | Negative = the modeled PUE is above this bar |

Build timeline and months saved: conventional timeline as published above; DataPlex time to finish and months saved are not established in the files. Profit / money saved: Published: expected average annual NOI of $454M on the 245 MW lease, about $37.8M per month. Each month of earlier delivery is worth about $37.8M of pulled-forward NOI (about $0.154M per MW per month).

Sources: https://www.hut8.com/data-centers/river-bend ; https://www.sec.gov/Archives/edgar/data/1964789/000110465925122052/hut-20251217xex99d1.htm

## 2. QTS Data Centers / Blackstone - Bessemer, Alabama mega-campus (Project Marvel)

- Public scale: $14.5B campus investment; MW not published in the sources checked.
- Public timeline: Buildout expected over the next five to seven years, in phases (ABC 33/40, Oct 27, 2026).
- Note: QTS says that once operational the data halls use closed-loop cooling that does not need a continuous water supply, so water savings here would apply mainly to construction, commissioning, and any non-closed-loop loads, not to steady operation.
- Outreach route: sales@q.com (QTS site footer and contact page). The QTS contact page also has a Supplier Interest option routed to Procurement. Attn: Adam Haubenreich, Chief Legal and Risk Officer, or Brian Herlihy, Chief Development Officer.

Price savings breakdown by category:

| Category | Figure | Basis |
|---|---|---|
| Construction / CapEx | Not established | No construction cost or % saving in the files |
| Site fill | Own dig supplies 0.1571 to 0.3646 of mound fill | DERIVED fill share; no dollar value attached in the files |
| Cooling water (OpEx) | $1.08M to $2.38M per year per 100 MW | Campus MW not published |
| Facility power vs industry-average PUE 1.54 | $23.8M to $39.0M per year per 100 MW | Modeled PUE 1.23726 to 1.04355 |
| Facility power vs hyperscale fleet PUE 1.09 | -$11.6M to $3.65M per year per 100 MW | Negative = the modeled PUE is above this bar |

Build timeline and months saved: conventional timeline as published above; DataPlex time to finish and months saved are not established in the files. Profit / money saved: No published lease or revenue figure for this campus, so early-revenue value per month saved cannot be priced yet.

Sources: https://q.com/resources/building-bessemers-next-chapter-the-facts-about-qtss-investment/ ; https://q.com/data-centers/bessemer/ ; https://abc3340.com/news/abc-3340-news-iteam/next-for-bessemer-qts-eyes-5-7-year-buildout-talks-on-economic-benefits-data-center-development-jefferson-county-continuing-coverage-follow-up-tax-revenue-investment-questions-construction-employment

## 3. Starwood Digital Ventures - Project Tamarack, Mason County, West Virginia

- Public scale: $12B planned investment; about 2.16 GW of power; about 1,500 jobs (Governor's office).
- Public timeline: No public construction or completion timeline found.
- Note: Certified as a High Impact Data Center by West Virginia in September 2026.
- Outreach route: StarwoodInvestorRelations@starwood.com (Starwood Capital contact page, investor relations; no SDV-specific email found). Attn: Anthony Balestrieri, CEO, Starwood Digital Ventures.

Price savings breakdown by category:

| Category | Figure | Basis |
|---|---|---|
| Construction / CapEx | Not established | No construction cost or % saving in the files |
| Site fill | Own dig supplies 0.1571 to 0.3646 of mound fill | DERIVED fill share; no dollar value attached in the files |
| Cooling water (OpEx) | $23.2M to $51.5M per year | Scaled to about 2.16 GW of power (may be utility capacity, not IT load; treated as an upper-bound scale) |
| Facility power vs industry-average PUE 1.54 | $513.3M to $841.7M per year (5,728 to 9,394 GWh) | Modeled PUE 1.23726 to 1.04355 |
| Facility power vs hyperscale fleet PUE 1.09 | -$249.7M to $78.8M per year | Negative = the modeled PUE is above this bar |

Build timeline and months saved: conventional timeline as published above; DataPlex time to finish and months saved are not established in the files. Profit / money saved: No published lease or revenue figure, so early-revenue value per month saved cannot be priced yet.

Sources: https://governor.wv.gov/article/governor-morrisey-announces-more-81-billion-new-investment-west-virginia-business-summit ; https://www.wsaz.com/2026/09/03/starwood-digital-ventures-announces-data-center-mason-county/ ; https://projecttamarack.com/

## 4. Google - Jackson County, Alabama data center campus (plus Google's own compute hardware)

- Public scale: $1.5B expansion investment across 2026 and 2027; campus MW not published in the sources checked.
- Public timeline: Expansion investment spread across 2026 and 2027.
- Note: Google says it funds 100% of its own power and infrastructure costs for the expansion.
- Outreach route: Google Patent Opportunity Submission portal: https://www.google.com/patents/opportunitysubmission/ . Caveat: Google considers licensing offers for granted patents only and asks that pending applications not be submitted, so use a counsel-introduced contact before grant. Attn: Kent Walker, President, Global Affairs and Chief Legal Officer.

Price savings breakdown by category:

| Category | Figure | Basis |
|---|---|---|
| Construction / CapEx | Not established | No construction cost or % saving in the files |
| Site fill | Own dig supplies 0.1571 to 0.3646 of mound fill | DERIVED fill share; no dollar value attached in the files |
| Cooling water (OpEx) | $1.08M to $2.38M per year per 100 MW | Campus MW not published |
| Facility power vs industry-average PUE 1.54 | $23.8M to $39.0M per year per 100 MW | Modeled PUE 1.23726 to 1.04355 |
| Facility power vs hyperscale fleet PUE 1.09 | -$11.6M to $3.65M per year per 100 MW | Negative = the modeled PUE is above this bar |

Build timeline and months saved: conventional timeline as published above; DataPlex time to finish and months saved are not established in the files. Profit / money saved: No published revenue figure for this campus, so early-revenue value per month saved cannot be priced yet.

Sources: https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/alabama-investment-june-2026/ ; https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/Google_Strengthens_Alabama_Presence.pdf

## 5. Meta - Richland Parish, Louisiana (Hyperion); also Huntsville and Montgomery, Alabama (plus Meta's own compute hardware)

- Public scale: Richland Parish: 5 GW compute capacity, more than $50B investment; Alabama: Montgomery more than $1.5B, Alabama total more than $3B with Huntsville.
- Public timeline: Construction expected to run through 2030 (American Buildout tracker, citing the Dec 2024 announcement).
- Outreach route: Counsel-introduced contact preferred; otherwise email: CorporateSecretary@meta.com (Meta DEF 14A, Apr 16, 2026, listed for shareholder and Secretary communications). Attn: C.J. Mahoney, Chief Legal Officer, or Daniel Gross, Co-Lead, Meta Compute.

Price savings breakdown by category:

| Category | Figure | Basis |
|---|---|---|
| Construction / CapEx | Not established | No construction cost or % saving in the files |
| Site fill | Own dig supplies 0.1571 to 0.3646 of mound fill | DERIVED fill share; no dollar value attached in the files |
| Cooling water (OpEx) | $53.8M to $119.2M per year | Scaled to 5 GW compute capacity (planned, full build) |
| Facility power vs industry-average PUE 1.54 | $1.19B to $1.95B per year (13,260 to 21,745 GWh) | Modeled PUE 1.23726 to 1.04355 |
| Facility power vs hyperscale fleet PUE 1.09 | -$577.9M to $182.3M per year | Negative = the modeled PUE is above this bar |

Build timeline and months saved: conventional timeline as published above; DataPlex time to finish and months saved are not established in the files. Profit / money saved: No published lease or revenue figure, so early-revenue value per month saved cannot be priced yet.

Sources: https://datacenters.atmeta.com/2026/07/deepening-our-investment-in-richland-parish-louisiana/ ; https://americanbuildout.com/meta-hyperion ; https://datacenters.atmeta.com/2025/09/montgomery-were-growing/

## 6. Amazon / AWS - Caddo and Bossier Parishes and Shreveport, northwest Louisiana (three planned campuses) (plus Amazon's own compute hardware)

- Public scale: $18B planned investment across three campuses; MW not published in the sources checked.
- Public timeline: No public completion timeline found.
- Note: Amazon says its data centers use air cooling most of the year and water only on the hottest days (less than 13% of the year in this region), and plans up to $400M for public water infrastructure for the three campuses.
- Outreach route: Counsel-introduced NDA path only. Amazon's published business-proposal policy declines unrequested proposals and takes no confidentiality duty without a signed agreement; do not use Amazon or AWS site forms. amazon-ir@amazon.com is investor relations only. Attn: David Zapolsky, Chief Global Affairs and Legal Officer, or Matt Garman, CEO, AWS.

Price savings breakdown by category:

| Category | Figure | Basis |
|---|---|---|
| Construction / CapEx | Not established | No construction cost or % saving in the files |
| Site fill | Own dig supplies 0.1571 to 0.3646 of mound fill | DERIVED fill share; no dollar value attached in the files |
| Cooling water (OpEx) | $1.08M to $2.38M per year per 100 MW | Campus MW not published |
| Facility power vs industry-average PUE 1.54 | $23.8M to $39.0M per year per 100 MW | Modeled PUE 1.23726 to 1.04355 |
| Facility power vs hyperscale fleet PUE 1.09 | -$11.6M to $3.65M per year per 100 MW | Negative = the modeled PUE is above this bar |

Build timeline and months saved: conventional timeline as published above; DataPlex time to finish and months saved are not established in the files. Profit / money saved: No published revenue figure, so early-revenue value per month saved cannot be priced yet.

Sources: https://www.aboutamazon.com/news/company-news/amazon-data-center-louisiana-new-jobs

## Caveats

- All DataPlex figures are paper model values; a prototype or site study is needed before any performance statement.
- PUE comparisons depend on the reference bar. Against top hyperscale fleets the modeled mid and worst cases do not beat the published 1.09 average.
- Water value uses a national sample average price and the LBNL evaporative baseline; QTS and Amazon publicly describe low-water cooling, which lowers the real water saving there.
- Savings numbers stay private. They are not in the emails or teasers.

## Scope framing (project, Dec 21, 2026)

Every email and teaser stays open across scopes, from rapid build speed alone, through a data-center campus or farm package, to broader multi-use modular infrastructure, and says that under mutual NDA the full tiered package options are shared so the company can choose the scope that fits its build.

---

## Step 4 update (Dec 21, 2026, approved by project: "Ah I see. Yes please run")

The gaps above marked "Not established" are now filled with Step 4 modeled estimates. Full detail is in 03-GROUP1-STEP4-MODELED-FIGURES-AND-GOALS.md, the model is step4_group1_dataplex_sim.py, and the audit is 03-GROUP1-STEP4-AUDIT.json. The files still hold no build-time or construction-cost figure, so the schedule cut (20% / 36% / 50%) and construction-cost cut (0% / 8% / 20%) are published modular-construction benchmarks used as a PUBLIC PROXY, not measured DataPlex results.

Per 100 MW, against a 21-month conventional build:

| Item | Worst (Tier C) | Mid (Tier M) | Best (Tier P) |
|---|---|---|---|
| DataPlex time to finish | 16.8 months | 13.4 months | 10.5 months |
| Months saved | 4.2 | 7.6 | 10.5 |
| Construction CapEx saving | $0 | $140.8M | $352.0M |
| Financing carry saved (8% assumed) | $49.3M | $88.7M | $123.2M |
| Early-delivery revenue (Hut 8 NOI per MW proxy) | $64.9M | $116.7M | $162.1M |
| Total 10-year money saved | $362.5M | $715.1M | $1.05B |

Mid-case 10-year totals by company: Hut 8 $1.75B (245 MW); Starwood $15.45B (2.16 GW, upper bound); Meta $17.00B (5 GW); QTS $691.3M per 100 MW, campus $2.35B / $5.70B / $8.87B at derived 340 / 824 / 1,283 MW; Google $361.9M per 100 MW, expansion $127.4M / $308.4M / $480.4M at derived 35 / 85 / 133 MW; Amazon $380.4M per 100 MW, campus $1.61B / $3.89B / $6.06B at derived 423 / 1,023 / 1,593 MW.

Each company's published goals and objectives are listed in the 03 file and on the Page. The six emails and six teasers are unchanged.
