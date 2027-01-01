#!/usr/bin/env python3
""": ''. (a) next slot, pad spread over the parts; (b) next slot, all pad on one part. Plus the hybrid (auto) and the literal LCM as a reference.
Worst / middle / best by case. Vendor rounding model (A): chance q the vendor changes a part's low bit (0.5 / 0.1 / 0.0); a change in a pad bit is free, in a data bit the side keeps one difference bit."""
import sys, json, random, time
sys.path.insert(0, "/workspace/legal/10-software-code")
from swstack.translator import overflow as O
random.seed(1105)
Q = O.ROUND_Q
CASES = {"best": [(64, 16), (1_000_000, 16)], "middle": [(100, 16), (48, 18), (1000, 24)], "worst": [(13, 16), (1_000_001, 7), (1_000_003, 13), (999_983, 16), (97, 16)]}
MODES = (O.PAD_SLOT_SPREAD, O.PAD_TO_SLOT, O.PAD_AUTO, O.PAD_TO_LCM)
out = {"modeled": True, "cases": {}}
for case, pairs in CASES.items:
    q = Q[case]; rows = []
    for v, s in pairs:
        row = {"value_width": v, "slot_width": s, "q": q}
        for m in MODES:
            pats = [(1 << v) - 1, 1 << (v - 1), 1] + [random.getrandbits(v) | (1 << (v - 1)) for _ in range(2)]
            exact = fits = True; ms = 0.0
            for b in pats:
                t0 = time.perf_counter; vr = O.vendor_round_split(b, s, m, q); back = O.vendor_rounded_rebuild(vr); ms += (time.perf_counter - t0) * 1e3
                exact &= back == b; fits &= vr.plan.fits and all(0 <= p < (1 << vr.plan.chunk_width) for p in vr.vendor_parts)
            sent = vr.vendor_bits_sent; diff = O.expected_rounding_difference_bits(vr, q)
            row[m] = dict(mode_used=vr.pad_mode, parts=vr.plan.parts, vendor_bits_sent=sent, pad_bits=vr.kept_difference, pad_pct=round(100 * vr.kept_difference / v, 4), expected_rounding_diff_bits=round(diff, 2),
                          diff_pct_of_sent=round(100 * diff / sent, 4), exact=bool(exact), fits=bool(fits), ms=round(ms / len(pats), 3))
        rows.append(row)
    out["cases"][case] = rows
def tot(c, m, k): return sum(r[m][k] for r in out["cases"][c])
S = {}
for c in CASES:
    S[c] = {m: dict(diff_bits=round(tot(c, m, "expected_rounding_diff_bits"), 1), sent_bits=tot(c, m, "vendor_bits_sent"), ms=round(tot(c, m, "ms"), 2),
                    exact=all(r[m]["exact"] and r[m]["fits"] for r in out["cases"][c])) for m in MODES}
out["summary"] = S
out["pick"] = {"rule": "exact and fit first; then fewer difference bits if the gain is over 0.1% of the bits sent; else the cheaper split (one side)", "hybrid": "auto = spread when it absorbs the rounding in enough more parts, else one side"}
json.dump(out, open("card1__check.json", "w"), indent=1)
for c, rows in out["cases"].items:
    for r in rows: print(c, r["value_width"], r["slot_width"], {m: (r[m]["mode_used"], r[m]["pad_bits"], r[m]["expected_rounding_diff_bits"], r[m]["diff_pct_of_sent"], r[m]["ms"]) for m in MODES})
print(json.dumps(S, indent=0))
