#!/usr/bin/env python3
"""STEP 4 add-on (project  + ): boron arsenide (BAs) thin-film making routes. ALL FIVE ROUTES ARE the (, the typed answer): (1) assembly line making small sections joined by fusing / welding / the appropriate method; (2) AI-printed small robot arms / hands / parts repeating the process to make ever smaller tools; (3) lasers;
(4) obsidian or the sharpest available edge for cutting thin; (5) molding through filters / stencils with tiny holes, material soaked or pushed through, stacked like painting / tattoo templates. : the inventions may serve as tools / enablers (tested in part B; untestable ones are carry-forward items).
BAs is a public material (closed card ); only its use in the stack can be the. Anchors from public literature (checked 19 Nov 2026): single crystals 900-1300 W/m/K; a 0.59 x 1.76 um BAs platelet 186 W/m/K (boundary-scattering MFP 1.15 um, calculated 780 W/m/K without defects); MBE films well below single-crystal values (grain boundaries and point defects limit them);
Al/BAs interface conductance 130 MW/m2/K (TDTR). Everything else is (A) with worst / middle / best. Honest feasibility notes included in the output."""
import os, sys, json, math, random, itertools, statistics, time
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
CASE = {"worst": dict(kdef=250.0, G=60e6, rgb=5e-9, rc=3e-9, join_defect=0.05, edge_nm=6.0, metro_nm=30.0, fid=0.55, tol_nm=200.0, polish=1.0),
        "mid":   dict(kdef=500.0, G=130e6, rgb=2e-9, rc=1.5e-9, join_defect=0.01, edge_nm=3.0, metro_nm=10.0, fid=0.35, tol_nm=80.0, polish=1.0),
        "best":  dict(kdef=1000.0, G=250e6, rgb=5e-10, rc=5e-10, join_defect=0.002, edge_nm=1.5, metro_nm=3.0, fid=0.2, tol_nm=30.0, polish=1.0)}
LAMBDA_UM = 1.0            # effective phonon mean free path scale for thickness suppression (anchored to the 1.15 um platelet, A)
def k_of_t(c, t_um): return c["kdef"] / (1.0 + LAMBDA_UM / max(t_um, 1e-3))
def r_film_cross(c, t_um, kfac=1.0): return (t_um * 1e-6) / (k_of_t(c, t_um) * kfac) + 2.0 / c["G"]
# ---------------------------------------------------------------- the stack: baseline = the AlN film (k 35, 20 um) with 20% Cu pillars; the rest of the path (spreader, base, cooling) R_rest
K_AIN, T_AIN, K_CU = 35.0, 20e-6, 400.0
R_REST = {"worst": 6.0e-5, "mid": 4.0e-5, "best": 2.5e-5}        # m2K/W of everything else in the cooling path (A)
QFLUX = 1.0e6                                                      # 100 W/cm2
def r_with_pillars(rf, t_m, phi, rc_cu): return 1.0 / (phi / (t_m / K_CU + rc_cu) + (1 - phi) / rf)
def stack(case, rfilm, t_m, phi):
    c = CASE[case]; r = r_with_pillars(rfilm, t_m, phi, c["rc"]) + R_REST[case]; return r, QFLUX * r
def baseline(case):
    c = CASE[case]; rf = T_AIN / K_AIN + 2e-8; return stack(case, rf, T_AIN, 0.20)
# ---------------------------------------------------------------- part A1: film physics
def tower:
    """film used as the bond layer between N stacked dies (the tower): the film resistance is paid N times"""
    out = {}
    for cs, c in CASE.items:
        rows = []
        for N in (1, 8, 16, 32):
            rb = baseline(cs)[0] - R_REST[cs]; base = N * rb + R_REST[cs]
            for t in (20.0, 2.0, 0.5):
                rf = r_film_cross(c, t); r1 = r_with_pillars(rf, t * 1e-6, 0.2, c["rc"]); tot = N * r1 + R_REST[cs]
                rows.append(dict(N=N, t_um=t, dT_his_aln=QFLUX * base, dT_bas=QFLUX * tot, gain_pct=100 * (1 - tot / base)))
        k_dep = {t: 400.0 * 100.0 / k_of_t(c, t) for t in (2.0, 20.0, 100.0)}
        out[cs] = dict(rows=rows, spreader_note=f"as a heat SPREADER a film must carry as much heat sideways as 100 um of copper (k*t = 0.04 W/K): a BAs film would need {400.0*100.0/k_of_t(c,100.0):.0f} um at its 100 um conductivity ({k_of_t(c,100.0):.0f} W/m/K); a 2 um film carries only {100*k_of_t(c,2.0)*2/ (400*100):.1f}% of that")
    return out
