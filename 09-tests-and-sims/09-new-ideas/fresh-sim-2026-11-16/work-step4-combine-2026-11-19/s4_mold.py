#!/usr/bin/env python3
"""Step 4: near-net-shape growth of BAs inside a mold with ports (project ) and large-seed growth ().
: grow in a mold of the final shape with N ports so arsenic gas cycles out and is reintroduced, bond-forming / stabilizing feeds go in, crystal is rebuilt in place -> finished solid, no reforming.
: a large chunk of crystal as seed -> bigger pieces faster; seed size, orientation, quality vs rate and defects; seed reuse / slicing ( grow-then-slice).
Public physics, (A) = assumed first-pass numbers; worst / mid / best. Earliest earlier words: mold ->  ('molding method', ); seed / large crystal -> none earlier ( itself; the 'sliced' #-line is the nautilus shell, unrelated)."""
import os, sys, json, math, random
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s4_growth as GR, s4_bas as BA
CS = ("worst", "mid", "best"); CASE = BA.CASE
VB = 297.0                                     # mean arsenic (As4) speed at ~1250 K, m/s
# ---------------- route parameters (A)
RT = dict(
    worst=dict(vapor=dict(r_um=2, stick=0.01, mult=1.5, rate_um_h=1.0), liquid=dict(D=1e-9, stir=1, rate_um_h=5.0), powder=dict(dens=0.90, shrink=0.12, rate_um_h=None)),
    mid=dict(vapor=dict(r_um=10, stick=0.003, mult=3, rate_um_h=5.0), liquid=dict(D=3e-9, stir=3, rate_um_h=30.0), powder=dict(dens=0.95, shrink=0.08, rate_um_h=None)),
    best=dict(vapor=dict(r_um=50, stick=0.0005, mult=6, rate_um_h=20.0), liquid=dict(D=1e-8, stir=10, rate_um_h=100.0), powder=dict(dens=0.99, shrink=0.03, rate_um_h=None)))
PORT = dict(worst=dict(d_mm=1.0, run_h=10), mid=dict(d_mm=0.5, run_h=10), best=dict(d_mm=0.2, run_h=10))
BODY = dict(L=20.0, Wd=20.0, H=5.0)           # mm: a heat-spreader tile, the default block
def reach_mm(cs, route):
    p = RT[cs][route]
    if route == "vapor": return 1.15 * (p["r_um"] * 1e-3) / math.sqrt(p["stick"]) * p["mult"]       # Thiele reach of a depositing gas in a pore, times forced-flow gain from the ports
    if route == "liquid": return math.sqrt(p["D"] * 10 * 3600) * 1e3 * p["stir"]                     # diffusion over a 10 h run times stirring (magnet / centrifugal / pulsed)
    return 300.0                                                                                   # powder compact: arsenic gas moves through open pores easily (Knudsen D ~ 1e-5 m2/s)
# ---------------- port placement: real coverage by sampling
def pts(method, n, L, rnd):
    if method == "grid":
        k = math.ceil(math.sqrt(n)); allp = [((i + .5) * L / k, (j + .5) * L / k) for i in range(k) for j in range(k)]
        step = len(allp) / n; return [allp[int(i * step)] for i in range(n)]          # n points spread over the k x k grid
    if method == "random": return [(rnd.random * L, rnd.random * L) for _ in range(n)]
    if method == "clustered": return [(L / 2 + rnd.gauss(0, L / 8), L / 2 + rnd.gauss(0, L / 8)) for _ in range(n)]
    if method == "ends_only": return [(L * 0.1 + (0 if i % 2 == 0 else L * 0.8), L / 2) for i in range(n)]
    if method == "golden_angle (the golden ratio)":
        ga = math.pi * (3 - math.sqrt(5)); out = []
        for i in range(n):
            r = math.sqrt((i + .5) / n) * L / 2 * 0.98; out.append((L / 2 + r * math.cos(i * ga), L / 2 + r * math.sin(i * ga)))
        return out
    if method == "tree / vein (Murray branching tips)":
        out = []; level = 1
        while len(out) < n:
            for i in range(2 ** level):
                out.append((L * (i + .5) / 2 ** level, L * (0.25 + 0.5 * (level % 2)) + (L * 0.1 if i % 2 else -L * 0.1)))
            level += 1
        return out[:n]
    raise ValueError(method)
