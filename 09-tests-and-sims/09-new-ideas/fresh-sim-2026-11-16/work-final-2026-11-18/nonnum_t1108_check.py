#!/usr/bin/env python3
""": '' - divide-by-zero / not-a-number word. Every single code and every combo of up to 3 of the codes
(8 codes of codes.py + colour = 129 candidates), worst / middle / best. All figures modeled stand-ins (A): slot flip chance f per wire slot, silent-wrong penalty weight."""
import sys, json, itertools, math
sys.path.insert(0, "/workspace/legal/10-software-code")
from swstack.translator import nonnum as N
from swstack.translator.codes import DecodeError
CASES = {"worst": 1e-2, "middle": 1e-3, "best": 1e-4}      # chance a wire slot flips (A)
PEN = 1e4                                                    # (A) cost of one silently wrong non-number kind, in slot-times
KINDS = 8; MAXFLIP = 3
def run:
    memo = {}
    def dec(b, lane):
        key = (b.name, lane)
        if key not in memo:
            try: memo[key] = b.from_slots(lane)
            except DecodeError: memo[key] = None
            except Exception: memo[key] = None
        return memo[key]
    out = {}
    for spec in N.all_specs(3):
        c = N.NonNumberCode(spec, KINDS); res = {cs: dict(ok=0.0, det=0.0, sil=0.0) for cs in CASES}; Ls = []
        # outcome counts by flip-count m: (ok, det, sil) fractions among flip sets, averaged over the 8 kinds
        frac = {m: [0, 0, 0] for m in range(0, MAXFLIP + 1)}; total_sets = {}
        for k in range(1, KINDS + 1):
            lanes = c.lanes(k); flat = [s for l in lanes for s in l]; L = len(flat); Ls.append(L)
            bounds = list(itertools.accumulate(len(l) for l in lanes)); starts = [0] + bounds[:-1]
            for m in range(0, MAXFLIP + 1):
                if m > L: continue
                n_sets = math.comb(L, m); cnt = [0, 0, 0]
                for pos in itertools.combinations(range(L), m):
                    f = list(flat)
                    for p in pos: f[p] ^= 1
                    rl = [tuple(f[a:b]) for a, b in zip(starts, bounds)]
                    ids = [dec(b, l) for b, l in zip(c.books, rl)]
                    if any(i is None for i in ids) or len(set(ids)) != 1: cnt[1] += 1
                    elif ids[0] == k: cnt[0] += 1
                    else: cnt[2] += 1
                for j in range(3): frac[m][j] += cnt[j] / n_sets / KINDS
        Lm = sum(Ls) / KINDS
        for cs, f in CASES.items:
            ok = det = sil = 0.0; mass = 0.0
            for m in range(0, MAXFLIP + 1):
                pm = math.comb(round(Lm), m) * f ** m * (1 - f) ** (round(Lm) - m); mass += pm
                ok += pm * frac[m][0]; det += pm * frac[m][1]; sil += pm * frac[m][2]
            sil += max(0.0, 1.0 - mass)                          # 4 or more flips: counted silent (conservative)
            J = 1.0 / (Lm / max(1e-9, 1 - det) + PEN * sil)
            res[cs] = dict(ok=ok, detected=det, silent=sil, J=J, mean_slots=Lm)
        out[spec] = dict(spec=spec, n_codes=len(spec.split("+")), mean_slots=Lm, max_slots=max(Ls), cases=res)
    return out
def pick(out):
    return max(out, key=lambda s: (round(out[s]["cases"]["worst"]["J"], 12), round(out[s]["cases"]["middle"]["J"], 12), round(out[s]["cases"]["best"]["J"], 12), -out[s]["n_codes"]))
if __name__ == "__main__":
    a = run; b = run; same = a == b
    win = pick(a); per_case = {cs: max(a, key=lambda s: a[s]["cases"][cs]["J"]) for cs in CASES}
    base = "oddeven"; hers = {}
    singles = {s: v for s, v in a.items if v["n_codes"] == 1}
    best_single = max(singles, key=lambda s: tuple(round(singles[s]["cases"][c]["J"], 12) for c in ("worst", "middle", "best")))
    def gain(spec, ref, cs): return round(100 * (a[spec]["cases"][cs]["J"] / a[ref]["cases"][cs]["J"] - 1), 3)
    top5 = sorted(a, key=lambda s: -a[s]["cases"]["worst"]["J"])[:5]
    res = dict(modeled=True, candidates=len(a), winner=win, per_case_winner=per_case, baseline_standin=base, best_single=best_single,
               gain_vs_standin={cs: gain(win, base, cs) for cs in CASES}, gain_vs_best_single={cs: gain(win, best_single, cs) for cs in CASES},
               top5_worst=[(s, a[s]["mean_slots"], a[s]["cases"]["worst"]["silent"], a[s]["cases"]["worst"]["detected"], a[s]["cases"]["worst"]["J"]) for s in top5],
               winner_numbers={cs: a[win]["cases"][cs] for cs in CASES}, singles={s: {cs: singles[s]["cases"][cs]["J"] for cs in CASES} | dict(slots=singles[s]["mean_slots"], silent_worst=singles[s]["cases"]["worst"]["silent"]) for s in singles},
               rerun_identical=same, all=a)
    json.dump(res, open("nonnum__check.json", "w"), indent=1)
    print("winner", win, "per case", per_case, "best single", best_single, "rerun identical", same)
    print("gain vs oddeven", res["gain_vs_standin"], "vs best single", res["gain_vs_best_single"]); print(res["top5_worst"]); print(res["winner_numbers"])
