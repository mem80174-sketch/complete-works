#!/usr/bin/env python3
"""
Step 4 targeted combine-and-test: Group 1 DataPlex campus builders.
PRIVATE. First-order engineering-economics model. Pointers, not proof.

project approved the run on Dec 21, 2026 ("Ah I see. Yes please run").

What this model does
- Fills the Group 1 gaps (construction price savings, time to finish, months saved,
  early-delivery revenue, combined multi-year money saved) with Worst / Mid / Best cases,
  mapped to Tier C (commercial), Tier M (middle) and Tier P (top-end).
- Uses the own modeled DataPlex figures where they exist (water capture, PUE, fill share).
- Where the files hold no figure (construction cost saving, build-time saving), uses PUBLISHED
  modular / prefabricated data-center construction benchmarks as a proxy for the modular
  rapid-build approach, clearly labelled PUBLIC PROXY. These are not the measured results.
- Scales to each company's campus using published MW, or a derived MW range from published
  investment / published $/MW, with the formula shown.

Rules kept: no over-unity (capture share <= 1, PUE >= 1, schedule factor in (0, 1]);
no contractor quotes invented; every input tagged with its source label.
"""
import json, os, hashlib

os.umask(0o077)
HERE = os.path.dirname(os.path.abspath(__file__))

HOURS = 8760
POWER_USD_PER_KWH = 0.0896      # EIA industrial, rolling 12 months ending Sep 2026 [PUBLISHED]
WATER_USD_PER_M3 = 15.66 / 1000 * 264.172052   # 50-city commercial water+sewer sample avg [PUBLISHED, sample]
HORIZON_YEARS = 10              # ASSUMED analysis horizon for multi-year operating savings
DISCOUNT = 0.08                 # ASSUMED discount rate for carry-cost saving

# the DataPlex modeled figures (packet JX-PPA-050 spec sections 6.23, 6.26; BUNDLE-001 [0128])
CAPTURE = {"worst": 0.165, "mid": 0.3655, "best": 0.3655}   # MODELED; best kept at 0.3655 (no higher modeled value on file)
CAPTURED_M3_PER_100MW = {"worst": 260172.0, "mid": 576320.0, "best": 576320.0}  # DERIVED in the spec
PUE = {"worst": 1.23726, "mid": 1.10043, "best": 1.04355}   # MODELED
FILL_SHARE = {"worst": 0.1571, "mid": 0.3646, "best": 0.5209}  # DERIVED fill share, not costed

# Public construction benchmarks
CONV_RANGE = (18.0, 30.0)
CONV_MONTHS = {"worst": 21.0, "mid": 21.0, "best": 21.0}  # PUBLISHED ranges: 18-30 months (GR1D, 2026); 18-24 (Opendock, 2026); JLL 18 months for 50 MW
TIME_CUT = {  # PUBLIC PROXY for modular rapid build, schedule reduction
    "worst": 0.20,  # low end, modular construction 20-50% faster (industry analysts, via Salas O'Brien)
    "mid": 0.36,    # SemiAnalysis: modular compresses data-center timelines ~36% (7-9 months)
    "best": 0.50,   # high end of 20-50%
}
CAPEX_CUT = {  # PUBLIC PROXY, construction cost reduction
    "worst": 0.0,   # conservative bound: no saving
    "mid": 0.08,    # SemiAnalysis: ~8% lower capex per MW for modular
    "best": 0.20,   # up to 20% (industry analysts, via Salas O'Brien)
}
COST_PER_MW = {"low": 11.3e6, "mid": 17.6e6, "high": 17.6e6 + 25.0e6}  # JLL 2026 shell+core; C&W 2026 all-in; + JLL AI fit-out up to $25M/MW
SHELL_SHARE = (0.09, 0.14)  # core and shell share of construction cost, Turner & Townsend 2025-26

CASES = ["worst", "mid", "best"]
TIER = {"worst": "Tier C (commercial)", "mid": "Tier M (middle)", "best": "Tier P (top-end)"}

