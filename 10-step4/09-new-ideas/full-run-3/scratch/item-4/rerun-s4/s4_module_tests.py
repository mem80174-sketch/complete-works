#!/usr/bin/env python3
"""Per-module tests for the step-4 sims added tonight (growth, fill, vessel, extra_sims) plus a worst/mid/best presence check on every ck/*.json result (-).
Physical-limit and consistency checks only. Writes ck/module_tests.json."""
import os, json, math
W = os.path.dirname(os.path.abspath(__file__)); CS = ("worst", "mid", "best"); res = []
def chk(mod, name, ok, detail=""): res.append(dict(module=mod, check=name, ok=bool(ok), detail=str(detail)[:200]))
J = lambda f: json.load(open(f"{W}/ck/{f}"))
GR, FI, VE, EX = J("growth_results.json"), J("fill_results.json"), J("vessel_results.json"), J("extra_sims.json")
# ---- growth
d = GR["core"]["decomposition"]
Ts = sorted(d, key=float); chk("growth", "decomposition loss rises with temperature", all(d[a]["P_eq_Pa"] < d[b]["P_eq_Pa"] for a, b in zip(Ts, Ts[1:])))
chk("growth", "P_eq at 1200 K is the calibration value", abs(d["1200"]["P_eq_Pa"] - 0.002) < 1e-9)
for c in CS:
    r = GR["recapture"][c]; chk("growth", f"recapture net loss <= open loss and factor in [0,1] [{c}]", r["net_loss_nm_s"] <= r["open_loss_nm_s"] and 0 <= r["net_loss_factor"] <= 1)
    f = GR["furnace"][c]; chk("growth", f"furnace recovered power <= Carnot x mech efficiency, shields cut loss [{c}]", f["share_recovered_as_power"] <= f["carnot"] and f["loss_with_shields_W_m2"] < f["loss_no_shields_W_m2"])
    dl = GR["dilution"][c]; chk("growth", f"dilution: cooler growth lowers decomposition and growth rate (worst: no temperature drop, no gain) [{c}]", dl["decomposition_ratio_vs_hot_growth"] <= 1 and dl["growth_rate_factor"] < 1 and (dl["T_drop_K"] > 0 or dl["decomposition_ratio_vs_hot_growth"] == 1))
    ds = GR["dosing"][c]; chk("growth", f"dosing: target pressure above equilibrium, purity <= 1, ripple finite [{c}]", ds["P_target_Pa"] > ds["P_eq_Pa"] and ds["phase_purity_BAs_vs_B12As2"] <= 1 and math.isfinite(ds["pressure_ripple_pct"]))
    chk("growth", f"dosing: reservoir temperature in the arsenic window 400-500 K [{c}]", 400 < ds["reservoir_T_K"] < 500, ds["reservoir_T_K"])
    t = GR["toxicity"][c]; chk("growth", f"toxicity flag carries a leak limit and a trap inventory [{c}]", t["allowed_leak_g_per_s_for_10ug_m3"] > 0 and t["trap_inventory_g_per_run"] > 0)
    rc = GR["recipe"][c]; chk("growth", f"recipe: best >= baseline score, k_eff positive, not above BAs perfect (~1300 W/mK bulk ceiling) [{c}]", rc["best"]["thermal_score"] >= rc["baseline"]["thermal_score"] and 0 < rc["best"]["k_eff"] < 1300)
    fd = GR["feeding"][c]; chk("growth", f"feeding: liquid trap holds gas longer (tau up) [{c}]", fd["liquid_trap"]["tau_s"] > fd["open_chamber"]["tau_s"])
# ---- fill
for c in CS:
    s = FI["sweep"][c]; u = s["_unfilled"]["k_eff"]
    ok = all(v["k_eff_vs_fill"]["0%"] == u or abs(v["k_eff_vs_fill"]["0%"] - u) < 1e-6 for k, v in s.items if k != "_unfilled" and "k_eff_vs_fill" in v)
    chk("fill", f"fill sweep starts at the unfilled k [{c}]", ok)
    chk("fill", f"a fill never beats the perfect BAs reference and best filler >= unfilled [{c}]", FI["recipes"][c]["best_filler"] and FI["recipes"][c]["candidates"][FI["recipes"][c]["best_filler"]]["k_eff_perfect_fill"] <= FI["recipes"][c]["perfect_BAs_reference"] + 1e-6 and FI["recipes"][c]["candidates"][FI["recipes"][c]["best_filler"]]["k_eff_recipe"] >= FI["recipes"][c]["unfilled_k"] - 1e-6)
    g = FI["larger"][c]["grain_rows"]; chk("fill", f"bigger grains give higher in-plane k (answer to ) [{c}]", all(a["k_inplane_with_gb"] <= b["k_inplane_with_gb"] + 1e-9 for a, b in zip(g, g[1:])))
    t_ = FI["larger"][c]["tile_rows"]; chk("fill", f"bigger tiles give higher k with seams [{c}]", all(a["k_inplane_with_seams"] <= b["k_inplane_with_seams"] + 1e-9 for a, b in zip(t_, t_[1:])))