def a1:
    out = {}
    for cs, c in CASE.items:
        rows = []
        for t in (20.0, 5.0, 2.0, 1.0, 0.5, 0.2, 0.1, 0.05, 0.02):
            k = k_of_t(c, t); rf = r_film_cross(c, t); rb = baseline(cs)
            r20, dT20 = stack(cs, rf, t * 1e-6, 0.20); r0, dT0 = stack(cs, rf, t * 1e-6, 0.0)
            rows.append(dict(t_um=t, k=k, R_film=rf, R_bulk_part=t * 1e-6 / k, R_interfaces=2 / c["G"], dT_pillars20=dT20, dT_nopillars=dT0, base_dT=rb[1], gain_vs_his_aln_pct=100 * (1 - dT20 / rb[1])))
        # thickness where the film's own bulk resistance equals its two interfaces
        ts = [x for x in rows if x["R_bulk_part"] <= x["R_interfaces"]]
        out[cs] = dict(rows=rows, interface_limited_below_um=(ts[0]["t_um"] if ts else None), baseline_dT_K=baseline(cs)[1])
    return out
# ---------------------------------------------------------------- A2 routes
def route1(cs):
    c = CASE[cs]; res = []
    JOIN = {"laser fuse": dict(rgb=c["rgb"] * 3.0, defect=c["join_defect"] * 3.0, as_release=True, note="local melt / decomposition at the seam: arsenic loss and a damaged seam"),
            "diffusion bond (pressure + heat below decomposition)": dict(rgb=c["rgb"] * 1.5, defect=c["join_defect"] * 1.5, as_release=False, note="no melt; needs flat, clean, matched faces"),
            "metal braze layer (Cu / Au interlayer)": dict(rgb=c["rgb"] * 1.0 + 1e-9, defect=c["join_defect"] * 0.8, as_release=False, note="adds a metal layer at each seam (extra resistance, but robust)"),
            "lateral epitaxial regrowth over the seam": dict(rgb=c["rgb"], defect=c["join_defect"] * 2.0, as_release=False, note="optional add-on (sealed choice): needs a growth reactor, not an assembly line")}
    for tile in (20.0, 100.0, 500.0, 2000.0):                              # tile edge, um
        for jn, j in JOIN.items:
            t_um = 2.0; k = k_of_t(c, t_um); k_in = k / (1 + k * j["rgb"] / (tile * 1e-6))                  # in-plane: tile conduction in series with a seam every tile length
            seams_per_cm2 = 2 * (1e4 / tile) ** 2 ** 0 * (1e4 / tile) if False else 2 * (1e4 / tile) * (1e4 / tile)          # seams (edges) per cm2 = 2 N, N tiles/cm2
            ntile = (1e4 / tile) ** 2; seams = 2 * ntile; p_good = (1 - j["defect"]) ** seams if seams < 1e7 else 0.0
            span_cm = 1.0; yield_cm2 = p_good
            place_s = 0.5 if tile >= 500 else 0.2; time_cm2_h = ntile * (place_s + (1.0 if jn.startswith("laser") else 2.0)) / 3600.0
            out_ = dict(tile_um=tile, join=jn, k_in_plane=k_in, k_in_plane_vs_tile=k_in / k, seam_defect_prob=j["defect"], film_cm2_yield_if_no_repair=p_good, bad_seams_per_cm2=seams * j["defect"], seams_per_cm2=seams, line_hours_per_cm2=time_cm2_h, arsenic_release=j["as_release"], note=j["note"])
            res.append(out_)
    # arsenic release by laser-fusing: seam volume x fraction decomposed
    seam_um = 5.0; per_cm2_seam_len_cm = 2 * (1e4 / 100.0)             # for 100 um tiles
    vol = (per_cm2_seam_len_cm * 1e4) * seam_um * 2.0 * 1e-18        # m3 (length um * width um * depth 2 um)
    m_as = vol * 5220.0 * 0.874                                       # kg of As if fully decomposed
    return dict(rows=res, arsenic_per_cm2_laser_seams_ug=m_as * 1e9, room_30m3_ug_per_m3=m_as * 1e9 / 30.0, osha_inorganic_arsenic_pel_ug_m3=10.0,
                note="whole-film decomposition is far worse: 1 cm2 x 1 um of BAs holds %.0f ug of arsenic (%.1f ug/m3 in a 30 m3 room, if all released)" % (1e-4 * 1e-6 * 5220 * 0.874 * 1e9, 1e-4 * 1e-6 * 5220 * 0.874 * 1e9 / 30))
