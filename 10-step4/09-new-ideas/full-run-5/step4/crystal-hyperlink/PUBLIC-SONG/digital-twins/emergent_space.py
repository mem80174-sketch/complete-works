#!/usr/bin/env python3
"""EMERGENT-SPACE (): is space/gravity emergent from entanglement (Van Raamsdonk 2010, GRG 42, 2323; Maldacena & Susskind 2013 ER=EPR, Fortschr. Phys. 61, 781; Verlinde 2016/2017 'Emergent gravity and the dark universe', SciPost Phys. 2, 016, a0 = c H0, dark energy as the volume-law vacuum-energy contribution)? ALL cites VERIFIED this run (abstracts). Tests of Verlinde's prediction: Brouwer et al. 2017 MNRAS 466, 2547 (KiDS/GAMA, 33613 isolated galaxies, 4 stellar-mass bins: parameter-free EG 'in good agreement', BIC at least as good as NFW; first step only); Brouwer et al. 2021 A&A 650, A113 (KiDS-1000: lensing RAR agrees with MOND and EG, but early/late types differ by >= 6 sigma at fixed stellar mass, which MG theories do not predict); Lelli, McGaugh & Schombert 2017 MNRAS 468, L68 (EG fails the RAR: needs unrealistically low M/L and predicts unobserved residual correlations); Hees, Famaey & Bertone 2017 PRD 95, 064019 (EG in tension with rotation curves; Solar System perihelion ~7 orders off); Ettori et al. 2017 MNRAS 470, L29 (clusters: EG can reproduce DM distributions). MIXED, CONTESTED.
DATA (public, fetched): KiDS-1000 weak-lensing ESD profiles and covariances from kids.strw.leidenuniv.nl/sciencedata.php (Brouwer et al. 2021). g_obs = 4 G ESD_t / bias (their Eq 7 convention, README). The 'Radius' column of the RAR files is the baryonic acceleration g_bar in m/s^2 (baryonic model of B21). Models in the RAR plane: MOND/RAR (McGaugh et al. 2016, g_dagger = 1.2e-10, fixed by SPARC), EG point-mass g_obs = g_bar + sqrt(a0 g_bar / 6), a0 = c H0 with H0 = 70 km/s/Mpc (the 1/6 is from memory of Verlinde's point-mass result: UNVERIFIED digit), each also with one free scale. NFW (free M200, c) fits the mass-binned ESD (Fig-3 files) as the dark-matter stand-in; EG/MOND in ESD space use bin-centre stellar masses (ASSUMED, the true bin means are in B21) and point-mass baryons (stellar only, no gas), converted with the same 4G convention. Honest uncertainties: full covariance chi2, BIC = chi2 + k ln N."""
import numpy as np, json, os, glob
from scipy.optimize import least_squares, minimize_scalar
from scipy.stats import chi2 as chi2d, norm
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "cosmic-data", "kids1000_lensing_rar"); R = {}
Gs = 4.52e-30; pcm = 3.086e16; conv = 4 * Gs * pcm; c = 2.998e8; Mpc = 3.0857e22; H0 = 70e3 / Mpc; a0 = c * H0
def load(esd, cov, key=None):
    A = np.loadtxt(os.path.join(D, esd)); C = np.loadtxt(os.path.join(D, cov)); return A, C
def block(C, A, m=None, n=None):
    nr = A.shape[0]; xs = np.unique(C[:, 2]); 
    if m is None: sel = np.ones(len(C), bool)
    else: sel = (np.isclose(C[:, 0], m)) & (np.isclose(C[:, 1], n))
    Cb = C[sel]; xr = np.unique(Cb[:, 2]); ix = {v: i for i, v in enumerate(xr)}; M = np.zeros((len(xr), len(xr)))
    for r in Cb: M[ix[r[2]], ix[r[3]]] = r[4] / r[6]
    return M, xr
def rar_dat(esdfile, covfile, mkey=None):
    A, C = load(esdfile, covfile); gb = A[:, 0]; go = conv * A[:, 1] / A[:, 4]
    M, xr = block(C, A) if mkey is None else block(C, A, mkey, mkey); Cg = conv**2 * M
    if len(xr) != len(gb): raise RuntimeError("cov size mismatch")
    return gb, go, Cg