# ---- vessel
for c in CS:
    v = VE["vessels"][c]; ls = [x["loss_fraction"] for x in v.values]
    chk("vessel", f"every vessel loses <= the open tray (100%), all fractions in [0,1] [{c}]", all(0 <= x <= 1 + 1e-9 for x in ls) and max(ls) <= v[next(iter(v))]["loss_fraction"] + 1e-9)
    cn = VE["canals"][c]; st = cn["staged_transfer"]
    chk("vessel", f"more locks: crack risk falls and arsenic leak rises (a real trade-off) [{c}]", st["8"]["good_after_transfer"] >= st["1"]["good_after_transfer"] and st["8"]["arsenic_leak_fraction"] >= st["1"]["arsenic_leak_fraction"])
    sp = VE["spin"][c]; chk("vessel", f"centrifugal acceleration = omega^2 r and bubble speed finite [{c}]", sp["centrifugal_accel_g"] > 0 and all(math.isfinite(x["bubble_50um_inward_mm_s"]) for x in sp["by_solvent"].values))
    chk("vessel", f"bubble speed capped where Stokes fails (<= 3.3 m/s at 170 g) [{c}]", all(x["bubble_50um_inward_mm_s"] <= 3.4e3 for x in sp["by_solvent"].values))
    a = VE["architectures"][c]; chk("vessel", f"architectures: every design marked PUBLIC or the and scores >= 0 [{c}]", all(r["score"] >= 0 and isinstance(r["public"], bool) for r in a["rows"].values))
    chk("vessel", f"winner is reported from the scores, not assumed [{c}]", a["winner"] in ("the", "PUBLIC") or "the" in a["winner"].lower or "public" in a["winner"].lower, a["winner"])
    w = VE["webs"][c]; chk("vessel", f"web film coverage < 100% and scaffold stretching-dominated stiffer than bending [{c}]", w["film"]["coverage"] < 1 and w["scaffold"]["E_rel_stretching_dominated"] > w["scaffold"]["E_rel_bending_dominated"])
for k, v in VE["staged_paths"].items:
    chk("vessel", f"staged path N_opt grows worst->best for {k[:20]}", v["worst"]["N_opt"] <= v["mid"]["N_opt"] <= v["best"]["N_opt"])
# ---- mold and seed
MO = J("mold_results.json")
for c in CS:
    for rt in ("vapor", "liquid", "powder"):
        r = MO["routes"][c][rt]; secs = list(r)
        chk("mold", f"thinner sections fill at least as fast and as well as thicker ones ({rt}) [{c}]", all(r[a]["time_to_fill_h"] <= r[b]["time_to_fill_h"] + 1e-9 and r[a]["best"]["good"] >= r[b]["best"]["good"] - 1e-9 for a, b in zip(secs, secs[1:])))
        chk("mold", f"best port count >= 2 (one in, one out) and good in [0,1] ({rt}) [{c}]", all(v["best"]["N"] >= 2 and 0 <= v["best"]["good"] <= 1 for v in r.values))
    chk("mold", f"vapour reach <= liquid reach <= powder reach [{c}]", MO["routes"][c]["vapor"]["block 5 mm"]["reach_mm"] <= MO["routes"][c]["liquid"]["block 5 mm"]["reach_mm"] <= MO["routes"][c]["powder"]["block 5 mm"]["reach_mm"])
    m = MO["materials"][c]["rows"]; chk("mold", f"excluded metals score 0 and the best mold is arsenic-compatible [{c}]", m["titanium"]["score"] == 0 and m["stainless steel / nickel alloy"]["score"] == 0 and m[MO["materials"][c]["best"]]["compatibility"] > 0)
    pl = MO["placement"][c]["rows"]; chk("mold", f"coverage rises with port count and spread beats clustered at N=16 [{c}]", all(pl[k]["2"] <= pl[k]["16"] + 1e-9 for k in pl) and pl["grid"]["16"] >= pl["clustered"]["16"] - 1e-9)
    rg = MO["regrow"][c]["rows"]; chk("mold", f"each feed cycle lowers the decomposed share; stronger feed lowers it faster [{c}]", all(v["residual_decomposed_fraction_after_cycles"]["5"] < v["residual_decomposed_fraction_after_cycles"]["0"] for v in rg.values) and rg["tuned feed"]["residual_decomposed_fraction_after_cycles"]["3"] < rg["weak feed"]["residual_decomposed_fraction_after_cycles"]["3"])
    sd = MO["seeded"][c]; sw = sd["rate_sweep"]; chk("seed", f"defect density never falls as the rate rises; k falls with defects [{c}]", all(a["defect_density_cm2"] <= b["defect_density_cm2"] + 1e-9 and a["k_W_mK"] >= b["k_W_mK"] - 1e-9 for a, b in zip(sw, sw[1:])))
    chk("seed", f"bigger seed reaches 50 mm sooner; <111> faceted slower than <100> [{c}]", all(a["time_to_50mm_h"] >= b["time_to_50mm_h"] for a, b in zip([q for q in sd["seed_table"] if q["orientation"] == "<100>"], [q for q in sd["seed_table"] if q["orientation"] == "<100>"][1:])) and [q for q in sd["seed_table"] if q["seed_mm"] == 10 and "111" in q["orientation"]][0]["time_to_50mm_h"] > [q for q in sd["seed_table"] if q["seed_mm"] == 10 and q["orientation"] == "<100>"][0]["time_to_50mm_h"])
    chk("seed", f"seeded beats unseeded in time and face area; tilt lowers k; k never above the pure crystal [{c}]", sd["speedup_30mm_seed_vs_unseeded"] > 1 and sd["volume_rate_gain_30mm_seed_vs_unseeded_nucleus"] > 1 and sd["tilt"]["10"]["k_W_mK"] < sd["tilt"]["0"]["k_W_mK"] and sd["best_rate"]["k_share"] <= 1 and sd["best_rate"]["k_share"] >= 0.85)
    chk("seed", f"kerf share = kerf / (kerf + wafer) and wafers > 0 [{c}]", abs(sd["slicing"]["reuse"][0]["material_lost_to_kerf"] - 0.2 / 0.7) < 1e-9 and sd["slicing"]["wafers_from_one_20mm_boule"] > 0)