def route2(cs):
    c = CASE[cs]; res = []
    for gen_ratio, nm in ((0.5, "each generation makes tools 1/2 the size"), (0.3, "1/3.3"), (0.1, "1/10")):
        for target_nm in (1000.0, 200.0, 50.0, 10.0):
            floors = {"3D printing (2-photon, ~100-150 nm features)": 120.0, "focused-ion / e-beam milling of tool tips (~10 nm)": 10.0}
            # fidelity: a tool reproduces the tool it makes only to fraction 'fid' of its own tolerance -> sigma_{n+1}^2 = (fid*sigma_n)^2 + metro^2 ; size_{n+1}=ratio*size_n but never below 10x sigma
            size = 50000.0; sig = 5000.0; gens = 0; hist = []
            floor = floors["3D printing (2-photon, ~100-150 nm features)"]
            while gens < 40:
                gens += 1; sig = math.sqrt((c["fid"] * sig) ** 2 + c["metro_nm"] ** 2); size = max(size * gen_ratio, 10 * sig, floor if gens < 6 else 10.0); hist.append((gens, size, sig))
                if size <= target_nm * 1.0001: break
                if gens > 3 and abs(hist[-1][1] - hist[-2][1]) < 1e-9: break
            ok = size <= target_nm * 1.0001; res.append(dict(ratio=gen_ratio, target_nm=target_nm, generations=gens, reached_nm=size, tolerance_nm=sig, ok=ok))
    return dict(rows=res, tolerance_floor_nm=c["metro_nm"] / math.sqrt(1 - c["fid"] ** 2), note="in this model the smallest tool is limited by about 10x the measuring error of the metrology, not by how many generations are made. Separately, public 2-photon 3D printing makes features of roughly 100-150 nm, so finer tool tips would need ion-beam or e-beam milling (modelled only as a floor on the first five generations)")
def route3(cs):
    c = CASE[cs]; out = {}
    delta_nm = 40.0; Fth = 0.5; rows = []
    for t_start, t_end in ((100.0, 5.0), (100.0, 1.0), (20.0, 1.0)):
        d_pulse = delta_nm * math.log(2.0); passes = (t_start - t_end) * 1e3 / d_pulse; spot_um = 10.0; area_cm2 = 1.0; spots = area_cm2 / ((spot_um * 1e-4) ** 2 * 0.785) * 2.0     # 50% overlap
        for rep in (1e6, 1e7):
            sec = spots * passes / rep; rows.append(dict(from_um=t_start, to_um=t_end, pulses_passes=passes, rep_hz=rep, seconds_per_cm2=sec, hours=sec / 3600))
    out["thinning"] = rows
    hz = 0.6                                                           # um heat-affected zone, ultrafast (A)
    out["kerf_um"] = 1.0; out["heat_affected_um"] = hz; out["surface_damage_note"] = "the thinned surface keeps a damaged layer of about the heat-affected depth (A: 0.1-1 um), larger than the target thickness at 100 nm"
    out["annealing"] = dict(note="laser annealing could heal arsenic vacancies only if arsenic overpressure is kept (BAs loses arsenic when heated); raises k_def by an assumed 1.0x / 1.2x / 1.5x (A)", k_def_gain={"worst": 1.0, "mid": 1.2, "best": 1.5}[cs])
    out["his_pulsed_laser"] = "the pulsed / change-only laser (invention #10) is a memory-bit light source, not an ablation source; its pulse energy is not on file here, so use as a process laser is a carry-forward item"
    return out
def route4(cs):
    c = CASE[cs]; rows = []
    TOOL = {"obsidian (volcanic glass), fractured edge": dict(H=6.0, edge=3.0), "obsidian, but chipped in use": dict(H=6.0, edge=15.0), "diamond knife": dict(H=80.0, edge=c["edge_nm"]), "cBN edge": dict(H=45.0, edge=c["edge_nm"] * 3), "sapphire edge": dict(H=22.0, edge=c["edge_nm"] * 4)}
    H_BAS = 19.0          # GPa, BAs hardness stand-in (A)
    for nm, t in TOOL.items:
        wear_per_um = (H_BAS / t["H"]) ** 3 * 0.02 if H_BAS > t["H"] else 0.001      # nm of edge lost per um of cut (A, abrasive-wear scaling)
        life_um = (5.0 * t["edge"]) / wear_per_um if wear_per_um else 1e9              # edge may grow to 5x before cuts stop being clean
        tmin = 10 * t["edge"]                                                           # thinnest slice ~10 edge radii (ultramicrotome practice, A)
        rows.append(dict(tool=nm, hardness_GPa=t["H"], edge_nm=t["edge"], tool_harder_than_BAs=t["H"] > H_BAS, thinnest_slice_nm=tmin, cutting_length_before_blunt_um=life_um, usable=(t["H"] > 1.2 * H_BAS)))
    return dict(rows=rows, note="a cutting edge must be clearly harder than the work: obsidian (about 6 GPa) is softer than BAs (about 19 GPa, A) so it blunts at once; it suits soft stencil / carrier layers, not BAs. A diamond edge is the sharp, hard option. BAs is brittle: slices thinner than a few hundred nm chip and cleave instead of slicing (A).")
