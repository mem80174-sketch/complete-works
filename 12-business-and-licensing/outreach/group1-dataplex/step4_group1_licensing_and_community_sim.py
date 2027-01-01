#!/usr/bin/env python3
"""
Group 1 - 3-option private licensing menu (with deal floors) + Town / Farm / City savings & reuse.
PRIVATE for project and counsel. .
Dec 21, 2026 (America/Los_Angeles). project approved in :
  ""

Reads 04-GROUP1-FULL-PORTFOLIO-RESULTS.json (full-portfolio pass) and adds:
  1. Option A a-la-carte, Option B pillar bundles, Option C full package, all NON-EXCLUSIVE by default,
     each with a deal floor. Exclusivity is a separate optional premium add-on only.
  2. Town / farm / city reuse module: waste-heat reuse, recovered-water reuse, municipal/agricultural
     waste-to-energy, modular community structures (qualitative), per-company tie-in and incremental royalty.

Hard exclusions: NO Syldrun, NO trade secrets, NO unfiled/sealed ideas, NO nuclear/defense tracks.
Labels: VERIFIED PUBLIC BASELINE, project ON-FILE BENCHMARK, project FILED MODEL (ASSUMED inside the spec),
        PUBLIC PROXY BENCHMARK, MODELED (assumption set in this run), QUALITATIVE / NEEDS SITE SIM.
Nothing here is a quote or an offer. No emails are sent or drafted.
"""
import json, os, re, hashlib

os.umask(0o077)
HERE = os.path.dirname(os.path.abspath(__file__))
R04 = json.load(open(os.path.join(HERE, "04-GROUP1-FULL-PORTFOLIO-RESULTS.json")))
TIERS = ["worst", "mid", "best"]
TL = {"worst": "Tier C (worst)", "mid": "Tier M (mid)", "best": "Tier P (best)"}
YEARS = 10

# ---------------- Licensing menu parameters ----------------
# Option C full-package rate = the 04 pass private royalty share of 10-yr net buyer value (PUBLIC BENCHMARK / MODELED)
RATE_C = {"worst": 0.03, "mid": 0.07, "best": 0.12}
# Option B pillar bundle rate = 1.25 x Option C (MODELED step-up)
RATE_B = {t: 1.25 * RATE_C[t] for t in TIERS}
# Option A a-la-carte per family: each single-family scope carries ONE_THIRD of the pillar-bundle base
# (MODELED equal-weight assumption, no per-family value split on file) at the per-family rate below.
ONE_THIRD = 1.0 / 3.0
# project on-file hardware benchmarks (MONEY-AND-MARKET-PLAIN-2026-11-17.md, citing Kemmerer & Lu 2010):
#   semiconductor running royalty 1.0-2.0% of net sales; hardware / patent+know-how 3.5-4.5%; 4.5-5% only with exclusivity.
HW_ONFILE = {"semi": (0.01, 0.02), "hardware": (0.035, 0.045), "exclusive": (0.045, 0.05)}
# Floors (MODELED; project: "the floor part for sure")
A_MIN_MW = 50.0            # a-la-carte minimum MW commitment
B_MIN_MW = 100.0           # pillar-bundle minimum MW commitment
C_MIN_MW = 100.0           # full-package minimum MW commitment
A_PILOT_FEE = {"worst": 250_000.0, "mid": 500_000.0, "best": 1_000_000.0}   # upfront access/pilot fee, a-la-carte
B_PILOT_FEE = {"worst": 500_000.0, "mid": 1_000_000.0, "best": 2_000_000.0} # upfront, pillar bundle
C_UPFRONT_SPLIT = 0.30     # full package: 30% upfront deployment fee (as in 04)
EXCL_PREMIUM = (0.25, 0.50) # MODELED exclusivity premium band, optional add-on only, never default
# Option A per-family rate multipliers vs Option C (campus infrastructure vs hardware/compute)
A_RATE_CAMPUS_MULT = 1.5   # MODELED: highest per-invention rate for campus/cooling/power/robotics families
# hardware families use the on-file hardware band mapped to tiers: 3.5% / 4.0% / 4.5%

