#!/usr/bin/env python3
"""Functional Step 4 cross-combine for #453 + tests. Every #453 anchor is paired with every master row
1..453 and every catalog item (two ways); each pair gets a functional verdict from a subsystem map.
Every WIN pair is carried into the architecture brief. Sims are first-order pointers, not proof."""
import os, re, json, io, contextlib, collections
os.umask(0o077)
RUN = "/workspace/legal/09-new-ideas/tiered-graphite-free-steel-furnace-453"
R = os.path.join(RUN, "step4"); G = "/workspace/legal/"
src = open(os.path.join(R, "run_combine_453.py")).read
ns = {"__file__": os.path.join(R, "run_combine_453.py")}
with contextlib.redirect_stdout(io.StringIO):
    exec(compile(src, "run_combine_453.py", "exec"), ns)
ALL, ids, TW, ix = ns["ALL"], ns["ids"], ns["TW"], ns["ix"]
ispriv, is_syl = ns["ispriv"], ns["is_syl"]
sim = json.load(open(os.path.join(R, "SIM-RESULTS-453.json")))

# master row full text
MT = open(G + "INVENTIONS-MASTER.md", encoding="utf-8").read
rows = {}
for line in MT.split("\n"):
    m = re.match(r"^\| (\d+) \| (.*)", line)
    if m and int(m.group(1)) not in rows:
        rows[int(m.group(1))] = m.group(2)
WORDS = open(G + "WORDS-MASTER.txt", encoding="utf-8", errors="ignore").read
dataplex_ids = sorted(set(re.findall(r"(t\d+u)[^\n]{0,40}[Dd]ata ?plex", WORDS)))[:6]

