#!/usr/bin/env python3
"""Card 4 (, "I did answer 4"): quantum memory = the existing answers combined: the holder = linked paired HoldGates/latches meeting in the middle with the same value (/); keeping = trap/bounce/store/release
filters released by speed, weight, count or other values (); backed by the central storage (); with shadow-copy proceed checks before release (). HONEST PHYSICS: this is a CLASSICAL ANALOG memory for a held
bit/value (rate of silent flips per tick). It does not store a quantum state: an unknown state cannot be copied (no-cloning) so the pair, the central store and the shadows can only hold/compare classical values, heralds, or
known encoded probes; coherence of a real qubit is not modeled and no quantum advantage is claimed. All rates are assumptions (A).
Hold T = 500 ticks. Lane A = the parts only (pair link yes/no, filter rule count/speed/weight/combo, shadow pre-check n/k/R, central refresh every K ticks). Lane B = standard: c-copy majority (1,3,5,7) with local scrub every K,
optional dynamical-decoupling (halves the flip rate for 10% time), optional double-read verify at release. J = P(correct and not flagged) / (time overhead x copies) / (1 + 1000 x P(silent wrong))."""
import sys, os, json, math, itertools, time
from lane_util import *
import q2_race as Q2
from swstack.learning import LearnedStore
PT = {"worst": 3e-4, "mid": 5e-5, "best": 5e-6}; T = 500; TR = 8.0; PRICE = 1000.0; PC = 1e-8             # flip rate per tick per replica; central access ticks; central error per tick (ECC'd, colder)
FR = {"count": 1e-3, "speed": 3e-3, "weight": 2e-3, "combo": 2e-4, "plain": 1e-2}; FT = {"count": 0.5, "speed": 0.5, "weight": 0.5, "combo": 1.5, "plain": 0.0}          # false-release rate, filter delay (ticks)
FM = {"worst": 3.0, "mid": 1.0, "best": 0.3}
def mem_A(case, link, rule, n, k, R, K):
    if n and k > n: return None
    p = PT[case]; Kk = K or T; e = 1 - (1 - p) ** Kk; S = T / Kk; pc = 1 - (1 - PC) ** Kk; silent = flag = 0.0; ovh = 0.0
    if link:                                                    # pair meets in the middle: disagreement is seen without any central access
        pdis = 2 * e * (1 - e); psil = e * e
        silent = 1 - (1 - psil) ** S
        if K: flag = 1 - (1 - pdis * pc) ** S; ovh = S * pdis * TR                          # on disagreement rewrite from the central store
        else: flag = 1 - (1 - pdis) ** S
    else:
        if K: silent = 0.0; flag = 1 - (1 - e * pc) ** S; ovh = S * TR                      # single cell: compare with central every interval
        else: silent = 1 - (1 - e) ** S
    sh = Q2.shadow(case, n, k, R, 5) if n else Q2.shadow(case, 0, 0, 0, 0); C = Q2.CASE[case]; err0 = C["b"] * C["pbad"] + (1 - C["b"]) * C["pgood"]
    catch = min(max(1 - sh["err"] / err0, 0.0), 1.0) if n else 0.0; rel = FR[rule] * FM[case] * (1 - catch); silent = 1 - (1 - silent) * (1 - rel); tm = 1 + (ovh + FT[rule] + (sh["time"] - 1)) / T
    return dict(silent=silent, flag=flag, time=tm, copies=2 if link else 1)