def coverage(method, n, rho, L=BODY["L"], trials=6, seed=3):
    rnd = random.Random(seed); G = 60; tot = 0.0
    for t in range(trials if method in ("random", "clustered") else 1):
        P = pts(method, n, L, rnd); hit = 0
        for a in range(G):
            x = (a + .5) * L / G
            for b in range(G):
                y = (b + .5) * L / G
                if any((x - px) ** 2 + (y - py) ** 2 <= rho * rho for px, py in P): hit += 1
        tot += hit / G / G
    return tot / (trials if method in ("random", "clustered") else 1)
METHODS = ["grid", "random", "clustered", "ends_only", "golden_angle (the golden ratio)", "tree / vein (Murray branching tips)"]
def ports_best(cs, route, half_thick_mm):
    """choose port count N (2..40), placement and diameter that maximise good fraction x flow adequacy x (1 - scar)"""
    ell = reach_mm(cs, route); rho = min(ell, BODY["L"]); S = 2 * (BODY["L"] * BODY["Wd"] + 2 * BODY["L"] * BODY["H"])
    depth_ok = min(1.0, ell / max(half_thick_mm, 1e-9))                       # fraction of the wall depth a port can reach
    rows = []
    for m in METHODS:
        for N in (2, 3, 4, 6, 8, 12, 16, 24, 32, 40):
            cov = coverage(m, N, rho) if rho < BODY["L"] else 1.0
            for d in (0.1, 0.2, 0.5, 1.0, 2.0):
                flow = 1 - math.exp(-N * (d / 0.5) ** 3 * 0.5) * (1.0 if m != "tree / vein (Murray branching tips)" else 0.7)   # exhaust conductance ~ N d^3 (free molecular); tree manifold has lower pressure drop (A)
                scar = N * math.pi * (d / 2) ** 2 / S
                good = cov * depth_ok * flow * (1 - 5 * scar)                     # scar zones need a plug fill () -> counted x5 of their area (A)
                rows.append(dict(method=m, N=N, d_mm=d, coverage=cov, depth_ok=depth_ok, flow=flow, scar=scar, good=max(0.0, good)))
    best = max(rows, key=lambda r: (r["good"], -r["N"]))
    best_by_method = {m: max([r for r in rows if r["method"] == m], key=lambda r: (r["good"], -r["N"])) for m in METHODS}
    # a recipe with fewest ports: N >= 2 (one in, one out) for cycling
    return dict(reach_mm=ell, best=best, by_method=best_by_method, two_ports=max([r for r in rows if r["N"] == 2], key=lambda r: r["good"]))
def routes:
    out = {}
    for cs in CS:
        out[cs] = {}
        for route in ("vapor", "liquid", "powder"):
            res = {}
            for hname, h in (("thin strut / web / vein 1 mm", 0.5), ("shell wall 2 mm", 1.0), ("block 5 mm", 2.5), ("thick 20 mm", 10.0)):
                pb = ports_best(cs, route, h); rate = RT[cs][route]["rate_um_h"]
                if route == "powder": pb = dict(pb); pb["best"] = dict(pb["best"], good=pb["best"]["good"] * RT[cs][route]["dens"]); pb["two_ports"] = dict(pb["two_ports"], good=pb["two_ports"]["good"] * RT[cs][route]["dens"])   # powder compact: part density caps the good share
                t_fill = h * 1e3 / rate if rate else 4.0          # hours to fill half the thickness; powder: sinter / hot-press cycle ~4 h (A)
                res[hname] = dict(half_thickness_mm=h, best=pb["best"], two_ports=pb["two_ports"], reach_mm=pb["reach_mm"], time_to_fill_h=t_fill, good_x_speed=pb["best"]["good"] / t_fill)
            out[cs][route] = res
    return out
# ---------------- mold materials: compatibility and release (public ranges, A)
MAT = {  # name: (CTE 1e-6/K, max T K, As-inert, B-inert, wetting/stick, note)
    "pyrolytic BN (pBN) crucible": (2.5, 2000, 1.0, 1.0, 0.9, "standard crucible for arsenide melts (GaAs / InP) -> public precedent; non-wetting"),
    "fused silica (quartz) ampoule": (0.55, 1500, 1.0, 0.5, 0.4, "standard As ampoule, but boron attacks SiO2 near 1300 K; softens; large CTE mismatch"),
    "graphite (coated with pBN or pyrolytic carbon)": (5.0, 2500, 1.0, 0.7, 0.6, "inert to As; porous (needs coating); boron carbide forms slowly above ~1400 K"),
    "silicon carbide": (4.4, 2000, 1.0, 0.9, 0.5, "CTE close to BAs; inert to As; can be dense; may bond to the part"),
    "alumina": (8.0, 2000, 1.0, 0.6, 0.5, "inert to As, boron slowly reduces it; CTE far above BAs (part pulls away on cooling)"),
    "tungsten / molybdenum": (4.8, 3000, 0.8, 0.5, 0.5, "CTE close; borides form above ~1300 K; heavy and costly; arsenic attack weak"),
    "stainless steel / nickel alloy": (16.0, 1400, 0.0, 0.4, 0.3, "arsenic embrittles Fe / Ni; excluded"),
    "titanium": (9.0, 1900, 0.0, 0.0, 0.2, "forms arsenides and borides; excluded")}