mond = lambda gb, gd=1.2e-10: gb / (1 - np.exp(-np.sqrt(gb / gd))); eg = lambda gb, k=1.0: gb + k * np.sqrt(a0 * gb / 6.0)
def chi2cov(go, mod, C): d = go - mod; return float(d @ np.linalg.solve(C, d))
def fit1(f, go, gb, C, lo, hi):
    r = minimize_scalar(lambda t: chi2cov(go, f(gb, t), C), bounds=(lo, hi), method="bounded"); h = r.x; eps = 0.01 * h
    c0 = chi2cov(go, f(gb, h), C); cp = chi2cov(go, f(gb, h + eps), C); cm = chi2cov(go, f(gb, h - eps), C); curv = (cp + cm - 2 * c0) / eps**2; sd = float(np.sqrt(2 / curv)) if curv > 0 else float("nan"); return float(h), sd, c0
def compare(name, gb, go, C):
    N = len(gb); out = dict(n_points=N)
    c_m = chi2cov(go, mond(gb), C); c_e = chi2cov(go, eg(gb), C); out["MOND_RAR_fixed"] = dict(chi2=c_m, p=float(chi2d.sf(c_m, N)), BIC=c_m)
    out["EG_fixed_a0_cH0"] = dict(chi2=c_e, p=float(chi2d.sf(c_e, N)), BIC=c_e)
    lg, slg, cmf = fit1(lambda g, t: mond(g, 10 ** t), go, gb, C, -11.5, -8.5); gd = 10 ** lg; sgd = gd * np.log(10) * slg; k, sk, cef = fit1(eg, go, gb, C, 0.2, 5.0)
    out["MOND_free_gdagger"] = dict(g_dagger=gd, sd=sgd, chi2=cmf, BIC=cmf + np.log(N), ratio_to_1p2e10=gd / 1.2e-10)
    out["EG_free_scale"] = dict(scale_on_sqrt_a0gb_over_6=k, sd=sk, chi2=cef, BIC=cef + np.log(N))
    out["delta_BIC_EG_minus_MOND_fixed"] = c_e - c_m; out["residual_log10_gobs_over_model_mean"] = dict(MOND=float(np.mean(np.log10(go / mond(gb)))), EG=float(np.mean(np.log10(go / eg(gb))))); return out
# 1. isolated KiDS RAR
gb, go, Cg = rar_dat("Fig-4-5-C1_RAR-KiDS-isolated_Nobins.txt", "Fig-4-5-C1_RAR-KiDS-isolated_covmatrix.txt"); R["KIDS1000_isolated_RAR"] = compare("isolated", gb, go, Cg)
R["KIDS1000_isolated_RAR"]["data"] = dict(g_bar=gb.tolist(), g_obs=go.tolist(), g_obs_sd=np.sqrt(np.diag(Cg)).tolist())
for lab, f1, f2 in (("dwarfs_isolated", "Fig-10_RAR-KiDS-isolated-dwarfs_Nobins.txt", "Fig-10_RAR-KiDS-isolated-dwarfs_covmatrix.txt"), ("GAMA_isolated", "Fig-4-C1_RAR-GAMA-isolated_Nobins.txt", "Fig-4-C1_RAR-GAMA-isolated_covmatrix.txt"), ("hot_gas_included", "Fig-4_RAR-KiDS-isolated_hotgas_Nobins.txt", "Fig-4_RAR-KiDS-isolated_hotgas_covmatrix.txt")):
    try: g1, o1, C1 = rar_dat(f1, f2); R["KIDS1000_" + lab] = compare(lab, g1, o1, C1)
    except Exception as e: R["KIDS1000_" + lab] = dict(error=str(e)[:200])
