#!/usr/bin/env python3
"""WAVE-DM-RIDE (): can hidden 'wave' dark matter explain SPARC rotation curves, and can it couple to light? Public data: SPARC (Lelli, McGaugh & Schombert 2016) rotation curves.
Citations VERIFIED this run: Schive, Chiueh & Broadhurst 2014 Nat. Phys. 10, 496 (cosmic structure from a coherent dark wave; soliton cores + granular haloes; Fornax m_B = 8.0e-23 eV, r_c = 0.93 kpc); Schive et al. 2014 PRL 113, 261302 (core-halo relation M_c ~ M_h^(1/3); r_c = 1.6 m22^-1 (M_h/1e9 Msun)^(-1/3) kpc at z=0); soliton density rho = 1.9 (m_B/1e-23 eV)^-2 (r_c/kpc)^-4 / [1+0.091 (r/r_c)^2]^8 Msun/pc^3 (accurate to 2% within 3 r_c); Hui, Ostriker, Tremaine & Witten 2017 PRD 95, 043541 (ultralight scalars, taken as cited, NOT separately verified this run); Berezhiani & Khoury 2015 PRD 92, 103510 (superfluid DM: axion-like eV-mass particles with strong self-interaction; superfluid core in galaxies; phonon-mediated MOND-like acceleration; clusters normal/mixed phase); Clowe et al. 2006 ApJ 648, L109 (Bullet Cluster 1E 0657-558: lensing mass peaks offset from the X-ray plasma by ~8 sigma); Sikivie 1983 PRL 51, 1415 (haloscope; power P = g^2 (rho_a/m_a) B0^2 V C Q, natural units, verified through the ADMX literature summary).
Model fit: per galaxy Upsilon_disk free with a 0.1 dex prior around 0.5, Upsilon_bulge = 0.7, 3 km/s error floor, catalogue distance and inclination FIXED (simplified compared with sparc_rar.py, which also fits nuisances). Soliton+NFW: M(<r) = M_sol(<r) inside r_eps = 3 r_c, then M_sol(r_eps) + [M_NFW(r) - M_NFW(r_eps)] beyond, r_c from the core-halo relation with the fitted M200 and a global m22 (grid). The 3 r_c transition and the continuity prescription are MY simplifications (Schive uses a fit to simulations). Cannot prove physics."""
import numpy as np, json, os, glob
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "cosmic-data"); Gk = 4.30091e-6; H0k = 0.070    # kpc km2/s2/Msun ; km/s/kpc
rows = {}
for l in open(os.path.join(D, "SPARC_Lelli2016c.mrt")).read().splitlines()[97:]:
    t = l.split()
    if len(t) < 18: continue
    try: rows[t[0]] = dict(T=int(t[1]), D=float(t[2]), Inc=float(t[5]), Vflat=float(t[15]), Q=int(t[17]))
    except Exception: pass
gals = {}
for f in sorted(glob.glob(os.path.join(D, "sparc_rotmod", "*_rotmod.dat"))):
    n = os.path.basename(f).replace("_rotmod.dat", ""); a = np.loadtxt(f)
    if n in rows and rows[n]["Q"] <= 2 and rows[n]["Inc"] >= 30 and len(a) >= 5: gals[n] = a
KM2KPC = 1e6 / 3.0857e19; GD = json.load(open(os.path.join(HERE, "twin-results", "sparc_rar.json")))["model_comparison"]["g_dagger_global_fit_m_s2"]
def vb2(a, ud): return ud * a[:, 4] * np.abs(a[:, 4]) + 0.7 * a[:, 5] * np.abs(a[:, 5]) + a[:, 3] * np.abs(a[:, 3])
def res(a, v2, ud): e = np.sqrt(a[:, 2]**2 + 9.0); return np.concatenate([(a[:, 1] - np.sqrt(np.maximum(v2, 1e-6))) / e, [np.log10(ud / 0.5) / 0.1]])
mfun = lambda y: np.log(1 + y) - y / (1 + y)
def mnfw(r, V200, c): r200 = V200 / (10 * H0k); return V200**2 * r200 / Gk * mfun(c * r / r200) / mfun(c)
def msol(r, rc, m22):
    rho0 = 1.9e7 * m22**-2 * rc**-4                         # Msun/kpc^3 (1.9 (m23)^-2 rc^-4 Msun/pc^3, m23 = 10 m22)
    x = np.linspace(0, max(r.max(), 3 * rc) * 1.0001, 4000); rho = rho0 / (1 + 0.091 * (x / rc)**2)**8; m = np.concatenate([[0], np.cumsum(0.5 * (rho[1:] * x[1:]**2 + rho[:-1] * x[:-1]**2) * np.diff(x)) * 4 * np.pi]); return np.interp(r, x, m), np.interp(3 * rc, x, m)
