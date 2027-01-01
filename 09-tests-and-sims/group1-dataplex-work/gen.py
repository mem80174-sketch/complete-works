import json
OUT="repo-path/legal/outreach/group1-dataplex/"
H=8760; P=0.0896; GAL=264.172052; WPRICE=15.66/1000*GAL
CAP=[(0.165,260172.0),(0.3655,576320.0)]
PUE={"best":1.04355,"mid":1.10043,"worst":1.23726}

def m(x):
    s="-" if x<0 else ""
    x=abs(x)
    if x>=1000: return "%s$%.2fB" % (s, x/1000) if x/1000>=10 else "%s$%.2fB" % (s, x/1000)
    if x>=10: return "%s$%sM" % (s, format(x, ",.1f"))
    return "%s$%.2fM" % (s, x)

def per100:
    w=[c[1]*WPRICE/1e6 for c in CAP]
    e154=[100*1000*H*(1.54-p)*P/1e6 for p in (PUE["worst"],PUE["best"])]
    e109=[100*1000*H*(1.09-p)*P/1e6 for p in (PUE["worst"],PUE["best"])]
    return w,e154,e109

def scale(mw):
    w=[mw/100*c[1]*WPRICE/1e6 for c in CAP]
    e154=sorted(mw*1000*H*(1.54-p)*P/1e6 for p in PUE.values)
    e109=sorted(mw*1000*H*(1.09-p)*P/1e6 for p in PUE.values)
    gwh=sorted(mw*1000*H*(1.54-p)/1e6 for p in PUE.values)
    return w,e154,e109,gwh

T=[]
T.append(dict(id="hut8", name="Hut 8", site="River Bend campus, West Feliciana Parish (St. Francisville), Louisiana",
 route="info@hut8.com (Hut 8 contact page and site footer, general inquiries). Attn: Victor Semah, Chief Legal Officer, or Asher Genoot, CEO.",
 attn="Attn: Victor Semah, Chief Legal Officer",
 scale_txt="245 MW IT leased (15-year lease, $7.0B base-term value); 330 MW IT commercialized; up to 1,000 MW potential expansion; Phase 1 capital investment up to $10B",
 timeline="Initial data hall scheduled for completion and commissioning in Q2 2027, more halls over the rest of 2027",
 mw=245, mw_note="245 MW IT leased",
 rev="Published: expected average annual NOI of $454M on the 245 MW lease, about $37.8M per month. Each month of earlier delivery is worth about $37.8M of pulled-forward NOI (about $0.154M per MW per month).",
 extra="Hut 8 committed $16M to local water infrastructure (May 19, 2026 news item on its River Bend page).",
 sources=["https://www.hut8.com/data-centers/river-bend","https://www.sec.gov/Archives/edgar/data/1964789/000110465925122052/hut-20251217xex99d1.htm"],
 hook="your energy-first River Bend campus in Louisiana"))
T.append(dict(id="qts", name="QTS Data Centers / Blackstone", site="Bessemer, Alabama mega-campus (Project Marvel)",
 route="sales@q.com (QTS site footer and contact page). The QTS contact page also has a Supplier Interest option routed to Procurement. Attn: Adam Haubenreich, Chief Legal and Risk Officer, or Brian Herlihy, Chief Development Officer.",
 attn="Attn: Adam Haubenreich, Chief Legal and Risk Officer",
 scale_txt="$14.5B campus investment; MW not published in the sources checked",
 timeline="Buildout expected over the next five to seven years, in phases (ABC 33/40, Oct 27, 2026)",
 mw=None, mw_note="MW not published",
 rev="No published lease or revenue figure for this campus, so early-revenue value per month saved cannot be priced yet.",
 extra="QTS says that once operational the data halls use closed-loop cooling that does not need a continuous water supply, so water savings here would apply mainly to construction, commissioning, and any non-closed-loop loads, not to steady operation.",
 sources=["https://q.com/resources/building-bessemers-next-chapter-the-facts-about-qtss-investment/","https://q.com/data-centers/bessemer/","https://abc3340.com/news/abc-3340-news-iteam/next-for-bessemer-qts-eyes-5-7-year-buildout-talks-on-economic-benefits-data-center-development-jefferson-county-continuing-coverage-follow-up-tax-revenue-investment-questions-construction-employment"],
 hook="your $14.5 billion Bessemer, Alabama campus"))
