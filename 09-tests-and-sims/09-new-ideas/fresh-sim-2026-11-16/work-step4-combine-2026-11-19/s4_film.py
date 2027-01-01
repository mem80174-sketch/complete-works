#!/usr/bin/env python3
""": 'the film wraps etcetera were mine ... '. Real radiation-physics model (public multilayer-insulation equations) of a film / foil wrap applied as a SPIRAL STRIP around a hot cylinder (a chip tower, pipe, tank or hull section):
 q = sigma (Th^4 - Tc^4) / ((N+1)(2/eps - 1))  for N floating shields with emissivity eps (radiation only; vacuum or gas-free), plus spacer conduction per layer;
 a strip of width w wound with pitch p overlaps itself: layers = w/p over most of the surface; if p > w there are bare gaps (fraction 1 - w/p).
 We search width, pitch, turns (strip count), emissivity class, with a mass/cost proxy; worst / middle / best = emissivity 0.10 / 0.05 / 0.02 and seam leakage 0.30 / 0.15 / 0.05.  (A) for the cases; the radiation formula is standard physics."""
import json, os, math, itertools
W = os.path.dirname(os.path.abspath(__file__)); SB = 5.670374419e-8
CASE = {"worst": dict(eps=.10, seam=.30, spacer=2e-4), "mid": dict(eps=.05, seam=.15, spacer=1e-4), "best": dict(eps=.02, seam=.05, spacer=5e-5)}
def q_wrap(Th, Tc, eps, layers, spacer, seam):
    if layers <= 0: return SB * (Th ** 4 - Tc ** 4) * 0.9                   # bare surface, emissivity 0.9
    q_rad = SB * (Th ** 4 - Tc ** 4) / ((layers + 1) * (2 / eps - 1)); q_cond = spacer * (Th - Tc) * layers ** -0.5 * 1e3
    return (1 - seam / (1 + layers)) * (q_rad + q_cond) + seam / (1 + layers) * SB * (Th ** 4 - Tc ** 4) / (2 / eps - 1) * 0.5
def q_air(Th, Tc, layers, gap_t=1e-3):
    # still-air gaps between films (no convection inside the gaps): conduction through N+1 air gaps in series plus radiation across them (film emissivity small)
    n = layers + 1; return (0.026 * (Th - Tc) / (gap_t * n)) 

def evaluate(case, Th=350.0, Tc=290.0, D=0.3, L=1.0, medium="vacuum"):
    c = CASE[case]; area = math.pi * D * L; qw = (lambda *a: q_wrap(*a)) if medium == "vacuum" else (lambda Th_, Tc_, e, lay, sp, sm: (q_air(Th_, Tc_, lay) + 0.5 * q_wrap(Th_, Tc_, e, lay, sp, sm)) if lay > 0 else 8.0 * (Th_ - Tc_) + SB * (Th_ ** 4 - Tc_ ** 4) * 0.9)
    base = qw(Th, Tc, c["eps"], 0, c["spacer"], 0) * area; rows = []
    for w in (0.02, 0.05, 0.1, 0.2):                                           # strip width, m
        for ovl in (-0.5, 0.0, 0.25, 0.5, 0.75, 0.9):                          # overlap fraction of strip (negative = gaps)
            for turns in (1, 2, 4, 8):                                         # how many times the wrap is repeated radially
                p = w * (1 - ovl); layers_loc = turns * (w / p) if p > 0 else 0.0; gap = max(0.0, 1 - w / p) if ovl < 0 else 0.0
                lay = turns * max(1.0, w / p) * (1 - gap) if ovl >= 0 else turns * (1 - gap)
                seam = c["seam"] * (1 if ovl < 0.5 else 0.5 if ovl < 0.75 else 0.2)          # more overlap hides the seam (A)
                q = qw(Th, Tc, c["eps"], lay, c["spacer"], seam) * area * ((1 + gap * 10) if gap > 0 else 1)
                mass = max(lay, 0) * area * 2700 * 6e-6                   # kg: 6 um aluminium foil per layer
                rows.append(dict(strip_width_m=w, overlap=ovl, turns=turns, layers=lay, heat_leak_W=q, reduction_pct=100 * (1 - q / base), mass_proxy_kg=mass))
    best = min(rows, key=lambda r: r["heat_leak_W"]); lite = min([r for r in rows if r["mass_proxy_kg"] <= best["mass_proxy_kg"] * 0.5] or rows, key=lambda r: r["heat_leak_W"])
    return dict(bare_leak_W=base, best=best, best_half_mass=lite, n=len(rows), widest_vs_narrowest={str(w): min(r["heat_leak_W"] for r in rows if r["strip_width_m"] == w) for w in (0.02, 0.05, 0.1, 0.2)}, by_overlap={str(o): min(r["heat_leak_W"] for r in rows if r["overlap"] == o) for o in (-0.5, 0.0, 0.25, 0.5, 0.75, 0.9)})
if __name__ == "__main__":
    out = {f"{m}|{c}": evaluate(c, medium=m) for m in ("vacuum", "air") for c in CASE}; json.dump(out, open(W + "/ck/film_results.json", "w"), indent=1); os.chmod(W + "/ck/film_results.json", 0o600)
    for c, v in out.items(): print(c, "bare %.1f W" % v["bare_leak_W"], "best", {k: (round(x, 3) if isinstance(x, float) else x) for k, x in v["best"].items()}, "by overlap", {k: round(x, 1) for k, x in v["by_overlap"].items()})