def v2_sol(r, V200, c, m22):
    M200 = V200**3 / (10 * Gk * H0k); rc = 1.6 / m22 * (M200 / 1e9)**(-1 / 3); ms, ms_e = msol(r, rc, m22); re = 3 * rc
    M = np.where(r < re, ms, ms_e + mnfw(r, V200, c) - mnfw(np.array([re]), V200, c)[0]); return Gk * M / r, rc
def v2_nfw(r, V200, c): return Gk * mnfw(r, V200, c) / r
def v2_bur(r, rho0, rs):
    x = r / rs; M = np.pi * rho0 * 1e6 * rs**3 * (np.log(1 + x**2) + 2 * np.log(1 + x) - 2 * np.arctan(x)); return Gk * M / r
def v2_mond(a, ud):
    gb = np.maximum(vb2(a, ud), 1e-6) / a[:, 0] * KM2KPC; go = gb / (1 - np.exp(-np.sqrt(gb / GD))); return go / KM2KPC * a[:, 0]
def run(fun, starts, lb, ub):
    best = (1e18, None)
    for p0 in starts:
        try: s = least_squares(fun, p0, bounds=(lb, ub))
        except Exception: continue
        if 2 * s.cost < best[0]: best = (2 * s.cost, s.x)
    return best
LB = [np.log10(0.1)]; UB = [np.log10(1.5)]
def fit(a, model, m22=None):
    r = a[:, 0]
    if model == "mond": return run(lambda p: res(a, v2_mond(a, 10**p[0]), 10**p[0]), [[np.log10(0.5)]], LB, UB)
    if model == "nfw": f = lambda p: res(a, vb2(a, 10**p[0]) + v2_nfw(r, 10**p[1], 10**p[2]), 10**p[0])
    if model == "bur": f = lambda p: res(a, vb2(a, 10**p[0]) + v2_bur(r, 10**p[2], 10**p[1]), 10**p[0])
    if model == "sol": f = lambda p: res(a, vb2(a, 10**p[0]) + v2_sol(r, 10**p[1], 10**p[2], m22)[0], 10**p[0])
    if model == "bur": st = [[np.log10(0.5), np.log10(rs), np.log10(r0)] for rs in (1.5, 5, 15) for r0 in (5, 30)]; lo = LB + [np.log10(0.1), -3]; hi = UB + [np.log10(200), 3]
    else: st = [[np.log10(0.5), np.log10(V), np.log10(c)] for V in (60, 120, 200) for c in (5, 12)]; lo = LB + [np.log10(10), 0.0]; hi = UB + [np.log10(500), np.log10(100)]
    return run(f, st, lo, hi)
M22 = [0.1, 0.3, 1.0, 3.0, 10.0]; per = []; names = list(gals)
for n in names:
    a = gals[n]; d = dict(galaxy=n, N=len(a), Vflat=rows[n]["Vflat"], T=rows[n]["T"]); d["chi2_mond"] = fit(a, "mond")[0]; d["chi2_nfw"] = fit(a, "nfw")[0]; d["chi2_burkert"] = fit(a, "bur")[0]
    for m in M22:
        c, p = fit(a, "sol", m); d["chi2_sol_m22_%g" % m] = c; d["rc_kpc_m22_%g" % m] = float(v2_sol(a[:, 0], 10**p[1], 10**p[2], m)[1]) if p is not None else None
    per.append(d); print(n, round(d["chi2_nfw"], 1), round(d["chi2_sol_m22_1"], 1), flush=True)
N = sum(p["N"] + 1 for p in per); ng = len(per)
tot = {k: float(sum(p["chi2_" + k] for p in per)) for k in ["mond", "nfw", "burkert"] + ["sol_m22_%g" % m for m in M22]}
kp = {k: (ng if k == "mond" else 3 * ng) + (1 if k.startswith("sol") else 0) for k in tot}
bic = {k: tot[k] + kp[k] * np.log(N) for k in tot}
bestm = min([k for k in tot if k.startswith("sol")], key=lambda k: tot[k])
wins = {k: 0 for k in ("mond", "nfw", "burkert", "soliton_best_m22")}
for p in per:
    sc = {"mond": p["chi2_mond"] + 1 * np.log(p["N"] + 1), "nfw": p["chi2_nfw"] + 3 * np.log(p["N"] + 1), "burkert": p["chi2_burkert"] + 3 * np.log(p["N"] + 1), "soliton_best_m22": p["chi2_" + bestm[:]] + 3 * np.log(p["N"] + 1)}; wins[min(sc, key=sc.get)] += 1
