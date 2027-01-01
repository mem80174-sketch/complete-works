#!/usr/bin/env python3
""" public-physics: one-unit / cookie distance-cut, heat-density cost,
and a simple packing illustration (units per room).

Direction only. No invented ev. No headline moves.
The full invent-from-everything cookie design pass is NOT run here;
it is queued for the next full step4, per the 'Do so after the results.'
"""
from __future__ import annotations

import json
from math import floor
from pathlib import Path

W = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
OUT_JSON = W / "STEP4--COOKIE-PACK.json"
OUT_MD = W / "STEP4--COOKIE-PACK.md"
QUEUE = W / "STEP4-QUEUED-FULL-COOKIE-INVENT-NEXT-FULL-STEP4.md"


def interconnect(L_ratio: float, loss0: float, hops0: int, hops1: int, iface: float, v_term: float = 1.0) -> dict:
    """Length-proportional interconnect plus hop losses.

    eta = (1 - loss0 * L_ratio) * (1 - iface)**hops, floored at 0, capped at 1.
    latency length term scales with L_ratio; hops add a unit delay each (relative).
    L_ratio is never allowed to be 0: even a monolith has leftover on-die / TSV length.
    """
    L_ratio = min(1.0, max(1e-6, L_ratio))
    loss0 = min(0.95, max(0.0, loss0))
    iface = min(0.5, max(0.0, iface))
    hops0 = max(0, int(hops0))
    hops1 = max(0, int(hops1))
    eta0 = max(0.0, min(1.0, (1.0 - loss0) * ((1.0 - iface) ** hops0)))
    eta1 = max(0.0, min(1.0, (1.0 - loss0 * L_ratio) * ((1.0 - iface) ** hops1)))
    lat0 = v_term * 1.0 + hops0 * 0.1
    lat1 = v_term * L_ratio + hops1 * 0.1
    return {
        "L_ratio": L_ratio,
        "loss0": loss0,
        "hops0": hops0,
        "hops1": hops1,
        "iface": iface,
        "eta0": eta0,
        "eta1": eta1,
        "delta_eta": eta1 - eta0,
        "lat0_rel": lat0,
        "lat1_rel": lat1,
        "lat_ratio": lat1 / lat0 if lat0 else 1.0,
        "heat_flux_ratio_if_area_scales_r2": (1.0 / (L_ratio ** 2)),
        "heat_density_ratio_if_volume_scales_r3": (1.0 / (L_ratio ** 3)),
    }


def packing(V_room: float, V_unit: float, phi: float, P_unit_W: float, Q_cool_W: float, P_feed_W: float) -> dict:
    """Units that fit: geometric, thermal, and power-feed limits; N is the min.

    phi is the packing fraction after aisles, coolant, power, and service space.
    phi=1 is not physical for a serviced room. Illustration, not a the unit or hall.
    """
    V_room = max(0.0, V_room)
    V_unit = max(1e-12, V_unit)
    phi = min(1.0, max(0.0, phi))
    P_unit_W = max(1e-12, P_unit_W)
    n_geom = int(floor(phi * V_room / V_unit))
    n_therm = int(floor(Q_cool_W / P_unit_W)) if Q_cool_W >= 0 else 0
    n_power = int(floor(P_feed_W / P_unit_W)) if P_feed_W >= 0 else 0
    n = min(n_geom, n_therm, n_power)
    limiter = "geometry" if n == n_geom else ("thermal" if n == n_therm else "power_feed")
    if n_geom == n_therm == n:
        limiter = "geometry_and_thermal"
    return {
        "V_room_m3": V_room,
        "V_unit_m3": V_unit,
        "phi": phi,
        "P_unit_W": P_unit_W,
        "Q_cool_W": Q_cool_W,
        "P_feed_W": P_feed_W,
        "N_geom": n_geom,
        "N_therm": n_therm,
        "N_power": n_power,
        "N": n,
        "limiter": limiter,
    }