COMPANIES = [
 dict(id="hut8", name="Hut 8", campus="River Bend, Louisiana",
      mw_published=245.0, mw_basis="245 MW IT leased (published)",
      invest=None,
      pue_ref=1.54, pue_ref_label="industry average 1.54 (no Hut 8 PUE published)",
      water_factor=1.0, water_note="No Hut 8 cooling-water statement found; evaporative baseline used",
      noi_month=454e6/12, noi_note="Published expected average annual NOI $454M on the 245 MW lease",
      goals=["Power-first development: 'high-velocity, utility-scale origination' to scale power 'often faster and more cost-effectively' (Hut 8 platform page)",
             "Execution certainty and capital efficiency through a staged, repeatable development model (River Bend page)",
             "Initial data hall completion and commissioning Q2 2027, more halls over the rest of 2027 (SEC exhibit, Dec 17, 2025)",
             "Phase 1 capital investment up to $10B; up to 1,000 MW potential expansion"]),
 dict(id="qts", name="QTS Data Centers / Blackstone", campus="Bessemer, Alabama",
      mw_published=None, mw_basis="MW not published; derived from $14.5B / $/MW range",
      invest=14.5e9,
      pue_ref=1.54, pue_ref_label="industry average 1.54 (no QTS PUE published)",
      water_factor=0.0, water_note="QTS: closed-loop cooling consumes no water for cooling once operational, so modeled operational water saving set to 0",
      noi_month=None, noi_note="No published lease NOI; Hut 8 NOI-per-MW proxy used",
      goals=["$14.5B Bessemer campus, built in phases over five to seven years",
             "Closed-loop cooling that consumes no water for cooling once operational (standard for new greenfield sites since 2019)",
             "46% WUE improvement in 2025; 100% carbon-free operational electricity; 100% of new buildings designed to Green Building Standards",
             "Community: scholarships for Bessemer graduates, local hiring, no local property tax incentives sought"]),
 dict(id="starwood", name="Starwood Digital Ventures", campus="Project Tamarack, Mason County, West Virginia",
      mw_published=2160.0, mw_basis="about 2.16 GW power required (published; may be utility capacity, upper-bound scale)",
      invest=12.0e9,
      pue_ref=1.54, pue_ref_label="industry average 1.54 (no SDV PUE published)",
      water_factor=1.0, water_note="No SDV cooling-water statement found; evaporative baseline used",
      noi_month=None, noi_note="No published lease NOI; Hut 8 NOI-per-MW proxy used",
      goals=["$12B Mason County project requiring about 2.16 GW, about 1,500 jobs (WV Governor, Sept 2026)",
             "Developer pays project infrastructure costs rather than ratepayers",
             "Community-conscious infrastructure delivery (SDV CEO statement); no public completion timeline",
             "Starwood Capital: about $8B committed to data-center development, 1.5 GW, at SDV launch"]),
 dict(id="google", name="Google", campus="Jackson County, Alabama expansion",
      mw_published=None, mw_basis="MW not published; derived from $1.5B expansion / $/MW range",
      invest=1.5e9,
      pue_ref=1.09, pue_ref_label="hyperscale fleet average 1.09 (as quoted in the Dataplex spec)",
      water_factor=1.0, water_note="Google balances energy and water in cooling; no site WUE found; evaporative baseline used",
      noi_month=None, noi_note="No published lease NOI; Hut 8 NOI-per-MW proxy used",
      goals=["Operate on 24/7 carbon-free energy by 2030",
             "Replenish more freshwater than consumed; 2025 projects replenished about 78% of freshwater consumption",
             "$1.5B Jackson County expansion across 2026 and 2027; Google funds 100% of its power and infrastructure costs",
             "Contracted 300+ MW new generation in the TVA region; up to 50 MW advanced nuclear with Kairos and TVA"]),
 dict(id="meta", name="Meta", campus="Richland Parish, Louisiana (5 GW planned); Alabama campuses",
      mw_published=5000.0, mw_basis="5 GW compute capacity planned (published)",
      invest=50e9,
      pue_ref=1.09, pue_ref_label="hyperscale fleet average 1.09 (no Meta PUE published)",
      water_factor=0.14/1.8, water_note="Meta 2025 data-center WUE 0.14 vs LBNL 1.8 L/kWh baseline; water saving scaled by 0.14/1.8",
      noi_month=None, noi_note="No published lease NOI; Hut 8 NOI-per-MW proxy used",
      goals=["Expand Richland Parish to 5 GW compute capacity, more than $50B investment, Hyperion AI training cluster",
             "Construction expected to run through 2030 (tracker, citing Dec 2024 announcement)",
             "Matched 100% of annual electricity use with clean and renewable energy; WUE 0.14 in 2025",
             "Embodied carbon in data-center designs cut about 77% vs original specifications"]),
 dict(id="amazon", name="Amazon / AWS", campus="Northwest Louisiana, three planned campuses",
      mw_published=None, mw_basis="MW not published; derived from $18B / $/MW range",
      invest=18.0e9,
      pue_ref=1.14, pue_ref_label="AWS 2025 global average PUE 1.14 (published)",
      water_factor=0.13, water_note="Amazon: water cooling only on hottest days, less than 13% of the year in this region; water saving scaled by 0.13",
      noi_month=None, noi_note="No published lease NOI; Hut 8 NOI-per-MW proxy used",
      goals=["$18B planned investment across three northwest Louisiana campuses",
             "Net-zero carbon by 2040 (Climate Pledge); water positive by 2030",
             "Air cooling most of the year; water only above about 85 F",
             "Pays for its own energy and utility infrastructure; up to $400M for public water infrastructure"]),
]

