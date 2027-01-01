#!/usr/bin/env python3
"""Gen-3 mid/high and Gen-4 C/M/P PROJECTION, same method as gen3_merged.py / gen25.

family() already returns C/M/P; gen3_merged.py had only stored P. This fills the
missing C and M package totals, kW, per-kW, and the §22.5 rack estimate
(package TB/s per kW * 0.868 / (1400/227)). Labeled projection. Fixed RNG
(work-merged ceiling_v4, per-call clear).
"""
import os, json, time
from multiprocessing import Pool

H = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(H, "..", "work-merged", "prism-concept")
C4 = os.path.join(W, "ceiling-v4", "sims", "ceiling_v4.py")
G = {"__file__": C4, "__name__": "c4"}
exec(compile(open(C4).read().split('\nif __name__=="__main__":')[0], C4, "exec"), G)
oc = G["cool"]
EXTRA = {"C6a": dict(Rcav=25, Rtop=5.5), "C6b": dict(Rcav=20, Rtop=4.5), "C7": dict(Rcav=15, Rtop=3.5)}

def cool(name, shape="square"):
    if name in EXTRA:
        d = oc("C5", shape)
        d.update(cav_every=1, Rcav=G["M"].mm(EXTRA[name]["Rcav"]), Rtop=G["M"].mm(EXTRA[name]["Rtop"]))
        return d
    return oc(name, shape)

G["cool"] = cool
KN = json.load(open(os.path.join(H, "..", "work-rngfix", "prism-concept", "ceiling-v4", "results", "ceiling_v4.json")))["results"]
base = dict(KN["Gen-2|ceiling"]["knobs"])
SETS = {
    "Gen-3 mid (A)": dict(base, rateP=45, lam=192, rows=4, loss_cut=4.75, wpe=0.375, cool="C6b", around=20, topP=14, margin=0.06, E=0.40),
    "Gen-3 high (A)": dict(base, rateP=50, lam=256, rows=5, loss_cut=5.0, wpe=0.40, cool="C6b", around=24, topP=16, margin=0.05, E=0.35),
    "Gen-4 low (A)": dict(base, rateP=56, lam=256, rows=5, loss_cut=5.0, wpe=0.42, cool="C7", around=24, topP=20, margin=0.05, E=0.30),
    "Gen-4 high (A)": dict(base, rateP=64, lam=256, rows=6, loss_cut=5.0, wpe=0.45, cool="C7", around=24, topP=24, margin=0.05, E=0.25),
}
SHAPES = ("square", "rect4", "hollow_rect4_c20", "hollow_rect4_c30")
RACK_RATIO = 0.868  # §22.5 (A)

def run(a):
    nm, shape = a
    G["_C"].clear()
    t0 = time.time()
    K = dict(SETS[nm], shape=shape)
    f = G["family"]("Gen-2", K, None)
    if not f:
        return nm, shape, dict(feasible=False, secs=round(time.time() - t0, 2))
    out = {}
    for t in ("C", "M", "P"):
        x = f[t]
        tb = x["n"] * x["TBs"]
        kw = x["pkg_W"] / 1e3
        perk = tb / kw if kw else None
        rack_x = round((perk * RACK_RATIO) / (1400 / 227), 1) if perk else None
        out[t] = dict(bits=x["bits"], rate=x["rate"], towers=x["n"],
                      pkg_TBs=round(tb, 1), pkg_kW=round(kw, 2),
                      TBs_per_pkg_kW=round(perk, 1) if perk else None,
                      rack_x_VR_est=rack_x,
                      margin=x.get("margin"))
    return nm, shape, dict(feasible=True, C=out["C"], M=out["M"], P=out["P"],
                           knobs={k: K[k] for k in ("rateP", "lam", "rows", "loss_cut", "wpe", "cool",
                                                    "around", "topP", "margin", "E", "shape") if k in K},
                           secs=round(time.time() - t0, 2), label="projection")

if __name__ == "__main__":
    tasks = [(n, s) for n in SETS for s in SHAPES]
    out = dict(method="gen3_merged.py / work-merged ceiling_v4 family() C/M/P",
               model="work-merged per-call fixed RNG (same as report §22.5)",
               note="PROJECTION. C/M/P = Commercial/Military/Private. Rack x = package TB/s per kW * 0.868 / (1400/227) (A, §22.5).",
               rack_ratio_A=RACK_RATIO, rows={})
    dest = os.path.join(H, "..", "results", "gen34_cmp_projection.json")
    with Pool(int(os.environ.get("NP", "4"))) as pool:
        for nm, shape, r in pool.imap_unordered(run, tasks):
            key = f"{nm}|{shape}"
            out["rows"][key] = r
            brief = r if not r.get("feasible") else {t: (r[t]["pkg_TBs"], r[t]["rack_x_VR_est"]) for t in ("C", "M", "P")}
            print(key, brief, flush=True)
            json.dump(out, open(dest, "w"), indent=1)
    print("DONE", flush=True)