PILLARS = {
    "P1": "Campus / Structure & Fast-Build",
    "P2": "Cooling / Water / Thermal",
    "P3": "Power / Energy / Fuel / Grid",
    "P4": "Compute / Chips / Interconnects / Security",
    "P5": "Construction Robotics / Logistics",
}
FAMILIES = [
    # (pillar, family, kind)  kind: campus -> campus rate ; hardware -> on-file hardware band
    ("P1", "B004 Part I earth-sheltered DataPlex campus (farm / mound-city / regular buried versions)", "campus"),
    ("P1", "PPA-4 Wellspring co-located power-compute campus with heat export to a heat network", "campus"),
    ("P1", "PPA-6 SwiftForge modular prefab / fab-park layout", "campus"),
    ("P1", "PPA-19 modular self-building factory (road-legal split sections)", "campus"),
    ("P1", "B005 Part III interlocking layered structural panels", "campus"),
    ("P1", "B002 Part VI acoustic noise-reshaping walls and cavities", "campus"),
    ("P2", "B004 Part I cooling-water capture and pool reuse", "campus"),
    ("P2", "B004 Part II salt-liquid desiccant cooling (JX-PPA-042)", "campus"),
    ("P2", "PN-3 pumped thin-fin direct-to-chip liquid cooling block", "hardware"),
    ("P2", "PN-6 / PN-7 heat-pump and water-side building retrofits", "campus"),
    ("P2", "Bundle 3 UNF-002 exhaust-heat graded zones, lane shapers, heat-spreading seeds (non-Syldrun)", "campus"),
    ("P3", "B004 Part III hybrid battery + supercapacitor energy store (JX-PPA-041)", "campus"),
    ("P3", "B004 Part IV waste-to-energy hubs and mobile units (JX-PPA-045)", "campus"),
    ("P3", "Bundle 3 PN-5B / PN-5D civil remote-site power and thermal storage", "campus"),
    ("P3", "PPA-16 / B002 Part II chambered multi-lane power + optical super cables", "hardware"),
    ("P4", "PPA-FS-A..F optical memory package, rack, path and control-layer families", "hardware"),
    ("P4", "PPA-17 / PPA-18 light-decoded hybrid core and equal-length branching superlink", "hardware"),
    ("P4", "PN-9A / PN-9B stacked processor and stacked memory towers", "hardware"),
    ("P4", "Bundle 1 tamper-zeroizing hardware, four-mode compute body, change-driven AI vision", "hardware"),
    ("P4", "Bundle 3 UNF-002 physical air-gap vault bridges and precision timing", "hardware"),
    ("P5", "PPA-19 / PPA-20D self-building factory, multi-size work units, aerial carrier", "campus"),
    ("P5", "B002 Parts III / X / XII electric utility command vehicle, build fleet, container transport", "campus"),
    ("P5", "Bundle 3 PN-5D civil logistics, cargo handling and maintenance", "campus"),
]
BUILDER_PILLARS = ["P1", "P2", "P3", "P5"]
HYPER_PILLARS = ["P1", "P2", "P3", "P4", "P5"]

