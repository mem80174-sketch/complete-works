#!/usr/bin/env python3
"""A7 (inventor pick 17 Nov 2026, : 'decide after sims').
Compare: every tier distinct (current) vs a few standard tower ratings (round-down, thermally safe), using EXISTING model data only:
base_cells.json (12 cells x C/M/P = 36 tower configs) and the existing ev() on the COPY of the merged model (work-a13-levers; no model file edited).
A 'tower rating' here = the tower's bit width (the model's per-line lane rate stays a line setting).
No cost per tower or per SKU exists in the files, and no spare-rate policy; none is invented: spares are reported as pooled-spare pools (SKU count)
and the rule 'at least one spare unit per SKU per site', not as dollar or unit counts."""
import json, sys, itertools, statistics
from pathlib import Path
H = Path(__file__).resolve().parents[1]
sys.argv = [sys.argv[0]]
import importlib.util
spec = importlib.util.spec_from_file_location("a13", H/"sims/a13_gen1_levers_run_2026_11_17.py"); a13 = importlib.util.module_from_spec(spec); spec.loader.exec_module(a13)
Gmod = a13.Gmod; WORK = a13.WORK
Gmod["load_work"](WORK); Gw, _, W = Gmod["WORKS"][WORK]; g = Gw["g"]
cells = Gmod["load_cells"](WORK, "base_cells")
configs = []
for key, c in cells.items():
    gen, lv, tier = key.split("|")
    kn = {k: v for k, v in c["v6_knobs"].items() if k not in ("endpoint_pitch_um", "io_area_frac")}
    K, f, gW0, cap0 = Gw["run"](gen, lv, tier, kn); K = dict(K)
    for k, v in kn.items():
        if k in ("inlet", "margin", "around", "topP", "shape", "loss_cut"): K[k] = v
    for line in "CMP":
        v = c["v6"][line]
        g["GPU"][gen] = c["gpu_W"]; g["GPU_FLUX"][gen] = c["gpu_W"]/1600
        g["_C"].clear(); a13.set_seed(g, 3203)
        x = g["ev"](line, v["bits"], gen, K, stacks=4)
        configs.append(dict(key=key, gen=gen, level=lv, tier=tier, line=line, bits=v["bits"], rate=v["rate"], n=v["n"], per_tower_TBs=v["per_tower"],
                            pkg_kW=v["pkg_kW"], stored_margin=v["margin"], ev_margin=x["margin"], ev_instack=x["instack"], ev_ok=bool(x["ok"]), K=K))
mism = [(c["key"], c["line"], c["stored_margin"], c["ev_margin"]) for c in configs if abs(c["stored_margin"] - c["ev_margin"]) > 0.15]
print("configs", len(configs), "margin mismatches vs stored base_cells (>0.15 pts):", len(mism), mism[:6])

def best_set(vals_w, k):
    """choose k standard widths (from existing widths) minimising total weighted round-down loss; weights = n * per-bit TB/s share."""
    vals = sorted(set(v for v, _ in vals_w)); best = None
    for S in itertools.combinations(vals, k):
        if S[0] != vals[0]: continue            # lowest must exist so nobody has nothing to round down to
        loss = 0.0
        for v, wgt in vals_w:
            s = max(x for x in S if x <= v); loss += wgt * (v - s) / v
        if best is None or loss < best[0]: best = (loss, S)
    return best[1]

res = {}
for gen in ("Gen-1", "Gen-2"):
    cs = [c for c in configs if c["gen"] == gen]
    vals_w = [(c["bits"], c["n"]) for c in cs]
    own = sorted(set(c["bits"] for c in cs))
    res[gen] = dict(distinct_widths_today=len(own), configs=len(cs))
    for k in (3, 4, 5, 6):
        S = best_set(vals_w, k)
        rows = []
        for c in cs:
            s = max(x for x in S if x <= c["bits"])
            K = dict(c["K"]); g["GPU"][gen] = cells[c["key"]]["gpu_W"]; g["GPU_FLUX"][gen] = cells[c["key"]]["gpu_W"]/1600
            g["_C"].clear(); a13.set_seed(g, 3203)
            x = g["ev"](c["line"], s, gen, K, stacks=4)
            ru = min([y for y in S if y >= c["bits"]] or [None], key=lambda z: (z is None, z)) if any(y >= c["bits"] for y in S) else None
            ry = None
            if ru is not None and ru != c["bits"]:
                g["_C"].clear(); a13.set_seed(g, 3203); ry = g["ev"](c["line"], ru, gen, K, stacks=4)
            rows.append(dict(key=c["key"], line=c["line"], own_bits=c["bits"], std_bits=s, n=c["n"], throughput_loss_pct=round(100*(c["bits"]-s)/c["bits"], 2),
                             margin_own=c["ev_margin"], margin_std=x["margin"], instack_own=c["ev_instack"], instack_std=x["instack"],
                             pkg_kW_change_pct=round(100*(x["instack"]-c["ev_instack"])*c["n"]/(c["pkg_kW"]*1000), 2),
                             round_up_bits=ru, round_up_ok=(None if ry is None else bool(ry["ok"])), round_up_margin=(None if ry is None else ry["margin"])))
        losses = [r["throughput_loss_pct"] for r in rows]
        wl = sum(r["throughput_loss_pct"]*r["n"]*r["own_bits"] for r in rows) / sum(r["n"]*r["own_bits"] for r in rows)
        res[gen][f"k{k}"] = dict(standard_widths=list(S), pools=k, loss_median_pct=statistics.median(losses), loss_max_pct=max(losses), loss_weighted_pct=round(wl, 2),
                                 configs_with_zero_loss=sum(1 for l in losses if l == 0),
                                 all_thermally_ok_round_down=all(r["margin_std"] >= r["margin_own"] - 1e-9 for r in rows),
                                 min_margin_gain_pts=min(r["margin_std"]-r["margin_own"] for r in rows), median_margin_gain_pts=statistics.median(r["margin_std"]-r["margin_own"] for r in rows),
                                 pkg_heat_drop_median_pct=statistics.median(r["pkg_kW_change_pct"] for r in rows),
                                 round_up_cases=sum(1 for r in rows if r["round_up_ok"] is not None), round_up_fail=sum(1 for r in rows if r["round_up_ok"] is False),
                                 rows=rows)
tot = dict(configs=len(configs), distinct_widths_today=len(set((c["gen"], c["bits"]) for c in configs)))
for k in (3, 4, 5, 6): tot[f"pools_k{k}"] = 2 * k
out = dict(title="A7 tower-rating comparison (existing model data only)", seed=3203, total=tot, by_gen=res, margin_mismatches=len(mism),
           not_modelled="No cost per tower or SKU and no spare-rate policy exist in the files; spares are shown as pools (one per SKU) only. Cost effect of fewer SKUs is NOT estimated.")
(H/"results/a7_tower_ratings_2026_11_17.json").write_text(json.dumps(out, indent=1, default=str))
print(json.dumps({g_: {k: (v if not isinstance(v, dict) else {a: b for a, b in v.items() if a != "rows"}) for k, v in d.items()} for g_, d in res.items()}, indent=1, default=str))