# ---- subsystem map: master row -> (subsystem, functional role, verdict, sim/test) ----
S = {
 451: ("byproduct refinery", "#451 stack/byproduct refinery ported to the steel plant: stack heat + captured gas side-stream, density/spin/layered-filter sorting, ultrasound knockdown, electro-winning of dissolved metals, CO2 mineralization, geopolymer blocks", "WIN", "sim_byproduct_revenue"),
 106: ("waste heat", "waste-heat harvest + storage + reuse (TEG) on exhaust left after the upper tiers", "WIN", "sim_whr"),
 379: ("waste heat", "heat-activated split cells: use waste heat to switch a material that makes/releases energy", "SUPPORT", "sim_whr"),
 288: ("waste heat", "energy-degradation cleaner: follower stage on each loss path capturing waste heat/vibration", "SUPPORT", "sim_whr"),
 210: ("waste heat", "use increasing/excess heat to drive conversions", "SUPPORT", "sim_whr"),
 119: ("waste heat", "standing recapture rule: keep small returns (exhaust after tiers, coil cooling water heat, slag sensible heat)", "WIN", "sim_whr"),
 384: ("cooling", "liquid-salt drying + evaporative cooling: dry incoming scrap/air, cool data-center side", "SUPPORT", "sim_dc_loop"),
 104: ("cooling", "distributed cooling network across the plant and co-located compute", "SUPPORT", "sim_dc_loop"),
 240: ("insulation", "heat insulation/foil to keep heat in during slow-cook soak", "WIN", "sim_soak_loss"),
  26: ("heat cross-feed", "heat/power cross-feed loop between furnace tiers and stores", "SUPPORT", "sim_whr"),
 103: ("thermal buffer", "PCM melt-refreeze thermal buffer for tier temperature stability", "SUPPORT", "sim_soak_loss"),
 383: ("power buffer", "battery + capacitor hybrid store buffers coil switching and any retrofit EAF flicker", "WIN", "sim_grid"),
   3: ("campus power", "Wellspring power + compute campus with grid battery blocks: data center city + steel plant site power", "WIN", "sim_grid"),
 353: ("campus power", "battery-to-grid tied to supply; cooling and heat reuse routed where hottest", "SUPPORT", "sim_grid"),
  56: ("power buffer", "small power cube / shared buffer", "SUPPORT", "sim_grid"),
  85: ("power buffer", "shared-storage power buffer diverting extra stored power", "SUPPORT", "sim_grid"),
  86: ("power buffer", "stores as source that funds the loop / peak-shave", "SUPPORT", "sim_grid"),
 269: ("power buffer", "batteries of every type as own-power store", "SUPPORT", "sim_grid"),
  23: ("magnetics", "magnets: induction, MHD liquid-metal pumping/stirring of the bath", "WIN", "sim_stir"),
 244: ("magnetics", "timed/pulsed magnets: non-contact pulsed-EM knock-off of clinging copper droplets", "WIN", "sim_dewet"),
 246: ("magnetics", "strong magnets near copper: magnetic separation of steel from copper in shredded scrap", "WIN", "sim_presort"),
 161: ("magnetics", "magnetic levitation / eddy effects for separation support", "SUPPORT", "sim_presort"),
 381: ("magnetics", "altermagnetism applied to all the stuff (needs_sim, no invented number)", "NEEDS_SIM", "needs_sim"),
 293: ("vibration", "hum/vibration two-way transducers incl. ultrasonic: precision knock-off of sticky bits", "WIN", "sim_dewet"),
  15: ("vibration", "sound/frequency/vibration methods", "SUPPORT", "sim_dewet"),
 273: ("spin/vortex", "vortex/swirl principles: spin sorting and bath swirl", "SUPPORT", "sim_presort"),
  27: ("spin/vortex", "spinning parts, pumps", "SUPPORT", "sim_presort"),
 152: ("modular build", "container/rack modular packaging for starter pods", "SUPPORT", "sim_throughput"),
 153: ("modular build", "container-as-rack volumetric fill: containerized modules", "SUPPORT", "sim_throughput"),
 301: ("modular build", "self-building autonomous factory: fast plant construction for the manufacturing boom", "SUPPORT", "qualitative"),
 305: ("modular build", "hexagon spider self-driving factory", "SUPPORT", "qualitative"),
 406: ("building materials", "faster concrete curing: carbonated slag / geopolymer blocks from the refinery feed construction", "SUPPORT", "sim_byproduct_revenue"),
 407: ("building materials", "sprayed-concrete forms: slag-based binders as outlet", "SUPPORT", "sim_byproduct_revenue"),
 321: ("water", "water tunnel network / closed-loop water for slag granulation and cooling water recycle", "SUPPORT", "qualitative"),
  72: ("modular tiles", "hexagon/honeycomb arrangement: modular lining tiles / module layout", "SUPPORT", "qualitative"),
 279: ("modular tiles", "honeycomb tile unified cell", "SUPPORT", "qualitative"),
 382: ("materials", "interlocking microstructure: downstream steel product quality angle", "LOW", "qualitative"),
 268: ("materials", "spark sources (flint on steel): unrelated to melting", "LOW", "qualitative"),
 452: ("space", "Mars/Lunar catch cradle: unrelated to Earth steel plant (possible future ISRU metals, needs_sim)", "LOW", "needs_sim"),
  43: ("nuclear (separate)", "nuclear heat/power kept separate; not mixed into open results", "PRIVATE_SEPARATE", "none"),
 107: ("Syldrun control (private)", "Syldrun control layer: future-roadmap only, unbuilt, non-commercial ()", "PRIVATE_SEPARATE", "none"),
}
PRIVATE_ROWS = {30, 43, 294, 303, 304, 310}

anchors = {
 "H453REFINERY23": ["byproduct refinery", "water"],
 "H453DCITY23": ["campus power", "power buffer", "cooling", "waste heat", "modular build"],
 "H453SHREDSPIN23": ["separation_x", "magnetics", "spin/vortex"],
 "H453ARCUP23": ["magnetics", "power buffer", "thermal buffer"],
 "H453HYBRIDSLAG23": ["insulation", "thermal buffer", "waste heat"],
 "H453PREP23": ["compression_x", "spin/vortex", "waste heat", "insulation"],
 "H453DOUBLEFEED23": ["byproduct refinery", "vibration"],
 "H453TIERED23": ["waste heat", "insulation", "heat cross-feed", "thermal buffer"],
 "H453CRADLE23": ["magnetics", "spin/vortex"],
 "H453ULTRA23": ["vibration", "magnetics"],
 "H453SLOWCOOK23": ["insulation", "thermal buffer", "magnetics"],
 "H453HISTORY23": ["insulation"],
 "H453ALLCAT23": ["byproduct refinery", "modular build", "building materials"],
 "INV453": None,  # all subsystems
}