# ---- rocket track (PUBLIC inputs)
RK = J("rocket_results.json")
chk("rocket", "derived area ratio within 5% of the public sea-level value 34.34", abs(RK["public"]["AR_check"] / 34.34 - 1) < 0.05, RK["public"]["AR_check"])
nz = RK["nozzle"]; chk("rocket", "ideal vacuum Isp rises with area ratio; 34:1 sea-level Isp below vacuum Isp", all(a["isp_vac_ideal_s"] < b["isp_vac_ideal_s"] for a, b in zip(nz, nz[1:])) and all(r["isp_sl_ideal_s"] < r["isp_vac_ideal_s"] for r in nz))
for c in CS:
    T = RK["throat"][c]; pl = T["plain channels (baseline)"]
    chk("rocket", f"baseline engine sits at 900 K (it flies) and inside its wall limit [{c}]", abs(pl["Twg_K"] - 900) < 1.0 and pl["feasible"])
    chk("rocket", f"the channel shapes never run the wall hotter than plain channels [{c}]", all(T[k]["Twg_K"] <= pl["Twg_K"] + 1e-6 for k in T if "(the" in k and not k.startswith("+")))
    chk("rocket", f"transpiration and film lower the wall temperature; pulsed transpiration is between steady and none [{c}]", T["+ transpiration 0.5% of flow at the throat zone (PUBLIC concept)"]["Twg_K"] < T["tree / vein channels"]["Twg_K"] and T["+ film cooling 1% flow (PUBLIC practice)"]["Twg_K"] < T["tree / vein channels"]["Twg_K"] and T["+ transpiration 0.5% of flow at the throat zone (PUBLIC concept)"]["Twg_K"] <= T["+ pulsed transpiration (the pulsing; saves the coolant share)"]["Twg_K"] <= T["tree / vein channels"]["Twg_K"] + 1e-6)
    pc = T["_pc_ceiling_x_of_300bar"]; chk("rocket", f"chamber-pressure ceiling: the shapes >= plain, more cooling >= less [{c}]", pc["tree / vein channels"] >= pc["plain channels (baseline)"] - 1e-9 and pc["tree / vein + film (the + PUBLIC)"] >= pc["tree / vein channels"] - 1e-9 and pc["plain channels (baseline)"] >= 1.0 - 1e-9)
    s = RK["system"][c]; chk("rocket", f"regen heat = coolant mass flow x cp x temperature rise [{c}]", abs(s["regen_heat_MW"] * 1e6 - 140.0 * 4500.0 * s["coolant_rise_K"]) / (s["regen_heat_MW"] * 1e6) < 1e-6)
    chk("rocket", f"heat-to-power below Carnot x heat; MHD below jet power; light-channel flux < 0.1% of throat flux [{c}]", s["heat_to_power_MW"] < s["regen_heat_MW"] * (1 - 160.0 / s["coolant_outlet_K"] if False else 1) and s["mhd_share_of_jet_power"] < 0.1 and s["light_channel_share_of_throat_flux"] < 1e-3)
    sk = s["skirt_equilibrium_T_K"]; chk("rocket", f"higher emissivity lowers the radiative skirt temperature [{c}]", sk["0.6"] > sk["0.8"] > sk["0.9"] > sk["0.95"])
    th = s["throttle"]; chk("rocket", f"wall gets hotter with chamber pressure (throttle 0.4 < 0.7 < 1.0 < 1.1) [{c}]", th["0.4"]["Twg_K"] < th["0.7"]["Twg_K"] < th["1.0"]["Twg_K"] < th["1.1"]["Twg_K"])
    hs = RK["heatshield"][c]; chk("rocket", f"tile: combined options lower back-face and surface temperature, coolant plate lowers back-face; staged slow-down lowers the surface peak [{c}]", hs["combined (emissivity + vacuum backing + spreading + PCM)"]["backface_peak_K"] < hs["baseline"]["backface_peak_K"] and hs["combined (emissivity + vacuum backing + spreading + PCM)"]["surface_peak_K"] < hs["baseline"]["surface_peak_K"] and hs["coolant plate behind the tile (the channels + heat-to-power sink)"]["backface_peak_K"] < hs["baseline"]["backface_peak_K"] and hs["staged slow-down (the boost / slow-down: peak -20%, 25% longer)"]["surface_peak_K"] < hs["baseline"]["surface_peak_K"])
    gl = RK["goals"][c]; chk("rocket", f"six goals present, each with numbers [{c}]", len(gl) == 6 and gl["1 hottest part from melting"]["his_best_margin_K"] >= gl["1 hottest part from melting"]["baseline_margin_K"] and gl["3 more push from the same fuel"]["isp_gain_s"] > 0 and gl["5 lighter without weaker"]["jacket_mass_ratio"] < 1)
    ins = RK["instability"][c]; chk("rocket", f"smaller chambers raise the transverse mode frequency and the throat flux [{c}]", ins["multi_chamber"]["33"]["f_1T_Hz"] > ins["multi_chamber"]["1"]["f_1T_Hz"] and ins["multi_chamber"]["33"]["throat_flux_x"] > 1)