ALPHA_BAS = 4.1; E_BAS = 300e9; NU = 0.25
def materials:
    out = {}
    for cs, (dT, strength_GPa, draft) in dict(worst=(950, 0.25, 0.0), mid=(950, 0.5, 1.5), best=(750, 1.0, 3.0)).items:
        rows = {}
        for n, (a, tmax, asi, bi, wet, note) in MAT.items:
            da = (a - ALPHA_BAS) * 1e-6
            sig = abs(da) * dT * E_BAS / (1 - NU) / 1e9                       # GPa, biaxial stress if fully locked
            interference = da < 0                                            # mold shrinks less than the part: the part locks onto the mold
            if not interference: sig_part = sig * 0.1                          # part pulls away: only residual contact stress (A)
            else: sig_part = sig * (1 - math.sin(math.radians(draft)) * 8) * (1 - 0.5 * wet) if draft else sig * (1 - 0.5 * wet)   # draft angle and a non-wetting coating relieve the lock (A)
            sig_part = max(0.0, sig_part)
            compat = min(asi, bi) * (1.0 if tmax >= 1450 else 0.0) * wet
            release_ok = sig_part < strength_GPa * 0.5
            rows[n] = dict(cte=a, mismatch_ppm=(a - ALPHA_BAS), locked_stress_GPa=sig, part_stress_after_release_design_GPa=sig_part, compatibility=compat, release_ok=release_ok,
                           score=compat * (1.0 if release_ok else 0.3), note=note)
        out[cs] = dict(rows=rows, best=max(rows, key=lambda k: rows[k]["score"]), strength_GPa=strength_GPa, draft_deg=draft, release_methods="split mold / draft angle / non-wetting pBN coating / sacrificial graphite burn-out / CTE-matched SiC or W mold")
    return out
# ---------------- shapes (the designs) inside the mold
def shapes:
    out = {}
    for cs in CS:
        v = routes[cs]["liquid"] if False else None
    R = routes; out = {}
    for cs in CS:
        rows = {}
        for sn, (thick, ports_mult, note) in {"solid block (baseline)": ("block 5 mm", 1.0, "thickest section 5 mm"),
                                               "golden-ratio shell": ("shell wall 2 mm", 1.0, "walls follow the golden spiral, thinner at the rim; ports at golden-angle points when reach is short"),
                                               "tree / vein network": ("thin strut / web / vein 1 mm", 0.8, "veins feed the ports; Murray branching lowers the pressure drop"),
                                               "web / lattice": ("thin strut / web / vein 1 mm", 1.0, "struts 1 mm; web ports at the hubs"),
                                               "chambers + canals + locks": ("shell wall 2 mm", 0.8, "each chamber has its own port pair; locks gate the exchange")}.items:
            r = R[cs]["liquid"][thick]; rv = R[cs]["vapor"][thick]
            rows[sn] = dict(section=thick, ports_N=r["best"]["N"], placement=("any pattern (reach covers the part)" if r["best"]["coverage"] >= 0.999 and r["best"]["N"] <= 2 else r["best"]["method"]), good_liquid=r["best"]["good"], time_h_liquid=r["time_to_fill_h"], good_vapor=rv["best"]["good"], time_h_vapor=rv["time_to_fill_h"], note=note)
        out[cs] = rows
    return out