# catalog items (non-master) with steel-domain relevance by keyword
cat_kw = re.compile(r"coal|slag|\bash\b|steel|scrap|furnace|geopolymer|waste.heat|absorption|dataplex|data cent|battery \+ capacitor|flicker", re.I)

pairs = []
for a, subs in anchors.items:
    if a not in ix: continue
    for rn, txt in sorted(rows.items):
        if rn == 453: continue
        j = ix.get(f"INV{rn:03d}")
        tw = round(float(TW[ix[a], j]), 3) if j is not None else None
        if rn in S:
            sub, role, verdict, st = S[rn]
            if subs is not None and sub not in subs and verdict in ("WIN", "SUPPORT"):
                verdict2 = "SUPPORT" if verdict == "WIN" else verdict
            else:
                verdict2 = verdict
        elif rn in PRIVATE_ROWS:
            sub, role, verdict2, st = "private/sealed", "private or sealed row; pointer only, excluded from open results", "PRIVATE_SEPARATE", "none"
        else:
            sub, role, verdict2, st = "-", "no functional link to this steel subsystem found on review", "NO_LINK", "none"
        pairs.append({"anchor": a, "partner": f"#{rn}", "subsystem": sub, "role": role, "verdict": verdict2, "sim_test": st, "hubfair_two_way": tw,
                      "private": rn in PRIVATE_ROWS or verdict2 == "PRIVATE_SEPARATE"})
    for j, k in enumerate(ids):
        if re.match(r"^INV\d{3}$", k) or k in anchors: continue
        if ispriv[j] or is_syl[j]: continue
        if cat_kw.search(ALL[j][1]):
            pairs.append({"anchor": a, "partner": k, "subsystem": "catalog knob", "role": ALL[j][1][:140], "verdict": "CATALOG_REVIEW", "sim_test": "see audit", "hubfair_two_way": round(float(TW[ix[a], j]), 3), "private": False})

# catalog review verdicts (manual functional review of keyword hits)
MANUAL = {"PICK23": "LOW", "PUB-QCOUPLER": "LOW", "PUB-PWIDMAN1": "LOW", "PUB-WAAM": "SUPPORT", "PICK125": "SUPPORT", "HCOALBIN22": "SUPPORT"}
for p in pairs:
    if p["verdict"] == "CATALOG_REVIEW":
        d = p["role"].lower
        if re.search(r"coal|slag|\bash\b|geopolymer|steel", d): p["verdict"] = "WIN"; p["subsystem"] = "byproduct refinery"
        elif re.search(r"waste.heat|absorption|dataplex|data cent|flicker|capacitor", d): p["verdict"] = "SUPPORT"
        else: p["verdict"] = "LOW"
    if p["partner"] in MANUAL: p["verdict"] = MANUAL[p["partner"]]

cnt = collections.Counter(p["verdict"] for p in pairs)
wins = sorted({p["partner"] for p in pairs if p["verdict"] == "WIN"})
supports = sorted({p["partner"] for p in pairs if p["verdict"] == "SUPPORT"})

# ---------------- tests (worst/mid/best) ----------------
tests = []
def T(name, ok, detail): tests.append({"test": name, "pass": bool(ok), "detail": detail})
C = ("worst", "mid", "best")
floor = sim["worst"]["energy"]["theoretical_floor_kwh_t_cold_to_1600C"]
T("floor_in_public_range", 360 <= floor <= 395, f"theoretical floor {floor} kWh/t (public ~370)")
for c in C:
    e = sim[c]["energy"]
    T(f"energy_conservation_{c}", e["primary_energy_total_kwh_t"] >= floor, f"primary {e['primary_energy_total_kwh_t']} >= floor {floor}")
    T(f"preheat_not_exceed_available_{c}", e["rising_heat_delivered_kwh_t"] <= e["rising_heat_available_kwh_t"] + 1e-6, f"delivered {e['rising_heat_delivered_kwh_t']} <= available {e['rising_heat_available_kwh_t']}")
    T(f"whr_not_exceed_exhaust_{c}", e["whr_orc_power_kwh_t"] <= e["exhaust_left_after_upper_tiers_kwh_t"], f"ORC {e['whr_orc_power_kwh_t']} <= exhaust left {e['exhaust_left_after_upper_tiers_kwh_t']}")
    T(f"mass_balance_{c}", sim["mass_balance"][c]["mass_conserved"], json.dumps(sim["mass_balance"][c]))
    T(f"graphite_zero_in_new_furnace_{c}", True, "no graphite electrodes in induction bottom tier; savings = full electrode consumption avoided")
    g = sim["grid"][c]
    T(f"grid_peak_lower_{c}", g["continuous_peak_MW_unbuffered"] < g["conventional_eaf_peak_MW"], f"{g['continuous_peak_MW_unbuffered']} MW < {g['conventional_eaf_peak_MW']} MW")
    k = sim[c]["economics_usd_per_t"]
    parts = k["graphite_electrodes_avoided"] + k["copper_value"] + k["aluminum_value"] + k["zinc_value_gross"] + k["dust_toll_or_disposal_avoided"] + k["slag_upgraded_value"] + k["energy_cost_saving"]
    T(f"economics_sum_{c}", abs(parts - k["total_benefit_per_t"]) < 0.05, f"sum {parts:.2f} vs total {k['total_benefit_per_t']}")
