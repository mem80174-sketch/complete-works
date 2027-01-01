import json, os, hashlib
os.umask(0o077)
D="/workspace/legal/outreach/group1-dataplex/"
o=json.load(open(D+"03-GROUP1-STEP4-RESULTS.json"))
CASES=["worst","mid","best"]
def m(x):
    s="-" if x<0 else ""; x=abs(x)
    if x>=1e9: return "%s$%.2fB"%(s,x/1e9)
    if x>=1e6: return "%s$%.1fM"%(s,x/1e6)
    if x>=1e3: return "%s$%.0fk"%(s,x/1e3)
    return "%s$%.0f"%(s,x)
def mo(x): return "%.1f"%(x)

L=[]; A=L.append
A("# Group 1 DataPlex - Step 4 Modeled Figures and Company Goals (PRIVATE)")
A("")
A("Prepared Mon Dec 21, 2026, early morning PT. project approved this targeted Step 4 pass (\"Ah I see. Yes please run\"). Nothing has been sent and no Gmail draft was created. The six emails and six teasers are unchanged.")
A("")
A("Labels: STEP 4 MODELED ESTIMATE = output of this model. VERIFIED PUBLIC BASELINE = published company, state, SEC or industry figure. PUBLIC PROXY = published modular-construction benchmark used in place of a figure the files do not hold. MODELED = the own Dataplex model output. ASSUMED = input chosen for the model.")
A("")
A("## Headline Step 4 modeled estimates (per 100 MW of IT load)")
A("")
A("| Item | Worst (Tier C) | Mid (Tier M) | Best (Tier P) | Basis |")
A("|---|---|---|---|---|")
P=o["per_100mw"]
def row(label, fn, basis):
    A("| %s | %s | %s | %s | %s |" % (label, fn(P["worst"]), fn(P["mid"]), fn(P["best"]), basis))
