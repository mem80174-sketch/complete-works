#!/usr/bin/env python3
""": PARALLEL WORLDS sweep: number of decoy worlds (1..16) x placement (core | entry | both) on the PRIMARY design. All 29 adversary styles + fuzz agents, cases worst/mid/best/stress. Writes ck/worlds_results.json."""
import sys, os, json, time, statistics as st
from multiprocessing import Pool
W0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W0)
import s2_world as S
NW = [1, 2, 3, 4, 6, 8, 12, 16]; PL = ["core", "entry", "both"]
def prog(m): open(W0 + "/PROGRESS-STEP2.txt", "a").write(f"{time.strftime('%H:%M:%S')} PROGRESS: {m}\n")
def agg(rows):
    m = lambda k: sum(r[k] for r in rows) / len(rows)
    med = lambda k: (lambda v: sorted(v)[len(v) // 2] if v else None)([r[k] for r in rows if r.get(k) is not None])
    return dict(escape=m("escape"), missed=m("missed"), cost=m("cost"), fc=m("fc"), fheld=m("fheld"), hops=m("hops"), fake_win=m("fake_win"), seen=m("seen"), first=m("first"), last=m("last"), ttd=med("ttd_med"), ttt=med("ttt_med"), cap=m("cap"), esc_cap=m("esc_cap"), n=len(rows))
if __name__ == "__main__":
    t0 = time.time(); ADV = list(S.ADV) + ["fuzz"]; N = 100; out = dict(NW=NW, PL=PL, N=N, grid={}); cfgs = []
    for pl in PL:
        for w in NW:
            if w == 1 and pl != "core": continue
            cfgs.append((w, pl))
    cells = [({**S.PRIMARY, "worlds": w, "wplace": pl}, a, c, N, 21) for (w, pl) in cfgs for a in ADV for c in S.CASES4]
    with Pool(6) as pool: rs = pool.map(S.run_cell, cells, chunksize=8)
    k = 0
    for (w, pl) in cfgs:
        d = {}
        for a in ADV:
            for c in S.CASES4:
                d.setdefault(c, []).append(rs[k]); k += 1
        out["grid"][f"{w}|{pl}"] = {c: agg(v) for c, v in d.items()}
        if w == 1: out["grid"][f"1|entry"] = out["grid"][f"1|both"] = out["grid"]["1|core"]
    # per-adversary effect of the chosen settings (worst case), and combination with 3-alert tuning
    out["per_adv_worst"] = {}
    for key in ("1|core", "4|both", "8|both"):
        w, pl = key.split("|"); rr = [S.run_cell(({**S.PRIMARY, "worlds": int(w), "wplace": pl}, a, "worst", 150, 22)) for a in S.ADV]
        out["per_adv_worst"][key] = {a: dict(escape=r["escape"], missed=r["missed"], cost=r["cost"]) for a, r in zip(S.ADV, rr)}
    out["with_3alert"] = {}
    for w, pl in ((1, "core"), (4, "both"), (6, "both")):
        rr = [S.run_cell(({**S.PRIMARY, "corro": 3, "worlds": w, "wplace": pl}, a, c, 60, 23)) for a in ADV for c in S.CASES4]
        out["with_3alert"][f"{w}|{pl}"] = {c: agg([r for r in rr if r["case"] == c]) for c in S.CASES4}
    out["wall"] = time.time() - t0; json.dump(out, open(W0 + "/ck/worlds_results.json", "w")); os.chmod(W0 + "/ck/worlds_results.json", 0o600); prog(f"worlds sweep done {out['wall']:.0f}s")
    print("done", out["wall"])