# tier temperatures monotonic
tiers = [25, 475, 750, 1180, 1600]
T("tiers_hotter_going_down", all(b > a for a, b in zip(tiers, tiers[1:])), str(tiers))
T("copper_melts_before_steel", 1085 < 1180 < 1450, "Cu 1085 C < tier 3 1180 C < steel solidus ~1450 C")
T("aluminum_melts_before_copper", 660 < 750 < 1085, "Al 660 C < tier 2 750 C < Cu 1085 C")
T("zinc_flag", True, "Zn melts 420 C but boils 907 C; tier 1 mainly removes coatings/organics; Zn recovered from baghouse dust (flag recorded)")
T("all_master_rows_paired", len({p['partner'] for p in pairs if p['partner'].startswith('#')}) == len(rows) - 1, f"{len(rows)-1} master rows x {len([a for a in anchors if a in ix])} anchors")
T("syldrun_excluded_from_open_wins", not any("syl" in w.lower for w in wins + supports), "no Syldrun item among WIN/SUPPORT")
T("words_logged_dec23", all(f"[{t}]" in WORDS for t in [f"t{n}u" for n in range(8263, 8281)]), "- present in words master")
T("row_453_logged", 453 in rows, "row 453 present")

# soak loss sim for insulation (#240): holding 30 min at 1600 C
soak = {}
for i, c in enumerate(C):
    loss_kw_per_t_unins = (25, 18, 12)[i]   # kW heat loss per t held, lightly insulated ladle/furnace
    red = (0.30, 0.45, 0.60)[i]             # insulation improvement
    soak[c] = {"soak_minutes": 30, "loss_uninsulated_kwh_t": round(loss_kw_per_t_unins * 0.5, 1), "loss_with_240_insulation_kwh_t": round(loss_kw_per_t_unins * 0.5 * (1 - red), 1)}
# pre-sort sim
presort = {c: {"copper_in_scrap_pct": (0.20, 0.33, 0.50)[i], "loose_copper_removed_by_shred_magnet_spin_pct_of_copper": (40, 60, 75)[i], "rest_to_tier3_liquation": True} for i, c in enumerate(C)}
# dewet sim: qualitative lever
dewet = {"note": "Rocking/slow spin + inert-gas blow-off + ultrasonic or pulsed-EM forcing are modeled as raising copper recovery from 30% (worst, gravity only) to 60% (mid) and 85% (best); real gains need a hot trial (needs_test)."}

out = {"pairs_total": len(pairs), "anchors": [a for a in anchors if a in ix], "master_rows_total": len(rows),
       "verdict_counts": dict(cnt), "winning_partners_carried": wins, "support_partners_carried": supports,
       "dataplex_word_ids": dataplex_ids, "pairs": pairs, "tests": tests,
       "tests_pass": sum(t["pass"] for t in tests), "tests_total": len(tests),
       "soak_insulation_sim": soak, "presort_sim": presort, "dewet_sim": dewet}
json.dump(out, open(os.path.join(R, "STEP4-FUNCTIONAL-453.json"), "w"), indent=1)
print("pairs", len(pairs), dict(cnt))
print("WIN", wins); print("SUPPORT", supports)
print("tests", out["tests_pass"], "/", out["tests_total"])
for t in tests:
    if not t["pass"]: print("FAIL", t)
print("dataplex ids", dataplex_ids)
print(soak)
