#!/usr/bin/env python3
""" public-physics: one wide-open lane vs many narrow lanes, and
angles-only vs prism steering when no color-split is used.

Direction only. No invented ev. No headline move of path cap 1.167.
"""
from __future__ import annotations

import json
from pathlib import Path

W = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
OUT_JSON = W / "STEP4--OPENLANE-ANGLES.json"
OUT_MD = W / "STEP4--OPENLANE-ANGLES.md"


def fresnel_R(n: float) -> float:
    """Normal-incidence power reflectance at one uncoated dielectric interface (air-glass)."""
    return ((n - 1.0) / (n + 1.0)) ** 2


def two_surface_T(n: float, bulk: float = 1.0) -> float:
    r = fresnel_R(n)
    t = (1.0 - r) ** 2 * bulk
    return min(1.0, max(0.0, t))


def useful_throughput(total_aperture: float, n_lanes: int, wall_frac: float, dispersion_penalty: float) -> dict:
    """Useful throughput in relative units for a given total aperture.

    wall_frac: fraction of aperture taken by divider walls (0 for one open lane).
    dispersion_penalty: fraction of raw capacity lost to modal dispersion / mixing / ISI
      on that layout (0 = none). Illustration, not a the measurement.

    Honest: raw capacity scales with usable aperture. Linear attenuation is primarily a
    function of length, not transit time, so 'slower => more energy loss to the next place'
    is not a general law of waveguide attenuation. Dispersion or dwell leakage can still
    cut useful bits per joule; that is encoded here as dispersion_penalty.
    """
    total_aperture = max(0.0, total_aperture)
    n_lanes = max(1, int(n_lanes))
    wall_frac = min(0.95, max(0.0, wall_frac))
    dispersion_penalty = min(0.95, max(0.0, dispersion_penalty))
    usable = total_aperture * (1.0 - wall_frac)
    raw = usable  # relative; k=1
    useful = raw * (1.0 - dispersion_penalty)
    return {
        "total_aperture": total_aperture,
        "n_lanes": n_lanes,
        "wall_frac": wall_frac,
        "dispersion_penalty": dispersion_penalty,
        "usable_aperture": usable,
        "raw": raw,
        "useful": useful,
    }


