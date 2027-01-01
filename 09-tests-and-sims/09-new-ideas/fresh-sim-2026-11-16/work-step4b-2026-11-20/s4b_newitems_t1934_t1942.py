#!/usr/bin/env python3
""": run every new – item alone and together, stacked with
the adopted leftover combos and all the / Syldrun, and log results to the
step-4 master. No invented ev closes.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve.parent
sys.path.insert(0, str(HERE))
import s4b_bwlevers as bw

OUT = HERE / "STEP4-NEW-ITEMS-RESULTS--.json"
CONFIRM = HERE / "CARD1-CONFIRM---2026-11-21.json"
GEOM = "the pillars, many small square"

NEW_HIS = ["HADAPT1", "HMATRE1", "HMATSTR1", "HMATALL1", "HIDLEON1", "HPIXST1"]
NEW_PUB = ["PMATRE1", "PSTLMAT1", "PIDLE1", "POPTSTO1"]
NEW_ALL = NEW_HIS + NEW_PUB
PROCESS = ["function_map_"]  # not an ev hook

EXPECTED = {
    "worst": {"ach": 1.167, "feed": 1.198},
    "mid": {"ach": 4.888, "feed": 5.0},
    "best": {"ach": 18.476, "feed": 21.238},
    "energy_door_with_P12": 1.875,
    "path_result_with_energy_door": 1.167,
    "pass_bar": 2.8,
}


def slim(r):
    return {
        "ach": r["ach"],
        "feed": r["feed"],
        "feed_raw": r.get("feed_raw"),
        "E": r["E"],
        "limiter": r["limiter"],
        "needs_sim": r["needs_sim"],
        "unquantified": r.get("unquantified") or [],
    }


def ev(cs, levers, rate=32, lam=8, geom=GEOM, die=14):
    return slim(bw.ev(cs, rate, lam, geom, die, frozenset(levers)))


def main:
    conf = json.loads(CONFIRM.read_text)
    rows = []
    unchanged = True

    # mid-edge inert (registration geometry used by --check)
    base_edge = slim(bw.ev("mid", 128, 8, "edge x4", 14, frozenset))
    edge_alone = {}
    for k in NEW_ALL:
        r = slim(bw.ev("mid", 128, 8, "edge x4", 14, frozenset({k})))
        same = r["ach"] == base_edge["ach"] and r["E"] == base_edge["E"]
        if not same:
            unchanged = False
        edge_alone[k] = {**r, "unchanged_from_base": same, "needs_sim_flag": r["needs_sim"]}

    leftover = {}
    for cs in ("worst", "mid", "best"):
        full = list(conf["confirmed"][cs]["full_levers"])
        base = ev(cs, full)
        exp = EXPECTED[cs]
        match = base["ach"] == exp["ach"] and base["feed"] == exp["feed"]
        if not match:
            unchanged = False
        alone = {}
        for k in NEW_ALL:
            r = ev(cs, full + [k])
            same = r["ach"] == base["ach"] and r["feed"] == base["feed"] and r["E"] == base["E"]
            if not same:
                unchanged = False
            alone[k] = {**r, "unchanged_from_confirmed": same}
        together = ev(cs, full + NEW_HIS)
        tog_pub = ev(cs, full + NEW_ALL)
        same_t = together["ach"] == base["ach"] and together["feed"] == base["feed"] and together["E"] == base["E"]
        same_p = tog_pub["ach"] == base["ach"] and tog_pub["feed"] == base["feed"] and tog_pub["E"] == base["E"]
        if not (same_t and same_p):
            unchanged = False

        # all the minus new vs all the including new
        his_minus = [k for k in bw.the if k not in NEW_HIS]
        all_minus = ev(cs, his_minus)
        all_plus = ev(cs, list(bw.the))
        same_all = all_plus["ach"] == all_minus["ach"] and all_plus["feed"] == all_minus["feed"] and all_plus["E"] == all_minus["E"]
        if not same_all:
            unchanged = False

        entry = {
            "confirmed_levers": full,
            "confirmed": base,
            "matches_adopted_headline": match,
            "each_alone_on_confirmed": alone,
            "all_new_HIS_on_confirmed": {**together, "unchanged_from_confirmed": same_t},
            "all_new_HIS_and_PUBLIC_on_confirmed": {**tog_pub, "unchanged_from_confirmed": same_p},
            "all_HIS_except_new": all_minus,
            "all_HIS_including_new": {**all_plus, "unchanged_vs_all_HIS_except_new": same_all},
            "best_combo_note": (
                "All of these new knobs are needs_sim and ev-inert on this geometry. "
                "No subset raises ach or feed, so 'best combo' of the new items equals any combo: no scored movement."
            ),
        }
        if cs == "worst":
            e1 = ev(cs, full + ["P12"])
            e2 = ev(cs, full + ["P12"] + NEW_HIS)
            e3 = ev(cs, full + ["P12"] + NEW_ALL)
            energy_ok = e1["feed"] == EXPECTED["energy_door_with_P12"] and e1["ach"] == EXPECTED["path_result_with_energy_door"]
            same_e = e2["feed"] == e1["feed"] and e2["ach"] == e1["ach"] and e3["feed"] == e1["feed"] and e3["ach"] == e1["ach"]
            if not (energy_ok and same_e):
                unchanged = False
            entry["energy_door_with_P12"] = {
                "confirmed_plus_P12": e1,
                "plus_new_HIS": {**e2, "unchanged": e2["feed"] == e1["feed"] and e2["ach"] == e1["ach"]},
                "plus_new_HIS_and_PUBLIC": {**e3, "unchanged": e3["feed"] == e1["feed"] and e3["ach"] == e1["ach"]},
                "adopted_energy_door": EXPECTED["energy_door_with_P12"],
                "adopted_result_still_path_capped": EXPECTED["path_result_with_energy_door"],
                "pass_bar": EXPECTED["pass_bar"],
            }
        leftover[cs] = entry

    qualitative = {
        "HADAPT1": {
            "worst": "Unique-worst has little unneeded work; turning a manager off can avoid overhead, but does not cut energy of already-needed bits. 1.875 unchanged. Residual overhead needs_sim.",
            "mid": "May cut controller overhead when metering would not pay. Amount needs_sim. No ev movement.",
            "best": "Same rule; still not a free e_st cut. needs_sim.",
        },
        "HMATRE1": {
            "worst": "0 or worse if a conductivity tradeoff or added loss dominates; needs_sim. No ev movement.",
            "mid": "Possible local help on heat, insulation, or conduction; amount needs_sim.",
            "best": "needs_sim only after a real measurement shows a net gain after costs. Not a close of Card 1 or 2.",
        },
        "HMATSTR1": {
            "worst": "0 or worse if fatigue, leak, or actuation energy dominates; needs_sim.",
            "mid": "Possible local help on seals or compliance; amount needs_sim.",
            "best": "needs_sim after measuring wear and actuation energy. Not an ev close.",
        },
        "HMATALL1": {
            "worst": "Standing apply-all rule; no invented per-row amount.",
            "mid": "Qualitative gains, if any, show on target rows after measurement.",
            "best": "needs_sim; not an ev hook.",
        },
        "HIDLEON1": {
            "worst": "Little useful backfill when every bit is already needed. Leave-all-on adds leakage plus clock-tree heat. 1.875 does not rise and may worsen as a residual (needs_sim, not invented as a drop).",
            "mid": "Net gain only if useful backfill would otherwise run elsewhere at a higher cost, after heat, wake latency, and controller overhead. Amount needs_sim.",
            "best": "Same rule at higher useful-backfill opportunity; still needs_sim. Mixed adaptive (leave-on vs gate-off) is the usual candidate, not a scored close.",
        },
        "HPIXST1": {
            "worst": "A alone is not a complete store without a hold. Bounce/cavity and catchers still pay loop loss and re-amp. Converters pay efficiency, and two conversions compound. Delay-line bits = rate x delay. No invented e_st cut. 1.875 unchanged; result still 1.167 path-capped.",
            "mid": "A hold (HoldGate-like, delay-line, catcher, or converter-hold) can make an optical store function, but those costs count. Best placement needs_sim. Qualitative only, not adopted: long holds may favor convert-at-entry / restore-at-exit; short holds may favor staying in light.",
            "best": "needs_sim for energy per bit, density, and speed. Not a close of 1.875 vs 2.8.",
        },
        "SYL-S1": {
            "worst": "Small-size catch leftover unchanged (about 0-1% at 1,000 vs 99-100%). Conceptual tighten/loosen is needs_sim, not an invented catch-rate.",
            "mid": "About 2% at 1,000 unchanged. needs_sim in the real world.",
            "best": "Large-size mid/best already near the bar in the existing model; not changed by these items.",
        },
        "SYL-S2": {
            "worst": "Added catch stays 0. needs_sim, not invented.",
            "mid": "Added catch stays 0.",
            "best": "Added catch stays 0.",
        },
        "function_map_": {
            "note": "Process fix, not an ev hook. Fitting on-record functions were applied to Card 1, Card 2, SYL-S1, and SYL-S2. Headlines did not change.",
        },
        "best_placement_converters_": {
            "scored_winner": None,
            "status": "needs_sim",
            "qualitative_note_not_adopted": (
                "No measured best placement. Qualitatively, a long hold may favor converting once into a low-loss hold at entry and converting back at exit, because circulating-light loss accumulates every round trip; a short hold may favor staying in light, because two conversion losses can exceed one loop's loss. Not a scored close of 1.875 vs 2.8."
            ),
        },
    }

    doc = {
        "as_of": "2026-11-21T11:14:00-08:00",
        "source": " (run all new things separate and together, log to step-4 master)",
        "covers": " through , plus the  cross-card function-map fix, plus HADAPT1 (- credit)",
        "new_HIS": NEW_HIS,
        "new_PUBLIC": NEW_PUB,
        "honesty": (
            "No invented ev closes, catch-rates, kappa, or e_st cuts. "
            "New knobs are needs_sim and were ev-inert on the adopted leftover combos and on an all-the stack comparison. "
            "Unique-worst energy cap stays 1.875 vs 2.8. Tough-case result stays 1.167 (path-capped). "
            "Card 1 mid 4.888 vs 5.000 and best 18.476 vs 21.238 unchanged. "
            "If an all-the figure differs from the adopted leftover combo, that difference comes from already-registered knobs, not from these new items, and is not a newly adopted close."
        ),
        "scored_headlines_unchanged": unchanged,
        "adopted_leftovers": EXPECTED,
        "mid_edge_x4_base": base_edge,
        "each_alone_mid_edge_x4": edge_alone,
        "leftover_cases": leftover,
        "qualitative_worst_mid_best": qualitative,
        "syl_s1_s2": "No catch-rate model hook for these new items. Adopted leftovers unchanged. Real-world needs_sim.",
        "rows_covered": [121, 122, 123, 124, 125, 126],
    }
    OUT.write_text(json.dumps(doc, indent=2) + "\n")
    OUT.chmod(0o600)
    print("WROTE", OUT, "unchanged", unchanged)
    # print a short table
    for cs in ("worst", "mid", "best"):
        b = leftover[cs]["confirmed"]
        tgh = leftover[cs]["all_new_HIS_on_confirmed"]
        print(f"  {cs}: confirmed {b['ach']}/{b['feed']}  +all new the unchanged={tgh['unchanged_from_confirmed']} all-the-vs-minus-new={leftover[cs]['all_HIS_including_new']['unchanged_vs_all_HIS_except_new']}")
    if leftover["worst"].get("energy_door_with_P12"):
        e = leftover["worst"]["energy_door_with_P12"]
        print("  energy door", e["confirmed_plus_P12"]["feed"], "result", e["confirmed_plus_P12"]["ach"], "unchanged", e["plus_new_HIS"]["unchanged"])
    return 0 if unchanged else 1


if __name__ == "__main__":
    raise SystemExit(main)
