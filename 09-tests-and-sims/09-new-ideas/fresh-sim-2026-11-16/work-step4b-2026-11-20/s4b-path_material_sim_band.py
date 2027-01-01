#!/usr/bin/env python3
""" best-estimate SIM BAND for the long / tightest path (leftover 1.167).

This is a predicted RANGE, clearly labeled needs_measurement.
It uses textbook physics and public handbook-order material / cryocooler data only.
It does NOT invent an official ev.
It does NOT move leftover path cap 1.167, store-feed 1.198 / 1.258, or energy door 1.875 vs 2.8.
A sim band cannot CLOSE a card; it can only estimate.

Reserved / "new" materials of the are not given open numeric recipes and are not
assigned invented ev numbers. Their band is qualitative + needs_measurement.

On-record rule already logged ( loss-map): T = C·u·(1−r) is not used here
to mint a new leftover figure, because u and the ohmic share of residual r on
the 1.167 leftover are not measured on-record numbers.
"""
from __future__ import annotations

import json
from pathlib import Path

# ---- already-scored leftovers (not invented this run) ----
PATH_CAP = 1.167
STORE_FEED = 1.198
STORE_FEED_GENEROUS = 1.258
ENERGY_DOOR = 1.875
ENERGY_DOOR_PASS = 2.8
CARD1_WORST_PASS = 1.198  # same number as store-feed bar; overall tough-case is path-capped at 1.167
CARD1_WORST_RESULT = 1.167
CARD1_GAP_WORST = round(CARD1_WORST_PASS - CARD1_WORST_RESULT, 3)  # 0.031; arithmetic only, not a predicted close

# ---- public textbook / handbook values (not the ev) ----
# Resistivity at 20 °C, standard handbook order (CRC / IACS-class).
RHO_CU_20C_OHM_M = 1.68e-8
RHO_AL_20C_OHM_M = 2.65e-8
RHO_SC_DC_OHM_M = 0.0  # ideal DC superconductor; joints, AC, and leak still remain

# Cryocooler specific power: room-temperature watts per watt of heat lifted at the cold stage.
# Public order-of-magnitude bands (mechanical cryocoolers), not measured on the hardware.
SP_77K_W_PER_W = {"low": 8.0, "high": 20.0, "note": "HTS / LN2-class mechanical cryocooler, public order of magnitude"}
SP_4K_W_PER_W = {"low": 250.0, "high": 1000.0, "note": "LTS / 4 K-class mechanical cryocooler, public order of magnitude"}

# Residual cold-stage heat load from joints + AC + leak, as a FRACTION of the
# original copper I2R on the replaced segment. Not measured on the path.
# Public qualitative order: well-built HTS DC bus, short joints, high current: small residual;
# many joints, AC, modest current, or poor thermal isolation: residual can be large.
RESIDUAL_FRACTION_OF_CU_I2R = {
    "hts_dc_best": (0.02, 0.10),
    "hts_mixed_mid": (0.10, 0.30),
    "ac_or_leaky_or_lts_burden": (0.30, 1.00),
}


def net_room_temp_fraction(residual_frac: float, specific_power: float) -> float:
    """Room-temp power still paid, as a fraction of the original copper I2R.

    Original copper pays ~1.0 * P_cu at room temp (plus ordinary cooling of that heat).
    SC segment pays: residual_frac * P_cu at the cold stage, times specific_power
    to lift that heat, plus the residual itself if it is also dissipated somewhere.
    Conservative net: specific_power * residual_frac.
    (The residual I2R is included in the heat that the cryocooler must lift.)
    Values > 1 mean net worse than leaving the copper I2R in place.
    """
    return specific_power * residual_frac


def band_for(sp: dict, residual_range: tuple[float, float]) -> dict:
    r0, r1 = residual_range
    cands = [
        net_room_temp_fraction(r0, sp["low"]),
        net_room_temp_fraction(r0, sp["high"]),
        net_room_temp_fraction(r1, sp["low"]),
        net_room_temp_fraction(r1, sp["high"]),
    ]
    return {
        "residual_fraction_of_original_Cu_I2R": {"low": r0, "high": r1},
        "cryocooler_specific_power_W_per_W": {"low": sp["low"], "high": sp["high"], "note": sp["note"]},
        "net_room_temp_power_as_fraction_of_original_Cu_I2R": {
            "low": round(min(cands), 3),
            "high": round(max(cands), 3),
            "meaning": (
                "Below 1: net savings vs copper I2R on that segment, before counting capital cost. "
                "Above 1: cryo + residual can cost more room-temp power than the copper I2R they replace. "
                "This is a SEGMENT band, not a new leftover 1.xxx."
            ),
        },
    }