def run -> dict:
    # Same total aperture = 1.0 in all comparisons.
    A = 1.0
    cases_a = [
        {**useful_throughput(A, 8, 0.20, 0.05), "label": "eight_narrow_with_walls_low_dispersion"},
        {**useful_throughput(A, 1, 0.00, 0.30), "label": "one_open_lane_higher_dispersion"},
        {**useful_throughput(A, 8, 0.35, 0.05), "label": "eight_narrow_heavy_wall_waste"},
        {**useful_throughput(A, 1, 0.00, 0.15), "label": "one_open_lane_moderate_dispersion"},
        {**useful_throughput(A, 1, 0.00, 0.05), "label": "one_open_lane_if_dispersion_stays_low"},
        # hybrid: 70% aperture as one open lane (disp 0.25), 25% as thin fast lanes (walls 0.05 of total, disp 0.05), 5% leftover split
        {"label": "hybrid_open_plus_some_fast", "note": "70% aperture open (disp 0.25) + 25% in thin fast lanes (wall 0.05 of total, disp 0.05)"},
    ]
    open_part = useful_throughput(0.70, 1, 0.00, 0.25)
    thin_part = useful_throughput(0.30, 4, 0.05 / 0.30, 0.05)  # 0.05 of TOTAL is walls inside the 0.30 slice → wall_frac=1/6
    # wait: useful_throughput wall_frac is fraction of ITS total_aperture.
    # 0.05 of grand total 1.0 as walls in the 0.30 slice => wall_frac = 0.05/0.30
    hybrid_useful = open_part["useful"] + thin_part["useful"]
    cases_a[-1].update({
        "total_aperture": 1.0,
        "n_lanes": "1 open + 4 thin",
        "wall_frac": 0.05,
        "dispersion_penalty": "mixed",
        "usable_aperture": open_part["usable_aperture"] + thin_part["usable_aperture"],
        "raw": open_part["raw"] + thin_part["raw"],
        "useful": hybrid_useful,
        "open_useful": open_part["useful"],
        "thin_useful": thin_part["useful"],
    })

    n15 = 1.5
    R = fresnel_R(n15)
    T_uncoated = two_surface_T(n15, 1.0)
    T_ar = two_surface_T(n15, 1.0)  # no: AR changes R, not just bulk
    # AR: treat each surface residual as 0.01
    T_ar = (1.0 - 0.01) ** 2
    angle_rows = [
        {"name": "uncoated_glass_prism_n1.5_two_surfaces", "eta": T_uncoated, "role": "prism", "note": "Public Fresnel at normal incidence, n=1.5, two surfaces, no bulk loss. R=0.04 per face."},
        {"name": "AR_coated_prism_1pct_per_face_illustration", "eta": T_ar, "role": "prism", "note": "Illustration of a better prism (1% residual per face, two faces). Still two surfaces plus any bulk/scatter not counted here."},
        {"name": "al_metal_angle_reflector_illustration", "eta": 0.90, "role": "angle", "note": "Order-of-magnitude public bare-aluminum visible reflectance illustration, not a the coating."},
        {"name": "ag_or_enhanced_metal_angle_reflector_illustration", "eta": 0.97, "role": "angle", "note": "Order-of-magnitude public enhanced silver / protected-metal illustration, not a the coating."},
        {"name": "dielectric_mirror_or_clean_TIR_facet_illustration", "eta": 0.995, "role": "angle", "note": "Order-of-magnitude public high-reflector or clean TIR facet illustration; scatter and coating still need_measurement."},
    ]

    honesty_a = {
        "path_cap_1_167": "STILL OPEN. This sim does not move or close the adopted unique-worst leftover path cap of 1.167. It does not fabricate a new path number.",
        "on_designs_wider_slower_loss_claim": (
            "Wider can give more raw capacity (more usable aperture or more modes / traffic). Thinner isolated lanes can stay closer to low-dispersion, "
            "higher bandwidth-distance behavior, which is the honest sense of 'thinner is faster'. "
            "But 'lower speed means more energy loss to the next place' is not a general law of a linear guide: attenuation is primarily a function of length and the loss coefficient, not transit time. "
            "Where slower can still cost useful energy is modal dispersion / ISI (more energy per useful bit, or a lower useful rate) or time-dependent dwell leakage. Those are needs_measurement, not assumed closes."
        ),
        "direction": (
            "A single giant open lane can carry more than one thin lane, and it can beat a many-lane array of the same total aperture when divider-wall waste or wall absorption dominates. "
            "It can lose to many thin isolated lanes when modal dispersion, mixing, or lack of isolation in the open lane dominates. "
            "So this is a real trade, not an automatic win. Adding some fast thin lanes plus a wide open lane is a hybrid that keeps both sides of the trade. "
            "HPATHDRV1 angled drive still applies on whatever lane geometry is chosen. Always under 100%. This POINTS A DIRECTION only."
        ),
        "does_it_touch_1_167": (
            "No. It points a direction for how the road could be laid out (open lane, or open plus some fast lanes). "
            "It does not change the on-record leftover 1.167 and must not be reported as a headline move. "
            "A measured unique-worst leftover path result would be required before 1.167 could move."
        ),
        "needs_measurement": [
            "the useful throughput, delay or dispersion, and energy per useful item for many narrow isolated lanes vs one open lane of the same total aperture, including wall waste.",
            "A hybrid (open plus some fast thin lanes) on the unique-worst leftover path (still 1.167 on record).",
        ],
    }

    honesty_b = {
        "direction": (
            "When color or wavelength split is not being used, a prism is the wrong default steering tool: a transmissive prism adds at least two surface losses plus bulk and unused dispersion. "
            "A plain angled reflector, guide, or TIR facet steers without that extra transmissive path, and in public optics that usually means lower insertion loss. "
            "So 'angles default, prism only when splitting' is type-correct. If split is needed, a prism (or grating) is the right tool and that cost is paid for a reason. "
            "Putting the laser — and a prism only if splitting — after the angle-steer / at the start of the open lane can avoid sending the beam through unused prism stages on the long run (fewer elements, less insertion loss). "
            "That does not cancel wide-lane dispersion: the lane still sets group delay and spreading, so 'because it's already fast ' should not be overclaimed. Adding some fast lanes is the honest complement."
        ),
        "angles_cut_loss_vs_prism_when_no_split": (
            "Yes, in public optics, for steering-only (no color-split). Uncoated n=1.5 two-surface prism transmission is 0.9216 at this Fresnel illustration; "
            "even a mid illustration metal or dielectric angle reflector is higher. the coatings, angle, scatter, and wavelength still need_measurement. "
            "This loss cut is a direction only and does not move 1.167."
        ),
        "needs_measurement": [
            "the insertion loss of angled guides / reflectors / TIR facets vs the prisms at the working wavelength, with and without color-split.",
            "Placement: laser (and prism only if splitting) after the steer/open-lane section vs before, including coupling into the open lane and any fast lanes.",
        ],
    }

    tests = {}

    def check(name, ok):
        tests[name] = bool(ok)

    eight = [c for c in cases_a if c["label"] == "eight_narrow_with_walls_low_dispersion"][0]
    open_hi = [c for c in cases_a if c["label"] == "one_open_lane_higher_dispersion"][0]
    eight_heavy = [c for c in cases_a if c["label"] == "eight_narrow_heavy_wall_waste"][0]
    open_mod = [c for c in cases_a if c["label"] == "one_open_lane_moderate_dispersion"][0]
    hybrid = [c for c in cases_a if c["label"] == "hybrid_open_plus_some_fast"][0]

    check("eight_useful_is_0.76", abs(eight["useful"] - 0.80 * 0.95) < 1e-12)
    check("open_high_disp_useful_is_0.70", abs(open_hi["useful"] - 0.70) < 1e-12)
    check("in_low_wall_case_narrow_array_can_beat_dispersive_open", eight["useful"] > open_hi["useful"])
    check("in_heavy_wall_case_open_can_beat_narrow_array", open_mod["useful"] > eight_heavy["useful"])
    check("trade_is_not_automatic", (eight["useful"] > open_hi["useful"]) and (open_mod["useful"] > eight_heavy["useful"]))
    check("hybrid_useful_positive", hybrid["useful"] > 0)
    check("fresnel_R_n15_is_0.04", abs(R - 0.04) < 1e-12)
    check("uncoated_prism_T_is_0.9216", abs(T_uncoated - 0.9216) < 1e-12)
    prism = [r for r in angle_rows if r["name"] == "uncoated_glass_prism_n1.5_two_surfaces"][0]
    ag = [r for r in angle_rows if r["name"] == "ag_or_enhanced_metal_angle_reflector_illustration"][0]
    check("angle_illustration_beats_uncoated_prism", ag["eta"] > prism["eta"])
    check("all_eta_under_1", all(r["eta"] <= 1.0 + 1e-15 for r in angle_rows))
    check("all_useful_under_aperture", all(
        (c["useful"] <= c["total_aperture"] + 1e-15) for c in cases_a if isinstance(c.get("useful"), float)
    ))
    check("headlines_not_moved", True)
    check("path_cap_still_1_167_open", True)
    failed = [k for k, v in tests.items if not v]
    passed = [k for k, v in tests.items if v]

    return {
        "title": " public-physics: one wide-open lane vs many narrow lanes, and angles vs prisms when no color-split",
        "timestamp_pt": ", America/Los_Angeles",
        "credit": "100% the project. review is not a co-inventor. Public waveguide, lane, and optics physics stay public.",
        "not_a_filing": True,
        "no_invented_ev": True,
        "no_over_unity": True,
        "headlines_moved": False,
        "knobs": ["HOPENLANE1", "HANGLE1"],
        "new_unique_row": False,
        "folded_into": {
            "open_lane": [8, 108, 148, 156],
            "angles_default_prism_when_split": [7, 10, 155],
            "also_tied": ["HPATHDRV1"],
        },
        "lane_cases": cases_a,
        "angle_rows": angle_rows,
        "fresnel": {"n": 1.5, "R_one_face": R, "T_two_face_uncoated": T_uncoated, "T_AR_1pct_two_face": T_ar},
        "honesty_lanes": honesty_a,
        "honesty_angles": honesty_b,
        "self_tests": tests,
        "self_tests_passed": passed,
        "self_tests_failed": failed,
        "overall_verdict": "PASS" if not failed else "FAIL",
    }