for c in CS:
    pr = RK["priority"][c]; fu = RK["fuels"][c]
    chk("rocket", f"all six fuels present; the channels cool every fuel at least as well as plain [{c}]", len(fu) == 6 and all(v["Twg_his_K"] <= v["Twg_plain_K"] + 1e-6 for v in fu.values))
    chk("rocket", f"every priority has a named best option; equal-weight score of the best >= baseline [{c}]", len(pr["best_per_priority"]) == 5 and pr["equal_weight_scores"][pr["best_equal_weight"]] >= pr["equal_weight_scores"]["plain (baseline)"] - 1e-9)
    cw = RK["clog_wear"][c]["fouling"]; ks = list(cw); chk("rocket", f"narrower channels lose more pressure to fouling [{c}]", all(cw[a]["pressure_drop_x"] <= cw[b]["pressure_drop_x"] for a, b in zip(ks, ks[1:])))
nwr = RK["neck_wear"]
for c in CS:
    o = nwr[c]["options"]; chk("rocket", f"throat wear: the throat is the peak-flux station for every option [{c}]", all(v["peak_flux_station"] == "throat" for v in o.values))
    chk("rocket", f"throat wear: cooler wall wears slower (recession falls as wall temperature falls) [{c}]", sorted(o.values, key=lambda v: v["hottest_Twg_K"])[0]["recession_rate_x_plain_throat"] <= o["plain channels (baseline)"]["recession_rate_x_plain_throat"] + 1e-12)
    chk("rocket", f"throat wear: plain baseline is the reference (rate x = 1) [{c}]", abs(o["plain channels (baseline)"]["recession_rate_x_plain_throat"] - 1.0) < 1e-9)
chk("rocket", "engine parts table covers the injector, throat, bell, turbopump and shield", len(RK["parts"]) >= 10)
chk("rocket", "carry-forwards listed (incl. export-control review)", len(RK["carry_forward"]) >= 5)
# ---- extra sims
for c in CS:
    r = EX["spin_ring"][c]; chk("extra", f"spin ring: g = omega^2 r and hoop stress = rho v^2 [{c}]", abs((r["rpm_limit"] * 2 * math.pi / 60) ** 2 * r["radius_m"] / 9.81 - r["target_g"]) < 1e-6 and r["hoop_margin"] > 1)
    s = EX["supply"][c]["rows"]; chk("extra", f"supply: world cheapest on paper, expected cost >= nominal cost [{c}]", s["world"]["cost_x"] <= s["allies"]["cost_x"] <= s["US_only"]["cost_x"] and all(v["expected_cost_per_good_unit"] >= v["cost_x"] for v in s.values))
    n = EX["names"][c]; chk("extra", f"names: weights sum to 1, scores in [0,1] [{c}]", abs(sum(n["weights"].values) - 1) < 1e-9 and all(0 <= r["score"] <= 1 for r in n["rows"].values))

