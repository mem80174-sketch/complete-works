#!/usr/bin/env python3
""" (project, ): fill the remaining rough spots, gaps, voids and grain boundaries in the BAs film with the NEXT-BEST thermal conductors (diamond, cBN, graphite / graphene, AlN, SiC, the materials) using the methods (stencils, magnets, pulsing, dosing).
Also : '' -> larger grains vs more joined sections. Earliest words: next-best fill =  itself; closest earlier ideas: 'fill in all gaps' (#0065, 9 Nov, about project gaps), pulsed / dosed methods  / , stencils .
Effective-medium model (Bruggeman) with interface resistance (Hasselman-Johnson), grain-boundary series resistance, Knudsen gas in nanogaps, rough-interface fill. Public physics; (A) assumed values; worst / middle / best."""
import os, sys, json, math
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W); CS = ("worst", "mid", "best")
import s4_bas as BA
CASE = BA.CASE
FILL = {  # name: (k_bulk W/mK, size-suppression length nm, interface conductance MW/m2K worst/mid/best, note)
 "diamond": (1500.0, 300.0, (100, 250, 450), "best conductor and a good acoustic match; costly to place"), "cubic BN": (700.0, 200.0, (80, 200, 350), "high k, electrically insulating"),
 "graphite / graphene flakes (random)": (450.0, 100.0, (40, 100, 200), "huge in-plane k but ~6 cross-plane; random flakes average down"), "graphite / graphene flakes (magnet-aligned, the magnets)": (1000.0, 100.0, (40, 100, 200), "diamagnetic flakes can be aligned by a field so the high-k plane bridges the gap (A)"),
 "AlN": (200.0, 100.0, (80, 150, 300), "crystalline; the film material"), "AlN (ALD / CVD nano-film)": (60.0, 20.0, (80, 150, 300), "conformal into nanogaps but low k when nano-grained (A)"), "SiC": (300.0, 100.0, (60, 120, 250), "good and cheap, strong"),
 "copper": (400.0, 40.0, (30, 60, 100), "electrically conducting; weak interface with BAs; the cooling stack uses it"), "copper-diamond composite (the spreader)": (600.0, 100.0, (50, 120, 250), "the spreader material"), "[REDACTED media A] paste (the liquid metal)": (16.5, 1e9, (10, 20, 50), "k is low but 600x air: a gap filler of last resort, conducts electricity")}
KAIR = 0.026; LAM_AIR = 68e-9
def k_gas(d_m): return KAIR / (1 + 2 * LAM_AIR / d_m)          # Knudsen: gas conductivity falls in nanogaps
VOID = dict(worst=dict(phi=0.15, dv=30e-9, open_gb=0.5, gb_gap=5e-9, dg=0.3e-6, Ra=200e-9, Ac=0.3), mid=dict(phi=0.06, dv=100e-9, open_gb=0.25, gb_gap=2e-9, dg=1.0e-6, Ra=50e-9, Ac=0.6), best=dict(phi=0.02, dv=400e-9, open_gb=0.05, gb_gap=1e-9, dg=3.0e-6, Ra=10e-9, Ac=0.9))
def k_matrix(cs, t_um=2.0): return BA.k_of_t(CASE[cs], t_um)
def r_gb(cs, fill_gb, filler=None, h=None, kf=None):
    v = VOID[cs]; Rc = CASE[cs]["rgb"]; Ro = v["gb_gap"] / k_gas(v["gb_gap"])
    if fill_gb > 0 and filler: Rf = v["gb_gap"] / kf + 2.0 / h; Ro_f = fill_gb * Rf + (1 - fill_gb) * Ro
    else: Ro_f = Ro
    return 1.0 / ((1 - v["open_gb"]) / Rc + v["open_gb"] / Ro_f)          # grain-boundary plane: closed and open patches conduct in PARALLEL (area-weighted conductance)
def k_grain_series(cs, Rgb, t_um=2.0):
    km = k_matrix(cs, t_um); return km / (1 + km * Rgb / VOID[cs]["dg"])