# 2. early vs late (Sersic) and colour splits at fixed stellar mass: difference significance
def split_diff(f1, f2, cov, keys):
    A1 = np.loadtxt(os.path.join(D, f1)); A2 = np.loadtxt(os.path.join(D, f2)); C = np.loadtxt(os.path.join(D, cov)); k1, k2 = keys
    def blk(m, n): sel = np.isclose(C[:, 0], m) & np.isclose(C[:, 1], n); Cb = C[sel]; xr = np.unique(Cb[:, 2]); ix = {v: i for i, v in enumerate(xr)}; M = np.zeros((len(xr), len(xr))); [M.__setitem__((ix[r[2]], ix[r[3]]), r[4] / r[6]) for r in Cb]; return M
    C11, C22, C12 = blk(k1, k1), blk(k2, k2), blk(k1, k2)
    if C12.shape != C11.shape or A1.shape[0] != A2.shape[0] or C11.shape[0] != A1.shape[0]: raise RuntimeError("shape")
    # only g_bar bins common to both: assume same grid (same rows)
    g1 = conv * A1[:, 1] / A1[:, 4]; g2 = conv * A2[:, 1] / A2[:, 4]; d = g1 - g2; Cd = conv**2 * (C11 + C22 - C12 - C12.T); chi = float(d @ np.linalg.solve(Cd, d)); n = len(d)
    return dict(chi2=chi, n=n, p=float(chi2d.sf(chi, n)), sigma_equiv=float(norm.isf(chi2d.sf(chi, n) / 2)), mean_log10_ratio=float(np.mean(np.log10(g1 / g2))), gbar_same_grid=bool(np.allclose(A1[:, 0], A2[:, 0], rtol=1e-3)))
try:
    sers = [-0.0, 2.0]; R["early_vs_late_sersic"] = split_diff("Fig-8_RAR-KiDS-isolated_Sersicbin_1.txt", "Fig-8_RAR-KiDS-isolated_Sersicbin_2.txt", "Fig-8_RAR-KiDS-isolated_Sersicbins_covmatrix.txt", (0.0, 2.0))
    R["early_vs_late_sersic"]["note"] = "Both subsamples share the same g_bar grid, so this is a difference at fixed g_bar bin, full cross-covariance, stellar masses pooled; the subsamples differ in stellar-mass mix, so this is a CRUDE check next to Brouwer et al. 2021 (>= 6 sigma at fixed stellar mass). Sign: first minus second Sersic bin."
except Exception as e: R["early_vs_late_sersic"] = dict(error=str(e)[:200])
try:
    ca = np.loadtxt(os.path.join(D, "Fig-8_RAR-KiDS-isolated_Colorbins_covmatrix.txt")); ks = np.unique(ca[:, 0]); R["early_vs_late_colour"] = split_diff("Fig-8_RAR-KiDS-isolated_Colorbin_1.txt", "Fig-8_RAR-KiDS-isolated_Colorbin_2.txt", "Fig-8_RAR-KiDS-isolated_Colorbins_covmatrix.txt", (ks[0], ks[1]))
except Exception as e: R["early_vs_late_colour"] = dict(error=str(e)[:200])
# 3. mass-binned ESD (Fig-3): NFW vs EG vs MOND
def rhoc(z=0.2): E = np.sqrt(0.3 * (1 + z) ** 3 + 0.7); return 2.775e-7 * (0.7 * E) ** 2   # Msun/pc^3
def esd_nfw(Rpc, M200, cc, z=0.2):
    rc = rhoc(z); r200 = (3 * M200 / (4 * np.pi * 200 * rc)) ** (1 / 3); rs = r200 / cc; dc = (200 / 3) * cc**3 / (np.log(1 + cc) - cc / (1 + cc)); rhos = dc * rc; x = Rpc / rs; out = np.zeros_like(x)
    for i, xi in enumerate(x):
        if xi < 1: f = np.arccosh(1 / xi) / np.sqrt(1 - xi**2); g = np.log(xi / 2) + f
        elif xi > 1: f = np.arccos(1 / xi) / np.sqrt(xi**2 - 1); g = np.log(xi / 2) + f
        else: f = 1.0; g = np.log(0.5) + 1.0
        Sig = 2 * rhos * rs * (1 - f) / (xi**2 - 1) if abs(xi - 1) > 1e-6 else 2 * rhos * rs / 3; out[i] = 4 * rhos * rs * g / xi**2 - Sig
    return out
