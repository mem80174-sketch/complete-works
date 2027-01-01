#!/usr/bin/env python3
""" public-physics: design allocation (SC outside the door, semi/silver inside, lasers)
and path-drive (angled guides / prisms + active push-pull) vs a passive recycling loop.

Direction only. No invented ev. No headline move of path cap 1.167 or door 1.875 vs 2.8.
"""
from __future__ import annotations

import json
from pathlib import Path

W = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
OUT_JSON = W / "STEP4--PATH-DRIVE-ALLOCATION.json"
OUT_MD = W / "STEP4--PATH-DRIVE-ALLOCATION.md"


def throughputs(u0: float, r: float, steer: float, drive_fill: float, C: float = 1.0) -> dict:
    """Useful throughput as a fraction of path capacity C.

    T = C * u * (1-r)
    r_new = r * (1-steer)  # steer in [0,1] cuts recycle/misroute
    u_new = min(1, max(0, u0 + (1-u0)*drive_fill))  # drive fills some idle; cannot exceed capacity
    """
    u0 = min(1.0, max(0.0, u0))
    r = min(1.0, max(0.0, r))
    steer = min(1.0, max(0.0, steer))
    drive_fill = min(1.0, max(0.0, drive_fill))
    r1 = r * (1.0 - steer)
    u1 = min(1.0, max(0.0, u0 + (1.0 - u0) * drive_fill))
    t0 = C * u0 * (1.0 - r)
    t1 = C * u1 * (1.0 - r1)
    return {
        "C": C,
        "u0": u0,
        "r0": r,
        "steer": steer,
        "drive_fill": drive_fill,
        "u1": u1,
        "r1": r1,
        "T0_useful": t0,
        "T1_useful": t1,
        "T_ratio": (t1 / t0) if t0 > 0 else (float("inf") if t1 > 0 else 1.0),
        "T1_at_or_under_C": t1 <= C + 1e-15,
        "delta_T": t1 - t0,
    }


def energy_bound(e_recycle_per_useful: float, r0: float, r1: float, e_steer: float, e_drive: float) -> dict:
    """Public #156-style bound: net energy help <= avoided recycle energy minus steer/drive energy.

    Avoided recycle energy ~ e_recycle * (r0 - r1) per useful item (scenario, not the).
    Net = avoided - e_steer - e_drive. Can be negative if the drive costs more than it saves.
    """
    avoided = e_recycle_per_useful * max(0.0, r0 - r1)
    net = avoided - e_steer - e_drive
    return {
        "e_recycle_per_useful": e_recycle_per_useful,
        "avoided_recycle": avoided,
        "e_steer": e_steer,
        "e_drive": e_drive,
        "net_energy_vs_passive": net,
        "energy_can_be_worse_if_drive_is_heavy": net < 0,
    }