def bruggeman(comps):
    """comps: [(fraction, k)]; solve sum f_i (k_i - k)/(k_i + 2k) = 0 for k (3-D spheres)"""
    lo, hi = 1e-4, max(k for f, k in comps if f > 0) * 1.0001
    for _ in range(200):
        mid = 0.5 * (lo + hi); s = sum(f * (k - mid) / (k + 2 * mid) for f, k in comps)
        if s > 0: lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)
def keff(cs, filler, f_void, f_gb, residue=1.0, h_mult=1.0, kf_mult=1.0, unfillable=0.0):
    """effective conductivity of the film. f_void / f_gb = fraction of voids / open grain-boundary gaps filled (unfillable = share of voids too small for the filler)"""
    v = VOID[cs]; name = filler
    if filler is None: kf = 0.0; h = 1.0; ke = KAIR
    else:
        kb, lam, hs, note = FILL[filler]; hv = hs[CS.index(cs)] * 1e6 * h_mult; size = max(v["dv"] * (1 - 0.0), 1e-9)
        kf = kb / (1 + lam * 1e-9 / size) * residue * kf_mult; h = hv
    a = v["dv"] / 2.0; f_eff = f_void * (1 - unfillable)
    kf_i = kf / (1 + 2 * kf / (h * a)) if filler else 0.0                    # Hasselman-Johnson: filler with an interface resistance, radius a
    Rg = r_gb(cs, f_gb * (1 - unfillable), filler, h if filler else None, kf if filler else None); kgs = k_grain_series(cs, Rg)
    phi = v["phi"]; comps = [(1 - phi, kgs), (phi * f_eff, kf_i if filler else KAIR), (phi * (1 - f_eff), k_gas(v["dv"]))]
    return bruggeman(comps), kgs
def sweep:
    out = {}
    for cs in CS:
        res = {}; k0, kgs0 = keff(cs, None, 0.0, 0.0)
        res["_unfilled"] = dict(k_eff=k0, k_with_gb_only=kgs0, k_matrix_thickness_limited=k_matrix(cs), porosity=VOID[cs]["phi"], grain_um=VOID[cs]["dg"] * 1e6, open_gb_share=VOID[cs]["open_gb"], void_nm=VOID[cs]["dv"] * 1e9, R_gb_unfilled=r_gb(cs, 0.0))
        for n in FILL:
            row = {}
            for f in (0.0, 0.25, 0.5, 0.75, 1.0): row[f"{int(f*100)}%"] = keff(cs, n, f, f)[0]
            hs = {}
            for hm in (0.1, 0.3, 1.0, 3.0): hs[f"x{hm}"] = keff(cs, n, 1.0, 1.0, h_mult=hm)[0]
            res[n] = dict(k_eff_vs_fill=row, k_eff_full_fill_vs_interface=hs, interface_MW_m2K=FILL[n][2][CS.index(cs)], filler_k_after_size_effect=FILL[n][0] / (1 + FILL[n][1] * 1e-9 / VOID[cs]["dv"]), full_fill_gain_pct=100 * (row["100%"] / k0 - 1), best_possible=max(row.values))
        out[cs] = res
    return out
# ---------------------------------------------------------------- rough interface to the next layer (cross-plane)
def rough_interface(cs, filler, f_fill, h_mult=1.0):
    v = VOID[cs]; G = CASE[cs]["G"]; Ra = v["Ra"]; Ac = v["Ac"]; Rgap = Ra / k_gas(Ra)
    if filler:
        kb, lam, hs, note = FILL[filler]; kf = kb / (1 + lam * 1e-9 / max(Ra, 1e-9)); h = hs[CS.index(cs)] * 1e6 * h_mult; Rfill = Ra / kf + 2.0 / h
        Rg = 1.0 / (f_fill / Rfill + (1 - f_fill) / Rgap)
    else: Rg = Rgap
    return 1.0 / (Ac * G + (1 - Ac) / (Rg + 1.0 / G))
