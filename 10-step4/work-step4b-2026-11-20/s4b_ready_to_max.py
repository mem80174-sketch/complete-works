#!/usr/bin/env python3
"""Step-4 ready-to-max harness.

Default: --status (prints READY-TO-MAX; does not run the max).
--check: confirm HS1/HS2 are registered and add no invented numbers.
--run: reserved. Refuses unless project has given the go and both
       --i-confirm-go and env DESIGN_STEP4_MAX_GO=1 are set.

This staging does not invent results. Model only — not proof.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve.parent
KNOBS = HERE / "STEP4-READY-TO-MAX-KNOBS.json"
STATUS = HERE / "STEP4-READY-TO-MAX-2026-11-20.md"
BW = HERE / "s4b_bwlevers.py"


def load_bw:
    spec = importlib.util.spec_from_file_location("s4b_bwlevers", str(BW))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def cmd_status:
    kn = json.loads(KNOBS.read_text)
    print("STEP 4 STATUS: READY-TO-MAX (not yet maxed)")
    print(f"as_of: {kn.get('as_of')}")
    print(f"requested_by: {kn.get('requested_by')}")
    print("default_future_max_bandwidth_knobs:",
          " ".join(kn["default_future_max_bandwidth_knobs"]))
    print("HS1/HS2, HD1A-HD1L, HC2A-HC2D, HC3, HC4A-HC4F, HC5, HD7, HAB, and HPL1 folded in as the knobs; needs_sim=True; no numbers assigned.")
    print("D1 answered with the approach (HD1A-L); public D1 levers not chosen. D7 answered (HD7). D2-D6 and D8-D10 still unapplied.")
    print(": Just don't run step4 — observed; full max has not been run.")
    print("Sealed S1-S5 excluded from the default future-max set.")
    print("No new results are claimed. The full max has not been run.")
    print(f"status_file: {STATUS}")
    print(f"knob_registry: {KNOBS}")
    print("To run the max later: only after project gives the go.")
    return 0


def cmd_check:
    bw = load_bw
    kn = json.loads(KNOBS.read_text)
    assert kn["status"] == "READY-TO-MAX" and kn["not_yet_maxed"] is True
    assert "HS1" in bw.LEV and "HS2" in bw.the
    for k in ("HD1A", "HD1B", "HD1C", "HD1D", "HD1E", "HD1F", "HD1G", "HD1H", "HD1I", "HD1J", "HD1K", "HD1L", "HC2A", "HC2B", "HC2C", "HC2D", "HC3", "HC4A", "HC4B", "HC4C", "HC4D", "HC4E", "HC4F", "HC5", "HD7", "HAB", "HPL1"):
        assert k in bw.LEV and k in bw.the and k in bw.FUTURE_MAX_DEFAULT
    assert bw.FUTURE_MAX_DEFAULT == kn["default_future_max_bandwidth_knobs"]
    assert "S1" in bw.FUTURE_MAX_EXCLUDE and "S2" in bw.FUTURE_MAX_EXCLUDE
    base = bw.ev("mid", 128, 8, "edge x4", 14, frozenset)
    the = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"HS1", "HS2"}))
    assert base and the and the["needs_sim"] is True
    assert the["unquantified"] == ["HS1", "HS2"]
    assert the["ach"] == base["ach"], "HS1/HS2 must not invent a numeric effect"
    d1 = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"HD1A", "HD1B", "HD1C", "HD1D", "HD1E", "HD1F", "HD1G", "HD1H", "HD1I", "HD1J", "HD1K", "HD1L"}))
    assert d1["needs_sim"] is True and d1["unquantified"] == ["HD1A", "HD1B", "HD1C", "HD1D", "HD1E", "HD1F", "HD1G", "HD1H", "HD1I", "HD1J", "HD1K", "HD1L"]
    assert d1["ach"] == base["ach"], "HD1A-L must not invent a numeric effect"
    c2 = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"HC2A", "HC2B", "HC2C", "HC2D"}))
    assert c2["needs_sim"] is True and c2["unquantified"] == ["HC2A", "HC2B", "HC2C", "HC2D"]
    assert c2["ach"] == base["ach"], "HC2A-D must not invent a numeric effect"
    c3 = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"HC3"}))
    assert c3["needs_sim"] is True and c3["unquantified"] == ["HC3"]
    assert c3["ach"] == base["ach"], "HC3 must not invent a numeric effect"
    c4 = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"HC4A", "HC4B", "HC4C", "HC4D", "HC4E", "HC4F"}))
    assert c4["needs_sim"] is True and c4["unquantified"] == ["HC4A", "HC4B", "HC4C", "HC4D", "HC4E", "HC4F"]
    assert c4["ach"] == base["ach"], "HC4A-F must not invent a numeric effect"
    c5 = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"HC5"}))
    assert c5["needs_sim"] is True and c5["unquantified"] == ["HC5"]
    assert c5["ach"] == base["ach"], "HC5 must not invent a numeric effect"
    d7 = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"HD7"}))
    assert d7["needs_sim"] is True and d7["unquantified"] == ["HD7"]
    assert d7["ach"] == base["ach"], "HD7 must not invent a numeric effect"
    d1l = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"HD1L"}))
    assert d1l["needs_sim"] is True and d1l["unquantified"] == ["HD1L"]
    assert d1l["ach"] == base["ach"], "HD1L must not invent a numeric effect"
    hab = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"HAB"}))
    assert hab["needs_sim"] is True and hab["unquantified"] == ["HAB"]
    assert hab["ach"] == base["ach"], "HAB must not invent a numeric effect"
    hpl1 = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"HPL1"}))
    assert hpl1["needs_sim"] is True and hpl1["unquantified"] == ["HPL1"]
    assert hpl1["ach"] == base["ach"], "HPL1 must not invent a numeric effect"
    # sealed S1 must not apply when HS1 is also present
    mixed = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"S1", "HS1"}))
    sealed = bw.ev("mid", 128, 8, "edge x4", 14, frozenset({"S1"}))
    assert mixed["ach"] == base["ach"]
    assert sealed["ach"] != base["ach"] or sealed["feed"] != base["feed"] or sealed["E"] != base["E"]
    print("CHECK OK: HS1/HS2, HD1A-L, HC2A-D, HC3, HC4A-F, HC5, HD7, HAB, and HPL1 registered, needs_sim, no invented numbers, sealed S1/S2 excluded from default, historical sealed path still replayable when HS1/HS2 are absent.")
    return 0


def cmd_run(confirm: bool):
    if not confirm or os.environ.get("DESIGN_STEP4_MAX_GO") != "1":
        print(
            "REFUSED: the full max is not authorized in this staging. "
            "Status is READY-TO-MAX, not yet maxed. "
            ": Just don't run step4. "
            "After project gives a later go, re-run with --run --i-confirm-go "
            "and DESIGN_STEP4_MAX_GO=1. No results were produced.",
            file=sys.stderr,
        )
        return 2
    print(
        "GO flag present, but this build of the harness is the staging "
        "stub only. A future update should execute the procedure in "
        "STEP4-READY-TO-MAX-2026-11-20.md. No results were produced.",
        file=sys.stderr,
    )
    return 3


def main(argv=None):
    ap = argparse.ArgumentParser(description="Step-4 ready-to-max harness")
    ap.add_argument("--status", action="store_true", help="print status (default)")
    ap.add_argument("--check", action="store_true", help="validate knob wiring")
    ap.add_argument("--run", action="store_true", help="reserved; refuses until go")
    ap.add_argument("--i-confirm-go", action="store_true", dest="confirm",
                    help="required with --run after project gives the go")
    args = ap.parse_args(argv)
    if args.run:
        return cmd_run(args.confirm)
    if args.check:
        return cmd_check
    return cmd_status


if __name__ == "__main__":
    sys.exit(main)
