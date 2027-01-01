#!/usr/bin/env python3
""": ''. Literal LCD (LCM) split; pad goes to the vendor as rounding, the side keeps the whole difference.
Both pad extents (to the common multiple / to the next whole slot) are run as sensitivity cases. All figures modeled."""
import sys, json, random, time
sys.path.insert(0, "/workspace/legal/10-software-code")
from swstack.translator import overflow as O
random.seed(1083)
CASES = {"best": [(64, 16), (1_000_000, 16)],
         "middle": [(100, 16), (48, 18), (1000, 24)],
         "worst": [(1_000_001, 16), (1_000_001, 7), (1_000_003, 13), (999_983, 16)]}
out = {"modeled": True, "reading": "literal LCD (LCM); padding = vendor-side rounding; the side keeps the whole difference ( style)", "cases": {}}
for case, pairs in CASES.items:
    rows = []
    for v, s in pairs:
        row = {"value_width": v, "slot_width": s}
        for mode in (O.PAD_TO_LCM, O.PAD_TO_SLOT):
            pats = [(1 << v) - 1, 1 << (v - 1)] + [random.getrandbits(v) | (1 << (v - 1)) for _ in range(3)]
            exact = fits = True; ms = 0.0
            for b in pats:
                t0 = time.perf_counter; vr = O.vendor_round_split(b, s, mode); back = O.vendor_rounded_rebuild(vr)
                ms += (time.perf_counter - t0) * 1e3
                exact &= (back == b); fits &= vr.plan.fits and all(0 <= p < (1 << vr.plan.chunk_width) for p in vr.vendor_parts)
            row[mode] = dict(parts=vr.plan.parts, chunk=vr.plan.chunk_width, vendor_bits_sent=vr.vendor_bits_sent, kept_difference_bits=vr.kept_difference,
                             overhead_pct=round(100.0 * vr.kept_difference / v, 4), exact_roundtrip=bool(exact), fits=bool(fits), ms_per_split_rebuild=round(ms / len(pats), 3))
        rows.append(row)
    out["cases"][case] = rows
w = out["cases"]["worst"]
out["summary"] = {"all_exact": all(r[m]["exact_roundtrip"] for c in out["cases"].values for r in c for m in (O.PAD_TO_LCM, O.PAD_TO_SLOT)),
                  "all_fit": all(r[m]["fits"] for c in out["cases"].values for r in c for m in (O.PAD_TO_LCM, O.PAD_TO_SLOT)),
                  "worst_overhead_pct_lcm": max(r[O.PAD_TO_LCM]["overhead_pct"] for r in w),
                  "worst_overhead_pct_slot": max(r[O.PAD_TO_SLOT]["overhead_pct"] for r in w)}
json.dump(out, open("card1__check.json", "w"), indent=1)
for c, rows in out["cases"].items:
    for r in rows: print(c, r["value_width"], r["slot_width"], {m: (r[m]["parts"], r[m]["kept_difference_bits"], r[m]["overhead_pct"], r[m]["exact_roundtrip"], r[m]["fits"]) for m in ("lcm", "slot")})
print(out["summary"])