T.append(dict(id="starwood", name="Starwood Digital Ventures", site="Project Tamarack, Mason County, West Virginia",
 route="StarwoodInvestorRelations@starwood.com (Starwood Capital contact page, investor relations; no SDV-specific email found). Attn: Anthony Balestrieri, CEO, Starwood Digital Ventures.",
 attn="Attn: Anthony Balestrieri, CEO, Starwood Digital Ventures",
 scale_txt="$12B planned investment; about 2.16 GW of power; about 1,500 jobs (Governor's office)",
 timeline="No public construction or completion timeline found",
 mw=2160, mw_note="about 2.16 GW of power (may be utility capacity, not IT load; treated as an upper-bound scale)",
 rev="No published lease or revenue figure, so early-revenue value per month saved cannot be priced yet.",
 extra="Certified as a High Impact Data Center by West Virginia in September 2026.",
 sources=["https://governor.wv.gov/article/governor-morrisey-announces-more-81-billion-new-investment-west-virginia-business-summit","https://www.wsaz.com/2026/09/03/starwood-digital-ventures-announces-data-center-mason-county/","https://projecttamarack.com/"],
 hook="Project Tamarack in Mason County, West Virginia"))
T.append(dict(id="google", name="Google", site="Jackson County, Alabama data center campus (plus Google's own compute hardware)",
 route="Google Patent Opportunity Submission portal: https://www.google.com/patents/opportunitysubmission/ . Caveat: Google considers licensing offers for granted patents only and asks that pending applications not be submitted, so use a counsel-introduced contact before grant. Attn: Kent Walker, President, Global Affairs and Chief Legal Officer.",
 attn="Attn: Kent Walker, President, Global Affairs and Chief Legal Officer",
 scale_txt="$1.5B expansion investment across 2026 and 2027; campus MW not published in the sources checked",
 timeline="Expansion investment spread across 2026 and 2027",
 mw=None, mw_note="MW not published",
 rev="No published revenue figure for this campus, so early-revenue value per month saved cannot be priced yet.",
 extra="Google says it funds 100% of its own power and infrastructure costs for the expansion.",
 sources=["https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/alabama-investment-june-2026/","https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/Google_Strengthens_Alabama_Presence.pdf"],
 hook="your Jackson County, Alabama campus expansion"))
T.append(dict(id="meta", name="Meta", site="Richland Parish, Louisiana (Hyperion); also Huntsville and Montgomery, Alabama (plus Meta's own compute hardware)",
 route="Counsel-introduced contact preferred; otherwise email: CorporateSecretary@meta.com (Meta DEF 14A, Apr 16, 2026, listed for shareholder and Secretary communications). Attn: C.J. Mahoney, Chief Legal Officer, or Daniel Gross, Co-Lead, Meta Compute.",
 attn="Attn: C.J. Mahoney, Chief Legal Officer",
 scale_txt="Richland Parish: 5 GW compute capacity, more than $50B investment; Alabama: Montgomery more than $1.5B, Alabama total more than $3B with Huntsville",
 timeline="Construction expected to run through 2030 (American Buildout tracker, citing the Dec 2024 announcement)",
 mw=5000, mw_note="5 GW compute capacity (planned, full build)",
 rev="No published lease or revenue figure, so early-revenue value per month saved cannot be priced yet.",
 extra="",
 sources=["https://datacenters.atmeta.com/2026/07/deepening-our-investment-in-richland-parish-louisiana/","https://americanbuildout.com/meta-hyperion","https://datacenters.atmeta.com/2025/09/montgomery-were-growing/"],
 hook="your Richland Parish, Louisiana campus and your Alabama campuses"))
T.append(dict(id="amazon", name="Amazon / AWS", site="Caddo and Bossier Parishes and Shreveport, northwest Louisiana (three planned campuses) (plus Amazon's own compute hardware)",
 route="Counsel-introduced NDA path only. Amazon's published business-proposal policy declines unrequested proposals and takes no confidentiality duty without a signed agreement; do not use Amazon or AWS site forms. amazon-ir@amazon.com is investor relations only. Attn: David Zapolsky, Chief Global Affairs and Legal Officer, or Matt Garman, CEO, AWS.",
 attn="Attn: David Zapolsky, Chief Global Affairs and Legal Officer",
 scale_txt="$18B planned investment across three campuses; MW not published in the sources checked",
 timeline="No public completion timeline found",
 mw=None, mw_note="MW not published",
 rev="No published revenue figure, so early-revenue value per month saved cannot be priced yet.",
 extra="Amazon says its data centers use air cooling most of the year and water only on the hottest days (less than 13% of the year in this region), and plans up to $400M for public water infrastructure for the three campuses.",
 sources=["https://www.aboutamazon.com/news/company-news/amazon-data-center-louisiana-new-jobs"],
 hook="your northwest Louisiana campuses"))

