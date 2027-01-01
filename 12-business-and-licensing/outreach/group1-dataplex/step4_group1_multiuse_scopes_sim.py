#!/usr/bin/env python3
"""
Group 1 - Multi-use scope breakdown: farms, shelters, underground infrastructure for existing cities,
new land-based city-scale builds, marine / floating city-scale builds.
PRIVATE for project and counsel. .
Dec 21, 2026 (America/Los_Angeles). project (): "".

Reads 04-GROUP1-FULL-PORTFOLIO-RESULTS.json and 05-GROUP1-LICENSING-COMMUNITY-RESULTS.json.
Only already-filed civilian provisionals are mapped (verified against the filed specs on disk).
Hard exclusions: NO Syldrun, NO trade secrets, NO unfiled/sealed ideas, NO nuclear/defense tracks.
Nothing here is a quote or an offer. No emails are sent or drafted.
"""
import json, os, re

os.umask(0o077)
HERE = os.path.dirname(os.path.abspath(__file__))
R04 = json.load(open(os.path.join(HERE, "04-GROUP1-FULL-PORTFOLIO-RESULTS.json")))
R05 = json.load(open(os.path.join(HERE, "05-GROUP1-LICENSING-COMMUNITY-RESULTS.json")))
TIERS = ["worst", "mid", "best"]
TL = {"worst": "Tier C", "mid": "Tier M", "best": "Tier P"}
YEARS = 10
RATE_C = {"worst": 0.03, "mid": 0.07, "best": 0.12}
RATE_B = {t: 1.25 * RATE_C[t] for t in TIERS}

# Filed figures (verified in the filed specs)
SPOIL_FILL_SHARE = {"half_buried": 0.1571, "fully_buried": 0.3646, "with_core_excavations": 0.5209}  # B001 Part III [0128] DERIVED
MODULAR_WASTE_CUT = {"worst": 0.20, "mid": 0.35, "best": 0.50}   # PUBLIC PROXY BENCHMARK used in 04
NETWORK = {"one_link": {"per_town": 0.9844, "after_1_lost": 0.8557, "after_6_lost": 0.4244},
           "three_links": {"per_town": 1.4375, "after_1_lost": 0.9676, "after_6_lost": 0.8456},
           "full_mesh": {"per_town": 2.5156, "after_1_lost": 1.0, "after_6_lost": 1.0}}  # B004 6.7 DERIVED, 64 towns
VIBRATION_DROP_DB = (6.151, 13.344)   # B004 6.8 DERIVED, 5 m to 20 m depth/distance
LIFT_KPA_TWO_STOREY = (10, 20)        # B004 6.8 / 6.16 DERIVED, 5-10 kPa per storey ASSUMED
STORM_COVER = "soil cover >= 12 in (305 mm) over horizontal and >= 36 in (914 mm) beside vertical surfaces (ICC 500 / FEMA P-361, PUBLISHED in B004 6.15)"

FILED = {
 "B001": "64/224,718", "B002": "64/224,720", "B004": "64/224,725", "B005": "64/224,727",
 "PPA-2": "64/204,951", "PPA-3": "64/204,976", "PPA-4": "64/204,991", "PPA-6": "64/205,021",
 "PPA-19": "64/209,179", "PPA-20D": "64/209,236", "B005-III": "64/224,727",
 "Bundle 3": "64/225,565", "Bundle 4": "64/225,569",
}