def rough:
    out = {}
    for cs in CS:
        c = CASE[cs]; base = BA.baseline(cs); res = {}
        for n in [None] + list(FILL):
            for ff in ((0.0,) if n is None else (0.5, 1.0)):
                Rif = rough_interface(cs, n, ff); k = keff(cs, n, ff, ff)[0]; t = 2.0e-6
                rf = t / k + Rif; r_, dT = BA.stack(cs, rf, t, 0.2); res[f"{n or 'no fill'} @ {int(ff*100)}%"] = dict(R_interface_m2K_W=Rif, k_eff=k, R_film=rf, dT=dT, gain_vs_his_aln_pct=100 * (1 - dT / base[1]))
        out[cs] = res; out[cs]["_base_dT"] = base[1]
    return out
# ---------------------------------------------------------------- the methods: how much of each void class can the owner actually fill
def methods:
    out = {}
    for cs, dp, f_nm, kpen, res_f, hm, dis in (("worst", 200e-9, 0.30, 0.5, 0.90, 1.0, 0.15), ("mid", 100e-9, 0.70, 0.7, 0.97, 1.3, 0.05), ("best", 50e-9, 0.95, 0.9, 0.99, 1.8, 0.01)):
        v = VOID[cs]; dv = v["dv"]; unf = 1 / (1 + math.exp((dv / dp - 1.0) * 4.0))      # share of voids smaller than the filler particle
        out[cs] = dict(particle_nm=dp * 1e9, void_nm=dv * 1e9, share_of_voids_too_small_for_particles=unf,
                       stencil_push=dict(note="stencil / template pushes or soaks filler paste into voids above the particle size ()", fills=1 - unf, filler_k_factor=1.0),
                       magnet_pull=dict(note="magnetic carrier pulls filler into the gap and aligns flakes; residue lowers the filler k ()", fills=(1 - unf) * 1.0, filler_k_factor=res_f),
                       pulsed_sinter=dict(note="pulsed pressure plus short pulsed heating fuses filler to the film and raises interface conductance, but a hot pulse above ~1200 K costs arsenic (see growth model)", interface_gain=hm, arsenic_risk="needs the overpressure dosing of the growth model"),
                       dosed_conformal=dict(note="dosed precursor (ALD / CVI of AlN, BN or carbon) fills nanogaps and open grain boundaries too small for particles ( dosing idea)", fills_small=f_nm, filler="AlN (ALD / CVD nano-film)", filler_k_factor=kpen, defect_share=dis))
    return out
def recipes:
    out = {}; M = methods
    for cs in CS:
        m = M[cs]; unf = m["share_of_voids_too_small_for_particles"]; f_big = 1 - unf; fn = m["dosed_conformal"]["fills_small"]
        cands = {}
        for n in ("diamond", "cubic BN", "graphite / graphene flakes (magnet-aligned, the magnets)", "AlN", "SiC", "copper-diamond composite (the spreader)", "[REDACTED media A] paste (the liquid metal)"):
            # large voids with the particle filler (stencil + magnet), small ones and open grain boundaries by dosed conformal AlN; interface gain from pulsed sinter
            res_f = m["magnet_pull"]["filler_k_factor"] if "magnet" in n or n in ("diamond", "cubic BN") else 1.0
            k_big, kgs = keff(cs, n, f_big, f_big, residue=res_f, h_mult=m["pulsed_sinter"]["interface_gain"])
            k_small, _ = keff(cs, "AlN (ALD / CVD nano-film)", fn, fn, kf_mult=m["dosed_conformal"]["filler_k_factor"])
            k0 = keff(cs, None, 0, 0)[0]
            # combine: voids split by size (big fraction filled by n, small by conformal AlN): weighted by void volume share
            wb = f_big; k_comb = wb * k_big + (1 - wb) * k_small if f_big < 1 else k_big; k_comb = max(k_comb, k0)
            k_perfect = keff(cs, n, 1.0, 1.0, h_mult=m["pulsed_sinter"]["interface_gain"])[0]
            cands[n] = dict(k_eff_recipe=k_comb, k_eff_perfect_fill=k_perfect, gain_recipe_pct=100 * (k_comb / k0 - 1), gain_perfect_pct=100 * (k_perfect / k0 - 1), fraction_of_perfect_gain=(k_comb - k0) / max(k_perfect - k0, 1e-9))
        best = max(cands, key=lambda n: cands[n]["k_eff_recipe"]); out[cs] = dict(unfilled_k=keff(cs, None, 0, 0)[0], candidates=cands, best_filler=best, perfect_BAs_reference=k_matrix(cs))
    return out