# ---------------- rebuild in place (regrow after decomposition)
def regrow:
    out = {}
    for cs in CS:
        do = GR.dosing[cs]; lost = 0.20                      # a hot run without dosing decomposes 20% of the surface layer (A)
        rows = {}
        for eta, lab in ((0.3, "weak feed"), (0.6, "typical feed"), (0.9, "tuned feed")):
            eta_cs = eta * dict(worst=0.7, mid=1.0, best=1.1)[cs]; eta_cs = min(eta_cs, 0.98)
            res = [lost * (1 - eta_cs) ** n for n in (0, 1, 2, 3, 5)]
            rows[lab] = dict(eta=eta_cs, residual_decomposed_fraction_after_cycles={str(n): r for n, r in zip((0, 1, 2, 3, 5), res)})
        out[cs] = dict(rows=rows, purity=do["phase_purity_BAs_vs_B12As2"], note="each feed cycle restores a share eta of the decomposed fraction; the dosed-feed purity of the cycle is the same as s4_growth dosing")
    return out
# ---------------- seeded growth ()
SEED = dict(worst=dict(Nd0=1e5, k_pure=300, vcrit=15, unseeded_mm=0.3, rate=10), mid=dict(Nd0=1e4, k_pure=800, vcrit=50, unseeded_mm=1.0, rate=30), best=dict(Nd0=1e3, k_pure=1300, vcrit=150, unseeded_mm=3.0, rate=100))   # defects /cm2, W/mK, um/h, mm, um/h
ORI = {"<100>": 1.0, "<110>": 0.85, "<111> (faceted)": 0.6}
def defects(cs, v, Nd0, vcrit, misorient_deg=0.0):
    ex = max(0.0, v / vcrit - 1.0)
    return Nd0 * (1 + 40 * ex ** 2) + 2e3 * misorient_deg                      # inherited + constitutional-supercooling cells above the critical rate + low-angle boundaries from tilt (A)
def kq(cs, Nd, k_pure): return k_pure / (1 + Nd / 1e6)                         # defect scattering: half of k lost at 1e6 /cm2 (A)
def seeded:
    out = {}
    for cs in CS:
        p = SEED[cs]; res = {}
        sweep = []
        for v in (p["rate"] * f for f in (0.25, 0.5, 1, 1.5, 2, 3, 5)):
            Nd = defects(cs, v, p["Nd0"], p["vcrit"]); k = kq(cs, Nd, p["k_pure"])
            sweep.append(dict(rate_um_h=v, defect_density_cm2=Nd, k_W_mK=k, k_share=k / p["k_pure"], k_x_rate=k * v))
        okq = [r for r in sweep if r["k_share"] >= 0.85]
        opt = max(okq or sweep, key=lambda r: r["k_x_rate"])                  # fastest rate that keeps >= 85% of the crystal's conductivity
        res["rate_sweep"] = sweep; res["best_rate"] = opt; res["unconstrained_best_rate"] = max(sweep, key=lambda r: r["k_x_rate"])
        # piece size vs time: target 50 mm
        Lt = 50.0; rows = []
        for seed_mm in (2, 5, 10, 20, 30):
            for ori, f in ORI.items:
                if ori != "<100>" and seed_mm not in (10,): continue
                v = opt["rate_um_h"] * f
                t = max(0.0, (Lt - seed_mm)) * 1e3 / v                          # hours to reach 20 mm from the seed by growth normal to the face
                area = math.pi * (seed_mm / 20.0) ** 2                          # seed face area, cm2
                vol_rate = area * v * 1e-4                                      # cm3 per hour at the face (v um/h = 1e-4 cm/h)
                rows.append(dict(seed_mm=seed_mm, orientation=ori, time_to_50mm_h=t, face_area_cm2=area, volume_rate_cm3_h=vol_rate))
        res["seed_table"] = rows
        t_unseeded = (Lt - p["unseeded_mm"]) * 1e3 / opt["rate_um_h"]           # unseeded: crystals nucleate at random and the largest starts at unseeded_mm
        big = [r for r in rows if r["seed_mm"] == 30 and r["orientation"] == "<100>"][0]
        res["unseeded_time_to_50mm_h"] = t_unseeded; res["speedup_30mm_seed_vs_unseeded"] = (t_unseeded / big["time_to_50mm_h"]) if big["time_to_50mm_h"] > 0 else None
        res["volume_rate_gain_30mm_seed_vs_unseeded_nucleus"] = big["volume_rate_cm3_h"] / (math.pi * (p["unseeded_mm"] / 20.0) ** 2 * opt["rate_um_h"] * 1e-4)
        # orientation / tilt / seed quality
        res["tilt"] = {str(a): dict(defects_cm2=defects(cs, opt["rate_um_h"], p["Nd0"], p["vcrit"], a), k_W_mK=kq(cs, defects(cs, opt["rate_um_h"], p["Nd0"], p["vcrit"], a), p["k_pure"])) for a in (0, 1, 3, 10)}
        res["seed_quality"] = {str(q): dict(k_W_mK=kq(cs, defects(cs, opt["rate_um_h"], q, p["vcrit"]), p["k_pure"])) for q in (1e2, 1e3, 1e4, 1e5, 1e6)}
        # slicing and reuse ( grow-then-slice)
        kerf, wafer = 0.20, 0.50                                                # mm (wire saw kerf, wafer thickness) (A)
        boule = 20.0; seed_keep = 1.0
        per_boule = int((boule - seed_keep) / (kerf + wafer))
        reuse = []
        for cycles in (1, 3, 5, 10):
            mm_grown = boule - 10                                               # each cycle regrows 10 mm from the retained seed slab
            wafers = (mm_grown / (kerf + wafer)) * cycles
            t_cycle = mm_grown * 1e3 / opt["rate_um_h"]
            a_seed = math.pi * (30 / 20.0) ** 2; a_nuc = math.pi * (p["unseeded_mm"] / 20.0) ** 2
            reuse.append(dict(wafer_area_cm2_per_100h_seeded_30mm=wafers / (t_cycle * cycles) * 100 * a_seed, wafer_area_cm2_per_100h_unseeded=wafers / (t_cycle * cycles) * 100 * a_nuc, cycles=cycles, wafers=wafers, time_h=t_cycle * cycles, wafers_per_100h=wafers / (t_cycle * cycles) * 100, material_lost_to_kerf=kerf / (kerf + wafer)))
        res["slicing"] = dict(wafers_from_one_20mm_boule=per_boule, kerf_mm=kerf, wafer_mm=wafer, reuse=reuse, note="reusing a retained seed slab skips the slow first 10 mm; kerf wastes 29% of the grown thickness (A)")
        km = BA.k_of_t(CASE[cs], 2.0)
        tiles = [dict(piece_mm=m, k_with_seams=km / (1 + km * (CASE[cs]["rgb"] * 3 + 2.0 / CASE[cs]["G"]) / (m * 1e-3))) for m in (0.03, 0.3, 3, 20)]
        res["tile_seams"] = tiles
        out[cs] = res
    return out