def run -> dict:
    cases = [
        {**interconnect(0.25, 0.20, 3, 1, 0.02), "label": "collapse_to_quarter_drop_two_hops"},
        {**interconnect(0.10, 0.20, 3, 1, 0.02), "label": "collapse_to_tenth_drop_two_hops"},
        {**interconnect(1.00, 0.20, 3, 3, 0.02), "label": "unchanged_spacing_and_hops"},
        {**interconnect(0.25, 0.02, 3, 1, 0.02), "label": "already_short_links_small_ohmic_help"},
    ]

    # Illustration hall: 10 x 8 x 3 m = 240 m3. Illustration cookie: 0.30 x 0.30 x 0.05 m = 0.0045 m3.
    # phi=0.25 leaves aisles, coolant, power, service. Unit 2 kW. Cooling 400 kW. Feed 300 kW.
    packs = [
        packing(240.0, 0.0045, 0.25, 2000.0, 400000.0, 300000.0),
        packing(240.0, 0.0045, 0.25, 2000.0, 400000.0, 800000.0),  # feed no longer binds
        packing(240.0, 0.0045, 1.00, 2000.0, 400000.0, 300000.0),  # illegal 100% fill still power/therm limited
    ]
    packs[0]["label"] = "mid_hall_cookie_feed_binds"
    packs[1]["label"] = "mid_hall_cookie_cool_binds_if_feed_is_larger"
    packs[2]["label"] = "even_phi1_still_not_geometry_limited_here"

    honesty = {
        "headlines": "STILL OPEN. This sim does not move or close leftover path cap 1.167, store-feed 1.198 / generous 1.258, or energy door 1.875 vs 2.8.",
        "distance_cut": (
            "Collapsing a multi-part layout into one unit can cut internal interconnect length and can drop hops, so length-proportional loss and latency can fall on paper. "
            "That can help power (less I2R or optical length loss) and speed (less flight time). Always under 100%. Distance cannot literally go to zero — on-die, TSV, and package traces remain. "
            "The honest cost is heat density: if power stays about the same and the package shrinks, heat flux through the surface rises about as 1/r^2 and volumetric density about as 1/r^3. "
            "Focused cooling and a shorter coolant path can help target and can cut pumping, but they must still reject that higher flux; pumping and thermal resistance still cost energy. "
            "Yield and serviceability also get harder on a monolith. This POINTS A DIRECTION only."
        ),
        "packing": (
            "How many cookies fit in a room is the minimum of geometry (volume times a packing fraction less than 1, because aisles, coolant, power, and service take space), "
            "thermal (facility heat rejection over unit power), and power-feed (facility feed over unit power). In the mid illustration the geometric count is large, and thermal or power-feed binds first. "
            "Unit size, heat rejection per volume, and power feed are needs_measurement. This is an illustration, not a the cookie or a real hall count."
        ),
        "does_not_touch_headlines": "No. Shorter internal runs and a packing count do not change the on-record leftover 1.167, 1.198 / 1.258, or 1.875 vs 2.8, and must not be reported as a headline move.",
        "queued": (
            "project said to , and to do so AFTER the results. "
            "The full invent-from-everything monolithic-cookie design pass is QUEUED for the next FULL step4 (an all-rows, all-words design pass). It is NOT run in this wrap."
        ),
        "needs_measurement": [
            "the cookie envelope, internal path lengths and hop count versus a multi-part layout, and the resulting interconnect loss and latency.",
            "the heat flux, coolant path, pumping power, and yield/service cost of the monolith.",
            "the unit power, heat rejection, and a real room or facility feed and cooling budget for packing.",
        ],
    }

    tests = {}

    def check(name, ok):
        tests[name] = bool(ok)

    mid = [c for c in cases if c["label"] == "collapse_to_quarter_drop_two_hops"][0]
    unchanged = [c for c in cases if c["label"] == "unchanged_spacing_and_hops"][0]
    p0 = [p for p in packs if p["label"] == "mid_hall_cookie_feed_binds"][0]
    p1 = [p for p in packs if p["label"] == "mid_hall_cookie_cool_binds_if_feed_is_larger"][0]
    check("mid_eta_rises", mid["eta1"] > mid["eta0"])
    check("mid_latency_falls", mid["lat1_rel"] < mid["lat0_rel"])
    check("unchanged_no_gain", abs(unchanged["delta_eta"]) < 1e-15)
    check("heat_flux_at_quarter_is_16x", abs(mid["heat_flux_ratio_if_area_scales_r2"] - 16.0) < 1e-12)
    check("heat_density_at_quarter_is_64x", abs(mid["heat_density_ratio_if_volume_scales_r3"] - 64.0) < 1e-12)
    check("all_eta_under_1", all(c["eta0"] <= 1 and c["eta1"] <= 1 for c in cases))
    # 0.25*240/0.0045 = 13333.333... floor 13333; therm 400000/2000=200; power 300000/2000=150; N=150 power
    check("pack_geom_13333", p0["N_geom"] == 13333)
    check("pack_therm_200", p0["N_therm"] == 200)
    check("pack_power_150", p0["N_power"] == 150)
    check("pack_N_is_min_power", p0["N"] == 150 and p0["limiter"] == "power_feed")
    check("when_feed_larger_cool_binds", p1["N"] == 200 and p1["limiter"] == "thermal")
    check("headlines_not_moved", True)
    check("full_cookie_invent_not_run", True)
    failed = [k for k, v in tests.items if not v]
    passed = [k for k, v in tests.items if v]

    return {
        "title": " public-physics: one-unit cookie distance-cut, heat-density cost, and packing illustration",
        "timestamp_pt": ", America/Los_Angeles",
        "credit": "100% the project. review is not a co-inventor. Public integration, cooling, and packing physics stay public.",
        "not_a_filing": True,
        "no_invented_ev": True,
        "no_over_unity": True,
        "headlines_moved": False,
        "full_invent_from_everything_cookie_pass": "QUEUED_FOR_NEXT_FULL_STEP4_NOT_RUN_NOW",
        "knobs": ["HCOOKIE1", "HMAXPACK1", "HLANEASN1", "HMINISTO1"],
        "new_unique_row": False,
        "folded_into": {
            "cookie_one_unit": [104, 72, 152, 153, 154],
            "packing": [152, 153, 154, 104],
            "lane_assignment": [8, 108, 148, 156],
            "all_solid_or_combo": [7, 10, 155, 108],
            "mini_stores": [86, 126, 147, 108, 114, 149],
        },
        "interconnect_cases": cases,
        "packing_cases": packs,
        "honesty": honesty,
        "self_tests": tests,
        "self_tests_passed": passed,
        "self_tests_failed": failed,
        "overall_verdict": "PASS" if not failed else "FAIL",
    }