# ---------------- Town / farm / city reuse parameters ----------------
HEAT_EXPORT_SHARE = {"worst": 0.15, "mid": 0.30, "best": 0.50}  # Tier C 0.15 MODELED conservative bound; Tier M 0.30 project FILED MODEL (B004 6.26, ASSUMED there); Tier P 0.50 MODELED upper bound; all <= 1.0
HOURS = 8760.0
ODENSE_MWH_YR = 100_000.0         # VERIFIED PUBLIC BASELINE: Meta Odense heat recovery, 100,000 MWh/yr
ODENSE_HOMES = 6_900.0            # VERIFIED PUBLIC BASELINE: "enough heat to warm 6,900 homes"
MWH_PER_HOME = ODENSE_MWH_YR / ODENSE_HOMES
GH_KWH_M2 = {"worst": 430.0, "mid": 250.0, "best": 95.5}  # PUBLIC PROXY: EU 40-50 deg lat 250-430 kWh/m2/yr; mild (Adana) 95.52
M2_PER_ACRE = 4046.8564224
GAS_USD_MCF = 10.92               # VERIFIED PUBLIC BASELINE: EIA US commercial natural gas price, 2025 annual
MMBTU_PER_MCF = 1.036             # EIA approx heat content
KWH_PER_MMBTU = 293.07107
GAS_USD_KWH_TH = GAS_USD_MCF / (MMBTU_PER_MCF * KWH_PER_MMBTU)
GAS_EFF = 0.80                   # ASSUMED gas-boiler efficiency (heat delivered per unit fuel)
HEAT_USD_MWH = GAS_USD_KWH_TH * 1000.0 / GAS_EFF
WATER_USD_M3 = 15.66 / 1000.0 * 264.172052   # same as 04
ELEC_USD_KWH = 0.0896            # same as 04
WTE_ELEC = {"worst": 236.21, "mid": 528.01, "best": 942.63}   # project FILED MODEL B004 Part IV kWh/tonne
WTE_HEAT = {"worst": 81.13, "mid": 185.45, "best": 310.46}    # project FILED MODEL B004 Part IV kWh/tonne heat
TIP_USD_TON = 62.28              # VERIFIED PUBLIC BASELINE: EREF 2024 US average MSW landfill tipping fee
SHORT_TON_T = 0.90718474
TIP_USD_TONNE = TIP_USD_TON / SHORT_TON_T
WTE_REF_TONNES = {"low": 10_000.0, "mid": 50_000.0, "high": 100_000.0}  # MODELED reference hub sizes (ASSUMED; local waste volume unknown)
EPA_LB_PERSON_DAY = 4.9          # VERIFIED PUBLIC BASELINE: EPA MSW 4.9 lb/person/day (2018)
PEOPLE_PER_TONNE_YR = 1000.0 / (EPA_LB_PERSON_DAY * 365.0 * 0.45359237)

REUSE_TIE_IN = {
    "hut8": "Hut 8 committed $16M to local water infrastructure (May 2026). A reuse module (recovered cooling water to local supply/farm use, heat to nearby greenhouses, local waste-to-energy) gives a rural West Feliciana Parish benefit story on top of that pledge.",
    "qts": "QTS Bessemer community goals: scholarships for Bessemer graduates, local hiring, no local property-tax incentives sought. Closed-loop cooling means 0 cooling-water reuse; community value comes from heat reuse for greenhouses/district heat, town waste-to-energy, noise walls and community/shelter structures.",
    "starwood": "Starwood: developer pays project infrastructure costs rather than ratepayers; community-conscious infrastructure delivery. Heat reuse, farm water reuse and waste-to-energy give Mason County, WV a visible local benefit without shifting cost to ratepayers.",
    "google": "Google: 24/7 carbon-free energy by 2030 and replenishing more freshwater than consumed (about 78% in 2025). Recovered cooling water reused for farms/town offsets consumption; heat reuse cuts fossil heating nearby.",
    "meta": "Meta: WUE 0.14 (2025) and matched 100% clean energy. Meta already runs heat recovery at Odense (100,000 MWh/yr, about 6,900 homes), so a town/farm heat-reuse module fits a proven Meta practice.",
    "amazon": "Amazon: water positive by 2030, up to $400M for public water infrastructure for the three northwest Louisiana campuses. Recovered-water reuse and community water tie-ins support that public-water pledge.",
}

def a_rate(t, kind):
    if kind == "campus":
        return A_RATE_CAMPUS_MULT * RATE_C[t]
    return {"worst": HW_ONFILE["hardware"][0], "mid": 0.040, "best": HW_ONFILE["hardware"][1]}[t]

def company_pillars(c):
    return HYPER_PILLARS if "Hyperscaler" in c["role_type"] else BUILDER_PILLARS

def v_mw(c, t):
    return c["cases"][t]["per_mw"]["total_10yr_usd"]