def main:
    o = dict(routes=routes, materials=materials, shapes=shapes, regrow=regrow, seeded=seeded)
    # placement comparison at mid reach sets
    pl = {}
    for cs in CS:
        rho = dict(worst=2.0, mid=4.0, best=8.0)[cs]          # disc radius (mm) a port serves on a short run: assumed so that port placement is visible (A)
        pl[cs] = dict(rho_mm=rho, rows={m: {str(N): coverage(m, N, rho) for N in (2, 4, 8, 16)} for m in METHODS})
    o["placement"] = pl
    o["carry_forward"] = [dict(item="Real reach of arsenic and boron species into a BAs preform or flux pocket", why="sticking, pore size, stirring gain and diffusion are assumed (worst / middle / best)", test_later="infiltration trials on a coupon with 2, 4 and 8 ports; weigh and section"),
                          dict(item="Mold material trials with boron and arsenic at ~1250 K", why="compatibility and CTE are public ranges for similar pairs, not tested with BAs", test_later="pBN, SiC and W coupons in a sealed ampoule: contact, release, stress"),
                          dict(item="Defect density versus growth rate and seed quality", why="critical rate and defect law are assumed", test_later="seeded growth at 3 rates; etch-pit and thermal-conductivity map"),
                          dict(item="Wire-saw kerf and wafer yield on BAs", why="BAs hardness / brittleness assumed", test_later="slice a test crystal; count cracked wafers")]
    json.dump(o, open(W + "/ck/mold_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/mold_results.json", 0o600); return o
if __name__ == "__main__":
    o = main
    for cs in CS:
        r = o["routes"][cs]
        print(cs, {rt: (round(r[rt]["block 5 mm"]["best"]["good"], 2), r[rt]["block 5 mm"]["best"]["N"], round(r[rt]["block 5 mm"]["time_to_fill_h"])) for rt in r}, "reach", {rt: round(r[rt]["block 5 mm"]["reach_mm"], 2) for rt in r})
        print("  mold best", o["materials"][cs]["best"], "| seed speedup", round(o["seeded"][cs]["speedup_30mm_seed_vs_unseeded"], 2), "best rate", round(o["seeded"][cs]["best_rate"]["rate_um_h"]), "k", round(o["seeded"][cs]["best_rate"]["k_W_mK"]))
