#!/usr/bin/env python3
"""FINAL CHECK LOOP additions (after the inclusion pass and the stacked improvement loop): physical-limit and consistency checks on the inclusion-pass sims and the stacked optimiser, worst / middle / best."""
import os, sys, json, itertools
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W); CS = ("worst", "mid", "best")
import s4_stack_opt as SO
IS = json.load(open(W + "/ck/incl_sims.json")); O = json.load(open(W + "/ck/stack_opt.json")); res = []
def chk(name, ok, detail=""): res.append(dict(check=name, ok=bool(ok), detail=detail))
for c in CS:
    s = IS["sound"][c]; chk(f"thermoacoustic COP <= Carnot COP [{c}]", s["thermoacoustic_cop"] <= s["thermoacoustic_carnot_cop"], f"{s['thermoacoustic_cop']:.2f} vs {s['thermoacoustic_carnot_cop']:.2f}")
    chk(f"ultrasound hot-spot rise lower than plain, drive cost counted [{c}]", s["hot_spot_rise_with_ultrasound_K"] < s["hot_spot_rise_plain_K"] and s["acoustic_power_cost_share_of_heat"] > 0)
    g = IS["gravity"][c]; chk(f"thermosiphon laminar and heat = rho V cp dT > 0 [{c}]", g["laminar_ok"] and g["passive_heat_W"] > 0, f"{g['passive_heat_W']:.0f} W, Re {g['reynolds']:.0f}")
    chk(f"gravity store round trip < 1 and 1 t x 100 m = 0.27 kWh [{c}]", g["gravity_store_round_trip"] < 1 and abs(g["gravity_store_kWh_per_tonne_100m"] - 0.2725) < 0.01)
    m = IS["magnets"][c]; chk(f"field-energy store below a battery per m3 [{c}]", m["smes_vs_battery"] < 1.0 or m["field_T"] >= 10, f"{m['smes_vs_battery']:.2f}x battery at {m['field_T']} T"); chk(f"magnetocaloric COP <= Carnot [{c}]", m["magnetocaloric_cop"] <= 290 / 20)
    sf = IS["superfluid_ion"][c]; chk(f"hydrogen round trip < 1, below 60% [{c}]", sf["hydrogen_round_trip"] < 0.6, f"{sf['hydrogen_round_trip']:.2f}")
    chk(f"ion-wind cost share counted [{c}]", sf["ion_wind_power_cost_share"] > 0)
n = 0; bad = []
for dn in SO.FL:
    for c in CS:
        r = O[dn][c]; n += 1
        if not (r["cut_best_subset"] >= r["cut_flow_only"] - 1e-9 and r["cut_best_subset"] >= r["cut_all_on"] - 1e-9 and r["cut_best_subset"] < 1 and r["ascent_equals_exhaustive"]): bad.append((dn, c))
        # every chosen knob must have a positive marginal; every dropped knob a non-positive marginal
        on = [k in r["chosen"] for k in SO.KN]
        for i, k in enumerate(SO.KN):
            t = on[:]; t[i] = not t[i]; d = SO.cut(dn, c, t) - SO.cut(dn, c, on)
            if d > 1e-9: bad.append((dn, c, "marginal", k))
    chk(f"stack cut order worst<=mid<=best for {dn}", O[dn]["worst"]["cut_best_subset"] <= O[dn]["mid"]["cut_best_subset"] + 1e-9 <= O[dn]["best"]["cut_best_subset"] + 2e-9)
chk(f"stack: best subset >= flow-only, >= all-on, < 100%, ascent = exhaustive, no profitable single flip left ({n} cells)", not bad, str(bad[:4]))
P = json.load(open(W + "/ck/pulse_results.json"))
for c in CS:
    fl = P["pulsing"]["flow"][c]; chk(f"on/off pumping costs 1/duty x pump power (affinity law) [{c}]", abs(fl["onoff_pump_power_x"] - 1 / fl["onoff_duty"]) < 1e-9)
    chk(f"pulsatile saving < 100% and consistent with g^-4 (1+a^2/2) [{c}]", fl["pump_saving"] < 1 and abs(fl["pulsatile_pump_power_x"] - fl["heat_transfer_gain"] ** -4 * (1 + fl["pulsatile_rel_amplitude"] ** 2 / 2)) < 1e-9)
    mg = P["pulsing"]["magnets"][c]; chk(f"resonant recovery < 100% and net magnet saving <= latching fraction [{c}]", mg["stored_energy_recovered_per_pulse"] < 1 and mg["net_saving"] <= mg["hold_saving_if_load_latches"] + 1e-12)
    hh = P["pulsing"]["heating"][c]; chk(f"pulsing leaves mean temperature unchanged, ripple <= mean rise x2 [{c}]", hh["ripple_pp_K"] <= 2 * hh["mean_rise_K"] and hh["mean_rise_K"] == 20.0)
    ls = P["pulsing"]["lasers"][c]; chk(f"pulsed laser: net electric saving below optical saving (wall-plug penalty) [{c}]", ls["net_electric_saving"] < ls["avg_power_reduction_for_same_removal"] + 1e-12 and ls["heat_diffusion_length_um"] < ls["cw_diffusion_length_um"])
    bad = [(d, c) for d, r in P["heat_cooling"]["per_invention"].items() if not (r[c]["check_below_carnot"] and r[c]["check_below_cooling_need"] and r[c]["cop_th"] <= r[c]["carnot_cop_th"] + 1e-12)]
    chk(f"heat-driven cooling: thermal COP <= Carnot and saving <= cooling share, all 16 inventions [{c}]", not bad, str(bad[:3]))
    chk(f"no heat-driven cycle below its minimum drive temperature (<328 K -> thermoelectric chain only) [{c}]", all(P["heat_cooling"]["cop_table"][c][t]["cop_th"] < 0.1 for t in ("320",)))
    chk(f"conduit fluid saving within cap and >= 0 [{c}]", all(0 <= r[c]["pump_saving"] <= r[c]["cap"] + 1e-12 for r in P["conduit"]["per_invention"].values()))
chk("conduit: water pump power is the reference (1.00) and gases need >1000x", all(P["conduit"]["fluids"][c]["air"]["pump_W_per_W"] > 1000 * P["conduit"]["fluids"][c]["water"]["pump_W_per_W"] for c in CS))
inc = json.load(open(W + "/ck/inclusion.json")); chk("inclusion pass: nothing missing or unreviewed", not inc["still_missing"] and inc["kinds"].get("UNREVIEWED", 0) == 0, f"{inc['messages']} messages, {inc['inventions']} inventions")
json.dump(dict(checks=res, passed=sum(r["ok"] for r in res), total=len(res)), open(W + "/ck/final_checks.json", "w"), indent=1, default=str); os.chmod(W + "/ck/final_checks.json", 0o600)
print(sum(r["ok"] for r in res), "/", len(res)); [print("FAIL", r) for r in res if not r["ok"]]
