#!/usr/bin/env python3
"""Gen-2.5 mid-cycle PROJECTION (~2030), not a proven sim.

Uses the existing Gen-3/4 method (fresh-sim/sims/gen3_merged.py) on the work-merged
ceiling-v4 model (per-call fixed RNG; same model as report §22.5).

Definition (A), mid-cycle between Gen-2 ceiling and Gen-3 low, with Gen-2 memory:
  - E kept at the Gen-2 ceiling value (Gen-2 memory, not the Gen-3 0.45 pJ/bit).
  - Cooling stays C5 (C6a is a Gen-3 invention, lab item 70). Thermal upgrades are
    hollow-core shapes (in-model) and an optional oval-pin +5 % side-cooling factor
    from report §24.2 (pending 3-D CFD, lab items 66/78).
  - Si/mirror faces are already the merged-model baseline (M2b); not added again.
  - rateP = 36 (between Gen-2 ceiling 32 and Gen-3 low 40).
  - lam stays 128 (Gen-3 low also kept 128; a colour step belongs at Gen-3 mid = 192).
  - rows = 4 (already in the ceiling allowed set; Gen-2 ceiling used 3, Gen-3 low uses 4).
  - loss_cut = 4.25, wpe = 0.325, margin = 0.085, around = 14 (midpoints vs Gen-3 low).
  - topP, intercept, inlet left at the Gen-2 ceiling / Gen-3-low shared values.
  - GPU watts held at Gen-2 (1.2 kW, A), same as Gen-3/4.

C/M/P are Commercial < Military < Private (family() in ceiling_v4.py), not cut-downs.

Writes ../results/gen25_projection.json. Labels every Gen-2.5 row as a projection.
"""
import os, json, time
from multiprocessing import Pool

H = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(H, "..", "work-merged", "prism-concept")
C4 = os.path.join(W, "ceiling-v4", "sims", "ceiling_v4.py")
G = {"__file__": C4, "__name__": "c4"}
exec(compile(open(C4).read().split('\nif __name__=="__main__":')[0], C4, "exec"), G)
oc = G["cool"]

# C6a exists in the Gen-3 method; Gen-2.5 does not use it. Keep the hook only for the
# Gen-3 low reference row (sanity check vs §22.5).
EXTRA = {"C6a": dict(Rcav=25, Rtop=5.5)}

def make_cool(pin_f):
    def cool(name, shape="square"):
        if name in EXTRA:
            d = oc("C5", shape)
            d.update(cav_every=1, Rcav=G["M"].mm(EXTRA[name]["Rcav"]), Rtop=G["M"].mm(EXTRA[name]["Rtop"]))
        else:
            d = oc(name, shape)
        if pin_f and pin_f != 1.0:
            d["g_side"] = d.get("g_side", 0.0) * pin_f
        return d
    return cool

KN = json.load(open(os.path.join(H, "..", "work-rngfix", "prism-concept", "ceiling-v4", "results", "ceiling_v4.json")))["results"]
base = dict(KN["Gen-2|ceiling"]["knobs"])

# Midpoints vs Gen-3 low; memory energy and C5 cooling stay Gen-2.
GEN25 = dict(base, rateP=36, rows=4, loss_cut=4.25, wpe=0.325, cool="C5",
             around=14, margin=0.085)
# E, lam, topP, intercept, inlet, ext_laser left as in `base`.

SETS = {
    "Gen-2 ceiling (reference)": dict(base),
    "Gen-3 low (A) (reference)": dict(base, rateP=40, rows=4, loss_cut=4.5, wpe=0.35,
                                       cool="C6a", around=16, margin=0.07, E=0.45),
    "Gen-2.5 (A)": dict(GEN25),
}
SHAPES = ("square", "rect4", "hollow_rect4_c20", "hollow_rect4_c30")
PINS = (1.0, 1.05)  # 1.05 = oval-pin +5 % side cooling (A), §24.2

def run(a):
    nm, shape, pin_f = a
    G["_C"].clear()
    G["cool"] = make_cool(pin_f)
    t0 = time.time()
    K = dict(SETS[nm], shape=shape)
    f = G["family"]("Gen-2", K, None)
    if not f:
        return nm, shape, pin_f, dict(feasible=False, secs=round(time.time() - t0, 2))
    out = {}
    for t in ("C", "M", "P"):
        x = f[t]
        tb = x["n"] * x["TBs"]
        kw = x["pkg_W"] / 1e3
        out[t] = dict(bits=x["bits"], rate=x["rate"], towers=x["n"],
                      pkg_TBs=round(tb, 1), pkg_kW=round(kw, 2),
                      TBs_per_pkg_kW=round(tb / kw, 1) if kw else None,
                      margin=x.get("margin"))
    p = out["P"]
    rack_x = round((p["TBs_per_pkg_kW"] * 0.868) / (1400 / 227), 1) if p["TBs_per_pkg_kW"] else None
    return nm, shape, pin_f, dict(
        feasible=True,
        C=out["C"], M=out["M"], P=out["P"],
        rack_x_VR_est=rack_x,  # same ×0.868 method as §22.5 (A)
        knobs={k: K[k] for k in ("rateP", "lam", "rows", "loss_cut", "wpe", "cool",
                                 "around", "topP", "margin", "E", "shape") if k in K},
        pin_side_factor=pin_f,
        secs=round(time.time() - t0, 2),
        label="projection" if nm.startswith("Gen-2.5") or "Gen-3" in nm else "reference",
    )

if __name__ == "__main__":
    tasks = [(n, s, p) for n in SETS for s in SHAPES for p in PINS]
    out = dict(method="gen3_merged.py / work-merged ceiling_v4, family() C/M/P",
               model="work-merged per-call fixed RNG (same as report §22.5)",
               note="Gen-2.5 is a PROJECTION. C/M/P = Commercial/Military/Private, not cut-downs.",
               knobs_A=GEN25, base_E=base.get("E"), base_lam=base.get("lam"),
               pin_note="pin_side_factor 1.05 is the §24.2 +5 % cooling assumption (A), pending CFD",
               rows={})
    with Pool(int(os.environ.get("NP", "4"))) as pool:
        for nm, shape, pin_f, r in pool.imap_unordered(run, tasks):
            key = f"{nm}|{shape}|pin{pin_f}"
            out["rows"][key] = r
            brief = r if not r.get("feasible") else {t: r[t]["pkg_TBs"] for t in ("C", "M", "P")}
            print(key, brief, "xVR" if r.get("feasible") else "", r.get("rack_x_VR_est"), flush=True)
            json.dump(out, open(os.path.join(H, "..", "results", "gen25_projection.json"), "w"), indent=1)
    print("DONE", flush=True)