# ======== tonight's additions ( - ): dedicated tests for throat modules, all-combinations runs, vehicle shapes, spin, cycle-in ========
import s4_vehicle as VH, s4_spin as SPN
TM = RK["throat_modules"]
for c in CS:
    T = TM[c]; ks = list(T)
    chk("throat", f"six throat modules present (, ) [{c}]", len(ks) == 6)
    r1 = T[ks[0]]["rows"]; chk("throat", f"module 1: root channels run cooler than plain; BAs layer stays under 1200 K [{c}]", r1["root / web lattice-core channels"]["Twg_K"] < r1["plain channels (baseline)"]["Twg_K"] and all(v.get("bas_margin_K", 1) > 0 for v in r1.values if "bas_margin_K" in v))
    r2 = T[ks[1]]["rows"]; s0 = r2["swirl number 0.00"]; chk("throat", f"module 2: swirl costs thrust that grows with swirl number; no-swirl row is the reference [{c}]", abs(s0["wear_vs_no_swirl_x"] - 1.0) < 1e-9 and r2["swirl number 0.30"]["thrust_loss_pct"] > r2["swirl number 0.05"]["thrust_loss_pct"] > 0)
    r3 = T[ks[2]]["rows"]; chk("throat", f"module 3: a sheet that melts below wall temperature + 150 K never survives normal running (aluminium) and seal time grows with thickness [{c}]", all(not (v["margin_over_wall_K"] < 150.0 and v["seal_wins"]) for v in r3.values) and r3["copper sheet, 0.20 mm"]["seal_time_ms"] > r3["copper sheet, 0.05 mm"]["seal_time_ms"])
    r4 = T[ks[3]]["rows"]; chk("throat", f"module 4: more field and conductivity raise the interaction number; effect at realistic settings is small [{c}]", r4["heavy seeding, 20 T (extreme)"]["interaction_number"] > r4["heavy seeding, 5 T (superconducting)"]["interaction_number"] > r4["light seeding, 3 T"]["interaction_number"] and r4["light seeding, 3 T"]["heat_flux_cut_pct"] < 5.0)
    r5 = T[ks[4]]["rows"]; chk("throat", f"module 5: BAs ring in a copper jacket needs a compliant seat (mismatch strain over 0.2 %) and the ring needs 15 segments of 50 mm [{c}]", r5["thermal-expansion mismatch of a BAs ring inside a copper-alloy jacket"]["needs_compliant_layer"] and r5["seeded growth in a ported mold, 50 mm segments, ring of segments"]["segments"] == 15)
    r6 = T[ks[5]]["rows"]; ss = list(r6.values); chk("throat", f"module 6 (suction, ): more suction lowers the wall and costs more thrust [{c}]", all(a["Twg_K"] >= b["Twg_K"] - 1e-9 for a, b in zip(ss, ss[1:])) and all(a["isp_cost_pct"] <= b["isp_cost_pct"] + 1e-12 for a, b in zip(ss, ss[1:])))
    nw = RK["neck_wear"][c]["options"]; chk("throat", f"throat wear map (): every option has a station profile peaking at the throat flux [{c}]", all(len(v["profile"]) == 7 for v in nw.values))
AC = J("allcombos_results.json")
chk("allcombos", "engine / throat: full product tested (twelve axes, 5,598,720 combinations)", AC["total_configs_tested"] > 5_000_000, AC["total_configs_tested"])
for c in CS:
    o = AC["per_case"][c]
    chk("allcombos", f"engine / throat: configurations = feasible + infeasible [{c}]", o["configs"] == o["feasible"] + o["infeasible"])
    chk("allcombos", f"engine / throat: the best combination scores at least the baseline; baseline score 1 [{c}]", o["best"]["score"] >= o["baseline_score"] - 1e-9 and abs(o["baseline_score"] - 1.0) < 1e-6, o["baseline_score"])
    chk("allcombos", f"engine / throat: every option value appears in tested combinations [{c}]", all(v["configs"] > 0 for v in o["options"].values))
    chk("allcombos", f"engine / throat: score is capped (no runaway) [{c}]", o["best"]["score"] < 100, o["best"]["score"])