SCOPES = [
 {"id": "farms", "name": "Farms",
  "families": [
   ("B004 Part I", "64/224,725", "Farm version 10701: halls buried under fields, farm surface level with adjoining fields, cropland keeps working"),
   ("B004 Part I", "64/224,725", "Cooling-water capture to pool; selectable uses include crops and greenhouse"),
   ("B004 Part IV", "64/224,725", "Waste-to-energy hubs and mobile units; standalone waste-factory elevator bin can sit on a farm"),
   ("B001 Part III", "64/224,718", "Farm version of the earth-sheltered computing hall cluster (FIG. 17A); cropland and greenhouses on mound terraces"),
   ("PPA-4", "64/204,991", "Co-located power-compute campus with warm-water loop and heat export to a heat network such as greenhouses"),
  ],
  "benefits": ["Farmland stays in production above the halls", "Recovered cooling water to crops and greenhouses", "Exported heat to greenhouses", "Farm and town waste to local energy"],
  "quant": "reuse",
  "schedule": "Same campus build schedule as the 04 model (no separate farm schedule on file)"},
 {"id": "shelters", "name": "Shelters",
  "families": [
   ("B004 Part I", "64/224,725", "Sealed public shelter use 10708: halls, tunnels and shelter rooms, sealed and wholly underground, for severe weather and emergencies; civilian protection only"),
   ("B004 Part I", "64/224,725", "Shelter rooms with sealed doors or airlock, filtered positive-pressure air, water/food/power/sanitation stores; tunnels give several exits"),
   ("B001 Part III", "64/224,718", "Sealed all-underground public shelter room and airlock 3508 in the mound base; halls, tunnels and shelter rooms serve as sealed public shelters"),
   ("B004 Part III", "64/224,725", "Hybrid energy store (JX-PPA-041) listed as a shelter power source"),
  ],
  "benefits": ["Community storm and disaster shelter built with the campus", "Supports community benefit agreements and local permitting conversations", "Storm-cover benchmark: " + STORM_COVER],
  "quant": "qualitative",
  "schedule": "Built with the campus halls; no separate shelter schedule or cost on file"},
 {"id": "underground_existing", "name": "Underground infrastructure for existing cities",
  "families": [
   ("B004 Part I", "64/224,725", "Version under an existing place 10703: facility built under a place that cannot be raised, reached by tunnels from outside the built area; hall heat to buildings above"),
   ("B004 Part I", "64/224,725", "Lifting existing places 10709 (6.8, 6.16): tunnels under the section, inflatable forms and jacks, staged lift, flexible utility joints, kept earth backfilled; house to whole town"),
   ("B004 Part I", "64/224,725", "Underground tunnel network 10790 linking towns: utility bays, walkway, shelter rooms; at least three links per town"),
   ("B001 Part III", "64/224,718", "Version under an existing place [0136]; non-demolition upward expansion over existing towns using existing buildings as struts and lift columns [0138]-[0140]"),
  ],
  "benefits": ["Adds compute and utility space under built-up places without demolition", "Heat to the buildings above", "Water, heat, jobs and shelter reach the existing place", "Redundant underground links between towns"],
  "quant": "network",
  "schedule": "No filed schedule figure; needs site simulation (soil, bedrock, water table, buried lines)"},
 {"id": "new_land_city", "name": "New land-based city-scale builds",
  "families": [
   ("B004 Part I", "64/224,725", "Community-deck version 10702: raised deck with homes, shops and a greenhouse; gravity water and waste flow; mounds, terraces, roads, walkways, bridge roadways (6.19)"),
   ("B001 Part III", "64/224,718", "City-on-a-mound terraced community decks above a flood and storm-surge freeboard embankment; multi-tier higher-architecture elevated city; tube-track transit"),
   ("B001 Part II", "64/224,718", "Hex-body capsule dome clusters (optional cover over a buried regular version)"),
   ("PPA-6", "64/205,021", "Modular prefab / fab-park rapid build layout"),
   ("PPA-19 / PPA-20D", "64/209,179 / 64/209,236", "Modular self-building factory and additive facility construction"),
   ("B005 Part III", "64/224,727", "Quick-assemble interlocking layered structural panels"),
  ],
  "benefits": ["Excavated earth reused as mound and deck fill", "Raised towns stand higher against floods and storm surge", "Community uses (homes, shops, greenhouse) on top of the campus", "Modular build speed from the campus model"],
  "quant": "spoil",
  "schedule": "Campus modular schedule from 04 applies to the halls; city-scale schedule not on file"},
 {"id": "marine_city", "name": "Marine / floating city-scale builds",
  "families": [
   ("B001 Part III", "64/224,718", "Crater-sea and sea-city habitat clusters: subsea modular habitat cluster and semi-submerged and floating shoreline habitat ring; coastal/subsea data centers with seawater heat exchange"),
   ("B004 Part I", "64/224,725", "Under-water version 10706: halls in the bed under a pond, lake, reservoir or coastal water (spec: no figure given; left to a site test)"),
   ("B005 Part II", "64/224,727", "Mobile submerged dry tunnel sections forming reconfigurable underwater barge-road networks (civil underwater roads and passages)"),
   ("B005 Part I", "64/224,727", "Vessel family with storm-sheltering hull and wave-countering row array; surface support and logistics for subsea modules"),
   ("B002 Part X", "64/224,720", "Hexcomb-riblet container-cargo hull with retractable storm-shield shell"),
   ("PPA-2", "64/204,951", "Floating structures: fibre-reinforced ice modules and foam-cored cementitious pontoons for platforms, breakwaters, piers"),
   ("PPA-3", "64/204,976", "Lightweight hull structure for large floating structures (offshore platforms, floating bases)"),
  ],
  "benefits": ["Coastal or water siting with water as a cooling sink", "Marine links between shore and water sites", "Floating platforms and pontoons for water-based structures"],
  "quant": "qualitative",
  "schedule": "No filed schedule or cost figure for marine builds; needs site simulation"},
]