def route5(cs):
    c = CASE[cs]; rows = []
    for pore_nm in (1000.0, 300.0, 100.0, 30.0):
        pitch = pore_nm * 1.6; open_frac = (math.pi / (2 * math.sqrt(3))) * (pore_nm / pitch) ** 2
        gam = 0.5; dP_MPa = 4 * gam * 0.8 / (pore_nm * 1e-9) / 1e6            # liquid infiltration pressure, J/m2 surface tension (A)
        for aspect in (2, 5, 10):
            h_nm = aspect * pore_nm
            # green body of BAs nanopowder pushed through: density ~0.55 (A) then sintered to rho_s
            for rho in (0.55, 0.75, 0.92):
                phi = 1 - rho; k_s = c["kdef"] / (1 + LAMBDA_UM / (pore_nm / 1000.0 * 3))               # grain size ~ 3 pore diameters limits phonons
                k_mat = k_s * (1 - phi) / (1 + phi / 2)                                              # Maxwell-Eucken porous medium
                grain_um = pore_nm / 1000.0 * 3; k_gb = k_mat / (1 + k_mat * c["rgb"] / (grain_um * 1e-6))
                rows.append(dict(pore_nm=pore_nm, aspect=aspect, template_h_nm=h_nm, open_fraction=open_frac, infiltration_MPa=dP_MPa, density=rho, k_eff=k_gb))
    # layers needed to fill the continuous film by offset stacking, overlay error accumulating
    lay = []
    for n in (2, 4, 8, 16):
        sig = c["tol_nm"] * math.sqrt(n); lay.append(dict(layers=n, overlay_sigma_nm=sig, ok_for_100nm_features=(sig < 30)))
    best = max([r for r in rows if r["density"] == 0.92 and r["aspect"] == 5], key=lambda r: r["k_eff"])
    return dict(rows=rows, stacking=lay, best_dense=best, note="a filter or stencil makes arrays (nanowires, dots) not a film: each template layer has open area at most 90.7% (hexagonal) so at least two offset layers are needed for a continuous layer; the pushed-in material is a powder or precursor, so after sintering the film is porous with many grain boundaries, which is where the conductivity goes (see k_eff).")

# ---------------------------------------------------------------- route 6 (): magnets + a temporary magnetic coating / solution, to pull BAs through stencils or soak it with precision, then remove it
MAGC = {"worst": dict(Ms=2.0e5, shell_nm=50.0, gradB=50.0, eta=3e-3, theta=0.30, strip="weak (plain rinse)", S=500.0),
        "mid":   dict(Ms=3.0e5, shell_nm=20.0, gradB=200.0, eta=1e-3, theta=0.05, strip="acid etch + rinse", S=200.0),
        "best":  dict(Ms=4.5e5, shell_nm=10.0, gradB=1000.0, eta=5e-4, theta=0.005, strip="acid etch + plasma clean", S=100.0)}