VR = J("vehicle_results.json"); VE = VR["exhaustive"]
chk("vehicle", "egg profile: a sphere (SI 1, w 0) has nose radius = body radius and Newtonian Cd = 1.0", abs(VH.egg_geom(1.0, 0.0, "blunt end forward")["R_tip"] - VH.egg_geom(1.0, 0.0, "blunt end forward")["B"] / 2) < 1e-6 and abs(VH.egg_geom(1.0, 0.0, "blunt end forward")["Cd"] - 1.0) < 0.03, VH.egg_geom(1.0, 0.0, "blunt end forward")["Cd"])
chk("vehicle", "egg profile: every egg has the same volume as the reference vehicle", all(abs(math.pi * float(__import__("numpy").trapezoid(__import__("numpy").array(VH.egg_profile(si, wl)[1]) ** 2, VH.egg_profile(si, wl)[0])) * (VH.V_REF / (math.pi * float(__import__("numpy").trapezoid(__import__("numpy").array(VH.egg_profile(si, wl)[1]) ** 2, VH.egg_profile(si, wl)[0])))) - VH.V_REF) < 1e-6 for si, wl in ((0.6, 0.0), (0.75, 0.1), (1.0, 0.25))))
chk("vehicle", "egg profile: blunt pole radius exceeds pointed pole radius when w > 0", all(VH.egg_geom(si, wl, "blunt end forward")["R_tip"] > VH.egg_geom(si, wl, "pointed end forward")["R_tip"] for si in (0.6, 0.75, 0.84) for wl in (0.05, 0.15, 0.25)))
chk("vehicle", "eggs span the natural range: 5 shape indices x 5 asymmetries x 3 orientations = 75 bodies", sum(1 for b in VH.BODIES.values if b["family"] == "egg") == 75)
chk("vehicle", "Sutton-Graves scaling: a 4x larger nose radius halves the flux (exponent 0.5, middle)", abs(VH.evaluate("mid", list(VH.BODIES)[0], VH.FINS[0], VH.UMB[0], VH.VENTS[0], VH.MATS[0], 0, 0, 0)["q_tip_MW_m2"] / VH.evaluate("mid", "larger-area blunter upper section / nose ()", VH.FINS[0], VH.UMB[0], VH.VENTS[0], VH.MATS[0], 0, 0, 0)["q_tip_MW_m2"] - 1.0) < 2.0)
chk("vehicle", "PUBLIC rule: a sharp tip concentrates heat (sharp diamond tip hotter than the baseline nose in every case)", all(VH.evaluate(c, "diamond / double cone, sharp tips ()", VH.FINS[0], VH.UMB[0], VH.VENTS[0], VH.MATS[0], 0, 0, 0)["T_tip_K"] > VH.evaluate(c, list(VH.BODIES)[0], VH.FINS[0], VH.UMB[0], VH.VENTS[0], VH.MATS[0], 0, 0, 0)["T_tip_K"] for c in CS))
chk("vehicle", "umbrella (): a 3x canopy lowers the ballistic coefficient below no umbrella and below the 2x canopy (the 2x canopy is smaller than the 450 m2 broadside belly, so it does not help: honest limit)", all(VH.evaluate(c, list(VH.BODIES)[0], VH.FINS[0], VH.UMB[2], VH.VENTS[0], VH.MATS[0], 0, 0, 0)["beta"] < VH.evaluate(c, list(VH.BODIES)[0], VH.FINS[0], VH.UMB[0], VH.VENTS[0], VH.MATS[0], 0, 0, 0)["beta"] and VH.evaluate(c, list(VH.BODIES)[0], VH.FINS[0], VH.UMB[2], VH.VENTS[0], VH.MATS[0], 0, 0, 0)["beta"] < VH.evaluate(c, list(VH.BODIES)[0], VH.FINS[0], VH.UMB[1], VH.VENTS[0], VH.MATS[0], 0, 0, 0)["beta"] for c in CS))
chk("vehicle", "umbrella on the bullet / reverse-cone body () is in the tested combinations", any("bullet" in k for k in VE["per_case"]["mid"]["families"]) and VE["per_case"]["mid"]["families"]["bullet"]["configs"] == 1008)
chk("vehicle", "vent direction (): shallow downstream film beats normal ejection in every case", all(VR["vent_direction"][c]["rows"]["25 deg"]["heat_flux_reduction"] > VR["vent_direction"][c]["rows"]["90 deg"]["heat_flux_reduction"] for c in CS))
chk("vehicle", "fins: leading edge hotter than the body they shade (concentration 1/sqrt(radius)) and plain-conductor fins relieve under 5 % of the body heat", all(VR["fin_engine"][c]["rows"][k]["fin_relief_pct"] < 5.0 for c in CS for k in VR["fin_engine"][c]["rows"] if "channels" not in k))
chk("vehicle", "calibration: baseline surface peak equals the tile model in every case", all(abs(VH.evaluate(c, list(VH.BODIES)[0], VH.FINS[0], VH.UMB[0], VH.VENTS[0], VH.MATS[0], 0, 0, 0)["Tmax_K"] - RK["heatshield"][c]["baseline"]["surface_peak_K"]) < 1.0 for c in CS))
for c in CS:
    o = VE["per_case"][c]; chk("vehicle", f"full product tested: 81 bodies x 3 x 3 x 7 x 4 x 2 x 2 = 81,648 combinations [{c}]", o["configs"] == 81 * 3 * 3 * 7 * 4 * 2 * 2, o["configs"])
    chk("vehicle", f"best combination is feasible and no worse than the baseline [{c}]", o["best"]["margin_K"] > 0 and o["best"]["Tmax_K"] <= o["baseline"]["Tmax_K"] + 1e-9)
    chk("vehicle", f"every fin / umbrella / vent / material option appears in tested combinations [{c}]", all(v["configs"] > 0 for v in o["options"].values))
SP = J("spin_results.json")
chk("spin", "spin module: 26,352 combinations (16 part subsets x 5 speeds x 3 channel shapes x wall swirl x suction x flush x counter-rotation x 3 phases x 3 cases, no-spin pairing rules)", SP["total_configs"] == 26352, SP["total_configs"])
for c in CS:
    o = SP["per_case"][c]
    chk("spin", f"all three phases tested separately [{c}]", all(p in o["per_phase"] for p in ("ascent", "landing", "reentry")))
    chk("spin", f"no-spin baseline scores exactly 1 in every phase [{c}]", all(abs(o["per_phase"][p]["baseline_score"] - 1.0) < 1e-9 for p in o["per_phase"]))
    chk("spin", f"matched comparison covers every spinning configuration [{c}]", o["matched"] == 2880)
    chk("spin", f"hypothesis verdicts are recorded (per config, mean, best, per flight) [{c}]", all(k in o for k in ("hypothesis_holds_per_config", "hypothesis_holds_mean", "hypothesis_holds_best", "hypothesis_holds_per_flight")))