HUT8_NOI_PER_MW_MONTH = (454e6/12) / 245.0

def derived_mw(invest):
    # low MW = investment / highest $/MW (facility + AI fit-out); high MW = investment / shell+core $/MW
    return {"low": invest / COST_PER_MW["high"], "mid": invest / COST_PER_MW["mid"], "high": invest / COST_PER_MW["low"]}

def per_mw_case(c, case):
    """All values per 1 MW IT for one case."""
    conv = CONV_MONTHS[case]
    cut = TIME_CUT[case]
    months_saved = conv * cut
    dp_months = conv - months_saved
    # construction cost basis per MW: all-in $17.6M per MW (facility, excl. chips), C&W 2026.
    capex_mw = COST_PER_MW["mid"]
    capex_save = capex_mw * CAPEX_CUT[case]
    carry = capex_mw * DISCOUNT * months_saved / 12.0   # financing carry avoided by earlier completion
    water = CAPTURED_M3_PER_100MW[case] / 100.0 * WATER_USD_PER_M3 * c["water_factor"]
    dpue = c["pue_ref"] - PUE[case]
    power = 1000.0 * HOURS * dpue * POWER_USD_PER_KWH
    noi_mw_month = (c["noi_month"] / c["mw_published"]) if c["noi_month"] else HUT8_NOI_PER_MW_MONTH
    early = noi_mw_month * months_saved
    ops_year = water + power
    total_10y = capex_save + carry + early + ops_year * HORIZON_YEARS
    return dict(conventional_months=conv, dataplex_months=dp_months, months_saved=months_saved,
                capex_per_mw=capex_mw, capex_saving_per_mw=capex_save, carry_saving_per_mw=carry,
                water_saving_per_mw_year=water, power_saving_per_mw_year=power, pue_modeled=PUE[case],
                early_revenue_per_mw=early, operating_saving_per_mw_year=ops_year,
                total_per_mw_10y=total_10y, fill_share=FILL_SHARE[case])

def scale(d, mw):
    keys = ["capex_saving_per_mw", "carry_saving_per_mw", "water_saving_per_mw_year", "power_saving_per_mw_year",
            "early_revenue_per_mw", "operating_saving_per_mw_year", "total_per_mw_10y"]
    return {k.replace("_per_mw", ""): d[k] * mw for k in keys}

def envelope:
    """Widest honest spread: worst = shortest published build (18 mo) x smallest cut (20%); best = longest (30 mo) x largest cut (50%)."""
    return {"months_saved_low": CONV_RANGE[0] * TIME_CUT["worst"], "months_saved_high": CONV_RANGE[1] * TIME_CUT["best"],
            "dataplex_months_low": CONV_RANGE[0] * (1 - TIME_CUT["best"]), "dataplex_months_high": CONV_RANGE[1] * (1 - TIME_CUT["worst"])}