KB, TK = 1.380649e-23, 300.0
def route6(cs):
    m = MAGC[cs]; out = {}
    # (a) native pull on BAs itself. BAs is a nonmagnetic semiconductor (weakly diamagnetic): volume susceptibility about -1e-5 (A, typical semiconductor).
    chi = -1.0e-5; mu0 = 4e-7 * math.pi; rho = 5220.0; g = 9.81; nat = []
    for d_um in (0.1, 1.0, 10.0):
        r = d_um * 0.5e-6; V = 4 / 3 * math.pi * r ** 3
        BgB = 1000.0                                           # T2/m: very strong permanent-magnet / pole-tip gradient
        F = abs(chi) * V * BgB / mu0; W = rho * V * g; v = F / (6 * math.pi * m["eta"] * r); Dm = KB * TK / (6 * math.pi * m["eta"] * r)
        nat.append(dict(particle_um=d_um, force_over_weight=F / W, drift_velocity_m_s=v, brownian_rms_um_per_s=1e6 * math.sqrt(2 * Dm), drift_um_per_s=v * 1e6))
    out["native_diamagnetic"] = nat
    # (b) magnetic-carrier coating (Fe3O4-like shell on a BAs flake 1 x 1 x 0.5 um, saturated in a field gradient)
    flake = (1e-6, 1e-6, 0.5e-6); sh = m["shell_nm"] * 1e-9; Vb = flake[0] * flake[1] * flake[2]; Vsh = 2 * (flake[0] * flake[1]) * sh + 4 * (flake[0] * flake[2]) * sh   # shell on all faces
    Vmag = Vsh; mom = m["Ms"] * Vmag; F = mom * m["gradB"]; req = (Vb * rho * g) # weight
    r_eq = (3 * Vb / (4 * math.pi)) ** (1 / 3); v = F / (6 * math.pi * m["eta"] * r_eq); Dd = KB * TK / (6 * math.pi * m["eta"] * r_eq)
    pore_um = 0.3; h_um = 1.5                                    # the tiny-hole stencil (route 5): 300 nm pore, 5:1 deep ~ 1.5 um
    t_pull = h_um * 1e-6 / v if v > 0 else float("inf"); sigma = math.sqrt(2 * Dd * t_pull) * 1e9
    B = 0.2; align = mom * B / (KB * TK)
    out["coated"] = dict(shell_nm=m["shell_nm"], magnetic_volume_share=Vmag / (Vmag + Vb), moment_Am2=mom, force_N=F, force_over_weight=F / req, velocity_um_s=v * 1e6, time_to_pull_through_s=t_pull, thermal_position_sigma_nm=sigma, sigma_over_pore=sigma / (pore_um * 1e3), alignment_energy_over_kT_at_0p2T=align,
                         plain_push_pressure_needed_MPa=4 * 0.5 * 0.8 / (pore_um * 1e-6) / 1e6, magnetic_pull_pressure_equiv_kPa=F / (math.pi * (pore_um * 1e-6 / 2) ** 2) / 1e3)
    out["thickness_note"] = "a magnet sets WHERE a flake goes, not HOW THIN it is; thickness comes from the flake itself (cleaving, thinning, deposition) or from the template height. Magnetic pull helps place, align and feed very thin flakes without touching them."
    # (c) removal, residue, contamination, effect on thermal conductivity
    t_um = 0.5; n_area = 1.0e19; n_vol = 7.3e28
    c_fe = 2 * m["theta"] * n_area / (n_vol * t_um * 1e-6)         # atomic fraction if residue atoms end up spread through the film (diffuse in during any anneal)
    kfac_bulk = 1.0 / (1.0 + m["S"] * c_fe * 1e3)                   # S per 1e-3 atomic fraction (A)
    R_res_int = 2 * m["theta"] * (2e-9 / 3.0)                       # residue oxide patch on both interfaces (2 nm of oxide, k = 3 W/m/K)
    c = CASE[cs]; rf0 = r_film_cross(c, t_um); rf1 = r_film_cross(c, t_um, kfac=kfac_bulk) + R_res_int
    r0, dT0 = stack(cs, rf0, t_um * 1e-6, 0.2); r1, dT1 = stack(cs, rf1, t_um * 1e-6, 0.2); b = baseline(cs)[1]
    rb_ = baseline(cs)[0] - R_REST[cs]; tw = {}
    for N in (16, 32):
        base_t = N * rb_ + R_REST[cs]; ca = N * r_with_pillars(rf0, t_um * 1e-6, 0.2, c["rc"]) + R_REST[cs]; rr_ = N * r_with_pillars(rf1, t_um * 1e-6, 0.2, c["rc"]) + R_REST[cs]
        tw[N] = dict(gain_clean_pct=100 * (1 - ca / base_t), gain_residue_pct=100 * (1 - rr_ / base_t))
    out["residue"] = dict(tower=tw, residue_coverage_theta=m["theta"], removal=m["strip"], fe_atomic_fraction_if_diffused=c_fe, k_factor_if_diffused=kfac_bulk, added_interface_R=R_res_int, film_R_clean=rf0, film_R_residue=rf1, dT_clean=dT0, dT_with_residue=dT1, gain_clean_pct=100 * (1 - dT0 / b), gain_with_residue_pct=100 * (1 - dT1 / b),
                          k_film_clean=k_of_t(c, t_um), k_film_residue=k_of_t(c, t_um) * kfac_bulk)
    out["contamination_flags"] = ["iron is a fast-diffusing contaminant that ruins silicon devices (public knowledge): any iron-coated carrier must never touch a silicon-device line without a clean-room barrier", "an acid etch that removes iron oxide must be checked against BAs and the other materials in the stack (not tested here)", "magnetic particles left in a pore or a seam are also voids and extra grain boundaries"]
    return out