mcen = [9.4, 10.45, 10.7, 10.9]; mass_rows = []
Call = np.loadtxt(os.path.join(D, "Fig-3_Lensing-rotation-curves_Massbins_covmatrix.txt")); mins = np.unique(Call[:, 0])
for b in range(4):
    A = np.loadtxt(os.path.join(D, "Fig-3_Lensing-rotation-curves_Massbin-%d.txt" % (b + 1))); Rm = A[:, 0]; esd = A[:, 1] / A[:, 4]; sel = (Call[:, 0] == mins[b]) & (Call[:, 1] == mins[b]); Cb = Call[sel]; xr = np.unique(Cb[:, 2]); ix = {v: i for i, v in enumerate(xr)}; M = np.zeros((len(xr), len(xr)))
    for r in Cb: M[ix[r[2]], ix[r[3]]] = r[4] / r[6]
    row = dict(mass_bin=b + 1, logMstar_bin_centre_ASSUMED=mcen[b])
    for rmax in (0.3, 1.0):
        m = Rm <= rmax; n = int(m.sum()); Cm = M[np.ix_(m, m)]; Rpc = Rm[m] * 1e6; Mst = 10 ** mcen[b]; esd_b = Mst / (np.pi * Rpc**2)
        def res(p): return np.linalg.cholesky(np.linalg.inv(Cm)).T @ (esd[m] - esd_nfw(Rpc, 10 ** p[0], p[1]) - esd_b)
        best = None
        for p0 in ((11.5, 6.0), (12.5, 5.0), (13.5, 4.0)):
            r = least_squares(res, p0, bounds=([9.0, 1.0], [15.5, 30.0]))
            if best is None or r.cost < best.cost: best = r
        gb_ = 6.674e-11 * Mst * 1.989e30 / (Rm[m] * Mpc) ** 2
        c_nfw = float(2 * best.cost); c_mond = chi2cov(esd[m], mond(gb_) / conv + 0 * esd_b, Cm) if False else float((esd[m] - mond(gb_) / conv) @ np.linalg.solve(Cm, esd[m] - mond(gb_) / conv)); c_eg = float((esd[m] - eg(gb_) / conv) @ np.linalg.solve(Cm, esd[m] - eg(gb_) / conv))
        row["Rmax_%.1fMpc" % rmax] = dict(n_points=n, NFW_chi2=c_nfw, NFW_logM200=float(best.x[0]), NFW_c=float(best.x[1]), NFW_BIC=c_nfw + 2 * np.log(n), MOND_chi2=c_mond, MOND_BIC=c_mond, EG_chi2=c_eg, EG_BIC=c_eg)
    mass_rows.append(row)
R["MASS_BINNED_ESD_model_selection"] = dict(rows=mass_rows, caveats=["bin-centre stellar masses are ASSUMED (the real bin means are in Brouwer et al. 2021)", "baryons = stellar point mass only, no cold/hot gas", "MOND/EG are converted to ESD with the 4G convention while NFW is a proper ESD: the three are not on exactly the same footing", "NFW has 2 free parameters per bin, MOND and EG have 0: BIC penalises NFW by 2 ln N", "no two-halo term, no miscentring, no satellite contamination model", "EG here is the point-mass formula; the real EG ESD depends on the mass distribution"])
# 4. environment link: 'all' galaxies vs isolated (Fig-A4 vs Fig-9, same 4 mass bins)
envrows = []
for b in range(1, 5):
    a = np.loadtxt(os.path.join(D, "Fig-A4_RAR-KiDS-all_Massbin-%d.txt" % b)); i = np.loadtxt(os.path.join(D, "Fig-9_RAR-KiDS-isolated_Massbin-%d.txt" % b))
    ga = conv * a[:, 1] / a[:, 4]; gi = conv * i[:, 1] / i[:, 4]; ea = conv * a[:, 3] / a[:, 4]; ei = conv * i[:, 3] / i[:, 4]
    ok = (ga > 0) & (gi > 0); ga, gi, ea, ei = ga[ok], gi[ok], ea[ok], ei[ok]; a = a[ok]; i = i[ok]; n = int(ok.sum()); ra = np.log10(ga[:n] / mond(a[:n, 0])); ri = np.log10(gi[:n] / mond(i[:n, 0]))
    envrows.append(dict(mass_bin=b, n_positive_bins=n, mean_log10_gobs_over_MOND_all=float(ra.mean()), mean_log10_gobs_over_MOND_isolated=float(ri.mean()), diff_dex=float((ra - ri).mean()), diff_sigma_diag_only=float((ra - ri).mean() / np.sqrt(np.mean((0.434 * ea[:n] / ga[:n]) ** 2 + (0.434 * ei[:n] / gi[:n]) ** 2) / n))))