PITCH = {
 "hut8": {"shelters": "Rural parish shelter capacity supports a community-benefit story.", "underground_existing": "Lower fit: greenfield rural site.", "new_land_city": "Mound or community-deck option beside the energy-first campus.", "marine_city": "Lower fit inland; river access only.", "farms": "Farm version keeps cropland; ties to the $16M local water commitment."},
 "qts": {"shelters": "Community shelter plus noise walls for Bessemer neighbors.", "underground_existing": "Option for later urban expansion.", "new_land_city": "Community-deck version for local amenities.", "marine_city": "Low fit inland.", "farms": "Heat reuse for greenhouses; closed-loop cooling gives no water reuse."},
 "starwood": {"shelters": "Shelter rooms as a Mason County community benefit.", "underground_existing": "Lower fit: new campus.", "new_land_city": "Mound city or community deck on kept earth.", "marine_city": "River-adjacent only.", "farms": "Heat and water reuse for local farms."},
 "google": {"shelters": "Community resilience benefit near Jackson County.", "underground_existing": "Urban retrofit option for constrained sites.", "new_land_city": "Community deck or mound option.", "marine_city": "Coastal or water siting option.", "farms": "Recovered water supports freshwater replenishment goal."},
 "meta": {"shelters": "Community shelter benefit near Richland Parish.", "underground_existing": "Urban retrofit option.", "new_land_city": "Mound city / community deck.", "marine_city": "Coastal siting option.", "farms": "Heat reuse matches Meta Odense heat-recovery practice."},
 "amazon": {"shelters": "Community shelter benefit for northwest Louisiana.", "underground_existing": "Urban retrofit option.", "new_land_city": "Community deck or mound option.", "marine_city": "Coastal or water siting option.", "farms": "Recovered water supports water-positive and public-water pledges."},
}

def per100():
    out = {}
    for t in TIERS:
        p = R04["per_100mw_ref"][t]
        ru = R05["per_100mw_reuse"][t]
        out[t] = {
          "conv_months": p["conv_months"], "dataplex_months": p["dataplex_months"], "months_saved": p["months_saved"],
          "capex_saved_usd": p["capex_saved_usd"], "carry_saved_usd": p["carry_saved_usd"],
          "early_rev_usd": p["early_rev_usd"], "power_usd_yr": p["power_usd_yr"], "water_usd_yr": p["water_usd_yr"],
          "campus_value_10yr_usd": p["total_10yr_usd"],
          "modular_waste_cut": MODULAR_WASTE_CUT[t],
          "farm_heat_value_usd_yr": ru["heat_usd_yr"], "farm_heat_mwh_yr": ru["heat_mwh_yr"],
          "farm_homes": ru["homes"], "farm_gh_acres": ru["gh_acres"],
        }
    return out

