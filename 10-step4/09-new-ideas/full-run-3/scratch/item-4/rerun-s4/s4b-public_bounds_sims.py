#!/usr/bin/env python3
""" public-physics / public-data bounds and tests.

Computes ceilings and definitional bounds only. Does not invent ev numbers,
the pJ/bit, the recovery fractions, or headline moves. Over-unity forbidden.
PRIVATE. For project only. NOT A FILING.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

W = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
K_BOLTZMANN = 1.380649e-23  # J/K, CODATA
LN2 = math.log(2)
L_ICE_J_PER_KG = 333.55e3  # textbook ice latent heat of fusion, J/kg
L_ICE_KJ_PER_KG = 333.55

# Already-on-record mid model (STEP4B-FULL-WRITEUP-2026-11-20), not a the pinhole measurement.
ON_RECORD_MID_LINK_W = 35.0
ON_RECORD_MID_ASSUMED_PJ = 2.0
ON_RECORD_MID_PJ_TO_BEAT_2_8 = 0.965
PUBLIC_OCI_PJ = 5.0
PUBLIC_OCI_ROADMAP_PJ = 3.0


def carnot(th_c: float, tc_c: float) -> float:
    th = th_c + 273.15
    tc = tc_c + 273.15
    if th <= tc:
        return 0.0
    return 1.0 - (tc / th)


def landauer_j(temp_k: float) -> float:
    return K_BOLTZMANN * temp_k * LN2


def compound_eta(eta_stage: float, n: int) -> float:
    return eta_stage ** n


def db_transmission(db: float) -> float:
    return 10.0 ** (-db / 10.0)


def run_sims -> dict:
    tests = []

    # ----- #155 pinhole-laser watt-to-bit -----
    landauer_300 = landauer_j(300.0)
    landauer_300_pj = landauer_300 * 1e12
    # Definitional bits/s = P / E. Do not present this as a replacement of the on-record mid model.
    def bits_per_s(p_w: float, e_pj: float) -> float:
        return p_w / (e_pj * 1e-12)

    parametric_pJ = [5.0, 3.0, 2.0, 0.965, 0.5]
    watt_to_bit_table = []
    for e in parametric_pJ:
        bps = bits_per_s(ON_RECORD_MID_LINK_W, e)
        watt_to_bit_table.append({
            "link_power_W": ON_RECORD_MID_LINK_W,
            "energy_pJ_per_bit": e,
            "bits_per_s": bps,
            "Tbit_per_s": bps / 1e12,
            "note": "Definitional P/E only. Not a substitute for the on-record mid model, which has other factors (lanes, 64G, etc.).",
        })

    pin = {
        "item": "#155 / HPINLAS1 pinhole-laser watt-to-bit",
        "lever": "efficiency (energy per useful bit); not a supply lever",
        "computed_public_bounds": {
            "on_record_mid_model_STEP4B_FULL_WRITEUP_2026_11_20": {
                "link_power_budget_W": ON_RECORD_MID_LINK_W,
                "assumed_pJ_per_bit_64G": ON_RECORD_MID_ASSUMED_PJ,
                "pJ_per_bit_needed_to_beat_2_8_in_that_model": ON_RECORD_MID_PJ_TO_BEAT_2_8,
                "note": "Already-on-record mid table. Not a measured the pinhole figure.",
            },
            "public_baselines_named_in_that_writeup": {
                "Intel_OCI_approx_pJ_per_bit": PUBLIC_OCI_PJ,
                "Intel_OCI_roadmap_approx_pJ_per_bit": PUBLIC_OCI_ROADMAP_PJ,
            },
            "definitional_P_over_E_at_35_W": watt_to_bit_table,
            "Landauer_floor_300_K_J_per_bit": landauer_300,
            "Landauer_floor_300_K_pJ_per_bit": landauer_300_pj,
            "Landauer_note": "Physical lower bound for irreversible bit erasure at 300 K (kT ln2). It is many orders of magnitude below practical optical I/O and is not a realistic close of 2.8.",
            "efficiency_bound": "Any real link is always <100% wall-plug to useful bits, and its energy per bit is at or above the Landauer floor. Lowering pJ/bit raises bits per joule; it does not create energy.",
        },
        "still_needs_real_world_test": {
            "what": "the actual pinhole-laser energy per bit on the design, in pJ/bit (or J/bit), under the coding, launch, coupling, alignment, and detection.",
            "why_not_computable_here": "Public baselines and the on-record mid model are not measurements of the pinhole apertures, placement, or receivers.",
            "also_needed_to_judge_a_2_8_close": "A measured the pJ/bit plugged into the same on-record mid model (or a new measured end-to-end watt-to-bit test at a stated power budget).",
        },
        "moves_1_875_vs_2_8": False,
        "headline_move": False,
    }
    tests.append(("landauer_positive_and_tiny", landauer_300_pj > 0 and landauer_300_pj < 1e-6))
    tests.append(("beat_2.8_threshold_on_record_under_assumed_2pJ", ON_RECORD_MID_PJ_TO_BEAT_2_8 < ON_RECORD_MID_ASSUMED_PJ))

    # ----- #156 no-recycle savings -----
    # If a recycle/round-trip costs r times the useful one-way path energy, avoiding it
    # saves at most r/(1+r) of (useful+recycle) path energy, minus added mux/laser energy.
    recycle_table = []
    for r in (0.10, 0.25, 0.50, 1.00, 2.00):
        max_frac_before_mux = r / (1.0 + r)
        for mux_frac_of_useful in (0.0, 0.05, 0.10, 0.25):
            # E_useful=1, E_recycle=r, E_mux=mux_frac_of_useful, E_total_old=1+r
            # savings = r - mux, if positive; fraction of old total = (r-mux)/(1+r)
            savings_frac = max(0.0, (r - mux_frac_of_useful) / (1.0 + r))
            recycle_table.append({
                "recycle_path_energy_as_multiple_of_useful_one_way": r,
                "mux_or_added_hardware_energy_as_fraction_of_useful_one_way": mux_frac_of_useful,
                "max_savings_as_fraction_of_old_path_energy": round(savings_frac, 6),
                "max_savings_percent_of_old_path_energy": round(100.0 * savings_frac, 3),
                "ceiling_before_mux_r_over_1_plus_r": round(max_frac_before_mux, 6),
            })
    db_table = [{"insertion_loss_dB": d, "power_transmission": round(db_transmission(d), 6),
                 "power_lost_fraction": round(1.0 - db_transmission(d), 6)} for d in (1, 2, 3, 4, 6)]

    nore = {
        "item": "#156 / HFREQNR1 frequency-combo no-recycle savings",
        "lever": "efficiency / path (avoid round-trip overhead); not a supply lever",
        "computed_public_bounds": {
            "formula": "savings_joules <= max(0, E_avoided_recycle - E_added_mux_or_laser); savings cannot exceed the trip you would otherwise have paid, minus added hardware energy. Always <100%. Not new energy.",
            "parametric_table": recycle_table,
            "illustration": "If cycling back to the beginning costs as much as the useful one-way path (r=1), the ceiling is 50% of old path energy before mux cost. After a mux that itself costs 10% of the useful one-way energy, the ceiling is 45% of old path energy. These are ceilings, not the measurements.",
            "public_dB_insertion_loss_definition": {
                "note": "Definition of decibel insertion loss only, not a claim about the mux. A real WDM / add-drop mux has insertion loss; that energy is part of E_added.",
                "table": db_table,
            },
        },
        "still_needs_real_world_test": {
            "what": "Measured energy (and latency) of the recycle-to-the-beginning path in the architecture, plus the added energy of the frequency-combo / mux / laser hardware that avoids that path.",
            "why_not_computable_here": "The recycle fraction r and the mux cost in the system were not measured. Only the algebraic ceiling is computable.",
        },
        "moves_1_875_vs_2_8": False,
        "headline_move": False,
    }
    # self-tests: never exceed r/(1+r); never negative; r=1, mux=0 -> 0.5
    row_r1 = next(x for x in recycle_table if x["recycle_path_energy_as_multiple_of_useful_one_way"]==1.0 and x["mux_or_added_hardware_energy_as_fraction_of_useful_one_way"]==0.0)
    tests.append(("no_recycle_r1_mux0_is_50_percent", abs(row_r1["max_savings_as_fraction_of_old_path_energy"]-0.5)<1e-12))
    tests.append(("no_recycle_all_under_one", all(x["max_savings_as_fraction_of_old_path_energy"] < 1.0 for x in recycle_table)))
    tests.append(("no_recycle_never_exceeds_r_over_1plusr", all(
        x["max_savings_as_fraction_of_old_path_energy"] <= x["ceiling_before_mux_r_over_1_plus_r"] + 1e-12
        for x in recycle_table)))

    # ----- heat-reuse / sewer recovery -----
    tc_c = 25.0
    carnot_rows = []
    for th in (40, 50, 60, 70, 80, 90, 100, 120, 150):
        eta = carnot(th, tc_c)
        carnot_rows.append({
            "T_h_C": th,
            "T_c_C": tc_c,
            "Carnot_eta": round(eta, 6),
            "Carnot_percent": round(100.0 * eta, 2),
            "note": "Hard ceiling for a heat engine between these temperatures. A real Rankine / ORC / bottoming cycle sits below this. Recovery work <= Q_waste * eta_cycle < Q_waste.",
        })
    carnot_100_25 = carnot(100.0, 25.0)
    melt = {
        "latent_heat_ice_kJ_per_kg_textbook": L_ICE_KJ_PER_KG,
        "note": "Melting pykrete / ice uses waste heat as latent heat. That heat is not also available as work. A pykrete-specific latent heat (ice plus sawdust) is the same order; the exact mix value needs measurement if used as a figure.",
        "example": "To melt 1 kg of ice at 0 C requires about 333.55 kJ of heat. That is a use of waste heat to make water/fluid, not a conversion of 333.55 kJ into work.",
    }
    heat = {
        "item": "Heat-reuse / sewer recovery fraction (#2 / #22 / #26 / #119 / #150 / #154)",
        "lever": "efficiency / waste-heat recovery (bottoming) and heat-removal path; not a supply lever",
        "computed_public_bounds": {
            "Carnot_table_vs_25C_sink": carnot_rows,
            "on_record_100C_vs_25C_Carnot": {
                "eta": round(carnot_100_25, 6),
                "percent": round(100.0 * carnot_100_25, 2),
                "formula": "1 - 298.15/373.15",
            },
            "real_cycle_note": "A real Rankine or ORC is below the Carnot ceiling (second-law efficiency typically well under 1). No invented the recovery fraction is assigned. Dirt/mud is a thermal-mass buffer, not itself a steam source (already on record, ).",
            "first_law": "recovered_work <= Q_waste * eta_cycle < Q_waste. Recapture cannot exceed unused return minus conversion and storage losses (). Over-unity forbidden.",
            "pykrete_or_ice_melt": melt,
        },
        "still_needs_real_world_test": {
            "what": "Measured waste-heat power (watts or Q) leaving the sewer / #154 housings, the actual source and sink temperatures, and the measured cycle efficiency (work or useful reused heat out / heat in) of the recovery path. If pykrete melt is used as the reuse, measure mass melted and the mix's latent heat; do not also count that heat as work.",
            "why_not_computable_here": "Carnot is a temperature-pair ceiling only. The geometry, flow, and temperatures were not measured.",
        },
        "moves_1_875_vs_2_8": False,
        "headline_move": False,
    }
    tests.append(("carnot_100_25_about_20_1_percent", abs(carnot_100_25 - (1 - 298.15/373.15)) < 1e-12))
    tests.append(("all_carnot_under_one_and_positive", all(0 < r["Carnot_eta"] < 1 for r in carnot_rows)))
    tests.append(("hotter_is_higher_carnot", all(carnot_rows[i]["Carnot_eta"] < carnot_rows[i+1]["Carnot_eta"] for i in range(len(carnot_rows)-1))))

    # ----- #33 clock / throttle brain -----
    gear_rows = []
    for eta in (0.95, 0.98, 0.99):
        for n in (1, 2, 3, 4, 6):
            tot = compound_eta(eta, n)
            gear_rows.append({
                "public_eta_per_stage": eta,
                "stages": n,
                "eta_total": round(tot, 6),
                "loss_fraction": round(1.0 - tot, 6),
            })
    # Parametric clock-energy share: if clock is fraction c of dynamic power and redesign
    # cuts clock energy by factor f (0=no cut, 1=clock energy eliminated), dynamic savings = c*f < 1.
    clock_save_rows = []
    for c in (0.10, 0.20, 0.30, 0.40):
        for f in (0.20, 0.50, 0.80):
            clock_save_rows.append({
                "clock_share_of_dynamic_power": c,
                "fractional_cut_in_clock_energy": f,
                "max_fraction_of_dynamic_power_saved": round(c * f, 6),
                "note": "Parametric public arithmetic only, not a measured the clock-tree share or cut.",
            })
    clock = {
        "item": "#33 / HCLOCK1 redesigned internal clock + throttle-energy brain",
        "lever": "efficiency / utilization / timing / space; not a supply lever",
        "computed_public_bounds": {
            "compound_gear_efficiency_public_examples": {
                "formula": "eta_total = eta_stage ** n_stages; always < 1 if eta_stage < 1",
                "note": "Handbook-order per-stage values (0.95 / 0.98 / 0.99) are public illustrations for well-lubricated involute gears, not a measured the sun/radiating/open-centre mesh. Fewer stages (the sun + radiating layout vs a long grandfather train) is a real direction for lower compound loss.",
                "table": gear_rows,
            },
            "mechanical_escapement_note": "A public Swiss-lever / mechanical-escapement timing reference wastes a large share of input energy in impulse and friction (always far below 100%). Replacing it as the internal timing reference with a lower-loss method is a real efficiency direction. the pJ/tick stays unmeasured.",
            "parametric_clock_energy_savings": {
                "formula": "dynamic_power_saved_fraction <= (clock_share_of_dynamic) * (fractional_cut_in_clock_energy); always < 100% of dynamic, and even smaller as a share of total energy once leakage and controller overhead are counted.",
                "table": clock_save_rows,
                "note": "Public clock-distribution share is design-dependent. These rows are ceilings for assumed shares and cuts, not the results.",
            },
            "perfect_use_bound": "useful_energy / input_energy is always < 100% after friction, conversion, residual clock/controller energy, leakage, and alignment losses. The throttle brain / Syldrun can raise utilization toward the hardware ceiling; they cannot exceed that ceiling or the adopted doors. Controller energy is a cost.",
            "space": "Open centre, sun/radiating gears, overlapping keys, and co-locating the brain in the open centre are a real compactness direction vs a long linear train plus a separate controller. A percent or m³ cannot be computed without a measured layout and stays a real-world measurement.",
            "recapture": "Leftover mechanical / timing energy recovered <= unused return minus conversion and storage losses ().",
        },
        "still_needs_real_world_test": {
            "what": [
                "Measured mesh / bearing efficiency of the sun + radiating + overlapping-key train (eta_stage and stage count, or end-to-end mechanical eta).",
                "Measured internal-clock energy per tick or per bit (pJ/tick or pJ/bit) of the optical / pinhole timing reference, including Syldrun / throttle-brain controller energy.",
                "Measured space (volume or footprint) of the integrated open-centre clock-plus-brain package vs the prior separate layout.",
                "Measured utilization or recapture after losses (useful work or reused energy out / energy in) under the throttle brain.",
            ],
            "why_not_computable_here": "Public compound-gear and parametric clock-share arithmetic need the measured eta, pJ/tick, layout, and utilization to become a the result.",
        },
        "moves_1_875_vs_2_8": False,
        "headline_move": False,
    }
    tests.append(("gear_all_under_one", all(r["eta_total"] < 1.0 for r in gear_rows)))
    tests.append(("gear_0.98_cubed", abs(compound_eta(0.98, 3) - 0.98**3) < 1e-15))
    tests.append(("clock_save_all_under_share", all(r["max_fraction_of_dynamic_power_saved"] < r["clock_share_of_dynamic_power"] + 1e-15 or r["fractional_cut_in_clock_energy"]==1 for r in clock_save_rows)))
    tests.append(("clock_save_all_under_one", all(r["max_fraction_of_dynamic_power_saved"] < 1.0 for r in clock_save_rows)))

    # ev honesty probe (must not move mid-edge 1.609)
    ev_probe = {}
    try:
        sys.path.insert(0, str(W))
        import s4b_bwlevers as bw
        import s4b_his_physics as hp
        base = bw.ev("mid", 128, 8, "edge x4", 14, frozenset)
        ev_probe["base_mid_edge_x4_ach"] = base["ach"]
        ev_probe["base_mid_edge_x4_eff"] = base["eff"]
        ok_ev = base["ach"] == 1.609 and base["eff"] == 1.609
        for k in ("HCLOCK1", "HPINLAS1", "HFREQNR1"):
            r = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({k}))
            good = r["ach"] == base["ach"] and r["eff"] == base["eff"] and r["needs_sim"] is True
            ev_probe[k] = {"ach": r["ach"], "eff": r["eff"], "needs_sim": r["needs_sim"], "headline_unchanged": good}
            ok_ev = ok_ev and good
        remain = tuple(hp.still_needs_sim(bw.the))
        allr = bw.ev("mid", 128, 8, "edge x4", 14, frozenset(remain))
        all_ok = allr["ach"] == base["ach"] and allr["eff"] == base["eff"]
        ev_probe["all_still_needs_sim_together_unchanged"] = all_ok
        ev_probe["still_needs_sim_count"] = len(remain)
        ev_probe["his_knobs"] = len(bw.the)
        ev_probe["HCLOCK1_in_still_needs_sim"] = "HCLOCK1" in remain
        tests.append(("ev_mid_edge_still_1.609", ok_ev and all_ok))
    except Exception as exc:
        ev_probe["error"] = str(exc)
        tests.append(("ev_mid_edge_still_1.609", False))

    failed = [name for name, ok in tests if not ok]
    doc = {
        "title": " public-physics sims and tests for outstanding needs_sim items",
        "timestamp_pt": ", America/Los_Angeles",
        "credit": "Novel combos 100% the project; review is not a co-inventor. Public textbook numbers are public.",
        "request_verbatim": "So do all Sims and tests please",
        "no_invented_ev": True,
        "no_over_unity": True,
        "headlines_moved": False,
        "adopted_headlines_unchanged": {
            "energy_door": "1.875 vs 2.8",
            "path_cap": "1.167",
            "store_feed": "1.198 (generous 1.258)",
            "CARD1_mid": "4.888 vs 5.0",
            "CARD1_best": "18.476 vs 21.238",
        },
        "items": [pin, nore, heat, clock],
        "ev_probe": ev_probe,
        "self_tests": {name: ok for name, ok in tests},
        "self_tests_passed": len(failed) == 0,
        "self_tests_failed": failed,
        "overall_verdict": "Public bounds and ceilings were computed for all four outstanding items. None is a measured the close. None moves 1.875 vs 2.8, the path cap, or store-feed. Remaining the-specific amounts need the real-world measurements named under each item.",
        "not_a_filing": True,
    }
    return doc


def main -> int:
    doc = run_sims
    jp = W / "STEP4--PUBLIC-BOUNDS-SIMS-AND-TESTS.json"
    jp.write_text(json.dumps(doc, indent=2) + "\n")
    jp.chmod(0o600)

    # markdown report
    lines = []
    a = lines.append
    a("#  public-physics sims and tests")
    a("")
    a("**Run:** , America/Los_Angeles")
    a("**Request (verbatim):** \"So do all Sims and tests please\"")
    a("**Credit:** Novel combos 100% the project; review is not a co-inventor. Public textbook numbers are public.")
    a("**Honesty:** no invented ev; no over-unity; headlines unchanged; public bounds/ceilings only. the-specific hardware numbers are named as real-world tests, not invented.")
    a(f"**Self-tests:** {'PASS' if doc['self_tests_passed'] else 'FAIL'} ({sum(1 for v in doc['self_tests'].values if v)}/{len(doc['self_tests'])}).")
    a("")
    a("ev mid-edge remains 1.609 / 1.609. HCLOCK1, HPINLAS1, and HFREQNR1 are needs_sim only and do not bump ev.")
    a("")
    for item in doc["items"]:
        a(f"## {item['item']}")
        a("")
        a(f"**Lever:** {item['lever']}")
        a("")
        a("**Computed public bound / ceiling:**")
        a("")
        if "on_record_mid_model_STEP4B_FULL_WRITEUP_2026_11_20" in item.get("computed_public_bounds", {}):
            m = item["computed_public_bounds"]["on_record_mid_model_STEP4B_FULL_WRITEUP_2026_11_20"]
            a(f"- On-record mid model (20 Nov 2026 writeup, not a the pinhole measurement): {m['link_power_budget_W']} W budget, assumed {m['assumed_pJ_per_bit_64G']} pJ/bit (64G); **{m['pJ_per_bit_needed_to_beat_2_8_in_that_model']} pJ/bit** would be needed in *that* model to beat 2.8.")
            b = item["computed_public_bounds"]["public_baselines_named_in_that_writeup"]
            a(f"- Public baselines named there: Intel OCI ~{b['Intel_OCI_approx_pJ_per_bit']} pJ/bit, roadmap ~{b['Intel_OCI_roadmap_approx_pJ_per_bit']} pJ/bit.")
            la = item["computed_public_bounds"]
            a(f"- Landauer floor at 300 K: about {la['Landauer_floor_300_K_pJ_per_bit']:.3e} pJ/bit (kT ln2). This is a physical floor, not a practical close of 2.8.")
            a(f"- {la['efficiency_bound']}")
        if "formula" in item.get("computed_public_bounds", {}) and "parametric_table" in item.get("computed_public_bounds", {}):
            a(f"- {item['computed_public_bounds']['formula']}")
            a(f"- {item['computed_public_bounds']['illustration']}")
            a("- Selected ceilings (public arithmetic, not the):")
            a("")
            a("| Recycle path as multiple of useful one-way | Mux cost as fraction of useful one-way | Max savings as % of old path energy |")
            a("|---:|---:|---:|")
            for row in item["computed_public_bounds"]["parametric_table"]:
                if row["mux_or_added_hardware_energy_as_fraction_of_useful_one_way"] in (0.0, 0.10) and row["recycle_path_energy_as_multiple_of_useful_one_way"] in (0.25, 0.50, 1.00, 2.00):
                    a(f"| {row['recycle_path_energy_as_multiple_of_useful_one_way']:.2f} | {row['mux_or_added_hardware_energy_as_fraction_of_useful_one_way']:.2f} | {row['max_savings_percent_of_old_path_energy']:.1f}% |")
            a("")
        if "Carnot_table_vs_25C_sink" in item.get("computed_public_bounds", {}):
            rec = item["computed_public_bounds"]["on_record_100C_vs_25C_Carnot"]
            a(f"- Carnot ceiling 100 °C vs 25 °C: **{rec['percent']}%** (formula {rec['formula']}). Already on record; recomputed and confirmed.")
            a("- Carnot ceilings vs a 25 °C sink (hard upper bound; a real cycle is lower):")
            a("")
            a("| Source T (°C) | Carnot ceiling |")
            a("|---:|---:|")
            for row in item["computed_public_bounds"]["Carnot_table_vs_25C_sink"]:
                a(f"| {row['T_h_C']} | {row['Carnot_percent']}% |")
            a("")
            a(f"- {item['computed_public_bounds']['real_cycle_note']}")
            a(f"- {item['computed_public_bounds']['first_law']}")
            a(f"- Pykrete / ice melt: textbook ice latent heat **{item['computed_public_bounds']['pykrete_or_ice_melt']['latent_heat_ice_kJ_per_kg_textbook']} kJ/kg**. {item['computed_public_bounds']['pykrete_or_ice_melt']['note']}")
        if "compound_gear_efficiency_public_examples" in item.get("computed_public_bounds", {}):
            g = item["computed_public_bounds"]["compound_gear_efficiency_public_examples"]
            a(f"- {g['formula']}. {g['note']}")
            a("- Selected compound totals (public illustrations, not the):")
            a("")
            a("| η per stage | Stages | η total | Loss fraction |")
            a("|---:|---:|---:|---:|")
            for row in g["table"]:
                if row["stages"] in (1, 2, 3, 6) and row["public_eta_per_stage"] in (0.98, 0.99):
                    a(f"| {row['public_eta_per_stage']:.2f} | {row['stages']} | {row['eta_total']:.4f} | {row['loss_fraction']:.4f} |")
            a("")
            a(f"- {item['computed_public_bounds']['mechanical_escapement_note']}")
            cs = item["computed_public_bounds"]["parametric_clock_energy_savings"]
            a(f"- {cs['formula']} {cs['note']}")
            a(f"- {item['computed_public_bounds']['perfect_use_bound']}")
            a(f"- Space: {item['computed_public_bounds']['space']}")
            a(f"- Recapture: {item['computed_public_bounds']['recapture']}")
        a("")
        a("**Still needs a real-world test:**")
        a("")
        need = item["still_needs_real_world_test"]
        if isinstance(need.get("what"), list):
            for w in need["what"]:
                a(f"- {w}")
            a(f"- Why not computed here: {need['why_not_computable_here']}")
        else:
            a(f"- {need['what']}")
            a(f"- Why not computed here: {need['why_not_computable_here']}")
        a("")
        a(f"**Moves 1.875 vs 2.8?** No. Headlines unchanged.")
        a("")
    a("## Overall")
    a("")
    a(doc["overall_verdict"])
    a("")
    a("Nothing filed.")
    md = W / "STEP4--PUBLIC-BOUNDS-SIMS-AND-TESTS.md"
    md.write_text("\n".join(lines) + "\n")
    md.chmod(0o600)
    print(json.dumps({
        "self_tests_passed": doc["self_tests_passed"],
        "self_tests_failed": doc["self_tests_failed"],
        "ev": doc["ev_probe"],
        "wrote": [str(jp), str(md)],
    }, indent=2))
    return 0 if doc["self_tests_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main)