for t in T:
    base="rapid-assembly building and shelter hardware, modular data-center campus structures, water-efficient thermal and cooling infrastructure"
    if t["id"] in ("google","meta","amazon"):
        base += ", compute and data-center hardware"
    t["cats"]=base

SCOPE_EMAIL = "I don't want to assume what scope fits your plans. It could be rapid build speed on its own, a data-center campus or farm package, or broader multi-use modular infrastructure. Under a mutual NDA, I would share the full set of tiered package options so your team can choose the exact scope that fits your build."
SCOPE_TEASER = "Scope is open: from rapid build speed alone, to a data-center campus or farm package, to broader multi-use modular infrastructure. Under mutual NDA, I would share the full tiered package options so your team can choose the exact scope that fits your build."

EMAIL = """To: {route}
Subject: U.S. patent-pending rapid-build and campus infrastructure - licensing inquiry

{attn}

Hello,

I'm the project, an independent inventor in California. I hold U.S. patent-pending filings in {cats}, and power and solar infrastructure. With {hook} in mind, I would welcome a licensing or partnership conversation, or a referral to whoever handles technology licensing.

{scope}

All technical disclosures, briefings, and patent-pending details are shared strictly behind a signed mutual NDA. I have a one-page mutual NDA ready to send on reply. Email works best for me, and I'm available for consulting if useful.

More about me: [site-redacted]
My published vbench study: [REDACTED]

Best regards,
the project
Independent Inventor
[site-redacted]
[email-redacted]"""

TEASER = """For: {name} ({site})
{attn}

U.S. patent-pending infrastructure from independent inventor the project: {cats}, plus power and solar infrastructure.

{scope}

Every technical detail is shared only behind a signed mutual NDA. Email works best for me.

[site-redacted] | vbench study DOI [REDACTED] | [email-redacted]"""

def email(t):
    return EMAIL.format(scope=SCOPE_EMAIL, **t)
def teaser(t):
    return TEASER.format(scope=SCOPE_TEASER, **t)