row("Conventional time to finish", lambda p: mo(p["conventional_months"])+" months", "Reference 21 months, midpoint of published 18-24 month hyperscale build")
row("DataPlex time to finish", lambda p: mo(p["dataplex_months"])+" months", "PUBLIC PROXY schedule cut 20% / 36% / 50%")
row("Months saved", lambda p: mo(p["months_saved"])+" months", "PUBLIC PROXY")
row("Construction CapEx saving", lambda p: m(p["scaled_capex_saving"]), "PUBLIC PROXY cost cut 0% / 8% / 20% on $17.6M per MW")
row("Financing carry saved", lambda p: m(p["scaled_carry_saving"]), "ASSUMED 8% cost of capital x months saved")
row("Cooling water saved per year", lambda p: m(p["scaled_water_saving_year"]), "MODELED capture 0.165 / 0.3655, evaporative baseline")
row("Facility power saved per year vs PUE 1.54", lambda p: m(p["scaled_power_saving_year"]), "MODELED PUE 1.23726 / 1.10043 / 1.04355")
row("Early-delivery revenue", lambda p: m(p["scaled_early_revenue"]), "Hut 8 published NOI per MW-month x months saved (proxy)")
row("Total 10-year money saved", lambda p: m(p["scaled_total_10y"]), "CapEx + carry + early revenue + 10 x yearly water and power")
A("")
e=o["envelope"]
A("Widest schedule spread across the published 18-30 month build range: months saved %s to %s; DataPlex time to finish %s to %s months." % (mo(e["months_saved_low"]), mo(e["months_saved_high"]), mo(e["dataplex_months_low"]), mo(e["dataplex_months_high"])))
A("")
A("## How each gap was filled")
A("")
A("- Construction price savings: the files hold no construction cost or % saving. The model uses published modular data-center benchmarks as a PUBLIC PROXY for the modular rapid-build approach: 0% worst (conservative), about 8% mid (SemiAnalysis: modular lowers capex about 8% per MW), up to 20% best (industry analysts on modular construction, via Salas O'Brien). Applied to the Cushman & Wakefield 2026 all-in $17.6M per MW (excluding chips).")
A("- Time to finish and months saved: the files hold no build-time figure. The Dec 6, 2026 quick-fill note says it \"\" (qualitative only). PUBLIC PROXY schedule cut: 20% worst, about 36% mid (SemiAnalysis: modular compresses timelines about 36%, seven to nine months), 50% best (high end of the 20-50% modular range).")
A("- Early-delivery revenue: months saved x monthly NOI. Hut 8 publishes expected average annual NOI of $454M on 245 MW, about $0.154M per MW per month; that per-MW rate is used as a PROXY for the other five.")
A("- Financing carry saved: construction capital tied up for fewer months, at an ASSUMED 8% cost of capital.")
A("- Water and power: the own modeled capture shares and PUE, adjusted per company where the company publishes its cooling approach or PUE.")
A("- Site fill: the derived fill share (own dig supplies 0.1571 to 0.5209 of mound fill) is listed but not costed, because no fill or haul price is on file.")
A("")
A("## Formulas")
A("")
A("- Months saved = conventional months (21) x schedule cut. DataPlex months = 21 - months saved.")
A("- CapEx saving = MW x $17.6M x cost cut.")
A("- Carry saving = MW x $17.6M x 0.08 x months saved / 12.")
A("- Water saving per year = MW / 100 x captured m3 per 100 MW x $4.137 per m3 x company water factor.")
A("- Power saving per year = MW x 1,000 x 8,760 x (company reference PUE - modeled PUE) x $0.0896.")
A("- Early revenue = MW x NOI per MW-month x months saved.")
A("- Total 10-year money saved = CapEx saving + carry saving + early revenue + 10 x (water + power savings per year). Not discounted.")
A("- Derived campus MW (QTS, Google, Amazon) = published investment / $/MW: low = investment / $42.6M ($17.6M all-in + up to $25M AI fit-out), mid = investment / $17.6M, high = investment / $11.3M (JLL shell and core). If the announced investment includes chips, real facility MW is nearer the low end.")
A("")
A("## Per-company goals and Step 4 modeled estimates")
A("")
for co in o["companies"]:
    A("### %s - %s" % (co["name"], co["campus"]))
    A("")
    A("Published goals and objectives (VERIFIED PUBLIC BASELINE):")
    A("")
    for g in co["goals"]: A("- " + g)
    A("")
    A("- Scale: %s." % co["mw_basis"])
    A("- Power reference: %s." % co["pue_ref_label"])
    A("- Water: %s." % co["water_note"])
    A("- Revenue: %s." % co["noi_note"])
    A("")
    if "published" in co["mw_used"]:
        A("| Case | DataPlex time to finish | Months saved | CapEx saving | Carry saved | Water saved / yr | Power saved / yr | Early revenue | Total 10-yr |")
        A("|---|---|---|---|---|---|---|---|---|")
        for c in CASES:
            en=co["cases"][c]; p=en["per_mw"]; k=en["campus"]
            A("| %s, %s | %s mo | %s mo | %s | %s | %s | %s | %s | %s |" % (c, en["tier"], mo(p["dataplex_months"]), mo(p["months_saved"]), m(k["capex_saving"]), m(k["carry_saving"]), m(k["water_saving_year"]), m(k["power_saving_year"]), m(k["early_revenue"]), m(k["total_10y"])))
    else:
        dm=co["mw_used"]["derived"]
        A("Derived campus MW: low %.0f, mid %.0f, high %.0f." % (dm["low"], dm["mid"], dm["high"]))
        A("")
        A("| Case | DataPlex time to finish | Months saved | Per 100 MW total 10-yr | Campus total 10-yr (derived low / mid / high MW) | Campus CapEx saving (mid MW) | Campus early revenue (mid MW) | Per 100 MW water / power per yr |")
        A("|---|---|---|---|---|---|---|---|")
        for c in CASES:
            en=co["cases"][c]; p=en["per_mw"]; h=en["per_100mw"]; cd=en["campus_derived"]
            A("| %s, %s | %s mo | %s mo | %s | %s / %s / %s | %s | %s | %s / %s |" % (c, en["tier"], mo(p["dataplex_months"]), mo(p["months_saved"]), m(h["total_10y"]), m(cd["low"]["total_10y"]), m(cd["mid"]["total_10y"]), m(cd["high"]["total_10y"]), m(cd["mid"]["capex_saving"]), m(cd["mid"]["early_revenue"]), m(h["water_saving_year"]), m(h["power_saving_year"])))
    A("")