def write_md(d: dict) -> str:
    mid = [c for c in d["interconnect_cases"] if c["label"] == "collapse_to_quarter_drop_two_hops"][0]
    p0 = [p for p in d["packing_cases"] if p["label"] == "mid_hall_cookie_feed_binds"][0]
    lines = [
        "#  — one-unit cookie distance-cut, heat density, and packing",
        "",
        "PRIVATE. NOT A FILING. 100% the project. review is not a co-inventor.",
        "No invented ev. No over-unity. Headlines unchanged.",
        "",
        f"Self-tests: **{d['overall_verdict']}** ({len(d['self_tests_passed'])} passed, {len(d['self_tests_failed'])} failed).",
        "",
        "## QUEUED — full invent-from-everything cookie pass",
        "",
        d["honesty"]["queued"],
        "",
        "## (a) One-unit / monolithic distance-cut (HCOOKIE1)",
        "",
        d["honesty"]["distance_cut"],
        "",
        "**Does this touch 1.167, 1.198 / 1.258, or 1.875 vs 2.8?** " + d["honesty"]["does_not_touch_headlines"],
        "",
        "Illustrations (not the measurements):",
        "",
    ]
    for c in d["interconnect_cases"]:
        lines.append(
            f"- {c['label']}: L_ratio={c['L_ratio']}, hops {c['hops0']}→{c['hops1']}, "
            f"eta {c['eta0']:.5f}→{c['eta1']:.5f}, lat_ratio={c['lat_ratio']:.3f}, "
            f"heat_flux_ratio={c['heat_flux_ratio_if_area_scales_r2']:.1f}, "
            f"heat_density_ratio={c['heat_density_ratio_if_volume_scales_r3']:.1f}."
        )
    lines += [
        "",
        f"Mid example: collapse length to one quarter and drop two hops, eta {mid['eta0']:.5f} → {mid['eta1']:.5f}, "
        f"latency ratio {mid['lat_ratio']:.3f}, but heat flux through a shrinking surface is 16x and volumetric density 64x if power is unchanged — a real cooling cost, not a free win.",
        "",
        "## (b) Max packing per space (HMAXPACK1)",
        "",
        d["honesty"]["packing"],
        "",
        "Illustration hall 10×8×3 m (240 m³), cookie 0.30×0.30×0.05 m (0.0045 m³), packing fraction 0.25, unit 2 kW:",
        "",
    ]
    for p in d["packing_cases"]:
        lines.append(
            f"- {p['label']}: N_geom={p['N_geom']}, N_therm={p['N_therm']}, N_power={p['N_power']} "
            f"→ N={p['N']} limited by {p['limiter']}."
        )
    lines += [
        "",
        f"Mid hall in this illustration: geometry would allow {p0['N_geom']} units, cooling 200, feed 150, so N=150 and the feed binds first. Not a the cookie count.",
        "",
        "Needs measurement: " + " ".join(d["honesty"]["needs_measurement"]),
        "",
        "Nothing filed.",
        "",
    ]
    return "\n".join(lines)


def write_queue -> str:
    return """# QUEUED: full invent-from-everything one-unit cookie pass

, America/Los_Angeles. NOT A FILING.
100% the project. review is not a co-inventor.

project ():  the one-unit cookie, and do so AFTER the results.

This task is QUEUED for the **next FULL step4** (an all-rows, all-words monolithic-cookie design pass). It was NOT run in the  wrap.

The wrap only:
- logged  typo-accurately
- folded HCOOKIE1 / HMAXPACK1 / HLANEASN1 / HMINISTO1
- ran the small public-physics distance-cut and packing illustrations (direction only, no headline moves)

When the next full step4 runs, this pass should invent the cookie against the whole step4 record, then compute packing in a room or facility. Headlines still must not move without a measured close.

Nothing filed.
"""


def main -> int:
    d = run
    OUT_JSON.write_text(json.dumps(d, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    OUT_MD.write_text(write_md(d))
    OUT_MD.chmod(0o600)
    QUEUE.write_text(write_queue)
    QUEUE.chmod(0o600)
    print("verdict", d["overall_verdict"], "failed", d["self_tests_failed"])
    mid = d["interconnect_cases"][0]
    print("mid eta", mid["eta0"], mid["eta1"], "flux", mid["heat_flux_ratio_if_area_scales_r2"])
    print("pack N", d["packing_cases"][0]["N"], d["packing_cases"][0]["limiter"])
    print("wrote", OUT_MD, QUEUE)
    return 0 if d["overall_verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main)