def companies():
    out = []
    c05 = {c["id"]: c for c in R05["companies"]}
    for c in R04["companies"]:
        m5 = c05[c["id"]]
        row = {"id": c["id"], "short": c["short"], "mw_mid": c["mw_mid"], "role_type": c["role_type"], "tiers": {}, "pitch": PITCH[c["id"]]}
        for t in TIERS:
            cm = c["cases"][t]["campus_mid"]
            ru = m5["reuse"][t]
            menu = m5["menu"][t]
            # Farm / reuse scope incremental licensing upside (Option C rate on 10-yr reuse value), from 05
            farm_inc = ru["incremental_royalty_10yr_usd"]
            row["tiers"][t] = {
              "campus_months_saved": cm["months_saved"], "campus_dataplex_months": cm["dataplex_months"],
              "campus_capex_saved_usd": cm["capex_saved_usd"], "campus_carry_saved_usd": cm["carry_saved_usd"],
              "campus_early_rev_usd": cm["early_rev_usd"],
              "campus_utility_saved_usd_yr": cm["power_usd_yr"] + cm["water_usd_yr"] + cm["diesel_usd_yr"],
              "campus_value_10yr_usd": cm["total_10yr_usd"],
              "farm_reuse_value_10yr_usd": ru["reuse_value_10yr_usd"],
              "farm_reuse_value_usd_yr": ru["reuse_value_10yr_usd"] / YEARS,
              "farm_heat_value_usd_yr": ru["heat_value_usd_yr"], "farm_water_reuse_m3_yr": ru["water_reuse_m3_yr"],
              "farm_homes_equiv": ru["homes_equiv"], "farm_gh_acres": ru["greenhouse_acres_equiv"],
              "combined_campus_plus_farm_10yr_usd": cm["total_10yr_usd"] + ru["reuse_value_10yr_usd"],
              "licensing": {
                "A_floor_one_family_10yr": menu["A"]["floor_one_family_10yr"],
                "B_floor_one_pillar_10yr": menu["B"]["floor_one_pillar_10yr"],
                "C_campus_10yr": menu["C"]["campus_total_10yr"],
                "C_floor_10yr": menu["C"]["floor_10yr"],
                "farm_incremental_C_10yr": farm_inc,
                "farm_incremental_B_10yr": RATE_B[t] * ru["reuse_value_10yr_usd"],
                "C_plus_farm_10yr": menu["C"]["campus_total_10yr"] + farm_inc,
              },
            }
        out.append(row)
    return out

def run():
    return {"meta": {"date": "2026-12-21", "private": True, "syldrun_excluded": True,
                     "spoil_fill_share": SPOIL_FILL_SHARE, "network": NETWORK,
                     "vibration_drop_db": VIBRATION_DROP_DB, "lift_kpa_two_storey": LIFT_KPA_TWO_STOREY,
                     "filed_numbers": FILED,
                     "note": "Shelters, underground, new city and marine scopes have no separate filed cost or schedule figures; their quantified value is the shared campus model. Farms carry the quantified heat/water reuse from 05. No scope value is added twice."},
            "scopes": SCOPES, "per_100mw": per100(), "companies": companies()}