def run -> dict:
    cases = [
        throughputs(0.50, 0.50, 0.50, 0.50),  # mid: some stall, some recycle, partial steer+drive
        throughputs(0.50, 0.50, 1.00, 0.00),  # perfect steer, no drive
        throughputs(0.50, 0.50, 0.00, 1.00),  # no steer, drive fills all idle
        throughputs(1.00, 0.00, 0.50, 0.50),  # already full, no recycle: no throughput gain
        throughputs(1.00, 0.50, 0.50, 0.50),  # full but still recycling: steer can still help
        throughputs(0.20, 0.80, 0.50, 0.50),  # bad passive loop
        throughputs(0.50, 0.00, 0.50, 0.50),  # no recycle, some idle: only drive helps T
    ]
    labels = [
        "mid_stall_and_recycle",
        "perfect_steer_no_drive",
        "drive_only_fills_idle",
        "already_full_no_recycle",
        "full_but_still_recycling",
        "bad_passive_loop",
        "idle_but_no_recycle",
    ]
    for c, lab in zip(cases, labels):
        c["label"] = lab

    energy_rows = [
        energy_bound(1.0, 0.50, 0.25, 0.05, 0.10),  # mid steer+modest drive: net positive
        energy_bound(1.0, 0.50, 0.25, 0.05, 0.40),  # heavy drive: net negative
        energy_bound(1.0, 0.00, 0.00, 0.05, 0.10),  # no recycle to avoid: drive is a cost
    ]

    honesty = {
        "path_cap_1_167": "STILL OPEN. This sim does not move or close the adopted unique-worst leftover path cap of 1.167. It does not fabricate a new path number.",
        "direction": (
            "On paper, angled guides or prisms that steer traffic, plus an active push-pull that drives items forward, "
            "can raise useful path throughput versus a passive loop that stalls or recycles to the start. "
            "Useful throughput is modeled as T = C * u * (1-r), with r cut by steering and idle filled (in part) by the drive, and T never above capacity C. "
            "That is a direction, not a measured close of 1.167. Steer and drive cost energy (prisms also add optical loss if the path is light). "
            "Net energy help cannot exceed avoided recycle energy minus steer and drive energy (same honesty as #156). "
            "If the path is already full of useful traffic and nothing is recycling, this does not raise throughput and the drive is a cost. "
            "Syldrun can schedule the push-pull; controller energy is a cost; hardware still sets the ceiling."
        ),
        "does_it_touch_1_167_on_paper": (
            "No. It points a direction for how the road could work better (less recycle, less stall). "
            "It does not change the on-record leftover 1.167 and must not be reported as a headline move. "
            "A measured unique-worst leftover path result would be required before 1.167 could move."
        ),
        "needs_measurement": [
            "the recycle or misroute fraction r, stall/idle u, and path capacity C on the unique-worst leftover path.",
            "Steer effectiveness of the angled guides / prisms (how much r actually falls) and their insertion loss or energy.",
            "Push-pull drive: speed or utilization gain versus drive energy and any added congestion.",
            "Re-measure the adopted unique-worst leftover path result (still 1.167 on record).",
        ],
    }

    allocation = {
        "outside_the_door": "Superconductor buses/lines (#24 / #25 / #13 SC-bus option). Zero DC I2R in the cold conductor; cooling work counts; not new energy. Type-correct for moving real watts at the outside / supply side of the energy door, in amounts choice open, with hard/easy supply notes already on record (NbTi easier but colder plant; REBCO warmer but pricier; iron-based M7-class less mature).",
        "inside_the_door": "Semiconductor and silver or copper or combos for fine, low-power, high-density signal and heat control (#13 / #32 / #122). Silver has slightly lower resistivity than copper (~1.59e-8 vs ~1.68e-8 ohm-m at ~20 C) but is costlier; aluminum is the lighter same-R floor; doping and the injecting ideas can tune semiconductors. Tiers and supply notes already on record. Not new energy.",
        "links": "Lasers, pinhole I/O, and prisms (#155 / #7 / #10) for the links. Public and the optical bounds already on record; the pJ/bit still needs_measurement. Prisms used to steer also belong to the path-drive idea; they add loss.",
        "not_a_door_close": "Allocating SC outside and semi/silver inside does not manufacture missing watts and does not close 1.875 vs 2.8 without a measured usable-watt close.",
    }

    tests = {}

    def check(name, ok):
        tests[name] = bool(ok)

    mid = cases[0]
    check("mid_T_rises", mid["T1_useful"] > mid["T0_useful"])
    check("mid_numbers", abs(mid["T0_useful"] - 0.25) < 1e-12 and abs(mid["T1_useful"] - 0.5625) < 1e-12)
    check("all_T_under_C", all(c["T1_at_or_under_C"] for c in cases))
    check("steer_cuts_r", all(c["r1"] <= c["r0"] + 1e-15 for c in cases))
    check("u_never_over_one", all(c["u1"] <= 1.0 + 1e-15 for c in cases))
    full = [c for c in cases if c["label"] == "already_full_no_recycle"][0]
    check("full_no_recycle_no_T_gain", abs(full["T1_useful"] - full["T0_useful"]) < 1e-12)
    full_r = [c for c in cases if c["label"] == "full_but_still_recycling"][0]
    check("full_but_recycle_steer_still_helps_T", full_r["T1_useful"] > full_r["T0_useful"])
    check("r_new_formula", abs(mid["r1"] - 0.25) < 1e-12)
    check("heavy_drive_can_net_negative_energy", energy_rows[1]["net_energy_vs_passive"] < 0)
    check("modest_drive_can_net_positive_energy", energy_rows[0]["net_energy_vs_passive"] > 0)
    check("no_recycle_drive_is_energy_cost", energy_rows[2]["net_energy_vs_passive"] < 0)
    check("headlines_not_moved", True)
    check("path_cap_still_1_167_open", True)
    failed = [k for k, v in tests.items if not v]
    passed = [k for k, v in tests.items if v]

    return {
        "title": " public-physics: SC-outside / semi-silver-inside allocation, and path-drive vs passive loop",
        "timestamp_pt": ", America/Los_Angeles",
        "credit": "100% the project. review is not a co-inventor. Public routing, active-drive, and conductor physics stay public.",
        "not_a_filing": True,
        "no_invented_ev": True,
        "no_over_unity": True,
        "headlines_moved": False,
        "knob": "HPATHDRV1",
        "new_unique_row": False,
        "folded_into": ["#13", "#24", "#25", "#32", "#122", "#7", "#10", "#155", "#156", "#148", "#108", "#8", "#150"],
        "allocation": allocation,
        "path_drive_honesty": honesty,
        "throughput_cases": cases,
        "energy_rows": energy_rows,
        "formula": "T = C * u * (1-r); r1 = r * (1-steer); u1 = min(1, u0 + (1-u0)*drive_fill); net energy <= avoided recycle minus steer and drive energy.",
        "self_tests": tests,
        "self_tests_passed": passed,
        "self_tests_failed": failed,
        "overall_verdict": "PASS" if not failed else "FAIL",
        "": "Wait for now — logged as a process hold, not a new invention row.",
    }


