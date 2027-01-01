#!/usr/bin/env python3
""" store-placement loss-map from ON-RECORD figures only. No new ev()."""
from __future__ import annotations
import json
from pathlib import Path

PATH_CAP = 1.167
STORE_FEED = 1.198
STORE_FEED_GENEROUS = 1.258
ENERGY_DOOR = 1.875
ENERGY_DOOR_PASS = 2.8
ETA_RT = {"worst": 0.70, "mid": 0.85, "best": 0.92}
HPEND1_REC_FRAC = {"worst": 0.05, "mid": 0.20, "best": 0.40}

def main() -> None:
    W = Path(__file__).resolve().parent
    nodes = [
        {"rank_tightest": 1, "node": "path", "on_record_figure": PATH_CAP,
         "note": "Tightest leftover node. Overall tough-case result is path-capped here."},
        {"rank_tightest": 2, "node": "store_feed", "on_record_figure": STORE_FEED,
         "generous_figure": STORE_FEED_GENEROUS,
         "note": "2nd tightest leftover NODE. Not the same thing as store round-trip eta."},
        {"rank_tightest": 3, "node": "energy_inner_door", "on_record_figure": ENERGY_DOOR,
         "pass_bar": ENERGY_DOOR_PASS, "note": "Not the binding overall cap."},
    ]
    out = {
        "as_of": ", America/Los_Angeles",
        "what_this_is": "On-record loss-map for  store placement. Not a new ev(). Not a measured close. Not a headline move.",
        "inventorship": "100% the project. review is not a co-inventor.",
        "leftover_nodes_tightest_first": nodes,
        "eta_rt_floor_unchanged_by_placement": ETA_RT,
        "official_figures_moved": False,
        "verdict": "Direction only. Placement can cut transport loss to or from storage, but the ETA_RT floor still applies. No leftover is closed. No invented ev(). No over-unity. needs_measurement.",
    }
    p = W / "STEP4--STORE-PLACEMENT-LOSS-MAP.json"
    # Do not overwrite the fuller audit JSON if it already exists with more fields.
    if p.exists() and "clarification" in p.read_text():
        print("fuller audit JSON already present; leaving it in place")
        return
    p.write_text(json.dumps(out, indent=2) + "\n")
    p.chmod(0o600)
    print("wrote", p)

if __name__ == "__main__":
    main()