def route6_unmagnetised_check:
    return dict(note="BAs is a nonmagnetic semiconductor, not a metal with a magnetic field of its own, so magnets alone do almost nothing to it; the idea works only as a TEMPORARY magnetic carrier (coating, or particles bonded on) that is removed afterwards")
def bas_total(cs, route, t_um, phi=0.2, kfac=1.0):
    c = CASE[cs]; rf = r_film_cross(c, t_um, kfac); r, dT = stack(cs, rf, t_um * 1e-6, phi); return r, dT
def a2:
    out = {}
    for cs, c in CASE.items:
        r1, r2, r3, r4, r5 = route1(cs), route2(cs), route3(cs), route4(cs), route5(cs)
        base_r, base_dT = baseline(cs)
        res = {}
        # route 1: tiles joined. cross-plane film resistance unaffected by seams (heat goes through the thickness), unless the seam area fraction f_seam (gap) bypasses: seam gap fraction = join width / tile
        for tile, jn in ((100.0, "diffusion bond (pressure + heat below decomposition)"), (100.0, "laser fuse"), (500.0, "diffusion bond (pressure + heat below decomposition)")):
            row = [x for x in r1["rows"] if x["tile_um"] == tile and x["join"] == jn][0]; f_seam = min(0.5, 2.0 / tile * (3 if jn.startswith("laser") else 1.0) )
            kk = k_of_t(c, 2.0); rf = (1 - f_seam) ** -1 * r_film_cross(c, 2.0) + f_seam * 0   # seam area contributes no path (lost area) -> effective R scales by 1/(1-f)
            r_, dT = stack(cs, rf, 2e-6, 0.2); res[f"route 1: tiles {tile:.0f} um, {jn.split(' (')[0]}"] = dict(thickness_um=2.0, dT=dT, gain_vs_his_aln_pct=100 * (1 - dT / base_dT), yield_cm2=row["film_cm2_yield_if_no_repair"], note=row["note"])
        # route 2: tools bootstrapped: enables the thinnest films the other routes need; result thickness limited by tolerance
        reach = [x for x in r2["rows"] if x["ratio"] == 0.3 and x["target_nm"] == 200.0][0]
        res["route 2: bootstrapped tools (enabler, no film by itself)"] = dict(generations_to_200nm=reach["generations"], reached_nm=reach["reached_nm"], ok=reach["ok"], tolerance_floor_nm=r2["tolerance_floor_nm"])
        # route 3: laser thinned film: thickness 1 um, damaged layer lowers k by factor
        dmg = min(0.9, 0.6 / 1.0); rf = r_film_cross(c, 1.0, kfac=(1 - dmg * 0.5)); r_, dT = stack(cs, rf, 1e-6, 0.2); res["route 3: laser-thinned to 1 um"] = dict(thickness_um=1.0, dT=dT, gain_vs_his_aln_pct=100 * (1 - dT / base_dT), hours_per_cm2_at_1e7Hz=[x for x in r3["thinning"] if x["to_um"] == 1.0 and x["rep_hz"] == 1e7][0]["hours"], note="surface damage layer assumed to halve k in the top 0.6 um")
        # route 4: diamond-knife slices (can't do obsidian on BAs)
        dk = [x for x in r4["rows"] if x["tool"] == "diamond knife"][0]; tmin = max(dk["thinnest_slice_nm"] / 1000.0, 0.3)
        rf = r_film_cross(c, tmin, kfac=0.8); r_, dT = stack(cs, rf, tmin * 1e-6, 0.2); res["route 4: diamond-edge slices"] = dict(thickness_um=tmin, dT=dT, gain_vs_his_aln_pct=100 * (1 - dT / base_dT), note="slice as thin as ~10 edge radii (A); brittle chipping assumed to cost 20% of k")
        ob = [x for x in r4["rows"] if x["tool"].startswith("obsidian (volcanic")][0]; res["route 4: obsidian edge on BAs"] = dict(usable=ob["usable"], cutting_length_before_blunt_um=ob["cutting_length_before_blunt_um"], note="softer than BAs: blunts within a few microns of cutting")
        # route 5: stencil filled and sintered
        b = r5["best_dense"]; kf_eff = b["k_eff"]; t_um = max(b["template_h_nm"] / 1000.0 * 2, 0.2); rf = t_um * 1e-6 / kf_eff + 2 / c["G"]; r_, dT = stack(cs, rf, t_um * 1e-6, 0.2); res["route 5: stencil / template layers, densest case"] = dict(thickness_um=t_um, k_eff=kf_eff, dT=dT, gain_vs_his_aln_pct=100 * (1 - dT / base_dT), note=f"pore {b['pore_nm']:.0f} nm; k_eff {kf_eff:.0f} W/m/K")
        # reference: ideal crystalline film of the same thickness
        for t in (2.0, 0.5): rf = r_film_cross(c, t); r_, dT = stack(cs, rf, t * 1e-6, 0.2); res[f"reference: perfect-quality film {t} um (no route losses)"] = dict(thickness_um=t, dT=dT, gain_vs_his_aln_pct=100 * (1 - dT / base_dT))
        r6 = route6(cs); rs = r6["residue"]; res["route 6: magnetic carrier + stencil (), carrier fully removed"] = dict(thickness_um=0.5, dT=rs["dT_clean"], gain_vs_his_aln_pct=rs["gain_clean_pct"], note="ideal removal")
        res["route 6: magnetic carrier + stencil (), with removal residue"] = dict(thickness_um=0.5, dT=rs["dT_with_residue"], gain_vs_his_aln_pct=rs["gain_with_residue_pct"], note=f"residue coverage {rs['residue_coverage_theta']}, k film {rs['k_film_residue']:.0f} vs clean {rs['k_film_clean']:.0f}")
        out[cs] = dict(baseline_dT=base_dT, results=res, route1=r1, route2=r2, route3=r3, route4=r4, route5=r5, route6=r6, route6_note=route6_unmagnetised_check)
    return out
