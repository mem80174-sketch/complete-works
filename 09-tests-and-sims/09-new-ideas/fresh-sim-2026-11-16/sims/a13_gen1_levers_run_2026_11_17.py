#!/usr/bin/env python3
"""A13 (inventor pick, 17 Nov 2026, : 'all four, one run').
Gen-1 relief levers from CONCEPT 31 item R40, run together at the scale-extreme widths 8,192 / 12,288 / 16,384 bits.
Uses a COPY of the merged model (work-a13-levers, byte-identical to work-merged at start); base_v6.py / ceiling_v4.py are not edited.
Levers are applied only as knob changes that the existing model already has; levers with no term in the model get NO credit (reported, not invented).
  L1 passive thermosyphon + assist (R1,R2): no heat-ceiling term in the model (an external loop; the model's SIGNAL pump fraction is power only).
       The only model term tied to R2 is the predictive setpoint from the activity signal: margin 0.15 -> 0.10 (existing PRED_MARGIN, S2 assumption).
  L2 outboard foam-glass shield (R3): no term in the model (no ambient/outboard leak path). No credit.
  L3 cooler loop (R12): inlet knob. Baseline Gen-1 'today' cell is already at 30 C, so the 30-35 C loop is not a further lever; colder inlets are scanned.
  L4 two-sided cooling (Sec 23.11): existing base_v6 move, about -4 C inlet equivalent (30 -> 26).
Seed 3203, same call pattern as scale_extremes_2026_11_17.py (Gen-1 high-width rows only)."""
from __future__ import annotations
import json, math, statistics, hashlib, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]
src = (H / "sims" / "cmp_rack_x.py").read_text().split("\nif __name__")[0]
Gmod = {"__file__": str(H / "sims" / "cmp_rack_x.py"), "__name__": "cmp_rack_x"}
exec(compile(src, str(H / "sims" / "cmp_rack_x.py"), "exec"), Gmod)
SEED = 3203; SV = 0.2584
GPU_CASES = [dict(id="gpu60_t5bA", raw=60, apply_sv=False), dict(id="gpu130_T1", raw=130, apply_sv=True), dict(id="gpu600_T2", raw=600, apply_sv=True)]
WORK = "work-a13-levers"

def set_seed(g, seed):
    try: import numpy as np
    except ImportError: return
    for name, m in list(sys.modules.items()):
        if name in ("redesign", "simulate") and hasattr(m, "rng"): m.rng = np.random.default_rng(seed)
    if "_C" in g: g["_C"].clear()