# core-halo exponent / radius test: where soliton wins at best m22, what are r_c values vs data coverage
rc_best = [p["rc_kpc_" + bestm.replace("sol_", "")] for p in per if p.get("rc_kpc_" + bestm.replace("sol_", "")) is not None]
out = dict(label="SPARC simplified fits (catalogue D and inclination fixed). Soliton+NFW is a simplified prescription. Cannot prove or exclude wave dark matter.", n_galaxies=ng, g_dagger_used=GD, total_chi2=tot, params=kp, BIC=bic, delta_BIC_vs_nfw={k: float(bic[k] - bic["nfw"]) for k in bic}, best_m22_grid_point=bestm, wins_by_per_galaxy_BIC=wins,
    soliton_rc_kpc_percentiles_best_m22=[float(np.percentile(rc_best, q)) for q in (10, 50, 90)] if rc_best else None, per_galaxy=per,
    reading="Same grid, same priors: compare delta_BIC_vs_nfw. A soliton core can mimic a cored (Burkert) profile in dwarfs but the prescription ties r_c to M200 (core-halo relation); a data preference for large m22 grid edges or no m22 that beats NFW means the core-halo prescription is not favoured by these curves. Published literature contains constraints from rotation curves and from stellar kinematics: not re-verified here.")
# --- superfluid DM generic -----
out["SUPERFLUID_DM_generic"] = dict(label="phonon-mediated MOND-like acceleration at galaxy scale (Berezhiani & Khoury 2015, verified)", rotation_curve_prediction="identical in form to the MOND/RAR fit above at the rotation-curve level (g = g_bar / (1 - exp(-sqrt(g_bar/g_dag)))) given its MOND-like phonon action; so total_chi2['mond'] is the superfluid-DM rotation-curve score, NOT a separate test", distinguishing_tests="clusters (normal/mixed phase), vortices, merger dynamics, bullet-like peaks (from the abstract); none are tested here (PENDING public cluster-lensing data)", link_to_BIG_WAVE="external-field and environment tests (BIG-WAVE) give no significant outer-slope dependence on environment (global p ~ 0.27-0.30): a null for any theory predicting strong environmental modulation of the SPARC outer curves, with the stated power.")
# --- mini-haloscope from COIL-LOOP + cavity (computed, honest) ---
hbar_eVs = 6.582119569e-16; eV2_W = 1.602176634e-19 / hbar_eVs * 1.602176634e-19 / 1.602176634e-19  # 1 eV^2 = (1 eV)(1 eV/hbar) -> J/s : eV * (eV/hbar)
eV2_W = 1.602176634e-19 * (1 / hbar_eVs) * 1.0 / 1.0                                              # 1 eV (in J) times 1 eV/hbar in 1/s: J/s per eV^2 (numerical: 1.6e-19 * 1.519e15)
Tesla_eV2 = 195.35; m_to_inv_eV = 5.0677e6; cm_to_inv_eV = 5.0677e4; kB = 1.380649e-23
def haloscope(B_T, V_m3, Q, C, f_Hz, Tsys, t_s, rho_GeVcm3=0.45, Qa=1e6, beta=1.0):
    ma = 6.62607015e-34 * f_Hz / 1.602176634e-19                                                     # eV
    rho = rho_GeVcm3 * 1e9 / cm_to_inv_eV**3; B = B_T * Tesla_eV2; V = V_m3 * m_to_inv_eV**3
    Ql = Q / (1 + beta); QQ = Ql * Qa / (Ql + Qa)
    P_per_g2 = (rho / ma) * B**2 * V * C * QQ * (beta / (1 + beta)) * 1.0 * 1e18 * eV2_W / 1.0   # W per (GeV^-1)^2: g in GeV^-1 -> eV^-1 = 1e-9; g^2 -> 1e-18 per (GeV^-1)^2
    P_per_g2 = (rho / ma) * B**2 * V * C * QQ * (beta / (1 + beta)) * 1e-18 * eV2_W                 # W / (GeV^-1)^2
    dnu_a = f_Hz / Qa; Pn = kB * Tsys * dnu_a; snr_per_g2 = P_per_g2 / Pn * np.sqrt(t_s * dnu_a)
    g5 = float(np.sqrt(5 / snr_per_g2)); fa = 5.70e-6 * 1e12 / (ma * 1e0) if False else (1e12 * 5.70e-6 / ma)  # GeV (QCD relation m_a f_a ~ 5.7e-6 eV 1e12 GeV, from memory)
    gksvz = 7.2973525693e-3 / (2 * np.pi * fa) * 1.92
    return dict(f_GHz=f_Hz / 1e9, m_a_eV=ma, P_per_g2_W_GeV2=float(P_per_g2), g_5sigma_GeV_inv=g5, g_KSVZ_GeV_inv_from_memory_relation=float(gksvz), factor_above_KSVZ=float(g5 / gksvz))
