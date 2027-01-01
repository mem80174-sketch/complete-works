#!/usr/bin/env python3
"""Organize already-run scale-extremes ev() rows by gen × C/M/P × scale.
Does not edit base_v6.py. Does not invent new physics or SKU wattages.
Cheapest / in-between / best-in-slot remain commercial SKU tiers from the product ladder;
they are not ev() knobs and are not re-labelled onto these rows.
"""
from __future__ import annotations
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16")
SRC = ROOT / "results" / "scale_extremes_2026_11_17.json"
OUT = ROOT / "results" / "tiers_gens_organize_2026_11_17.json"

FOCUS_BITS = (1, 64, 300, 800, 1080, 1024, 2048, 4096, 8192, 16384)
FOCUS_AROUND = (1, 2, 4, 12, 24, 48)

def r2(x, n=3):
    if x is None:
        return None
    return round(float(x), n)

def main():
    d = json.loads(SRC.read_text())
    rows = d["ev_rows"]
    out = {
        "title": "Tier / generation organization of already-run scale-extremes (model only, not SKUs)",
        "time": "17 Nov 2026, after , America/Los_Angeles",
        "source": str(SRC.name),
        "seed": d.get("seed"),
        "ev_n": d["ev_n"],
        "ev_ok": d["ev_ok"],
        "method": "Re-tabulate existing ev() and family() results. No new ev() calls. base_v6.py not edited.",
        "tier_note": (
            "Cheapest / in-between / best-in-slot are commercial SKU tiers already in PRODUCT-LADDER.md. "
            "These ev() rows used work-merged Gen-1/Gen-2 Value T2 Best-cell knobs with around and width overrides. "
            "Do not relabel a row as a cheapest or best-in-slot commercial SKU."
        ),
        "gen_note": (
            "Only Gen-1 and Gen-2 were ev()-screened at the  extremes. "
            "Gen-2.5, Gen-3, and Gen-4 remain projections already on file. Gen-5 remains concept-only, no numbers."
        ),
        "fanless_note": d.get("fanless_note"),
        "quantum_rack_note": d.get("quantum_rack_note"),
        "family_model_floor_note": d.get("family_model_floor_note"),
        "by_gen_line": {},
        "focus_grid": [],
        "infeasible_highlights": [],
        "family_summary": [],
    }

    # counts
    by = defaultdict(lambda: {"n": 0, "ok": 0})
    for r in rows:
        k = f"{r['gen']}|{r['line']}"
        by[k]["n"] += 1
        if r.get("ok"):
            by[k]["ok"] += 1
    out["by_gen_line"] = {k: by[k] for k in sorted(by)}

    # focus grid: 1-tower and 48-tower, named widths, C/M/P, both gens, the 60 W GPU assumption (tiny/laptop class)
    # plus huge-end T2 600 W class if present
    gpus_present = sorted({r["gpu_id"] for r in rows})
    out["gpus_present"] = gpus_present

    def pick(gen, around, bits, line, gpu_id=None):
        cands = [r for r in rows if r["gen"] == gen and r["around"] == around and r["bits"] == bits and r["line"] == line]
        if gpu_id:
            cands = [r for r in cands if r["gpu_id"] == gpu_id]
        return cands

    for gen in ("Gen-1", "Gen-2"):
        for around in FOCUS_AROUND:
            for bits in FOCUS_BITS:
                for line in ("C", "M", "P"):
                    cands = pick(gen, around, bits, line)
                    if not cands:
                        continue
                    # keep one row per gpu
                    for r in cands:
                        out["focus_grid"].append({
                            "gen": gen,
                            "around": around,
                            "bits": bits,
                            "line": line,
                            "gpu_id": r["gpu_id"],
                            "ok": bool(r.get("ok")),
                            "TBs": r2(r.get("TBs"), 4),
                            "pkg_W": r2(r.get("pkg_W"), 2),
                            "wall_W": r2(r.get("wall_W"), 2),
                            "margin_pct": r2(r.get("margin"), 1),
                            "laser_W": r2(r.get("laser_W"), 3),
                        })

    for r in rows:
        if r.get("ok") is False and r.get("bits", 0) >= 8192:
            out["infeasible_highlights"].append({
                "gen": r["gen"], "around": r["around"], "bits": r["bits"],
                "line": r["line"], "gpu_id": r["gpu_id"],
                "margin_pct": r2(r.get("margin"), 1),
                "pkg_W": r2(r.get("pkg_W"), 2),
            })

    for r in d.get("family") or []:
        out["family_summary"].append({
            "gen": r.get("gen"),
            "around": r.get("around"),
            "cap_W": r.get("cap_W"),
            "gpu_id": r.get("gpu_id"),
            "feasible": r.get("feasible"),
            "width": r.get("width") or r.get("bits") or r.get("best_bits"),
            "line": r.get("line") or r.get("best_line"),
            "TBs": r.get("TBs") or r.get("P") or r.get("best_TBs"),
            "pkg_W": r.get("pkg_W") or r.get("best_pkg_W"),
        })

    # compact key points already used in reports
    def one(name, **kw):
        cands = [r for r in rows if all(r.get(k) == v for k, v in kw.items())]
        return {"name": name, "n": len(cands), "row": ({
            "gen": cands[0]["gen"], "around": cands[0]["around"], "bits": cands[0]["bits"],
            "line": cands[0]["line"], "gpu_id": cands[0]["gpu_id"], "ok": cands[0]["ok"],
            "TBs": r2(cands[0].get("TBs"), 4), "pkg_W": r2(cands[0].get("pkg_W"), 2),
            "wall_W": r2(cands[0].get("wall_W"), 2), "margin_pct": r2(cands[0].get("margin"), 1),
        } if cands else None)}

    out["key_points"] = [
        one("tiny_g2_1t_1bit_P_gpu60", gen="Gen-2", around=1, bits=1, line="P", gpu_id="gpu60_t5bA"),
        one("laptop_g2_1t_1080_P_gpu60", gen="Gen-2", around=1, bits=1080, line="P", gpu_id="gpu60_t5bA"),
        one("laptop_g2_1t_1024_P_gpu60", gen="Gen-2", around=1, bits=1024, line="P", gpu_id="gpu60_t5bA"),
        one("laptop_g2_1t_16384_P_gpu60", gen="Gen-2", around=1, bits=16384, line="P", gpu_id="gpu60_t5bA"),
        one("g1_1t_8192_P_gpu60", gen="Gen-1", around=1, bits=8192, line="P", gpu_id="gpu60_t5bA"),
        one("g1_1t_16384_P_gpu60", gen="Gen-1", around=1, bits=16384, line="P", gpu_id="gpu60_t5bA"),
        one("huge_g2_48t_16384_P", gen="Gen-2", around=48, bits=16384, line="P"),
    ]

    # huge may have multiple gpus — keep all in a list
    huge = [r for r in rows if r["gen"]=="Gen-2" and r["around"]==48 and r["bits"]==16384]
    out["huge_16384_48t"] = [{
        "line": r["line"], "gpu_id": r["gpu_id"], "ok": r["ok"],
        "TBs": r2(r.get("TBs"), 3), "pkg_W": r2(r.get("pkg_W"), 1),
        "wall_W": r2(r.get("wall_W"), 1), "margin_pct": r2(r.get("margin"), 1),
    } for r in huge]

    OUT.write_text(json.dumps(out, indent=2))
    print(f"wrote {OUT} focus={len(out['focus_grid'])} infeas={len(out['infeasible_highlights'])}")
    print("by_gen_line", json.dumps(out["by_gen_line"]))
    print("key_points:")
    for k in out["key_points"]:
        print(" ", k["name"], k["row"])
    print("huge count", len(out["huge_16384_48t"]))

if __name__ == "__main__":
    main()