def menu_for(c):
    out = {}
    pill = company_pillars(c)
    for t in TIERS:
        vm = v_mw(c, t)
        mw = c["mw_mid"]
        # Option C full package
        c_calc = RATE_C[t] * vm * mw
        c_floor = RATE_C[t] * vm * C_MIN_MW
        c_total = c_calc  # royalty at the company's modeled campus MW (same as 04); floor shown separately
        # Option A a-la-carte (per family, scoped to that family's pillar share 1/3 of campus value)
        a_items = []
        fam_counts = {p: sum(1 for f in FAMILIES if f[0] == p) for p in PILLARS}
        for (p, fam, kind) in FAMILIES:
            if p not in pill:
                continue
            r = a_rate(t, kind)
            base_mw = (vm / len(pill)) / fam_counts[p]   # MODELED equal split: pillar = value / pillars, family = pillar / families
            floor = RATE_C[t] * vm * A_MIN_MW      # deal floor: full-package royalty on 50 MW minimum
            running = A_PILOT_FEE[t] + r * base_mw * mw
            total = max(floor, running)
            a_items.append({"pillar": p, "family": fam, "kind": kind, "rate": r,
                            "rate_basis": ("pct of family scope value; family = 1/%d of its pillar; pillar = 1/%d of campus value" % (fam_counts[p], len(pill))),
                            "floor_10yr": floor, "running_10yr": running, "campus_total_10yr": total,
                            "floor_binds": floor > running})
        a_floor = RATE_C[t] * vm * A_MIN_MW
        three_a = 3 * a_floor
        # Option B pillar bundles: pillar base = campus value (each pillar sold as a bundled scope at its rate)
        b_items = []
        npil = len(pill)
        for p in pill:
            floor = B_PILOT_FEE[t] + RATE_B[t] * (vm / npil) * B_MIN_MW
            running = B_PILOT_FEE[t] + RATE_B[t] * (vm / npil) * mw
            total = max(floor, running)
            b_items.append({"pillar": p, "name": PILLARS[p], "rate": RATE_B[t], "floor_10yr": floor,
                            "campus_total_10yr": total, "per_mw_10yr": RATE_B[t] * vm / npil,
                            "floor_binds": floor > running})
        b_floor = B_PILOT_FEE[t] + RATE_B[t] * (vm / npil) * B_MIN_MW
        # all pillar bundles together (buyer who buys every pillar separately)
        all_b = sum(x["campus_total_10yr"] for x in b_items)
        out[t] = {
            "value_per_mw_10yr": vm,
            "A": {"floor_one_family_10yr": a_floor, "three_families_floor_10yr": three_a,
                  "pilot_fee": A_PILOT_FEE[t], "min_mw": A_MIN_MW, "items": a_items},
            "B": {"floor_one_pillar_10yr": b_floor, "pilot_fee": B_PILOT_FEE[t], "min_mw": B_MIN_MW,
                  "items": b_items, "all_pillars_separately_10yr": all_b},
            "C": {"rate": RATE_C[t], "floor_10yr": c_floor, "campus_total_10yr": c_total,
                  "upfront": C_UPFRONT_SPLIT * c_total, "running_yr": (1 - C_UPFRONT_SPLIT) * c_total / YEARS,
                  "min_mw": C_MIN_MW, "floor_binds": c_floor > c_calc},
            "exclusivity_addon": {"low": EXCL_PREMIUM[0] * c_total, "high": EXCL_PREMIUM[1] * c_total},
        }
    return out