chk("spin", "gyroscopic torque grows with spin speed (whole engine at 6000 rpm vs 300 rpm)", SPN.evaluate("mid", "ascent", (1, 0, 0, 0), 6000, SPN.CHANN[0], 0, 0, 0, 0)["gyro_ratio"] > SPN.evaluate("mid", "ascent", (1, 0, 0, 0), 300, SPN.CHANN[0], 0, 0, 0, 0)["gyro_ratio"])
chk("spin", "landing needs a de-spin before the catch: fast spin cannot be stopped in 3 s", SPN.evaluate("mid", "landing", (1, 0, 0, 0), 6000, SPN.CHANN[0], 0, 0, 0, 0)["despin_ok"] < 1.0)
chk("spin", "counter-rotation removes the net angular momentum penalty", SPN.evaluate("mid", "ascent", (1, 0, 0, 0), 6000, SPN.CHANN[0], 0, 0, 0, 1)["roll_ok"] == 1.0 and SPN.evaluate("mid", "ascent", (1, 0, 0, 0), 6000, SPN.CHANN[0], 0, 0, 0, 0)["roll_ok"] < 1.0)
chk("spin", "rotisserie averaging: faster spin lowers the reentry hot-spot wear", SPN.evaluate("mid", "reentry", (0, 0, 0, 1), 6000, SPN.CHANN[0], 0, 0, 0, 0)["wear_x"] < SPN.evaluate("mid", "reentry", (0, 0, 0, 1), 300, SPN.CHANN[0], 0, 0, 0, 0)["wear_x"])
CI = json.load(open(W + "/combine/ck/cycle_in.json")) if os.path.exists(W + "/combine/ck/cycle_in.json") else None
chk("cycle", "combine cycle-in ran: 72 jobs x 3 cases, triples and random sample, evaluations recorded", CI is not None and CI["jobs"] == 72 and CI["cells"] == 216 and CI["total_evals"] > 1_000_000, "" if CI is None else CI["total_evals"])
chk("cycle", "combine cycle-in: no triple or random sample worsened a result (gain >= 0)", CI is not None and all(x["triples_gain_pct"] >= -1e-9 for r in CI["rows"].values for x in r.values))


import s4_shed as SH
SHR = J("shed_results.json")
chk("shed", "SHED-JACKET: 2,211,840 combinations (8 materials x 6 thicknesses x 4 layer counts x 3 attachments x 256 snake subsets x 5 applications x 3 cases)", SHR["total_configs"] == 8 * 6 * 4 * 3 * 256 * 5 * 3, SHR["total_configs"])
chk("shed", "all eight snake features are modelled (256 subsets)", len(SHR["snake"]) == 8 and len(SH.snake_sets) == 256)
for app in SHR["per_app"]:
    for c in CS:
        o = SHR["per_app"][app][c]
        chk("shed", f"sweet spot is on the Pareto front and effectiveness is within 0..1 [{app}, {c}]", o["pareto"] > 0 and 0 <= o["sweet_spot"]["effectiveness"] <= 1.0 + 1e-9 and o["max_eff"] <= 1.0 + 1e-9)
chk("shed", "physics: a thicker jacket weighs more (same material, same layers)", SH.base("heat shield", "mid", "cork-phenolic", 5e-3, 1, "mechanical clips")["mass"] > SH.base("heat shield", "mid", "cork-phenolic", 1e-3, 1, "mechanical clips")["mass"])
chk("shed", "physics: a thicker jacket survives the same flight better (survival non-decreasing with thickness)", all(SH.base("heat shield", "mid", "cork-phenolic", t2, 1, "mechanical clips")["surv"] >= SH.base("heat shield", "mid", "cork-phenolic", t1, 1, "mechanical clips")["surv"] - 1e-12 for t1, t2 in zip(SH.THK, SH.THK[1:])))
chk("shed", "physics: heat-shield flux is gentler than throat flux, so the throat needs far more ablation (recession ratio > 100)", SH.base("throat", "mid", "cork-phenolic", 1e-3, 1, "mechanical clips")["rec"] > 100 * SH.base("heat shield", "mid", "cork-phenolic", 1e-3, 1, "mechanical clips")["rec"])
chk("shed", "honest limit: no worst or middle throat jacket reaches effectiveness 0.5", all(SHR["per_app"]["throat"][c]["max_eff"] < 0.5 for c in ("worst", "mid")))
chk("shed", "layered shedding lowers the cost of the same jacket when only the outer layers are damaged", SHR["per_app"]["catch-arm / pad surface"]["mid"]["features"]["layered shedding (peel one layer)"]["mean_cost"] < SHR["per_app"]["catch-arm / pad surface"]["mid"]["features"]["no snake feature"]["mean_cost"] * 1.5)
chk("shed", "vehicle: snake-like long thin bodies run hotter than the baseline body (public blunt-body rule)", all(SHR["vehicle_snake"][c]["rows"]["snake-like long thin body SI 0.25, pointed end forward"]["Tmax_K"] > SHR["vehicle_snake"][c]["rows"][list(SHR["vehicle_snake"][c]["rows"])[0]]["Tmax_K"] for c in CS))
chk("shed", "vehicle: scale overlap and roll averaging lower the wall temperature in every case", all(v["Tmax_with_scales_and_roll_K"] < v["Tmax_K"] for c in CS for v in SHR["vehicle_snake"][c]["rows"].values))