def main():
    Gmod["load_work"](WORK)
    Gw, _, W = Gmod["WORKS"][WORK]; g = Gw["g"]
    cells = Gmod["load_cells"](WORK, "base_cells")
    c = cells["Gen-1|Value|T2 Workstation"]
    extra = {k: c["v6_knobs"][k] for k in ("inlet", "margin", "around", "topP", "shape") if k in c["v6_knobs"]}
    def knobs(around):
        e = dict(extra); e["around"] = around; e["topP"] = 0; e["intercept"] = None
        K, f, gW0, cap0 = Gw["run"]("Gen-1", "Value", "T2 Workstation", e)
        K = dict(K); K["around"] = around; K["topP"] = 0; K["intercept"] = None
        if c["v6_knobs"].get("shape"): K["shape"] = c["v6_knobs"]["shape"]
        return K
    widths = [8192, 12288, 16384]; arounds = [1, 2, 4, 24, 48]
    K1 = knobs(1)
    print("baseline Gen-1 knobs:", {k: v for k, v in K1.items() if k != "g1fixed"}, flush=True)
    SCEN = {
      "S0 baseline": {},
      "L1 predictive setpoint (margin 0.10; thermosyphon + assist have no model term)": {"margin": 0.10},
      "L2 foam-glass shield (no model term)": {},
      "L3 cooler loop 30 C (already the baseline)": {"inlet": 30},
      "L3b loop 26 C (colder than baseline, below the 30-35 C chiller-free loop)": {"inlet": 26},
      "L4 two-sided cooling (inlet 30 -> 26 equivalent)": {"inlet": K1["inlet"] - 4},
      "ALL FOUR (modelled terms: margin 0.10 + two-sided; L2 and passive loop zero credit)": {"margin": 0.10, "inlet": K1["inlet"] - 4},
    }
    rows = []
    for gc in GPU_CASES:
        gW = gc["raw"] * (1 - SV) if gc["apply_sv"] else float(gc["raw"])
        g["GPU"]["Gen-1"] = gW; g["GPU_FLUX"]["Gen-1"] = gW / 1600; g["_C"].clear()
        for around in arounds:
            Kb = knobs(around)
            g["GPU"]["Gen-1"] = gW; g["GPU_FLUX"]["Gen-1"] = gW / 1600
            for sname, mod in SCEN.items():
                K = dict(Kb); K.update(mod)
                set_seed(g, SEED)
                for w in widths:
                    for line in "CMP":
                        x = g["ev"](line, w, "Gen-1", K, stacks=4)
                        rows.append(dict(scen=sname, gpu=gc["id"], around=around, bits=w, line=line, ok=bool(x["ok"]), margin=x["margin"], instack=x["instack"], pkg_W=x["pkg_W"], worst=x["worst"], pitch=x["pitch"]))
    # reproduce saved baseline
    saved = {(r["around"], r["bits"], r["line"], r["gpu_id"]): r for r in json.loads((H/"results/scale_extremes_2026_11_17.json").read_text())["ev_rows"] if r["gen"] == "Gen-1" and r["bits"] in widths}
    diffs = 0
    for r in rows:
        if r["scen"] == "S0 baseline":
            s = saved[(r["around"], r["bits"], r["line"], r["gpu"])]
            if s["ok"] != r["ok"] or abs((s["margin"] or 0) - (r["margin"] or 0)) > 1e-9 or abs(s["pkg_W"] - r["pkg_W"]) > 1e-6: diffs += 1
    print("baseline reproduction differences vs saved 1,080-call run:", diffs, flush=True)
    # break-even inlet (integer C) per width/line, around=1, gpu60, at margin .15 and .10
    be = {}
    gW = 60.0; g["GPU"]["Gen-1"] = gW; g["GPU_FLUX"]["Gen-1"] = gW / 1600; g["_C"].clear()
    Kb = knobs(1)
    for marg in (0.15, 0.10):
        for w in widths:
            for line in "CMP":
                found = None; worst_other = None
                for inlet in range(30, -61, -1):
                    K = dict(Kb); K["margin"] = marg; K["inlet"] = inlet; g["_C"].clear(); set_seed(g, SEED)
                    x = g["ev"](line, w, "Gen-1", K, stacks=4)
                    if x["ok"]: found = inlet; break
                # if not found, say why at inlet 30: margin vs other limit
                K = dict(Kb); K["margin"] = marg; K["inlet"] = 30; g["_C"].clear(); set_seed(g, SEED); x30 = g["ev"](line, w, "Gen-1", K, stacks=4)
                be[f"{marg}|{w}|{line}"] = dict(margin=marg, bits=w, line=line, min_inlet_C=found, margin_at_30C=x30["margin"], link_pitch_ok=bool(x30["pitch"] >= 0), worst_dBm=x30["worst"], pitch=x30["pitch"])
    # summarise
    summ = {}
    for sname in SCEN:
        sub = [r for r in rows if r["scen"] == sname]
        summ[sname] = dict(n=len(sub), ok=sum(r["ok"] for r in sub),
            by_width={str(w): dict(ok=sum(r["ok"] for r in sub if r["bits"] == w), n=sum(1 for r in sub if r["bits"] == w),
                       median_margin=statistics.median(r["margin"] for r in sub if r["bits"] == w)) for w in widths})
    out = dict(title="A13 Gen-1 relief levers, one run (inventor pick 17 Nov 2026, )", seed=SEED, baseline_knobs={k: v for k, v in K1.items() if k != "g1fixed"},
               baseline_reproduction_differences=diffs, n_calls=len(rows), scenarios=summ, break_even=be, rows=rows,
               note="margin = percent below the heat ceiling after the model's required spare margin is applied separately: ok needs margin >= 100*margin_knob. Negative margin = heat over the ceiling.")
    (H / "results" / "a13_gen1_levers_2026_11_17.json").write_text(json.dumps(out, indent=1, default=str))
    print(json.dumps(summ, indent=1))
    for k, v in be.items(): print(k, v["min_inlet_C"], v["margin_at_30C"], v["pitch"], v["worst_dBm"])

if __name__ == "__main__":
    main()