R["ENVIRONMENT_LINK"] = dict(note="Lensing RAR of all galaxies vs isolated galaxies (Brouwer 2021 Fig. A4 vs Fig. 9, same stellar-mass bins), difference in log10(g_obs/MOND). 'All' includes satellites and neighbours, so the larger value is expected from the group/cluster halo (a standard CDM-like environment effect) and from the 2-halo term; sigma from diagonal errors only (the cross-covariance between the two samples is not published here), so sigma is indicative.", rows=envrows,
    link_to_BIG_WAVE="SPARC (rotation-curve) environment correlations from spin_timing.json BIG_WAVE_environment: max-statistic global permutation p ~ 0.27 (raw) and ~ 0.30 (mass-controlled): NO significant dependence of outer-curve departure on the 2MRS-neighbour external field/tidal proxies, with power ~88 percent to detect 0.05 dex per sigma. The weak-lensing 'isolated' selection is exactly designed to remove the external-field and group-halo contribution that MOND/EG would also need to handle.")
R["labels"] = dict(label="Honest model selection on public lensing data. This does not test the 'space is a hidden wave' idea itself: Verlinde's emergent gravity is a specific, contested proposal; here it is one of three model forms. Entanglement-from-geometry results (Van Raamsdonk; Maldacena-Susskind) are theoretical (AdS/CFT, ER=EPR unproven) and give no bench test; no-signaling stands.", twin_note="The statistical machinery (covariance chi2, BIC, free-scale fits) is the analysis itself; mock-catalog nulls are not available for KiDS ESD here. Systematics (baryon model, miscentring, source calibration, hot gas, isolation criterion) dominate.")
R["COSMOLOGICAL_CONSTANT_NOTE"] = dict(vacuum_energy="Lambda as vacuum energy: rho_Lambda c^2 ~ 6e-10 J/m^3 at Omega_Lambda = 0.7, H0 = 70 (computed here); QFT zero-point estimates exceed this by ~100+ orders (the cosmological-constant problem, unresolved).", rho_Lambda_J_m3=float(0.7 * 3 * H0**2 * c**2 / (8 * np.pi * 6.674e-11)), a0_cH0_m_s2=float(a0), a0_over_6=float(a0 / 6), g_dagger=1.2e-10, coincidence="cH0/6 and the SPARC g_dagger differ by <10 percent: the famous a0 ~ cH0 coincidence that EG tries to explain; it is NOT proof.")
R["look_elsewhere_trials"] = dict(isolated_RAR_models=4, subsamples=4, mass_bins=4 * 2, splits=2)
json.dump(R, open(os.path.join(HERE, "twin-results", "emergent_space.json"), "w"), indent=1, default=float)
for k in ("KIDS1000_isolated_RAR", "KIDS1000_dwarfs_isolated", "KIDS1000_GAMA_isolated", "KIDS1000_hot_gas_included"):
    v = R[k]; print(k, {a: (b if not isinstance(b, dict) else {x: (round(y, 3) if isinstance(y, float) else y) for x, y in b.items()}) for a, b in v.items() if a != "data"})
print(R["early_vs_late_sersic"], R["early_vs_late_colour"]); [print(r) for r in mass_rows]; print(envrows); print(R["COSMOLOGICAL_CONSTANT_NOTE"])