halo = [dict(label=l, B_T=B, V_L=V * 1e3, Q=Q, C=0.5, T_K=T, t_s=t, **haloscope(B, V, Q, 0.5, f, T, t)) for (l, B, V, Q, f, T, t) in (("home COIL-LOOP 10 mT, 1 L cavity, Q 1e4, 2 GHz, 300 K, 1 h", 0.01, 1e-3, 1e4, 2e9, 300.0, 3600.0), ("same, 1 week", 0.01, 1e-3, 1e4, 2e9, 300.0, 604800.0), ("same but 0.1 T permanent-magnet-class, 1 week", 0.1, 1e-3, 1e4, 2e9, 300.0, 604800.0), ("benchmark-class (chosen, NOT a quote of any experiment): 8 T, 100 L, Q 1e5, 2 GHz, 0.1 K-class noise, 1 week", 8.0, 0.1, 1e5, 2e9, 2.0, 604800.0))]
out["MINI_HALOSCOPE"] = dict(label="DEMO / UPPER LIMIT only, from CHOSEN parameters, Sikivie-type formula P = g^2 (rho/m) B^2 V C Q beta/(1+beta) (verified), Dicke radiometer SNR; dark-matter density 0.45 GeV/cm^3 and the QCD-axion g(m) relation are from memory (ASSUMED)", rows=halo,
    honest="A home rig has a limit many orders of magnitude above the QCD-axion band; a null result would be a (very weak) upper limit on the axion-photon coupling at that single frequency. It is a teaching demo of method and noise accounting, NOT a discovery path. Dark photons optional: kinetic mixing couples to the electric field without a B field (not computed). The real bench-class numbers need a measured cavity Q, form factor and amplifier noise.")
out["LENSING_DM_AND_LIGHT"] = dict(Clowe2006="Bullet Cluster lensing mass peaks follow the galaxies, not the X-ray plasma (8 sigma offset, per the verified summary): evidence for mass not tracing baryons. This is a lensing statement independent of the force law; it is challenging for plain MOND, accommodated in superfluid DM via normal/superfluid components (their abstract). Dark matter interacts with light only gravitationally in the CDM model: the deflection is alpha = 4GM/(c^2 b) like any mass.", public_data_PENDING="Chandra X-ray and weak-lensing maps of 1E 0657-558 not fetched in this pass: method written, numbers pending.", wave_dm_note="fuzzy DM is also a gravitationally-acting-only candidate for lensing; its signature would be granule lensing flux anomalies and heating: PENDING (needs public strong-lens flux-ratio or stellar-stream data)")
out["GRANULE_HEATING_PENDING"] = "granule heating of stellar discs/streams and oscillation signatures need public stellar-kinematic and stream-gap catalogues not fetched here; method: compare predicted heating rate (Hui 2017) to disc-thickness/stream-width data with look-elsewhere; PENDING."
out["look_elsewhere_trials"] = dict(galaxy_model_comparisons=ng * (3 + len(M22)), m22_grid=len(M22), haloscope_rows=len(halo), lensing=0)
json.dump(out, open(os.path.join(HERE, "twin-results", "wave_dm_ride.json"), "w"), indent=1, default=float)
print(json.dumps({k: out[k] for k in ("total_chi2", "params", "delta_BIC_vs_nfw", "best_m22_grid_point", "wins_by_per_galaxy_BIC", "soliton_rc_kpc_percentiles_best_m22")}, indent=0, default=float)); print(json.dumps(halo, indent=0, default=float)[:2500])