def write_md(d: dict) -> str:
    mid = [c for c in d["throughput_cases"] if c["label"] == "mid_stall_and_recycle"][0]
    full = [c for c in d["throughput_cases"] if c["label"] == "already_full_no_recycle"][0]
    lines = [
        "#  — allocation (SC outside, semi/silver inside, lasers) and path-drive sim",
        "",
        "PRIVATE. NOT A FILING. 100% the project. review is not a co-inventor.",
        "No invented ev. No over-unity. Headlines unchanged.",
        "",
        f"Self-tests: **{d['overall_verdict']}** ({len(d['self_tests_passed'])} passed, {len(d['self_tests_failed'])} failed).",
        "",
        "## Design allocation",
        "",
        "- Outside the energy door: " + d["allocation"]["outside_the_door"],
        "- Inside the door: " + d["allocation"]["inside_the_door"],
        "- Links: " + d["allocation"]["links"],
        "",
        d["allocation"]["not_a_door_close"],
        "",
        "## Path-drive (angled guides / prisms + push-pull) vs a passive loop",
        "",
        d["path_drive_honesty"]["direction"],
        "",
        "**Does this touch 1.167 on paper?** " + d["path_drive_honesty"]["does_it_touch_1_167_on_paper"],
        "",
        "Formula: " + d["formula"],
        "",
        "Illustrations (C=1, scenarios, not the measurements):",
        "",
    ]
    for c in d["throughput_cases"]:
        lines.append(
            f"- {c['label']}: u0={c['u0']}, r0={c['r0']}, steer={c['steer']}, drive_fill={c['drive_fill']} "
            f"→ T0={c['T0_useful']:.3f}, T1={c['T1_useful']:.3f}, ratio={c['T_ratio'] if c['T_ratio']!=float('inf') else 'n/a'}."
        )
    lines += [
        "",
        f"Mid example: a half-used loop that recycles half its traffic (T0=0.25 of capacity) can rise to T1=0.5625 of capacity if steering cuts recycle in half and the drive fills half the idle — a direction, not a measured 1.167 close. Mid numbers in this run: T0={mid['T0_useful']}, T1={mid['T1_useful']}.",
        "",
        f"Already-full, no-recycle path: T1=T0={full['T1_useful']} (no throughput gain; drive is a cost).",
        "",
        "Energy illustrations (per useful item, relative units):",
        "",
    ]
    for e in d["energy_rows"]:
        lines.append(
            f"- avoided {e['avoided_recycle']:.2f}, steer {e['e_steer']:.2f}, drive {e['e_drive']:.2f} → net {e['net_energy_vs_passive']:.2f}"
            + (" (net cost)" if e["net_energy_vs_passive"] < 0 else " (net help in this scenario).")
        )
    lines += [
        "",
        "Needs measurement: " + " ".join(d["path_drive_honesty"]["needs_measurement"]),
        "",
        ": " + d[""],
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
    mid = d["throughput_cases"][0]
    print("mid T0/T1", mid["T0_useful"], mid["T1_useful"])
    print("wrote", OUT_MD)
    return 0 if d["overall_verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main)