def run:
    out = {"meta": {"run": "Step 4 targeted Group 1 DataPlex pass", "date": "Dec 21, 2026 PT", "private": True,
                    "horizon_years": HORIZON_YEARS, "discount_rate": DISCOUNT,
                    "power_usd_per_kwh": POWER_USD_PER_KWH, "water_usd_per_m3": WATER_USD_PER_M3},
           "inputs": {"capture": CAPTURE, "pue": PUE, "fill_share": FILL_SHARE, "conv_months": CONV_MONTHS,
                      "time_cut_public_proxy": TIME_CUT, "capex_cut_public_proxy": CAPEX_CUT, "cost_per_mw": COST_PER_MW},
           "per_100mw": {}, "companies": [], "envelope": envelope}
    # per-100-MW normalized model, generic (industry PUE 1.54, full evaporative baseline)
    generic = dict(pue_ref=1.54, water_factor=1.0, noi_month=None, mw_published=None)
    for case in CASES:
        d = per_mw_case(generic, case)
        out["per_100mw"][case] = {"tier": TIER[case], **d, **{"scaled_" + k: v for k, v in scale(d, 100.0).items}}
    for c in COMPANIES:
        rec = {k: c[k] for k in ("id", "name", "campus", "mw_basis", "pue_ref", "pue_ref_label", "water_factor", "water_note", "noi_note", "goals")}
        if c["mw_published"]:
            rec["mw_used"] = {"published": c["mw_published"]}
        else:
            rec["mw_used"] = {"derived": derived_mw(c["invest"]), "formula": "MW = published investment / $/MW; low = invest / $42.6M, mid = invest / $17.6M, high = invest / $11.3M"}
        rec["cases"] = {}
        for case in CASES:
            d = per_mw_case(c, case)
            entry = {"tier": TIER[case], "per_mw": d, "per_100mw": scale(d, 100.0)}
            if c["mw_published"]:
                entry["campus"] = scale(d, c["mw_published"])
            else:
                dm = derived_mw(c["invest"])
                entry["campus_derived"] = {k: scale(d, v) for k, v in dm.items}
            rec["cases"][case] = entry
        out["companies"].append(rec)
    return out

def tests(out):
    t = []
    def chk(name, ok, detail=""):
        t.append({"test": name, "pass": bool(ok), "detail": detail})
    for k, v in CAPTURE.items: chk("capture share <= 1 (%s)" % k, 0 <= v <= 1, str(v))
    for k, v in PUE.items: chk("PUE >= 1, no over-unity (%s)" % k, v >= 1.0, str(v))
    for k, v in TIME_CUT.items: chk("schedule factor in (0,1] (%s)" % k, 0 < v <= 1, str(v))
    for k, v in CAPEX_CUT.items: chk("capex cut in [0,1) (%s)" % k, 0 <= v < 1, str(v))
    for k, v in FILL_SHARE.items: chk("fill share <= 1 (%s)" % k, 0 <= v <= 1, str(v))
    for case in CASES:
        p = out["per_100mw"][case]
        chk("DataPlex months < conventional (%s)" % case, p["dataplex_months"] < p["conventional_months"])
        chk("months saved = conventional x cut (%s)" % case, abs(p["months_saved"] - p["conventional_months"] * TIME_CUT[case]) < 1e-9)
    # monotonic schedule: worst case has longest conventional; check months saved ordering reported, not forced
    for c in out["companies"]:
        for case in CASES:
            e = c["cases"][case]
            if c["id"] == "qts":
                chk("QTS water saving = 0 (%s)" % case, abs(e["per_mw"]["water_saving_per_mw_year"]) < 1e-9)
            tot = e["per_mw"]
            s = tot["capex_saving_per_mw"] + tot["carry_saving_per_mw"] + tot["early_revenue_per_mw"] + tot["operating_saving_per_mw_year"] * HORIZON_YEARS
            chk("total = sum of parts (%s %s)" % (c["id"], case), abs(s - tot["total_per_mw_10y"]) < 1e-6)
    # Hut 8 early revenue check: 245 MW x NOI per MW-month x months saved
    h = [c for c in out["companies"] if c["id"] == "hut8"][0]
    for case in CASES:
        e = h["cases"][case]
        exp = 454e6/12 * e["per_mw"]["months_saved"]
        chk("Hut 8 early revenue = $37.8M x months saved (%s)" % case, abs(e["campus"]["early_revenue"] - exp) < 1.0)
    return t

if __name__ == "__main__":
    out = run
    tt = tests(out)
    out["tests"] = tt
    out["tests_passed"] = sum(1 for x in tt if x["pass"])
    out["tests_total"] = len(tt)
    p = os.path.join(HERE, "03-GROUP1-STEP4-RESULTS.json")
    with open(p, "w") as f:
        json.dump(out, f, indent=1)
    os.chmod(p, 0o600)
    print("tests %d/%d passed" % (out["tests_passed"], out["tests_total"]))
    for x in tt:
        if not x["pass"]: print("FAIL", x)