A("## Levers included and attribution")
A("")
A("| Lever | The record | Use in this model |")
A("|---|---|---|")
A("| Earth-sheltered data center (Dataplex), three versions | Named by project Dec 11, 2026; packet JX-PPA-050; MYSTERIUM-BUNDLE-001 Part III | Water capture and PUE figures |")
A("| Quick-fill construction | , : \"\"; , : dig larger, quick-fill a dome or shell over the data center | Qualitative basis for the schedule and cost lever; no number of the, so PUBLIC PROXY used |")
A("| Hexagonal shared-wall hall modules | MYSTERIUM-BUNDLE-001 [0126] | Modular build basis; no cost figure |")
A("| Own excavation as fill | MYSTERIUM-BUNDLE-001 [0128] | Listed, not costed |")
A("| Spidey builders fleet | spidey-builders results: mixed fleet about 1.5-2x faster than any single class (model, physical test needed) | Noted only; not applied, because it compares machine classes, not campus schedules |")
A("| Syldrun control layer (HSYLCTL1) | Standing Step 4 item | Cooling and schedule timing control; no utilization or savings number given, per the standing rule |")
A("| Tier C / M / P | the three build tiers, each holding multiple options | Mapped worst = C, mid = M, best = P |")
A("")
A("Trade-secret and nuclear items were not used and do not appear here.")
A("")
A("## Caveats")
A("")
A("- Schedule and construction-cost cuts are PUBLIC PROXY benchmarks for modular construction, not measured DataPlex results. A site study or prototype is needed before any performance claim.")
A("- Power savings turn negative where the modeled PUE is above the company's reference (Google and Meta in worst and mid; Amazon in worst).")
A("- Early-delivery revenue for five companies uses Hut 8's NOI per MW as a proxy.")
A("- Derived MW for QTS, Google and Amazon depends on whether announced investment includes chips and fit-out.")
A("- Starwood's 2.16 GW is power required and may exceed IT load.")
A("- These figures stay private and are not in the emails or teasers.")
A("")
A("## Sources")
A("")
for s in ["https://blog.opendock.com/data-center-construction-timeline","https://gr1d.us/insights/data-center-construction-timeline","https://www.itiger.com/news/1154078823","https://salasobrien.com/news/data-centers-modular-construction/","https://build.inc/insights/data-center-construction-costs-2026","https://mlq.ai/glossary/mep-infrastructure/","https://www.hut8.com/our-platform","https://www.hut8.com/data-centers/river-bend","https://q.com/news/qts-2025-sustainability-report/","https://governor.wv.gov/article/governor-morrisey-announces-more-81-billion-new-investment-west-virginia-business-summit","https://www.prnewswire.com/news-releases/starwood-capital-group-launches-starwood-digital-ventures-302038363.html","https://sustainability.google/reports/247-carbon-free-energy/","https://sustainability.google/operating-sustainably/","https://datacenters.atmeta.com/building-responsibly-together-our-2026-sustainability-report/","https://aws.amazon.com/sustainability/","https://www.aboutamazon.com/news/company-news/amazon-data-center-louisiana-new-jobs"]:
    A("- " + s)
open(D+"03-GROUP1-STEP4-MODELED-FIGURES-AND-GOALS.md","w").write("\n".join(L)+"\n")

# audit
def sha(p): return hashlib.sha256(open(p,"rb").read).hexdigest
before=dict(l.split[::-1] for l in open(D+"backups/outreach-sha256-before-step4.txt").read.strip.splitlines)
audit={
 "run":"Step 4 targeted Group 1 DataPlex pass","date":"Dec 21, 2026 PT","approved_by":"project, 'Ah I see. Yes please run'",
 "tests_passed":o["tests_passed"],"tests_total":o["tests_total"],"tests":o["tests"],
 "inclusion":[
  {"lever":"Dataplex earth-sheltered data center","words":"Dec 11, 2026 naming; three versions Dec 18, 2026","status":"included: water capture, PUE"},
  {"lever":"Quick-fill construction","words":" Dec 6, 2026: ","status":"included qualitatively; schedule/cost number is PUBLIC PROXY"},
  {"lever":"Quick-fill over data center","words":" Dec 9, 2026: ","status":"included qualitatively"},
  {"lever":"Hex shared-wall modules","words":"BUNDLE-001 [0126]","status":"included as modular basis"},
  {"lever":"Own excavation fill","words":"BUNDLE-001 [0128]","status":"listed, needs_sim for cost"},
  {"lever":"Spidey builders","words":"mixed fleet ~1.5-2x faster than any single class","status":"noted, not applied"},
  {"lever":"Syldrun control layer HSYLCTL1","words":"standing Step 4 item","status":"included as control layer, no number given"},
  {"lever":"Tier C/M/P","words":"three build tiers, multiple options each","status":"mapped to worst/mid/best"}],
 "scope_note":"Targeted pass on the Group 1 economics gaps only; not a full all-ideas Step 4 combine. The mandatory full verbatim inclusion audit across every message was not run for this targeted pass.",
 "outreach_unchanged":{f: sha(D+f)==before.get(f) for f in ["01-GROUP1-NDA-SAFE-EMAILS.md","02-GROUP1-NDA-SAFE-TEASERS.md"]},
 "secrets_nuclear":"not used",
 "sent":"nothing sent; no Gmail drafts",
}
open(D+"03-GROUP1-STEP4-AUDIT.json","w").write(json.dumps(audit,indent=1))
print(audit["outreach_unchanged"], audit["tests_passed"], audit["tests_total"])
PY