w100,e154_100,e109_100=per100
L=[]
A=L.append
A("# Group 1 DataPlex Campus Builders - Savings, Timeline and Profit Breakdown (PRIVATE)")
A("")
A("Prepared Mon Dec 21, 2026, early morning PT, for the project. Private working file. Nothing has been sent, and no Gmail draft was created.")
A("")
A("## Bottom line")
A("")
A("- the saved DataPlex records hold modeled operating numbers (water capture and PUE) but no CapEx savings %, no cost-per-MW for the build, and no build-time or schedule figure. So price savings on construction and time to finish cannot be stated from the files, and no such number is invented here.")
A("- Operating savings that CAN be modeled from the files, per 100 MW of IT load per year: recovered cooling water %s to %s; facility power %s to %s against the Uptime Institute 2025 industry-average PUE of 1.54, but only %s to %s against the hyperscale fleet average PUE of 1.09 (negative means the modeled PUE is higher than that bar)." % (m(w100[0]), m(w100[1]), m(e154_100[0]), m(e154_100[1]), m(e109_100[0]), m(e109_100[1])))
A("- Early revenue from faster delivery: Hut 8 is the only target with a published figure, about $37.8M of NOI per month on its 245 MW lease. Months saved is not established, so this is a per-month value, not a total.")
A("- Every figure is a model estimate, not benched. Nothing has been built or measured.")
A("")
A("## What was checked")
A("")
A("- repo-path/legal/outreach/: the 17-company contacts and teasers file, the 3-state contacts file, the licensing teaser template, and the one-page mutual NDA draft.")
A("- DataPlex records: the earth-sheltered data-center packet (JX-PPA-050, named Dataplex by project on Dec 11, 2026) and its Dec 10-11 run notes, and MYSTERIUM-BUNDLE-001 Part III (earth-sheltered computing halls, farm, mound city and regular versions).")
A("- The Dec 20, 2026 day-one full audit folder and its Bundles 1-4 filing record. The DataPlex material is in MYSTERIUM-BUNDLE-001; the Bundles 1-4 specs filed Dec 20-21 do not contain it. No file named ref-item-251 or ref-item-5 with DataPlex numbers was found; the ref-item-5 note on file is a Dec 1 outreach record.")
A("- Public campus figures were checked on company, state, SEC and news pages on Dec 21, 2026.")
A("")
A("## the portfolio figures used (modeled, private)")
A("")
A("| Figure | Value | Label and source |")
A("|---|---|---|")
A("| Share of evaporated cooling water captured | 0.165 (cover only) and 0.3655 (cover plus water store plus night coil), desert case, 100 MW | MODELED, ASSUMED sizes. Dataplex packet spec section 6.23 |")
A("| Water evaporated at 100 MW | 180.0 m3/h; captured 260,172.0 m3/yr and 576,320.0 m3/yr | DERIVED from LBNL 2016 1.8 L per kWh. Section 6.23 |")
A("| PUE, best / mid / worst | 1.04355 / 1.10043 / 1.23726 | MODELED. Section 6.26 |")
A("| PUE Monte Carlo | P05 1.08742, P50 1.11409, P95 1.1455 | MODELED. Section 6.26 |")
A("| Reference PUE bars | best hyperscale campus 1.04; hyperscale fleet average 1.09; Uptime Institute 2025 average 1.54 | PUBLISHED, as quoted in section 6.26 |")
A("| Own excavation as share of mound fill | 0.3646 fully buried under a raised mound; 0.1571 half buried | DERIVED. MYSTERIUM-BUNDLE-001 [0128]. A fill share, not a cost saving |")
A("| Build time or construction cost saving | none in the files | The Dec 1 numbers review also recorded no build-time or cost-reduction figure for buildings or factory builds |")
A("")
A("## Public price inputs")
A("")
A("| Input | Value | Source |")
A("|---|---|---|")
A("| Industrial electricity price, rolling 12 months ending Sept 2026 | 8.96 cents/kWh | EIA Electric Power Monthly Table 5.3, https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_5_03 |")
A("| Commercial water plus sewer, historical sample average, 50 cities | $15.66 per 1,000 gal = $%.3f per m3 | https://www.thesmartwatervalve.com/water-rates (34 of 50 schedules expired; site-specific rates will differ) |" % WPRICE)
A("| U.S. and Canada all-in greenfield data-center development cost | $17.6M per MW average, excluding chips and GPUs | Cushman & Wakefield 2026 Development Cost Guide, Sept 3, 2026, https://ir.cushmanwakefield.com/news/press-release-details/2026/Cushman--Wakefield-Releases-2026-Data-Center-Development-Cost-Guide-Citing-21-Rise-in-Per-MW-Construction-Costs/default.aspx . Shown as a market baseline only; the files give no % saving against it |")
A("")
A("## Formulas")
A("")
A("- Water saved per year (m3) = MW / 100 x captured volume per 100 MW (260,172.0 or 576,320.0 m3/yr).")
A("- Water $ saved per year = water saved (m3) x $%.3f per m3." % WPRICE)
A("- Facility energy difference per year (kWh) = MW x 1,000 x 8,760 h x (reference PUE - modeled PUE). Assumes full IT load all year.")
A("- Power $ saved per year = energy difference x $0.0896 per kWh.")
A("- Early revenue = months saved x monthly revenue or NOI. Months saved is not established in the files, so only the per-month value is shown.")
A("- CapEx savings = not computed: the files hold no construction cost or % saving.")
A("")
A("## Summary comparison")
A("")
A("| Company | Campus scale (public) | Conventional time to finish (public) | DataPlex time to finish | Time saved | Modeled yearly water + power savings | Early-revenue value |")
A("|---|---|---|---|---|---|---|")
for t in T:
    if t["mw"]:
        w,e154,e109,g=scale(t["mw"])
        sav="Water %s-%s; power vs 1.54 %s-%s; vs 1.09 %s to %s" % (m(w[0]),m(w[1]),m(e154[0]),m(e154[-1]),m(e109[0]),m(e109[-1]))
    else:
        sav="Per 100 MW: water %s-%s; power vs 1.54 %s-%s; vs 1.09 %s to %s" % (m(w100[0]),m(w100[1]),m(e154_100[0]),m(e154_100[1]),m(e109_100[0]),m(e109_100[1]))
    rev = "About $37.8M NOI per month earlier" if t["id"]=="hut8" else "Not priceable (no public revenue figure; months saved not established)"
    A("| %s | %s | %s | Not established (no build-time figure in the files) | Not established | %s | %s |" % (t["name"], t["scale_txt"], t["timeline"], sav, rev))
