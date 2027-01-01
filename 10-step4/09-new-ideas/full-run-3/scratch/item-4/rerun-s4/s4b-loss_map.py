#!/usr/bin/env python3
""" loss-map / tightness map from ON-RECORD leftover figures only.

Not a new ev. Not a measured close. Not a headline move.
Uses only already-scored leftovers:
  path cap 1.167, store-feed 1.198 (generous 1.258), energy/inner door 1.875 vs 2.8.
The overall the-only tough-case result is path-capped at 1.167 (on the record).
The binding node is the one with the lowest current throughput figure, because
the overall result cannot exceed the tightest cap.

the instinct (): place the single best piece at the greatest-loss
spot; the owner guesses not the door (near the supply) but further down, likely
store + semi; also match lane sizes; shrink bit/joule "cars" at a condense
point.

Public physics cited only as a BOUND, not as a new score:
  Landauer kT ln(2) at 300 K is a lower bound on energy per irreversible bit
  erasure. Finer "cars" hit energy-per-bit / noise / Landauer-type floors
  and grow overhead. This is not turned into a new leftover number.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

# ---- on-record leftover figures (already scored; not invented this run) ----
PATH_CAP = 1.167
STORE_FEED = 1.198
STORE_FEED_GENEROUS = 1.258
ENERGY_DOOR = 1.875
ENERGY_DOOR_PASS = 2.8

# Public Landauer bound (constraint only; not a leftover score)
K_B = 1.380649e-23  # J/K
T_K = 300.0
LANDAUER_J_PER_BIT = K_B * T_K * math.log(2.0)

NODES = [
    {
        "node": "path",
        "label": "path cap",
        "on_record_figure": PATH_CAP,
        "kind": "ceiling_on_tough_case_result",
        "pass_bar": None,
        "notes": "On-record leftover path cap. The the-only tough-case result is path-capped here.",
    },
    {
        "node": "store_feed",
        "label": "store-feed",
        "on_record_figure": STORE_FEED,
        "generous_figure": STORE_FEED_GENEROUS,
        "kind": "store_feed_wall",
        "pass_bar": None,
        "notes": "On-record store-feed leftover. Slightly above the path cap. Generous already-tested access case is 1.258, still this same leftover.",
    },
    {
        "node": "energy_inner_door",
        "label": "energy / inner door",
        "on_record_figure": ENERGY_DOOR,
        "kind": "door_figure_vs_pass_bar",
        "pass_bar": ENERGY_DOOR_PASS,
        "gap_to_own_pass_bar": round(ENERGY_DOOR_PASS - ENERGY_DOOR, 3),
        "notes": "On-record energy-door figure 1.875 vs pass bar 2.8. Higher than path and store-feed, so this is not the binding cap on the overall tough-case result. It is still short of its own 2.8 bar.",
    },
]

# Tightest = lowest current throughput figure (binding cap on the overall result)
ranked = sorted(NODES, key=lambda n: n["on_record_figure"])
for i, n in enumerate(ranked, 1):
    n["tightness_rank_on_overall_result"] = i  # 1 = tightest / binding

tightest = ranked[0]["node"]
assert tightest == "path"

result = {
    "as_of": ", America/Los_Angeles",
    "what_this_is": "A tightness / loss map of the three already-scored leftovers. It does not invent ev. It does not move official leftover figures. It is not a measured close.",
    "inventorship": "100% the project. review is not a co-inventor.",
    "method": (
        "Compare the on-record leftover figures as caps on the the-only tough-case result. "
        "The overall result cannot exceed the tightest (lowest) cap. "
        "No new ev numbers are created. No unmeasured utilization u is assumed, "
        "so T = C*u*(1-r) is not used to mint a new leftover figure."
    ),
    "on_record_figures_used": {
        "path_cap": PATH_CAP,
        "store_feed": STORE_FEED,
        "store_feed_generous": STORE_FEED_GENEROUS,
        "energy_inner_door": ENERGY_DOOR,
        "energy_inner_door_pass_bar": ENERGY_DOOR_PASS,
    },
    "nodes_ranked_tightest_first": ranked,
    "tightest_node_on_overall_result": "path",
    "tightest_figure": PATH_CAP,
    "second_tightest_node": "store_feed",
    "second_tightest_figure": STORE_FEED,
    "door_is_tightest_on_overall_result": False,
    "design_instinct": {
        "verbatim_guess": ".",
        "door_is_not_the_tightest": True,
        "further_down_is_correct": True,
        "store_and_semi_neighborhood": (
            "Store-feed at 1.198 is the second-tightest node, only slightly above the path at 1.167. "
            "The store+semi guess is in the right neighborhood (further down from the door, at the store/path junction), "
            "but the binding leftover on the overall result is the PATH by a small margin."
        ),
    },
    "placement_verdict": {
        "right_instinct": (
            "Putting the lever at the max-loss / tightest node is the right instinct. "
            "A lever placed only at a non-binding node cannot raise the overall result above the binding cap."
        ),
        "door_only_placement": (
            "Placing the single piece only at the energy/inner door cannot lift the overall tough-case result "
            "above 1.167, because the path is binding. That conclusion uses only on-record figures. No new ev."
        ),
        "best_spot_on_this_map": (
            "The path (1.167) is the tightest node. The store-feed / path junction (store+semi feeding the paths) "
            "sits on the two tightest leftovers (1.167 and 1.198) and is a reasonable place for a single condense piece, "
            "but the path remains the binding cap unless the path itself also improves."
        ),
    },
    "smaller_cars_and_lane_match": {
        "lane_size_matching": (
            "Matching lane sizes to the correct spots is already in the same family as on-record HLANEASN1 / HOPENLANE1. "
            "Those were direction only and did not close 1.167. This pass does not invent a new ev for them."
        ),
        "smaller_cars": (
            "Shrinking bits / joules / 'cars' at a condense point can raise effective utilization u in T = C*u*(1-r), "
            "and can pack more units per spot in a store. u cannot exceed 1. Each pass stays under 100%. "
            "Finer encoding hits physical limits: noise, an energy-per-bit floor, and Landauer-type limits "
            f"(kT ln(2) at 300 K = {LANDAUER_J_PER_BIT:.3e} J per irreversible bit erasure — a bound, not a new score). "
            "Overhead (headers, control, encoding) grows as units get smaller. "
            "Condensing everything at one point can also concentrate heat and loss at that node."
        ),
        "no_honest_numeric_bump": (
            "Current utilization u on the 1.167 leftover is not a measured on-record number. "
            "This script will not assume a value of u in order to mint a new leftover figure. "
            "Therefore no honest on-paper bump to 1.167, 1.875, or 1.198 can be claimed from smaller cars or placement."
        ),
    },
    "paper_figures_after_this_pass": {
        "path_cap": {"value": PATH_CAP, "moved": False},
        "energy_inner_door": {"value": f"{ENERGY_DOOR} vs {ENERGY_DOOR_PASS}", "moved": False},
        "store_feed": {"value": f"{STORE_FEED} / generous {STORE_FEED_GENEROUS}", "moved": False},
        "reason": "No new ev was computed. Official leftover figures stay exactly as already scored. Direction only. needs_measurement for any real close.",
    },
    "landauer_bound_only": {
        "T_K": T_K,
        "kT_ln2_J_per_irreversible_bit": LANDAUER_J_PER_BIT,
        "use": "Constraint on how far 'smaller cars' can be pushed. Not an ev and not a leftover close.",
    },
    "honesty": "No invented ev. No over-unity. No headline move. needs_measurement. CARD1 and CARD2 stay open. Not a filing.",
}

W = Path(__file__).resolve.parent
out = W / "STEP4--LOSS-MAP.json"
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({
    "ok": True,
    "tightest_node": result["tightest_node_on_overall_result"],
    "tightest_figure": result["tightest_figure"],
    "second": result["second_tightest_node"],
    "door_is_tightest": False,
    "figures_moved": False,
    "wrote": str(out),
    "landauer_J": LANDAUER_J_PER_BIT,
}, indent=2))