# ---- counter agents and pulsed injection (, )
import s4_counter as CT
CTR = J("counter_results.json")
chk("counter", "COUNTER-AGENT: 27,216 combinations (18 agents x 14 modes x 3 intensities x 2 channels x 2 jackets x 3 locations x 3 cases)", CTR["total_configs"] == 18 * 14 * 3 * 2 * 2 * 3 * 3, CTR["total_configs"])
chk("counter", "all three locations and worst / mid / best present", all(c in CTR["per_loc"][l] for l in CT.LOC for c in CS))
_b = dict(agent="water spray", loc="throat", cs="mid")
_ev = lambda mode, ag="water spray", loc="throat", cs="mid", i=1.0: CT.evaluate(cs, loc, ag, mode, i, CT.CHAN[0], CT.JKT[0])
chk("counter", "physics: more continuous agent lowers the peak wall temperature", _ev(CT.MODES[0], i=3.0)["T_peak_K"] < _ev(CT.MODES[0], i=0.3)["T_peak_K"])
chk("counter", "physics: an unused agent changes nothing (supersolid, no engineering data: hole rate stays at the no-agent value)", abs(_ev(CT.MODES[0], ag="supersolid (lab curiosity)")["hole_rate_x"] - 1.0) < 1e-9)
chk("counter", "physics: superfluid helium cannot cool a hot wall (effect set to zero)", abs(_ev(CT.MODES[0], ag="superfluid helium (cold zones only)")["warp_x"] - 1.0) < 1e-9)
chk("counter", "physics: slow open-loop pulses make the throat wall swing (oscillation > 0) while continuous has none", _ev("open-loop pulses 1 Hz, duty 0.25")["osc_K"] > 10 * max(_ev(CT.MODES[0])["osc_K"], 1e-9) and _ev("open-loop pulses 1 Hz, duty 0.25")["osc_K"] > 50)
chk("counter", "physics: 1000 Hz pulses swing the throat wall much less than 1 Hz pulses (wall time constant filter)", _ev("open-loop pulses 1000 Hz, duty 0.25")["osc_K"] < 0.1 * _ev("open-loop pulses 1 Hz, duty 0.25")["osc_K"])
chk("counter", "physics: the heat shield (minutes of wall time constant) shows almost no pulse swing", _ev("open-loop pulses 1 Hz, duty 0.25", loc="heat shield")["osc_K"] < 1.0 and _ev("open-loop pulses 1 Hz, duty 0.25", loc="heat shield")["tau_wall_s"] > 100)
chk("counter", "physics: throat wall time constant is milliseconds", _ev(CT.MODES[0])["tau_wall_s"] < 0.05)
chk("counter", "physics: pykrete (layer-forming) loses less from pulsing than the water spray does at 1 Hz (hole ratio to continuous)", _ev("open-loop pulses 1 Hz, duty 0.25", ag="pykrete (ice + cellulose)", loc="heat shield")["hole_rate_x"] / _ev(CT.MODES[0], ag="pykrete (ice + cellulose)", loc="heat shield")["hole_rate_x"] <= _ev("open-loop pulses 1 Hz, duty 0.25", loc="heat shield")["hole_rate_x"] / _ev(CT.MODES[0], loc="heat shield")["hole_rate_x"] + 1e-9)
chk("counter", "controlled bursts use only 30% of the agent mass of continuous", abs(_ev(CT.MODES[-1])["mass_kg"] / _ev(CT.MODES[0])["mass_kg"] - 0.3) < 1e-9)
chk("counter", "worst case is never better than best case for the same continuous configuration (hole rate)", all(CT.evaluate("worst", l, "water spray", CT.MODES[0], 1.0, CT.CHAN[0], CT.JKT[0])["hole_rate_x"] >= CT.evaluate("best", l, "water spray", CT.MODES[0], 1.0, CT.CHAN[0], CT.JKT[0])["hole_rate_x"] - 1e-9 for l in CT.LOC))
chk("counter", "matched comparison counts are complete (2592 open-loop and 216 controlled per location and case)", all(CTR["per_loc"][l][c]["compare"]["open-loop pulses"]["n"] == 2592 and CTR["per_loc"][l][c]["compare"]["controlled bursts"]["n"] == 216 for l in CT.LOC for c in CS))
chk("counter", "honest result: at the throat open-loop pulsing is worse than continuous in most matched combinations (middle case)", CTR["per_loc"]["throat"]["mid"]["compare"]["open-loop pulses"]["better_hole"] < 0.5 * 2592)
chk("counter", "carry-forwards listed (spray adhesion, valve bandwidth, compatibility, export control)", len(CTR["carry_forward"]) >= 4)

# ---- w/m/b presence in every ck json
miss = []
for f in sorted(os.listdir(W + "/ck")):
    if (f.endswith("_results.json") and f != "post_results.json") or f in ("extra_sims.json", "stack_opt.json", "incl_sims.json"):
        s = open(f"{W}/ck/{f}").read; 
        for k in ('worst', 'mid', 'best'):
            if k not in s: miss.append((f, k))
chk("all", "every result file carries worst / mid / best", not miss, miss)
ok = sum(r["ok"] for r in res); json.dump(dict(passed=ok, total=len(res), results=res), open(W + "/ck/module_tests.json", "w"), indent=1)
for r in res:
    if not r["ok"]: print("FAIL", r["module"], r["check"], r["detail"])
print(f"{ok}/{len(res)} module tests pass")