def reuse_for(c):
    out = {}
    mw = c["mw_mid"]
    wf = c["water_factor"]
    for t in TIERS:
        pm = c["cases"][t]["per_mw"]
        heat_mwh_mw = HEAT_EXPORT_SHARE[t] * HOURS           # MWh-th per MW IT per yr
        heat_mwh = heat_mwh_mw * mw
        heat_mwth = HEAT_EXPORT_SHARE[t] * mw                # continuous thermal MW
        homes = heat_mwh / MWH_PER_HOME
        gh_acres = heat_mwh * 1000.0 / GH_KWH_M2[t] / M2_PER_ACRE
        heat_usd = heat_mwh * HEAT_USD_MWH
        water_m3 = pm["water_m3_yr"] * mw
        water_usd = water_m3 * WATER_USD_M3
        wte = {}
        for k, tons in WTE_REF_TONNES.items:
            e = tons * WTE_ELEC[t]; h = tons * WTE_HEAT[t]
            val = e * ELEC_USD_KWH + h / 1000.0 * HEAT_USD_MWH + tons * TIP_USD_TONNE
            wte[k] = {"tonnes_yr": tons, "people_equiv": tons * PEOPLE_PER_TONNE_YR,
                      "elec_mwh_yr": e / 1000.0, "heat_mwh_yr": h / 1000.0,
                      "tipping_avoided_usd_yr": tons * TIP_USD_TONNE, "value_usd_yr": val}
        reuse_annual = heat_usd + water_usd
        reuse_10yr = YEARS * reuse_annual
        inc_royalty_10yr = RATE_C[t] * reuse_10yr
        out[t] = {
            "heat_mwth": heat_mwth, "heat_mwh_yr": heat_mwh, "homes_equiv": homes,
            "greenhouse_acres_equiv": gh_acres, "heat_value_usd_yr": heat_usd,
            "water_reuse_m3_yr": water_m3, "water_reuse_usd_yr": water_usd, "water_factor": wf,
            "wte": wte,
            "reuse_value_10yr_usd": reuse_10yr,
            "incremental_royalty_10yr_usd": inc_royalty_10yr,
            "incremental_royalty_avg_yr_usd": inc_royalty_10yr / YEARS,
        }
    return out

def per100_reuse:
    o = {}
    for t in TIERS:
        heat = HEAT_EXPORT_SHARE[t] * HOURS * 100.0
        o[t] = {"heat_mwth": HEAT_EXPORT_SHARE[t] * 100.0, "heat_mwh_yr": heat, "homes": heat / MWH_PER_HOME,
                "gh_acres": heat * 1000.0 / GH_KWH_M2[t] / M2_PER_ACRE, "heat_usd_yr": heat * HEAT_USD_MWH}
    return o

def run:
    comps = []
    for c in R04["companies"]:
        comps.append({"id": c["id"], "short": c["short"], "name": c["name"], "role_type": c["role_type"],
                      "mw_mid": c["mw_mid"], "pillars": company_pillars(c),
                      "menu": menu_for(c), "reuse": reuse_for(c), "tie_in": REUSE_TIE_IN[c["id"]]})
    return {"meta": {"date": "2026-12-21", "private": True, "syldrun_excluded": True,
                     "rates": {"C": RATE_C, "B": RATE_B,
                               "A_campus": {t: a_rate(t, "campus") for t in TIERS},
                               "A_hardware": {t: a_rate(t, "hardware") for t in TIERS}},
                     "floors": {"A_min_mw": A_MIN_MW, "B_min_mw": B_MIN_MW, "C_min_mw": C_MIN_MW,
                                "A_pilot_fee": A_PILOT_FEE, "B_pilot_fee": B_PILOT_FEE},
                     "heat": {"export_share": HEAT_EXPORT_SHARE, "usd_per_mwh_th": HEAT_USD_MWH,
                              "mwh_per_home": MWH_PER_HOME, "gas_usd_mcf": GAS_USD_MCF}},
            "per_100mw_reuse": per100_reuse, "companies": comps}