# ---------------------------------------------------------------- part B: the inventions as tools / enablers ()
def partB:
    out = {}
    # B1: Syldrun Lane A (the method, coordinate descent) tunes the film process parameters; compare to exhaustive + random
    FS = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; [sys.path.insert(0, p) for p in (FS + "/work-final-2026-11-19", FS + "/work-combine-2026-11-19", FS + "/work-race-g1-2026-11-19")]; os.environ.setdefault("OMP_NUM_THREADS", "1")
    try:
        from lane_util import lane_A
        res = {}
        for cs, c in CASE.items:
            SP = [("tile", [20.0, 100.0, 500.0, 2000.0]), ("join", ["laser fuse", "diffusion bond", "braze", "regrowth"]), ("t", [0.2, 0.5, 1.0, 2.0, 5.0, 10.0]), ("phi", [0.0, 0.1, 0.2, 0.3, 0.4]), ("anneal", [0, 1]), ("route", ["tile", "slice", "thin"])]
            JV = {"laser fuse": 3.0, "diffusion bond": 1.5, "braze": 1.2, "regrowth": 1.0}
            def F(p):
                tile, jn, t, phi, an, rt = p; kk = k_of_t(c, t) * (1.2 if an else 1.0)
                rf = t * 1e-6 / kk + 2 / c["G"]
                fseam = min(0.5, 2.0 / tile * JV[jn]) if rt == "tile" else 0.0
                pen = {"tile": 1.0 / (1 - fseam), "slice": 1.25 if t < 0.3 else 1.0, "thin": (1.5 if t < 1.0 else 1.1)}[rt]
                if rt == "slice" and t < 0.3: return 0.0
                r, dT = stack(cs, rf * pen, t * 1e-6, phi); return 1.0 / dT
            allp = list(itertools.product(*[v for _, v in SP])); vals = [F(p) for p in allp]; bi = max(range(len(allp)), key=lambda i: vals[i])
            ev = [0]
            def Fc(p): ev[0] += 1; return F(p)
            starts = [allp[0], allp[len(allp) // 2], allp[-1]]; best = None
            for s in starts:
                b, j, *_ = lane_A(SP, Fc, s, (("tile", "join"), ("t", "phi")), {})
                if best is None or j > best[1]: best = (b, j)
            rng = random.Random(3); rbest = max(F(tuple(rng.choice(v) for _, v in SP)) for _ in range(ev[0]))
            res[cs] = dict(space=len(allp), exhaustive_best=allp[bi], exhaustive_dT=1.0 / vals[bi], laneA_best=list(best[0]), laneA_dT=1.0 / best[1], laneA_evals=ev[0], laneA_vs_exhaustive=best[1] / vals[bi], random_same_evals_vs_exhaustive=rbest / vals[bi])
        out["B1_syldrun_laneA_process_tuning"] = res
    except Exception as e:
        import traceback; out["B1_syldrun_laneA_process_tuning"] = dict(error=repr(e), tb=traceback.format_exc[-500:])
    # B2 the cooling stack as the film's destination and as laser-process cooling
    c = CASE["mid"]; q_abs = 5.0e5                         # W/m2 absorbed average during laser thinning of a 1 cm2 area, A
    out["B2_his_cooling_path"] = {cs: dict(film_process_dT_K=q_abs * R_REST[cs], note="the same cooling path (Cu pillars, vapour-chamber base, spreader) holds the film during laser thinning; ΔT of the part during 50 W/cm2 absorbed average") for cs in CASE}
    # B3 the Swiftforge-style fast rebuild for the line: availability of a tool line
    def line_avail(mttr_h, mtbf_h=40.0, tool_swap=1.0): return mtbf_h / (mtbf_h + mttr_h * tool_swap)
    out["B3_swiftforge_style_fast_rebuild"] = {cs: dict(avail_normal=line_avail(m), avail_fast=line_avail(m / 6.0)) for cs, m in (("worst", 8.0), ("mid", 4.0), ("best", 2.0))}
    # B4 the slow-down energy recovery on the robot arms (flow model, PPA-6 numbers)
    try:
        fl = json.load(open(W + "/ck/flow_results.json"))["E5_net_balance"]["PPA-6 Swiftforge fab"]; out["B4_slowdown_recovery_on_arms"] = {cs: dict(cut_outside_energy=fl[cs]["cut_in_outside_energy"], self_run=fl[cs]["self_run_fraction"], share_from_recovery=fl[cs]["share_of_cut_from_recovery"]) for cs in CASE}
    except Exception as e: out["B4_slowdown_recovery_on_arms"] = dict(error=repr(e))
    # B5 lock / DMZ for the process recipe (IP secrecy): measured private-set-intersection cost for comparing recipe parameter sets without showing them
    try:
        lp = json.load(open(W + "/ck/lockphase_results.json")); out["B5_lock_dmz_for_recipes"] = dict(ms_per_item=lp["L1_shield_psi"]["n=256"]["ms_per_item"], correct=lp["L1_shield_psi"]["n=256"]["correct"], note="a recipe held by two parties can be matched for common steps without either seeing the other's list")
    except Exception as e: out["B5_lock_dmz_for_recipes"] = dict(error=repr(e))
    out["carry_forward"] = [
        dict(item="The prism / pulsed laser (invention #7, #10) as the process laser", why="its pulse energy, wavelength and spot are not specified in the record; needs the laser spec from the invention drafts", test_later="ablation threshold and thinning rate with the pulse parameters"),
        dict(item="AI-printed robot arms / hands ( idea 2)", why="needs a model of the printer, the print resolution of each generation and measured arm precision; only the tolerance-accumulation math is tested here", test_later="bootstrap simulation with real printer data"),
        dict(item="The new inventions 'when complete' ()", why="not complete yet; nothing to test", test_later="re-run part B when each is final"),
        dict(item="The optics (prism memory) as inspection / alignment metrology for the stencil stack", why="no overlay-metrology spec", test_later="overlay error budget with the optics"),
        dict(item="The materials (Cu-diamond spreader, [REDACTED media A], aerographite) as handling / bonding aids", why="no bonding or wetting data for BAs", test_later="bond and wetting tests, then rerun route 1 seams"),
        dict(item="Syldrun running the real line (closed loop, not just tuning)", why="needs sensor interfaces and a real line", test_later="hardware-in-the-loop"),
        dict(item="Arsenic safety case (enclosure, scrubber, waste)", why="engineering design and regulation check", test_later="safety review before any real work")]
    return out
if __name__ == "__main__":
    t = time.time; res = dict(film_physics=a1, tower=tower, routes=a2, his_inventions_as_enablers=partB, anchors=dict(single_crystal_W_mK="900-1300 (Science 2018 and two others)", platelet="186 +/- 46 W/mK for 0.59 x 1.76 um (APL 2016)", mbe_films="well below single crystal; defects and grain boundaries limit them (JVST 2024)", interface="130 MW/m2/K Al/BAs (TDTR)", note="values from the public search of 19 Nov 2026; the model parameters are (A)"))
    json.dump(res, open(W + "/ck/bas_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/bas_results.json", 0o600); print("done", round(time.time - t, 1))