def mem_B(case, c, K, dd, ver, master=0):
    p = PT[case] * (0.5 if dd else 1.0); Kk = K or T; e = 1 - (1 - p) ** Kk; S = T / Kk
    pw = sum(math.comb(c, i) * e ** i * (1 - e) ** (c - i) for i in range(c // 2 + 1, c + 1)); silent = 1 - (1 - pw) ** S
    flag = 0.0; ovh = (S * 0.5 * TR if K and c > 1 else 0.0)
    if master and K:                                            # standard equivalent of a central store: compare with a master reference every interval
        pc = 1 - (1 - PC) ** Kk; silent = 0.0; flag = 1 - (1 - e * pc) ** S; ovh = S * TR
    rel = FR["plain"] * FM[case] * (0.2 if ver else 1.0); silent = 1 - (1 - silent) * (1 - rel); ovh += (1 if ver else 0.0); tm = 1 + ovh / T + (0.1 if dd else 0.0)
    return dict(silent=silent, flag=flag, time=tm, copies=c)
def J(m): return None if m is None else (1 - m["silent"]) * (1 - m["flag"]) / m["time"] / m["copies"] / (1 + PRICE * m["silent"])
SA = [("link", [0, 1]), ("rule", ["count", "speed", "weight", "combo"]), ("n", [0, 1, 2, 3]), ("k", [1, 2, 3]), ("R", [0, 1, 2, 3]), ("K", [None, 10, 25, 50, 100, 250])]
SB = [("c", [1, 3, 5, 7]), ("K", [None, 10, 25, 50, 100, 250]), ("dd", [0, 1]), ("ver", [0, 1]), ("master", [0, 1])]
def cell(args):
    case, oc = args[:2]; nc = len(args) > 2 and args[2]; SA = [(n, ([None] if (nc and n == "K") else v)) for n, v in globals["SA"]]; SB = [(n, ([None] if (nc and n == "K") else v)) for n, v in globals["SB"]]; fA = lambda p: (J(mem_A(case, *p)) or 0.0); fB = lambda p: J(mem_B(case, *p))
    t0 = time.time; bA, jA, sA, g, ordn = lane_A(SA, fA, (0, "count", 0, 1, 0, None), (("link", "K"), ("n", "k")), oc); tA = time.time - t0
    t0 = time.time; bB, jB, sB = lane_B(SB, fB, (1, None, 0, 0, 0), 20261119); tB = time.time - t0
    jTA = max(fA(p) for p in itertools.product(*[v for _, v in SA])); jTB = max(fB(p) for p in itertools.product(*[v for _, v in SB]))
    base = fB((1, None, 0, 0, 0)); ab = {"no pair link": fA((0,) + bA[1:]), "no central refresh": fA(bA[:5] + (None,)) if not nc else None, "no shadow check": fA(bA[:2] + (0, 1, 0) + bA[5:]), "plain release (no filter rule)": fA((bA[0], "plain") + bA[2:]) if False else 0}
    ab.pop("plain release (no filter rule)")
    return case, dict(A=dict(best=dict(zip(("pair_link", "release_rule", "shadows", "k_of_n", "retries", "central_refresh_K"), bA)), J=jA, steps=sA, secs=round(tA, 3), order=ordn, **mem_A(case, *bA)),
                      B=dict(best=dict(zip(("copies", "scrub_K", "decoupling", "verify", "master_reference"), bB)), J=jB, steps=sB, secs=round(tB, 3), **mem_B(case, *bB)), truthA=jTA, truthB=jTB, base_J=base, ablation_A=ab, winner=winner(jA, jB), gains=g)
def run_nc:
    res = dict(cell((c, {}, True)) for c in PT); return {c: {k: v for k, v in r.items if k != "gains"} for c, r in res.items}
def run(store_path):
    store = LearnedStore(store_path); st, _ = store.load; counts = (st or {}).get("observer", {}).get("counts", {})
    res = dict(cell((c, {n: counts.get(f"Q4|{n}", 0) for n, _ in SA})) for c in PT); newc = dict(counts)
    for c, r in res.items:
        for n, v in r["gains"].items: newc[f"Q4|{n}"] = newc.get(f"Q4|{n}", 0) + v
    store.save({"observer": {"counts": newc, "runs": (st or {}).get("observer", {}).get("runs", 0) + 1}, "brains": {"learned": {}, "learned_seen": 0}}); return res
if __name__ == "__main__":
    out = run(HERE + "/ck/qmem.store"); out["no_central"] = run_nc; json.dump(out, open(HERE + "/ck/qmem.json", "w"), indent=1, default=str)
    for c, v in out.items:
        if c == 'no_central':
            for c2, v2 in v.items: print('NOCENTRAL', c2, v2['A']['best'], round(v2['A']['J'], 4), v2['A']['silent'], v2['A']['flag'], '| B', v2['B']['best'], round(v2['B']['J'], 4), v2['winner'])
            continue
        print(c, "A", v["A"]["best"], round(v["A"]["J"], 4), "silent", f"{v['A']['silent']:.2e}", "| B", v["B"]["best"], round(v["B"]["J"], 4), f"silent {v['B']['silent']:.2e}", "| truth", round(v["truthA"], 4), round(v["truthB"], 4), "base", round(v["base_J"], 4), v["winner"], {k: round(x, 4) for k, x in v["ablation_A"].items})