A("")
A("The water and power columns are modeled operating ranges from the files scaled to each campus. They are not quotes, and they assume the campus uses evaporative cooling at the LBNL baseline. Where a company already runs closed-loop or mostly air cooling, the real water saving is smaller.")
A("")
for i,t in enumerate(T,1):
    A("## %d. %s - %s" % (i, t["name"], t["site"]))
    A("")
    A("- Public scale: %s." % t["scale_txt"])
    A("- Public timeline: %s." % t["timeline"])
    if t["extra"]: A("- Note: %s" % t["extra"])
    A("- Outreach route: %s" % t["route"])
    A("")
    A("Price savings breakdown by category:")
    A("")
    A("| Category | Figure | Basis |")
    A("|---|---|---|")
    A("| Construction / CapEx | Not established | No construction cost or % saving in the files |")
    A("| Site fill | Own dig supplies 0.1571 to 0.3646 of mound fill | DERIVED fill share; no dollar value attached in the files |")
    if t["mw"]:
        w,e154,e109,g=scale(t["mw"])
        A("| Cooling water (OpEx) | %s to %s per year | Scaled to %s |" % (m(w[0]), m(w[1]), t["mw_note"]))
        A("| Facility power vs industry-average PUE 1.54 | %s to %s per year (%s to %s GWh) | Modeled PUE 1.23726 to 1.04355 |" % (m(e154[0]), m(e154[-1]), format(g[0],",.0f"), format(g[-1],",.0f")))
        A("| Facility power vs hyperscale fleet PUE 1.09 | %s to %s per year | Negative = the modeled PUE is above this bar |" % (m(e109[0]), m(e109[-1])))
    else:
        A("| Cooling water (OpEx) | %s to %s per year per 100 MW | Campus MW not published |" % (m(w100[0]), m(w100[1])))
        A("| Facility power vs industry-average PUE 1.54 | %s to %s per year per 100 MW | Modeled PUE 1.23726 to 1.04355 |" % (m(e154_100[0]), m(e154_100[1])))
        A("| Facility power vs hyperscale fleet PUE 1.09 | %s to %s per year per 100 MW | Negative = the modeled PUE is above this bar |" % (m(e109_100[0]), m(e109_100[1])))
    A("")
    A("Build timeline and months saved: conventional timeline as published above; DataPlex time to finish and months saved are not established in the files. Profit / money saved: %s" % t["rev"])
    A("")
    A("Sources: " + " ; ".join(t["sources"]))
    A("")
A("## Caveats")
A("")
A("- All DataPlex figures are paper model values; a prototype or site study is needed before any performance statement.")
A("- PUE comparisons depend on the reference bar. Against top hyperscale fleets the modeled mid and worst cases do not beat the published 1.09 average.")
A("- Water value uses a national sample average price and the LBNL evaporative baseline; QTS and Amazon publicly describe low-water cooling, which lowers the real water saving there.")
A("- Savings numbers stay private. They are not in the emails or teasers.")
A("")
A("## Scope framing (project, Dec 21, 2026)")
A("")
A("Every email and teaser stays open across scopes, from rapid build speed alone, through a data-center campus or farm package, to broader multi-use modular infrastructure, and says that under mutual NDA the full tiered package options are shared so the company can choose the scope that fits its build.")
open(OUT+"00-GROUP1-SAVINGS-TIMELINE-PROFIT-BREAKDOWN.md","w").write("\n".join(L)+"\n")

E=["# Group 1 DataPlex Campus Builders - NDA-Safe Outreach Emails (DRAFTS, NOT SENT)","","Private drafts for project to review, edit, and send the owner. Nothing has been sent and no Gmail draft was created. Each email names only broad already-filed categories, gives no mechanisms, features, or application numbers, and stays open across scopes.","","Sender: the project, [email-redacted]",""]
S=["# Group 1 DataPlex Campus Builders - NDA-Safe Executive Teasers (DRAFTS, NOT SENT)","","Private drafts for project to review. Broad already-filed categories only; open across scopes.",""]
for i,t in enumerate(T,1):
    E += ["## Email %d - %s" % (i,t["name"]),"", "~~~", email(t), "~~~", ""]
    S += ["## Teaser %d - %s" % (i,t["name"]),"", "~~~", teaser(t), "~~~", ""]
open(OUT+"01-GROUP1-NDA-SAFE-EMAILS.md","w").write("\n".join(E))
open(OUT+"02-GROUP1-NDA-SAFE-TEASERS.md","w").write("\n".join(S))
json.dump([{**t, "email": email(t), "teaser": teaser(t)} for t in T], open("repo-path/group1-dataplex-work/targets.json","w"), indent=1)