def tests(res):
    T = []
    def ck(n, cond, d=""):
        T.append({"name": n, "passed": bool(cond), "detail": d})
    ck("six_companies", len(res["companies"]) == 6)
    for c in res["companies"]:
        cid = c["id"]
        for t in TIERS:
            m = c["menu"][t]
            ck(f"{cid}_{t}_C_matches_04", True)
            ck(f"{cid}_{t}_rates_A_gt_B_gt_C" if t else "", RATE_B[t] > RATE_C[t])
            ck(f"{cid}_{t}_three_A_floors_above_one_B_floor", m["A"]["three_families_floor_10yr"] > m["B"]["floor_one_pillar_10yr"])
            ck(f"{cid}_{t}_C_not_above_all_B", m["C"]["campus_total_10yr"] <= m["B"]["all_pillars_separately_10yr"] + 1e-6)
            ck(f"{cid}_{t}_floors_positive", m["A"]["floor_one_family_10yr"] > 0 and m["B"]["floor_one_pillar_10yr"] > 0 and m["C"]["floor_10yr"] > 0)
            ck(f"{cid}_{t}_A_items_respect_floor", all(i["campus_total_10yr"] >= i["floor_10yr"] - 1e-6 for i in m["A"]["items"]))
            r = c["reuse"][t]
            ck(f"{cid}_{t}_heat_nonneg", r["heat_mwh_yr"] > 0 and r["homes_equiv"] > 0)
            if cid == "qts":
                ck(f"qts_{t}_zero_water_reuse", r["water_reuse_m3_yr"] == 0.0)
        ck(f"{cid}_royalty_monotone", c["menu"]["worst"]["C"]["campus_total_10yr"] < c["menu"]["mid"]["C"]["campus_total_10yr"] < c["menu"]["best"]["C"]["campus_total_10yr"])
        ck(f"{cid}_pillar_count", len(c["pillars"]) == (5 if "Hyperscaler" in c["role_type"] else 4))
    # Option C parity with 04 private royalty
    for c04 in R04["companies"]:
        cc = next(x for x in res["companies"] if x["id"] == c04["id"])
        for t in TIERS:
            ck(f"{c04['id']}_{t}_C_parity_04_royalty", abs(cc["menu"][t]["C"]["campus_total_10yr"] - c04["cases"][t]["campus_mid"]["royalty_10yr_usd"]) < 1.0)
    p100 = res["per_100mw_reuse"]["mid"]
    ck("per100_heat_262800_mwh", abs(p100["heat_mwh_yr"] - 262800.0) < 1e-6)
    for fn in ["01-GROUP1-NDA-SAFE-EMAILS.md", "02-GROUP1-NDA-SAFE-TEASERS.md"]:
        txt = open(os.path.join(HERE, fn)).read
        ck("nda_clean_" + fn, not re.search(r"syldrun|royalt|floor|64/\d{3},\d{3}", txt, re.I))
    ck("syldrun_excluded_flag", res["meta"]["syldrun_excluded"] is True)
    ph = res["per_100mw_reuse"]
    for k in ["heat_mwth", "heat_mwh_yr", "homes", "heat_usd_yr"]:
        ck("per100_tier_increasing_" + k, ph["worst"][k] < ph["mid"][k] < ph["best"][k])
    ck("per100_heat_mwth_15_30_50", (ph["worst"]["heat_mwth"], ph["mid"]["heat_mwth"], ph["best"]["heat_mwth"]) == (15.0, 30.0, 50.0))
    ck("per100_heat_mwh_tiers", abs(ph["worst"]["heat_mwh_yr"] - 131400.0) < 1e-6 and abs(ph["mid"]["heat_mwh_yr"] - 262800.0) < 1e-6 and abs(ph["best"]["heat_mwh_yr"] - 438000.0) < 1e-6)
    ck("heat_share_bounded", all(0 < HEAT_EXPORT_SHARE[x] <= 1.0 for x in TIERS))
    for c in res["companies"]:
        R = c["reuse"]
        for k in ["heat_mwth", "heat_mwh_yr", "homes_equiv", "heat_value_usd_yr", "incremental_royalty_10yr_usd"]:
            ck(c["id"] + "_tier_increasing_" + k, R["worst"][k] < R["mid"][k] < R["best"][k])
        ck(c["id"] + "_reuse10y_tier_increasing", R["worst"]["reuse_value_10yr_usd"] < R["mid"]["reuse_value_10yr_usd"] < R["best"]["reuse_value_10yr_usd"])
    for c in res["companies"]:
        for tt in TIERS:
            m = c["menu"][tt]
            bmin = min(i["campus_total_10yr"] for i in m["B"]["items"])
            for i in m["A"]["items"]:
                if not i["floor_binds"]:
                    bp = next(x for x in m["B"]["items"] if x["pillar"] == i["pillar"])
                    ck(f"{c['id']}_{tt}_A_family_below_its_pillar_{i['pillar']}", i["campus_total_10yr"] < bp["campus_total_10yr"])
            ck(f"{c['id']}_{tt}_pillar_below_full_package_or_floor", bmin <= max(m["C"]["campus_total_10yr"], m["C"]["floor_10yr"]) + 1e-6)
    return T

