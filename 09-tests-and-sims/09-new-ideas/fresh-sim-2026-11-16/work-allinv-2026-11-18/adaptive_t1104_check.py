#!/usr/bin/env python3
""": adaptive main-brain count (3 / 2 / 1) vs fixed 3, worst / middle / best; switching overhead and its break-even."""
import json, sys
from adaptive_model import *
out = {"modeled": True, "cases": {}}
G = True
for case in ("worst", "middle", "best"):
    row = {p: avg(p, case) for p in ("fixed3", "fixed2", "fixed1", "adaptive", "oracle")}
    f3 = row["fixed3"]["score"]
    for p in row: row[p]["gain_vs_fixed3_pct"] = round(100 * (f3 / row[p]["score"] - 1), 2)
    row["switch_cost_sensitivity"] = {str(S): dict(score=round(avg("adaptive", case, S=S, graceful=G)["score"], 3), gain_pct=round(100 * (f3 / avg("adaptive", case, S=S, graceful=G)["score"] - 1), 2), switches=round(avg("adaptive", case, S=S, graceful=G)["switches"], 1)) for S in (0.0, 2.0, 5.0, 10.0, 20.0, 40.0)}
    row["hard_pause_sensitivity"] = {str(S): dict(gain_pct=round(100 * (f3 / avg("adaptive", case, S=S, graceful=False)["score"] - 1), 2)) for S in (0.0, 2.0, 5.0)}
    out["cases"][case] = {k: (v if isinstance(v, dict) and k in ("switch_cost_sensitivity", "hard_pause_sensitivity") else {a: round(b, 3) for a, b in v.items()}) for k, v in row.items()}
json.dump(out, open("adaptive__check.json", "w"), indent=1)
for c, r in out["cases"].items():
    print(c, {p: (r[p]["score"], r[p]["gain_vs_fixed3_pct"], r[p]["switches"], r[p]["sub_job_share"]) for p in ("fixed3", "fixed2", "fixed1", "adaptive", "oracle")})
    print("  S:", {s: (v["gain_pct"], v["switches"]) for s, v in r["switch_cost_sensitivity"].items()})
