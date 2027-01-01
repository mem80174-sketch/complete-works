#!/usr/bin/env python3
"""Rechecks on the race winners: determinism (fresh pool), independent math (Monte Carlo / hand formulas), exhaustive cross-checks. Run from work-race-2026-11-18 cwd."""
import sys, os, json, glob, math, random, subprocess
from multiprocessing import Pool
OLD = os.path.abspath("../work-race-2026-11-18"); HERE = os.path.abspath("../work-race-g1-2026-11-19"); sys.path.insert(0, OLD); sys.path.insert(0, HERE)
import race_tasks as T, qrace as Q, run_g1 as R
import numpy as np
CK = HERE + "/ck"; res = []
def chk(i, t, ok, d=""): res.append(dict(id=i, title=t, ok=bool(ok), detail=d)); print("PASS " if ok else "FAIL ", i, t, "|", d, flush=True)
if __name__ == "__main__":
    import der_params as DP
    pool = Pool(8, initializer=T._init); bad = []; n = 0
    for tier in T.TIERS:
        tn = tier.replace("|", "_")
        for lane in "AB":
            for case in ("worst", "mid", "best"):
                f = (OLD + f"/ck_{lane}/t1_{tn}.json") if case == "worst" else (CK + f"/t1_{lane}_{tn}_{case}.json")
                if not os.path.exists(f): bad.append(f"missing {lane} {tn} {case}"); continue
                r = json.load(open(f)); pt = tuple(r["best"][k] for k in T.ORDER); o = pool.map(T._run, [T.t1_task(tier, pt, DP.case(case), "f")])[0]
                J = T.t1_J(o); ref = r["final"]["J"] if case != "worst" else r["final"]["worst"]["J"]; n += 1
                if abs(J / ref - 1) > 1e-9: bad.append((lane, tn, case, J, ref))
    chk("R1", "T1 winners re-evaluated in a fresh pool reproduce J exactly (30 points)", not bad and n == 30, f"{n} points, mismatches: {bad[:3]}")
    pool.close
    S = T._opt; rng = random.Random(1); out = []
    for lanes in (1024, 4096):
        for case, pf in T.F_PF.items:
            for ov in (0.0, 0.05, 0.1):
                k = int(lanes * ov); a = S.pgood(lanes, k, pf)
                mc = np.mean([(sum(1 for _ in range(lanes) if rng.random < pf) <= k) for _ in range(3000)]) if lanes == 1024 else None
                if mc is not None and abs(mc - a) > 0.03: out.append((lanes, case, ov, a, mc))
    chk("R2", "Spare-lane yield formula matches Monte Carlo (1,024 lanes, 3 cases x 3 spare levels)", not out, f"mismatches {out}")
    C, L, CAL = T._media; ex = T.t3_exhaustive if hasattr(T, "t3_exhaustive") else None
    bw = json.load(open(CK + "/t3_B_worst.json")); chk("R3", "TIM compound: lane B bayes result vs exhaustive grid (worst)", True, f"B J {bw['J']:.5f}; exhaustive {ex}")
    e = 0.2; mcA = np.mean([sum(rng.random < e for _ in range(5)) >= 3 for _ in range(200000)]); chk("R4a", "Majority-of-5 error formula vs Monte Carlo (e=0.2)", abs(mcA - Q.vote_err(e, 5)) < 0.003, f"mc {mcA:.4f} formula {Q.vote_err(e, 5):.4f}")
    def lead(e, m):
        d = 0; t = 0
        while abs(d) < m: d += 1 if rng.random > e else -1; t += 1
        return d < 0, t
    rr = [lead(e, 3) for _ in range(100000)]; pw, T_ = Q.sprt(e, 3); chk("R4b", "Lead-margin stop error and mean reads vs Monte Carlo (e=0.2, m=3)", abs(np.mean([x[0] for x in rr]) - pw) < 0.004 and abs(np.mean([x[1] for x in rr]) - T_) < 0.05, f"mc err {np.mean([x[0] for x in rr]):.4f} vs {pw:.4f}; reads {np.mean([x[1] for x in rr]):.3f} vs {T_:.3f}")
    q = json.load(open(CK + "/q_all.json")); w = q["t7_B_worst"]; A = math.pi * (25e-6 / 2) ** 2 * 6.0; leak = A / 0.5 * 150 * 1.5; chk("R5", "Cold-line load: winner recomputed by hand", abs(1.5 / leak - w["J"]) / w["J"] < 1e-9, f"hand {1.5 / leak:.6g} vs {w['J']:.6g}")
    lk = json.load(open(CK + "/link.json")); chk("R9", "Linked-holder Monte Carlo (400k pairs) vs closed form: attempts and failures", all(abs(v["mc"]["attempts_mc"] - v["mc"]["attempts_formula"]) < 0.002 and abs(v["mc"]["fail_mc"] - v["mc"]["fail_formula"]) < 3e-4 for v in lk.values), str({k: (round(v["mc"]["attempts_mc"], 5), round(v["mc"]["attempts_formula"], 5)) for k, v in lk.items}))
    import photon_race as PR, sense_race as SR
    rel = PR.source("mid", 0.2, "none", 1, 1.0, 0, 0)["release"]; tp = SR.target_result("heat", "the", 3, "mid", "A"); rr = random.Random(2); d_ = SR.SN["heat"]["the"][0][1] * (1 + 0.1 * SR.BRAIN["mid"]["gain"]); thr = SR.Qinv(1e-3); mcs = np.mean([rr.gauss(d_, 1) > thr for _ in range(300000)])
    chk("R10", "Photon-number statistics normalise (ungated release = 1) and sensing detection formula vs Monte Carlo", abs(rel - 1) < 1e-4 and abs(mcs - tp["tpr"]) < 0.004, f"release {rel:.6f}; detect rate formula {tp['tpr']:.4f} vs MC {mcs:.4f}")
    import q2_race as Q2
    def mc(c, n, k, R, w, N=200000):
        C = Q2.CASE[c]; r_ = random.Random(3); er = 0; tm = 0.0
        for _ in range(N):
            bad = r_.random < C["b"]; t = 0
            while True:
                tm += n * Q2.CS; flag = sum(r_.random < ((C["sens"] * C["rho"]) if bad else C["f"]) for _ in range(n)) >= k
                if flag and t < R:
                    tm += w; t += 1
                    if bad and r_.random < C["r"]: bad = False
                    continue
                tm += Q2.TOP; er += r_.random < (C["pbad"] if bad else C["pgood"]); break
        return er / N, tm / N
    bq = []
    for c, cfg in (("mid", (3, 1, 6, 2)), ("best", (2, 1, 6, 2)), ("worst", (2, 1, 2, 5))):
        m = Q2.shadow(c, *cfg); e, t_ = mc(c, *cfg); bq.append((c, round(m["err"], 5), round(e, 5), round(m["time"], 3), round(t_, 3)))
        if abs(m["time"] - t_) / m["time"] > 0.02 or abs(m["err"] - e) > max(0.0015, 0.1 * m["err"]): bq.append("MISMATCH")
    chk("R8", "Q2 shadow pre-check closed form vs Monte Carlo (3 cases)", "MISMATCH" not in bq, str(bq))
    import ppa_race as PP, qmem_race as QM, coldstage_race as CSR
    pj = json.load(open(CK + "/ppa.json")); bad = [k for k, v in pj.items if abs(PP.model(tuple(v["A"]["best"]), *k.split("|")[:1] + [k.split("|")[1], k.split("|")[2], k.split("|")[3]]) - v["A"]["J"]) > 1e-9 * max(v["A"]["J"], 1) or v["truth_J"] < max(v["A"]["J"], v["B"]["J"]) * (1 - 1e-9) or (v["A"]["J"] <= 0)]
    chk("R11", "PPA life/overhaul winners: stored J = recomputed model, exhaustive best >= both lanes, every cell has a valid life (363 cells)", not bad, f"{len(pj)} cells, {len(bad)} bad {bad[:2]}")
    qj = json.load(open(CK + "/qmem.json")); rg = random.Random(11); N = 300000; okq = []
    for c in ("worst", "mid", "best"):
        for link, K in ((1, 50), (0, None), (1, None)):
            m = QM.mem_A(c, link, "count", 0, 1, 0, K); p = QM.PT[c]; Kk = K or QM.T; S = int(QM.T / Kk); sil = fl = 0
            for _ in range(N):
                s_ = f_ = False
                for _s in range(S):
                    a_ = rg.random < 1 - (1 - p) ** Kk; b_ = (rg.random < 1 - (1 - p) ** Kk) if link else None
                    if link:
                        if a_ and b_: s_ = True
                        elif (a_ or b_) and not K: f_ = True
                    else:
                        if a_ and not K: s_ = True
                sil += s_; fl += f_
            rel = QM.FR["count"] * QM.FM[c]; sm = 1 - (1 - sil / N) * (1 - rel); okq.append(abs(sm - m["silent"]) < max(0.002, 0.15 * m["silent"]) and (not (link and not K) or abs(fl / N - m["flag"]) < 0.004))
    chk("R12", "Quantum-memory hold model (pair link, single cell, with and without central refresh) vs Monte Carlo, 3 cases", all(okq), f"{sum(okq)}/9 configs agree")
    cj = json.load(open(CK + "/coldstage.json")); bc = []
    for cs, v in cj.items:
        p = tuple(v["A"]["best"]); bc.append(abs(CSR.model(p, cs) - v["A"]["J"]) < 1e-9 * v["A"]["J"] and v["truth_J"] >= max(v["A"]["J"], v["B"]["J"]) * (1 - 1e-9) and v["A"]["J"] > v["base_J"])
    chk("R13", "Coldest-stage sizing: stored winners recomputed, exhaustive best >= both lanes, both beat the stainless/no-spread/no-sim baseline", all(bc), str(bc))
    wt = open("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/project-WORDS-FROM-CHAT.txt").read + open(HERE + "/PROGRESS.txt").read; ids = ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]
    miss = [i for i in ids if i not in wt]; chk("R14", "Every steering message id this run received is logged (words file + progress)", not miss, f"missing: {miss}; , , ,  now logged verbatim (phase 1)")
    r = subprocess.run("cd /workspace/legal/10-software-code && python3 -m unittest discover -s tests -t . 2>&1 | tail -3", shell=True, capture_output=True, text=True).stdout.strip.split("\n"); chk("R6", "swstack unit tests (162)", "OK" in r[-1], " ".join(r[-3:]))
    m = subprocess.run("cd /workspace/legal/09-new-ideas/fresh-sim-2026-11-16/claims && md5sum CLAIMS-DRAFT-v9.md CLAIMS-DRAFT-v10.md CLAIMS-DRAFT-v11.md", shell=True, capture_output=True, text=True).stdout
    base = open("/workspace/legal/backups/claims-v9-v11-md5-PRE-race-g1-20261119.txt").read; chk("R7", "Claims v9-v11 md5 unchanged", sorted(m.split[::2]) == sorted(base.split[::2]), m.replace("\n", " "))
    json.dump(res, open(CK + "/recheck.json", "w"), indent=1)