hts_best = band_for(SP_77K_W_PER_W, RESIDUAL_FRACTION_OF_CU_I2R["hts_dc_best"])
hts_mid = band_for(SP_77K_W_PER_W, RESIDUAL_FRACTION_OF_CU_I2R["hts_mixed_mid"])
lts_burden = band_for(SP_4K_W_PER_W, RESIDUAL_FRACTION_OF_CU_I2R["ac_or_leaky_or_lts_burden"])
# also LTS with small residual still has huge SP
lts_even_if_small_residual = band_for(SP_4K_W_PER_W, RESIDUAL_FRACTION_OF_CU_I2R["hts_dc_best"])

result = {
    "as_of": ", America/Los_Angeles",
    "word_tag": "",
    "what_this_is": (
        "Best-estimate SIM BAND (predicted range) for putting superconductors at math-correct tight spots "
        "on the long / tightest path, with low-cost conductors elsewhere, plus a qualitative reserved-material "
        "and reserved-superconductor-invent note. Textbook physics + public handbook-order data only. "
        "needs_measurement. Not an official ev. Not a measured close. A sim band cannot close a card."
    ),
    "inventorship": "100% the project. review is not a co-inventor.",
    "on_record_leftovers_unchanged": {
        "path_cap": PATH_CAP,
        "store_feed": STORE_FEED,
        "store_feed_generous": STORE_FEED_GENEROUS,
        "energy_door": f"{ENERGY_DOOR} vs {ENERGY_DOOR_PASS}",
        "moved": False,
    },
    "card1_worst_arithmetic_gap_only": {
        "result": CARD1_WORST_RESULT,
        "pass_bar": CARD1_WORST_PASS,
        "gap": CARD1_GAP_WORST,
        "note": (
            "1.198 − 1.167 = 0.031 is on-record arithmetic, not a predicted close. "
            "This script does not claim the leftover will move across that gap."
        ),
    },
    "assumptions": {
        "math_correct_spots": (
            "On-record tightness map: path cap 1.167 is the tightest leftover on the overall tough-case result; "
            "store-feed 1.198 is second. Superconductors aimed at raising the overall result belong first at the "
            "path (the long / tightest path node), not door-only. Door-only SC can still be a cost/cooling choice "
            "for a high-current door segment; it cannot lift the overall result above 1.167 by itself."
        ),
        "low_cost_conductors_elsewhere": (
            "Public copper (ρ ≈ 1.68e-8 Ω·m at 20 °C) or aluminum (ρ ≈ 2.65e-8 Ω·m at 20 °C) on non-tight spots, "
            "so cryo is not paid where avoided I2R would not justify it. Aluminum is cheaper and more resistive than copper."
        ),
        "ideal_SC_DC_resistance_is_zero": "Textbook. Joints, AC loss, heat leak, and quench protection still count.",
        "net_help_rule": "Net help cannot exceed avoided loss minus the element's own cost (including cryo, joints, AC, quench).",
        "not_used_to_mint_leftover": (
            "T = C·u·(1−r) is not used to mint a new 1.xxx leftover, because u and the ohmic share of r "
            "on the 1.167 leftover are not measured on-record numbers (same rule as the  loss-map)."
        ),
        "residual_and_cryo_are_order_of_magnitude_public_bands": (
            "Residual joint/AC/leak fractions and cryocooler W/W are public order-of-magnitude bands, "
            "not measurements of the hardware. They set a RANGE, not a point score."
        ),
        "reserved_materials_not_numerically_opened": (
            "The reserved / new cheaper-better conductors and any reserved superconductor invent are not "
            "given open recipes or invented ev numbers."
        ),
        "each_pass_under_100": True,
        "no_over_unity": True,
    },
    "public_material_constants_used": {
        "rho_Cu_20C_ohm_m": RHO_CU_20C_OHM_M,
        "rho_Al_20C_ohm_m": RHO_AL_20C_OHM_M,
        "rho_ideal_SC_DC_ohm_m": RHO_SC_DC_OHM_M,
        "Al_vs_Cu_resistivity_ratio": round(RHO_AL_20C_OHM_M / RHO_CU_20C_OHM_M, 3),
    },
    "sim_band_segment_only": {
        "label": "needs_measurement",
        "scope": (
            "Fraction of the ORIGINAL COPPER I2R on the replaced long-path segment that is still paid "
            "as room-temperature power after SC-at-tight-spots + cryo. This is NOT a new path-cap leftover."
        ),
        "A_public_HTS_class_77K_at_tight_path_spots_low_cost_conductors_elsewhere": {
            "best_DC_short_joints": hts_best,
            "mixed_or_moderate_residual": hts_mid,
            "reading": (
                "Best HTS-class DC case: net room-temp fraction can fall well below 1 (segment I2R savings possible). "
                "Mixed residual: the band straddles 1 — net can still help or can be a wash. "
                "This does not close 1.167."
            ),
        },
        "B_public_LTS_class_4K_at_tight_path_spots": {
            "even_if_residual_is_small": lts_even_if_small_residual,
            "if_residual_is_large": lts_burden,
            "reading": (
                "4 K specific power is so large that even a small residual heat load often costs more room-temp "
                "power than the copper I2R it replaces (net fraction >> 1), unless the avoided I2R was itself huge "
                "and the residual truly tiny. Not a default win on an unmeasured path. Does not close 1.167."
            ),
        },
        "C_reserved_cheaper_better_and_reserved_SC_invent": {
            "open_numeric_band": None,
            "why": (
                "The reserved materials and a superconductor invent 'with my stuff' are not opened here. "
                "No recipe, no invented ev. Qualitatively: a reserved conductor that is cheaper than copper "
                "or a reserved SC that works at a higher temperature (less cryo) could improve the net versus "
                "public Cu/HTS/LTS IF those properties are later measured. That cannot be assumed. needs_measurement."
            ),
        },
        "low_cost_conductors_elsewhere_alone": {
            "Al_vs_Cu": (
                f"Public Al is about {round(RHO_AL_20C_OHM_M / RHO_CU_20C_OHM_M, 2)}× the resistivity of public Cu, "
                "so it is a cost choice, not a path-loss improvement versus copper. It does not close 1.167."
            )
        },
    },
    "why_this_does_not_remap_1_167": (
        "The official leftover 1.167 is a path-cap ceiling on the tough-case result. It is not known, on the record, "
        "what fraction of the residual holding that ceiling is this long-path ohmic term, versus utilization, hops, "
        "interfaces, or other loss. Without that measured share, a segment I2R band cannot be honestly turned into "
        "a new leftover figure such as 1.18 or 1.20. Even a large segment saving leaves 1.167 officially unmoved "
        "until a real measured close. This band cannot close CARD1."
    ),
    "larger_store_capacity_honesty": {
        "question": "?",
        "answer": (
            "A larger store adds storage / buffer — it can hold more of what was already supplied — but it does not, "
            "by itself, add throughput or invent store-feed capacity. The path and the feed still bound how much can "
            "be delivered. Always pass-through, <= 100%. The already-logged ETA_RT floor is not raised. "
            "A larger store does not close store-feed 1.198 / generous 1.258, and it does not close path cap 1.167."
        ),
    },
    "official_figures_moved": False,
    "closes_card1": False,
    "honesty": "needs_measurement. No invented ev. No over-unity. Each pass under 100%. Headlines unchanged. Not a filing.",
}

W = Path(__file__).resolve.parent
out_json = W / "STEP4--PATH-MATERIAL-SIM-BAND.json"
out_json.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({
    "ok": True,
    "wrote": str(out_json),
    "hts_best_net_frac": hts_best["net_room_temp_power_as_fraction_of_original_Cu_I2R"],
    "hts_mid_net_frac": hts_mid["net_room_temp_power_as_fraction_of_original_Cu_I2R"],
    "lts_small_residual_net_frac": lts_even_if_small_residual["net_room_temp_power_as_fraction_of_original_Cu_I2R"],
    "lts_large_residual_net_frac": lts_burden["net_room_temp_power_as_fraction_of_original_Cu_I2R"],
    "figures_moved": False,
    "closes_card1": False,
}, indent=2))