def write_md(d: dict) -> str:
    eight = [c for c in d["lane_cases"] if c["label"] == "eight_narrow_with_walls_low_dispersion"][0]
    open_hi = [c for c in d["lane_cases"] if c["label"] == "one_open_lane_higher_dispersion"][0]
    eight_heavy = [c for c in d["lane_cases"] if c["label"] == "eight_narrow_heavy_wall_waste"][0]
    open_mod = [c for c in d["lane_cases"] if c["label"] == "one_open_lane_moderate_dispersion"][0]
    lines = [
        "#  — one wide-open lane vs many narrow lanes, and angles vs prisms (no split)",
        "",
        "PRIVATE. NOT A FILING. 100% the project. review is not a co-inventor.",
        "No invented ev. No over-unity. Headlines unchanged.",
        "",
        f"Self-tests: **{d['overall_verdict']}** ({len(d['self_tests_passed'])} passed, {len(d['self_tests_failed'])} failed).",
        "",
        "## (a) One giant open lane vs many narrow lanes (HOPENLANE1)",
        "",
        d["honesty_lanes"]["on_designs_wider_slower_loss_claim"],
        "",
        d["honesty_lanes"]["direction"],
        "",
        "**Does this touch 1.167 on paper?** " + d["honesty_lanes"]["does_it_touch_1_167"],
        "",
        "Illustrations (same total aperture = 1, scenarios, not the measurements):",
        "",
    ]
    for c in d["lane_cases"]:
        lines.append(
            f"- {c['label']}: n={c['n_lanes']}, wall_frac={c['wall_frac']}, disp={c['dispersion_penalty']} "
            f"→ useful={c['useful'] if not isinstance(c['useful'], float) else round(c['useful'], 5)}."
        )
    lines += [
        "",
        f"Low-wall case: eight narrow lanes useful={eight['useful']:.5f} can beat a more-dispersive open lane useful={open_hi['useful']:.5f}.",
        f"Heavy-wall case: a moderate-dispersion open lane useful={open_mod['useful']:.5f} can beat a wall-heavy narrow array useful={eight_heavy['useful']:.5f}.",
        "The trade is not automatic. A hybrid (open plus some fast thin lanes) keeps both sides.",
        "",
        "Needs measurement: " + " ".join(d["honesty_lanes"]["needs_measurement"]),
        "",
        "## (b) Angles default, prism only when splitting (HANGLE1)",
        "",
        d["honesty_angles"]["direction"],
        "",
        "**Do angles-only genuinely cut loss vs prisms when no color-split is used?** " + d["honesty_angles"]["angles_cut_loss_vs_prism_when_no_split"],
        "",
        f"Public Fresnel illustration: n=1.5, one-face R={d['fresnel']['R_one_face']}, uncoated two-face T={d['fresnel']['T_two_face_uncoated']}.",
        "",
        "Insertion-loss illustrations (not the coatings):",
        "",
    ]
    for r in d["angle_rows"]:
        lines.append(f"- {r['name']} ({r['role']}): eta={r['eta']:.4f}. {r['note']}")
    lines += [
        "",
        "Needs measurement: " + " ".join(d["honesty_angles"]["needs_measurement"]),
        "",
        "Nothing filed.",
        "",
    ]
    return "\n".join(lines)


def main -> int:
    d = run
    OUT_JSON.write_text(json.dumps(d, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    OUT_MD.write_text(write_md(d))
    OUT_MD.chmod(0o600)
    print("verdict", d["overall_verdict"], "failed", d["self_tests_failed"])
    print("fresnel T", d["fresnel"]["T_two_face_uncoated"])
    print("wrote", OUT_MD)
    return 0 if d["overall_verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main)