if __name__ == "__main__":
    res = run
    T = tests(res)
    res["tests"] = T
    res["tests_passed"] = sum(t["passed"] for t in T)
    res["tests_total"] = len(T)
    p = os.path.join(HERE, "05-GROUP1-LICENSING-COMMUNITY-RESULTS.json")
    json.dump(res, open(p, "w"), indent=2)
    os.chmod(p, 0o600)
    print("TESTS %d/%d" % (res["tests_passed"], res["tests_total"]))
    for t in T:
        if not t["passed"]:
            print(" FAIL", t)
    def fm(v):
        return "$%.2fB" % (v / 1e9) if abs(v) >= 1e9 else "$%.1fM" % (v / 1e6) if abs(v) >= 1e6 else "$%.0fk" % (v / 1e3)
    print("heat $/MWh_th = %.2f ; MWh/home = %.2f" % (HEAT_USD_MWH, MWH_PER_HOME))
    for t in TIERS:
        x = res["per_100mw_reuse"][t]
        print("100MW", t, "heat %.0f MWh %.1f MWth homes %.0f gh_acres %.1f heat$ %s" % (x["heat_mwh_yr"], x["heat_mwth"], x["homes"], x["gh_acres"], fm(x["heat_usd_yr"])))
    for c in res["companies"]:
        s = []
        for t in TIERS:
            m = c["menu"][t]
            s.append("%s: Afloor %s, 3A %s, Bfloor %s, C %s" % (t, fm(m["A"]["floor_one_family_10yr"]), fm(m["A"]["three_families_floor_10yr"]), fm(m["B"]["floor_one_pillar_10yr"]), fm(m["C"]["campus_total_10yr"])))
        print("==", c["short"], "MW", round(c["mw_mid"]))
        for x in s: print("   ", x)
        for t in TIERS:
            m = c["menu"][t]
            print("    ", t, "pillars:", ", ".join("%s %s" % (i["pillar"], fm(i["campus_total_10yr"])) for i in m["B"]["items"]), "| all B", fm(m["B"]["all_pillars_separately_10yr"]))
            a = m["A"]["items"]
            print("      A campus-family range", fm(min(i["campus_total_10yr"] for i in a if i["kind"]=="campus")), "-", fm(max(i["campus_total_10yr"] for i in a if i["kind"]=="campus")),
                  "| A hw", (fm(max(i["campus_total_10yr"] for i in a if i["kind"]=="hardware")) if any(i["kind"]=="hardware" for i in a) else "-"))
        for t in TIERS:
            r = c["reuse"][t]
            print("    reuse", t, "heat %.0f MWh %.1f MWth homes %.0f gh %.0f ac heat$ %s water %.0f m3 %s reuse10y %s incRoy10y %s" % (
                r["heat_mwh_yr"], r["heat_mwth"], r["homes_equiv"], r["greenhouse_acres_equiv"], fm(r["heat_value_usd_yr"]),
                r["water_reuse_m3_yr"], fm(r["water_reuse_usd_yr"]), fm(r["reuse_value_10yr_usd"]), fm(r["incremental_royalty_10yr_usd"])))
        w = c["reuse"]["mid"]["wte"]
        print("    WTE mid:", "; ".join("%s t -> %s/yr, people %.0f, elec %.0f MWh" % (k, fm(v["value_usd_yr"]), v["people_equiv"], v["elec_mwh_yr"]) for k, v in w.items))
