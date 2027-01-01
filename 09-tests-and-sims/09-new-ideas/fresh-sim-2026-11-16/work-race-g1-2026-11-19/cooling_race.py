#!/usr/bin/env python3
""" cooling race: the current cooling (ambient-limited liquid/pump path, with the enhancements: fan space, heat wheel free-cooling, cold site, cold store, the loops) versus COMMON REFRIGERATION
(vapor-compression freezer-style: R134a, R1234yf, R290 on a secondary loop) enhanced with the same ideas. Heat loads come from the T1 winners (the lane-A setups) per tier x class C/M/P x case.
ALL modeled stand-ins (A): Carnot-fraction COPs, approach temperatures, the 0.4 %/K performance slope and the 3 % pump share are assumptions; chiller capex, noise, charge-limit and flammability rules are NOT priced here."""
import json, os, itertools, math
HERE = os.path.dirname(os.path.abspath(__file__)); FS = os.path.dirname(HERE); OLD = FS + "/work-race-2026-11-18"; CK = HERE + "/ck"
CLIM = {"hot desert": (46, 32, 22), "tropical humid": (36, 29, 24), "temperate": (32, 14, 4), "cold": (20, -2, -15), "arctic": (8, -15, -30)}   # ambient C: worst (design hot) / middle (annual mean) / best (cool season)
CASE_I = {"worst": 0, "mid": 1, "best": 2}
REF = {"R134a": dict(eta=0.55, tboil=-26.3, tcrit=101.0), "R1234yf": dict(eta=0.52, tboil=-29.5, tcrit=94.7), "R290": dict(eta=0.58, tboil=-42.1, tcrit=96.7)}
TIERS = ["Gen-1_today", "Gen-1_near", "Gen-1_ceiling", "Gen-2_near", "Gen-2_ceiling"]
TJ_REF = 30 + 14; SLOPE = 0.004; PUMP = 0.03; STACK = 8.0; APP_AIR = 6.0; APP_COND = 12.0; APP_EVAP = 5.0
def perf(tj): return min(1.15, max(0.5, 1 + SLOPE * (TJ_REF - tj)))
def cell(Q, TBs, tamb, mode, ref=None, ts=None, fan=0, wheel=0, site=0, store=0, loops=0, case="mid"):
    """returns (TBs_eff, cooling_kW). mode 'the': no compressor. mode 'fz': vapor compression at supply temp ts."""
    amb = tamb - (6 if site else 0) - ((5 if case == "worst" else 3) * 0 if not store else 0)
    app = APP_AIR - (2.5 if fan else 0)
    if mode == "the":
        tj = amb + app + STACK - (2.0 if loops else 0); return TBs * perf(tj), Q * PUMP * (1 + 0.1 * store)
    R = REF[ref]; tcond = amb + APP_COND - (5 if fan else 0) - ((5 if case == "worst" else 3) if store else 0)
    tev = ts - APP_EVAP + (4 if loops else 0)
    if tev < R["tboil"] or tcond > R["tcrit"] - 10 or tcond <= tev + 5: return None
    if wheel and amb + app <= ts: return TBs * perf(ts + STACK), Q * PUMP                  # free cooling: heat wheel / outside air does the job, compressor off
    cop = R["eta"] * (tev + 273.15) / (tcond - tev); w = Q / cop * (1.05 if store else 1.0)
    return TBs * perf(ts + STACK), Q * PUMP + w
def best_cell(Q, TBs, tamb, mode, case):
    best = None
    tog = list(itertools.product((0, 1), repeat=5))
    cfgs = [dict(mode="the", fan=f, wheel=0, site=s, store=st, loops=lo) for f, _, s, st, lo in tog if _ == 0] if mode == "the" else \
           [dict(mode="fz", ref=r, ts=ts, fan=f, wheel=w, site=s, store=st, loops=lo) for r in REF for ts in (25, 20, 15, 10, 5, 0, -10, -20, -30) for f, w, s, st, lo in tog]
    for c in cfgs:
        o = cell(Q, TBs, tamb, case=case, **c)
        if o is None: continue
        j = o[0] / (Q + o[1])
        if best is None or j > best[0]: best = (j, o[0], o[1], c)
    return best
def run:
    out = {}
    for case in ("worst", "mid", "best"):
        for clim, T3 in CLIM.items:
            ta = T3[CASE_I[case]]; sumA = [0, 0, 0]; sumB = [0, 0, 0]; wins = {"the": 0, "fz": 0}; per = {}; cfg = {}
            for tier in TIERS:
                r = json.load(open(OLD + f"/ck_A/t1_{tier}.json")) if case == "worst" else json.load(open(CK + f"/t1_A_{tier}_{case}.json"))
                f = r["final"][case] if case == "worst" else r["final"]
                for L in "CMP":
                    if L not in f: continue
                    Q, TBs = f[L]["wall_kW"], f[L]["TBs"]; a = best_cell(Q, TBs, ta, "the", case); b = best_cell(Q, TBs, ta, "fz", case)
                    sumA[0] += a[1]; sumA[1] += Q + a[2]; sumB[0] += b[1] if b else 0; sumB[1] += (Q + b[2]) if b else 1e9
                    w = "fz" if (b and b[0] > a[0] * 1.005) else "the"; wins[w] += 1; per[f"{tier}|{L}"] = dict(the=a[0], fz=b[0] if b else None, win=w, fz_cfg=b[3] if b else None, his_cfg=a[3], Q=Q)
            out[f"{clim}|{case}"] = dict(his_J=sumA[0] / sumA[1], fz_J=sumB[0] / sumB[1], wins=wins, cells=per, ambient=ta)
    # quantum rack warm side: 15 kW of classical control electronics, supply 20 C, performance factor not used
    q = {}
    for case in ("worst", "mid", "best"):
        for clim, T3 in CLIM.items:
            ta = T3[CASE_I[case]]; Q = 15.0; the = 1 / (1 + PUMP)
            b = None
            for ref in REF:
                for fan, wheel, site, store, loops in itertools.product((0, 1), repeat=5):
                    o = cell(Q, 1.0, ta, "fz", ref=ref, ts=20, fan=fan, wheel=wheel, site=site, store=store, loops=loops, case=case)
                    if o and (b is None or 1 / (1 + o[1] / Q) > b[0]): b = (1 / (1 + o[1] / Q), ref, (fan, wheel, site, store, loops))
            hisJ = max(1 / (1 + cell(Q, 1.0, ta, "the", fan=f, site=s, loops=l, store=st, case=case)[1] / Q) for f, s, l, st in itertools.product((0, 1), repeat=4))
            hot = ta + APP_AIR + STACK > 20 + STACK + 0.01 and not any(cell(Q, 1.0, ta, "the", fan=1, site=1, loops=1, case=case) is None for _ in (0,))
            q[f"{clim}|{case}"] = dict(the=hisJ, fz=b[0] if b else None, his_holds_20C_supply=(ta - 6 + APP_AIR - 2.5 <= 20))
    out["quantum_rack_warm_side"] = q
    json.dump(out, open(CK + "/cooling_all.json", "w"), indent=1, default=str); return out
if __name__ == "__main__":
    o = run
    for k, v in o.items:
        if k != "quantum_rack_warm_side": print(k, "amb", v["ambient"], "the J %.4f fz J %.4f" % (v["his_J"], v["fz_J"]), v["wins"])