def tests(res):
    T = []
    def ck(n, c): T.append({"name": n, "passed": bool(c)})
    ck("five_scopes", len(res["scopes"]) == 5)
    ck("scope_ids", [s["id"] for s in res["scopes"]] == ["farms", "shelters", "underground_existing", "new_land_city", "marine_city"])
    filed_nums = set()
    import glob
    audit = json.load(open("/workspace/legal/day-one-full-audit-2026-12-20/filed_47_audit.json"))
    filed_nums |= {a["app_no"] for a in audit}
    filed_nums |= {"64/225,561", "64/225,563", "64/225,565", "64/225,569"}
    for s in res["scopes"]:
        ck("families_present_" + s["id"], len(s["families"]) >= 3)
        for f in s["families"]:
            for n in re.findall(r"64/\d{3},\d{3}", f[1]):
                ck("filed_" + s["id"] + "_" + n, n in filed_nums)
    blob = json.dumps(res)
    ck("no_syldrun_in_scopes", not re.search("syldrun", json.dumps(res["scopes"]) + json.dumps(res["companies"]), re.I))
    ck("no_defense_nuclear_terms", not re.search(r"nuclear|defen[cs]e|military|warship|weapon", json.dumps(res["scopes"]), re.I))
    ck("no_unfiled_bundles", not re.search(r"BUNDLE-0[56]-MYSTERIUM|NUC-001|STEALTH", blob, re.I))
    p = res["per_100mw"]
    ck("months_saved_tiers", p["worst"]["months_saved"] < p["mid"]["months_saved"] < p["best"]["months_saved"])
    ck("farm_heat_tiers", p["worst"]["farm_heat_value_usd_yr"] < p["mid"]["farm_heat_value_usd_yr"] < p["best"]["farm_heat_value_usd_yr"])
    ck("six_companies", len(res["companies"]) == 6)
    c05 = {c["id"]: c for c in R05["companies"]}
    for c in res["companies"]:
        for t in TIERS:
            x = c["tiers"][t]
            L = x["licensing"]
            ck(c["id"] + t + "_C_parity_05", abs(L["C_campus_10yr"] - c05[c["id"]]["menu"][t]["C"]["campus_total_10yr"]) < 1e-6)
            ck(c["id"] + t + "_farm_inc_parity_05", abs(L["farm_incremental_C_10yr"] - c05[c["id"]]["reuse"][t]["incremental_royalty_10yr_usd"]) < 1e-6)
            ck(c["id"] + t + "_combined_sum", abs(x["combined_campus_plus_farm_10yr_usd"] - (x["campus_value_10yr_usd"] + x["farm_reuse_value_10yr_usd"])) < 1e-6)
            ck(c["id"] + t + "_C_plus_farm_ge_C", L["C_plus_farm_10yr"] >= L["C_campus_10yr"])
            ck(c["id"] + t + "_floors_kept", L["A_floor_one_family_10yr"] > 0 and L["B_floor_one_pillar_10yr"] > 0 and L["C_floor_10yr"] > 0)
        ck(c["id"] + "_combined_monotone", c["tiers"]["worst"]["combined_campus_plus_farm_10yr_usd"] < c["tiers"]["mid"]["combined_campus_plus_farm_10yr_usd"] < c["tiers"]["best"]["combined_campus_plus_farm_10yr_usd"])
        ck(c["id"] + "_Cfarm_monotone", c["tiers"]["worst"]["licensing"]["C_plus_farm_10yr"] < c["tiers"]["mid"]["licensing"]["C_plus_farm_10yr"] < c["tiers"]["best"]["licensing"]["C_plus_farm_10yr"])
        ck(c["id"] + "_pitch_all_scopes", set(c["pitch"]) == {"farms", "shelters", "underground_existing", "new_land_city", "marine_city"})
    ck("floors_unchanged", R05["meta"]["floors"]["A_min_mw"] == 50.0 and R05["meta"]["floors"]["B_min_mw"] == 100.0 and R05["meta"]["floors"]["C_min_mw"] == 100.0)
    for fn in ["01-GROUP1-NDA-SAFE-EMAILS.md", "02-GROUP1-NDA-SAFE-TEASERS.md"]:
        txt = open(os.path.join(HERE, fn)).read()
        ck("nda_clean_" + fn, not re.search(r"syldrun|royalt|floor|64/\d{3},\d{3}", txt, re.I))
    em = open(os.path.join(HERE, "01-GROUP1-NDA-SAFE-EMAILS.md")).read()
    ck("emails_marine_in_para1", em.count("power and solar infrastructure, and marine structures.") == 6)
    ck("emails_para2_synced", em.count("or broader modular infrastructure for farms, shelters, underground infrastructure for existing cities, and new land-based or marine city-scale builds. Under a mutual NDA, I would share the full set of tiered package options so your team can choose the exact scope that fits your build.") == 6)
    ck("emails_old_para2_gone", "broader multi-use modular infrastructure" not in em)
    return T

if __name__ == "__main__":
    res = run()
    T = tests(res)
    res["tests"] = T
    res["tests_passed"] = sum(t["passed"] for t in T)
    res["tests_total"] = len(T)
    p = os.path.join(HERE, "06-GROUP1-MULTIUSE-SCOPES-RESULTS.json")
    json.dump(res, open(p, "w"), indent=2); os.chmod(p, 0o600)
    print("TESTS %d/%d" % (res["tests_passed"], res["tests_total"]))
    for t in T:
        if not t["passed"]: print(" FAIL", t["name"])
    def fm(v): return "$%.2fB" % (v/1e9) if abs(v) >= 1e9 else "$%.1fM" % (v/1e6) if abs(v) >= 1e6 else "$%.0fk" % (v/1e3)
    for t in TIERS:
        x = res["per_100mw"][t]
        print("100MW", t, "months saved %.2f" % x["months_saved"], "capex", fm(x["capex_saved_usd"]), "carry", fm(x["carry_saved_usd"]), "early", fm(x["early_rev_usd"]), "campus10y", fm(x["campus_value_10yr_usd"]), "farm heat/yr", fm(x["farm_heat_value_usd_yr"]))
    for c in res["companies"]:
        s = []
        for t in TIERS:
            x = c["tiers"][t]; L = x["licensing"]
            s.append("%s campus %s + farm %s = %s | C %s + farmInc %s = %s | Afloor %s Bfloor %s" % (t[0], fm(x["campus_value_10yr_usd"]), fm(x["farm_reuse_value_10yr_usd"]), fm(x["combined_campus_plus_farm_10yr_usd"]), fm(L["C_campus_10yr"]), fm(L["farm_incremental_C_10yr"]), fm(L["C_plus_farm_10yr"]), fm(L["A_floor_one_family_10yr"]), fm(L["B_floor_one_pillar_10yr"])))
        print("==", c["short"])
        for y in s: print("   ", y)