# ---------------------------------------------------------------- : larger pieces / grains vs joined sections
def larger:
    out = {}
    for cs in CS:
        km = k_matrix(cs); rg = r_gb(cs, 0.0); rows = []
        for dg in (0.1e-6, 0.3e-6, 1e-6, 3e-6, 10e-6, 30e-6):
            k = km / (1 + km * rg / dg); rows.append(dict(grain_um=dg * 1e6, k_inplane_with_gb=k, share_of_matrix=k / km))
        join = []
        for tile in (10e-6, 30e-6, 100e-6, 300e-6, 1e-3):
            Rs = CASE[cs]["rgb"] * 3 + 2.0 / CASE[cs]["G"]; seam_k = km / (1 + km * Rs / tile); good = (1 - CASE[cs]["join_defect"]) ** (2 * 1e-2 / tile * 0 + 1)
            join.append(dict(tile_um=tile * 1e6, k_inplane_with_seams=seam_k, share_of_matrix=seam_k / km, seams_per_cm=1e-2 / tile))
        out[cs] = dict(grain_rows=rows, tile_rows=join, answer="yes: bigger grains and bigger joined pieces both cut the number of boundaries a heat path crosses; the gain flattens once grain size is well above k * R_boundary (about %.1f um here); the limit is growth: bigger grains need slower, hotter or better-controlled growth, which is where arsenic loss bites (growth model)" % (km * rg * 1e6 * 10))
    return out
def main:
    o = dict(sweep=sweep, rough=rough, methods=methods, recipes=recipes, larger=larger)
    o["carry_forward"] = [dict(item="Real void, gap and grain-boundary statistics of a BAs film grown by the routes", why="porosity, void size, open-boundary share and gap widths are assumed (worst / middle / best)", test_later="electron microscopy and thermal-reflectance map of real films, then rerun"),
                          dict(item="Measured interface conductance of each filler on BAs", why="interface values are public ranges for similar pairs, not measured on BAs", test_later="TDTR of each filler / BAs pair"),
                          dict(item="Filler particle size and wetting in the stencils", why="particle sizes of 50-200 nm assumed", test_later="fill trials with real paste through the stencil")]
    json.dump(o, open(W + "/ck/fill_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/fill_results.json", 0o600); return o
if __name__ == "__main__":
    o = main
    for cs in CS:
        r = o["recipes"][cs]; print(cs, "unfilled", round(r["unfilled_k"], 1), "matrix", round(r["perfect_BAs_reference"], 1), "best", r["best_filler"], {n: round(v["k_eff_recipe"], 1) for n, v in list(r["candidates"].items)[:4]})
        s = o["sweep"][cs]["diamond"]; print("  diamond vs fill", {k: round(v, 1) for k, v in s["k_eff_vs_fill"].items}, "vs h", {k: round(v, 1) for k, v in s["k_eff_full_fill_vs_interface"].items})
        rr = o["rough"][cs]; print("  rough interface gain", {k: round(v["gain_vs_his_aln_pct"], 2) for k, v in list(rr.items)[:6] if k != "_base_dT"})
    print(json.dumps(o["larger"]["mid"]["grain_rows"][:3])[:300])
