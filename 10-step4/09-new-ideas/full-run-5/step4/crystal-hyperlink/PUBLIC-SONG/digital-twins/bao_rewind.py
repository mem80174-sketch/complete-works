#!/usr/bin/env python3
"""BAO-REWIND twin (). the idea: build the ~490 Mly (~150 Mpc, ~105 Mpc/h) map, rewind it, replay it.
Method precedents (VERIFIED this run): Eisenstein, Seo, Sirko & Spergel 2007, ApJ 664, 675 (reconstruction sharpens the BAO peak); Padmanabhan et al. 2012, MNRAS 427, 2132 (SDSS DR7 LRG, Sigma_nl 8.1 -> 4.4 Mpc/h, distance error 3.5 -> 1.9 percent); Jasche & Wandelt 2013, MNRAS 432, 894 (BORG: Bayesian forward-model inference of initial conditions).
TWIN: periodic box 1000 Mpc/h, 192^3 Fourier grid, ASSUMED toy linear P(k) (BBKS-like shape + damped acoustic wiggles, NOT CAMB), Zel'dovich evolution with rms 1D displacement 5.5 Mpc/h (ASSUMED), biased Poisson galaxy tracers n = 3e-4 (h/Mpc)^3 (Eulerian bias ~2, Lagrangian 1). Real-space (no redshift-space distortions) and no survey mask: simpler than the data.
Pipeline: observed galaxy field -> Gaussian smoothing R = 15 Mpc/h -> Zel'dovich displacement estimate Psi = i k delta_s / (b k^2) -> REWIND (shift galaxies and randoms by -Psi) -> measure BAO damping Sigma_nl and scale alpha before/after -> FORWARD REPLAY (Zel'dovich with the estimated displacement) vs observed field -> residual z-map against a mock ensemble (the LambdaCDM-like null) -> hot-spot look-elsewhere -> injected anomaly recovery -> injected 1 percent anisotropy recovery."""
import numpy as np, json, os, sys
from scipy.optimize import least_squares
from scipy.ndimage import map_coordinates
HERE = os.path.dirname(os.path.abspath(__file__)); R = {}
L0 = 1000.0; N = 192; rd = 105.0; ngal = 3e-4; sigpsi = 5.5; bE = 2.0; bL = 1.0; Rs = 15.0; A0 = 0.1
def pk_nw(k):
    q = np.maximum(k, 1e-6) / 0.2; T = np.log(1 + 2.34 * q) / (2.34 * q) * (1 + 3.89 * q + (16.1 * q) ** 2 + (5.46 * q) ** 3 + (6.71 * q) ** 4) ** -0.25; return k * T * T
def wig(k): return A0 * np.exp(-(k / 0.1) ** 1.4)
def kgrid(Ls, n=N):
    kx = 2 * np.pi * np.fft.fftfreq(n, d=Ls[0] / n); ky = 2 * np.pi * np.fft.fftfreq(n, d=Ls[1] / n); kz = 2 * np.pi * np.fft.rfftfreq(n, d=Ls[2] / n)
    return np.meshgrid(kx, ky, kz, indexing="ij")
def make_ic(seed, Ls=(L0, L0, L0)):
    rng = np.random.default_rng(seed); V = Ls[0] * Ls[1] * Ls[2]; KX, KY, KZ = kgrid(Ls); K = np.sqrt(KX**2 + KY**2 + KZ**2); K[0, 0, 0] = 1e-9
    P = pk_nw(K) * (1 + wig(K) * np.sin(K * rd)); P[0, 0, 0] = 0
    w = rng.standard_normal((N, N, N)); wk = np.fft.rfftn(w); dk = wk * np.sqrt(P * N**3 / V)
    psi = [np.fft.irfftn(1j * k_ * dk / K**2, s=(N, N, N)) for k_ in (KX, KY, KZ)]
    s = np.sqrt(np.mean(psi[0] ** 2)); sc = sigpsi / s; psi = [p * sc for p in psi]; dlin = np.fft.irfftn(dk, s=(N, N, N)) * sc
    return dlin, psi
def cic_weights(pos, Ls, n):
    g = pos / np.array(Ls) * n; i0 = np.floor(g).astype(np.int64); f = g - i0; return i0, f
def cic(pos, Ls, n, w=None):
    i0, f = cic_weights(pos, Ls, n); out = np.zeros(n**3)
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                ww = (f[:, 0] if dx else 1 - f[:, 0]) * (f[:, 1] if dy else 1 - f[:, 1]) * (f[:, 2] if dz else 1 - f[:, 2])
                if w is not None: ww = ww * w
                idx = ((i0[:, 0] + dx) % n * n + (i0[:, 1] + dy) % n) * n + (i0[:, 2] + dz) % n
                out += np.bincount(idx, weights=ww, minlength=n**3)
    return out.reshape(n, n, n)
def interp(grid, pos, Ls, n=N):
    g = pos / np.array(Ls) * n; return map_coordinates(grid, [g[:, 0], g[:, 1], g[:, 2]], order=1, mode="grid-wrap")
def pk_est(delta, Ls, nshot, n=N, dk=0.005, mu=None):
    V = Ls[0] * Ls[1] * Ls[2]; KX, KY, KZ = kgrid(Ls, n); K = np.sqrt(KX**2 + KY**2 + KZ**2)
    dkk = np.fft.rfftn(delta); P = V / n**6 * np.abs(dkk) ** 2
    cx = np.sinc(KX * Ls[0] / n / (2 * np.pi)) ** 2 * np.sinc(KY * Ls[1] / n / (2 * np.pi)) ** 2 * np.sinc(KZ * Ls[2] / n / (2 * np.pi)) ** 2
    P = P / cx**2 - nshot; w = np.ones_like(P); w[:, :, 1:-1] = 2
    sel = (K > 0.02) & (K < 0.35) if mu is None else (K > 0.02) & (K < 0.35) & (np.abs(KZ) / np.maximum(K, 1e-9) >= mu[0]) & (np.abs(KZ) / np.maximum(K, 1e-9) <= mu[1])
    kb = np.arange(0.02, 0.35, dk); ib = np.digitize(K[sel], kb); Pb = np.bincount(ib, weights=(P[sel] * w[sel]), minlength=len(kb) + 1); Nb = np.bincount(ib, weights=w[sel], minlength=len(kb) + 1); Kb = np.bincount(ib, weights=(K[sel] * w[sel]), minlength=len(kb) + 1)
    ok = Nb > 20; return (Kb[ok] / Nb[ok]), (Pb[ok] / Nb[ok]), Nb[ok]
def fit_bao(k, P, Nm):
    def model(p, k): a0, a1, a2, Sig, al = p; return (a0 + a1 * k + a2 * k**2) * pk_nw(k) * (1 + wig(k) * np.exp(-0.5 * k**2 * Sig**2) * np.sin(al * k * rd))
    sg = P / np.sqrt(Nm / 2) + 1e-9; m = (k > 0.03) & (k < 0.30)
    best = None
    for al0 in (0.97, 1.0, 1.03):
        for S0 in (4.0, 8.0):
            r = least_squares(lambda p: (model(p, k[m]) - P[m]) / sg[m], [P[m][0] / pk_nw(k[m][0]), 0, 0, S0, al0], bounds=([-np.inf] * 3 + [0.0, 0.85], [np.inf] * 3 + [20.0, 1.15]))
            if best is None or r.cost < best.cost: best = r
    J = best.jac; cov = np.linalg.pinv(J.T @ J); return dict(Sigma_nl=float(best.x[3]), alpha=float(best.x[4]), sd_Sigma=float(np.sqrt(abs(cov[3, 3]))), sd_alpha=float(np.sqrt(abs(cov[4, 4]))), chi2=float(2 * best.cost), n=int(m.sum()))
def make_catalog(seed, inject=None, stretch=1.0):
    dlin, psi = make_ic(seed); rng = np.random.default_rng(1000 + seed); grid = (np.indices((N, N, N)).reshape(3, -1).T.astype(float) + 0.5) * (L0 / N)
    Psi = np.stack([p.reshape(-1) for p in psi], 1); x = (grid + Psi) % L0
    sel = np.clip(1 + bL * dlin.reshape(-1), 0, None); sel = sel / sel.mean()
    if inject: c = np.array(inject["centre"]); d = np.abs(grid - c); d = np.minimum(d, L0 - d); sel = sel * (1 + inject["amp"] * (np.sqrt((d**2).sum(1)) < inject["radius"]))
    p = ngal * L0**3 / (N**3) * sel; keep = rng.random(N**3) < p; xg = x[keep]; Psi_g = Psi[keep]
    if stretch != 1.0: xg = xg.copy(); xg[:, 2] = xg[:, 2] * stretch
    return xg, Psi_g, dlin, psi, x
def recon(xg, Ls, rng, nr_fac=5, Rsm=Rs, b=bE):
    V = Ls[0] * Ls[1] * Ls[2]; nd = len(xg); dg = cic(xg, Ls, N); dg = dg / dg.mean() - 1
    KX, KY, KZ = kgrid(Ls); K2 = KX**2 + KY**2 + KZ**2; K2[0, 0, 0] = 1e-9
    dk = np.fft.rfftn(dg) * np.exp(-0.5 * K2 * Rsm**2); Psi_est = [np.fft.irfftn(1j * k_ * dk / K2 / b, s=(N, N, N)) for k_ in (KX, KY, KZ)]
    shift = np.stack([interp(P_, xg, Ls) for P_ in Psi_est], 1); xs = (xg - shift) % np.array(Ls)
    xr = rng.random((nr_fac * nd, 3)) * np.array(Ls); shr = np.stack([interp(P_, xr, Ls) for P_ in Psi_est], 1); xrs = (xr - shr) % np.array(Ls)
    dd = cic(xs, Ls, N); ds = cic(xrs, Ls, N) / nr_fac; mean = nd / (N**3); drec = (dd - ds) / mean
    return drec, dg, Psi_est, shift, nd * (1 + 1 / nr_fac) / nd
def smooth(delta, R, Ls=(L0, L0, L0)):
    KX, KY, KZ = kgrid(Ls, delta.shape[0]); return np.fft.irfftn(np.fft.rfftn(delta) * np.exp(-0.5 * (KX**2 + KY**2 + KZ**2) * R**2), s=delta.shape)
def pipeline(seed, inject=None, full=False):
    xg, Psi_true, dlin, psi, xall = make_catalog(seed, inject); Ls = (L0, L0, L0); V = L0**3; nd = len(xg); rng = np.random.default_rng(5000 + seed)
    drec, dg, Psi_est, shift, _ = recon(xg, Ls, rng); out = dict(seed=seed, n_gal=nd)
    # displacement recovery
    var_t = float((Psi_true**2).sum(1).mean()); res = float(((shift - Psi_true) ** 2).sum(1).mean()); out["displacement_variance_recovered"] = 1 - res / var_t; out["rms_residual_displacement_Mpc_h_3D"] = float(np.sqrt(res)); out["rms_true_displacement_Mpc_h_3D"] = float(np.sqrt(var_t))
    out["corr_est_true_displacement"] = float(np.corrcoef(shift.reshape(-1), Psi_true.reshape(-1))[0, 1])
    # BAO fits before and after
    k, P, Nm = pk_est(dg, Ls, V / nd); out["fit_pre"] = fit_bao(k, P, Nm)
    kr, Pr, Nr_ = pk_est(drec, Ls, V / nd * (1 + 1 / 5)); out["fit_post"] = fit_bao(kr, Pr, Nr_)
    out["_k"] = k.tolist(); out["_Ppre"] = (P / pk_nw(k)).tolist(); out["_Ppost"] = (Pr / pk_nw(kr)).tolist()
    # forward replay (Zel'dovich with the ESTIMATED displacement field taken at Lagrangian positions) at 96^3 particles
    n2 = 96; q = (np.indices((n2, n2, n2)).reshape(3, -1).T.astype(float) + 0.5) * (L0 / n2)
    Pq = np.stack([interp(P_, q, Ls) for P_ in Psi_est], 1); xrep = (q + Pq) % L0; rep = cic(xrep, Ls, n2); rep = rep / rep.mean() - 1
    obs = cic(xg, Ls, n2); obs = obs / obs.mean() - 1
    out["replay_vs_observed_corr"] = {}; zmaps = {}
    for Rr in (10, 15, 20, 30, 40):
        a = smooth(obs / bE, Rr, Ls) if False else np.fft.irfftn(np.fft.rfftn(obs / bE) * np.exp(-0.5 * sum(kk**2 for kk in kgrid(Ls, n2)) * Rr**2), s=(n2, n2, n2))
        bb = np.fft.irfftn(np.fft.rfftn(rep) * np.exp(-0.5 * sum(kk**2 for kk in kgrid(Ls, n2)) * Rr**2), s=(n2, n2, n2))
        out["replay_vs_observed_corr"][str(Rr)] = float(np.corrcoef(a.reshape(-1), bb.reshape(-1))[0, 1]); zmaps[Rr] = a - bb
    for Rr in (15, 20, 30, 40): zmaps[("ic", Rr)] = smooth(dg, Rr, Ls) / bE        # rewound initial-condition (linear) field estimate: delta_s / b
    return out, zmaps, (xg, Psi_true, Psi_est, shift, dlin, drec, dg)
if __name__ == "__main__":
    res0, zm0, obj0 = pipeline(0)
    ens = []; zms = {Rr: [] for Rr in (10, 15, 20, 30, 40)}; zic = {Rr: [] for Rr in (15, 20, 30, 40)}; stk = [(np.array(res0["_k"]), np.array(res0["_Ppre"]), np.array(res0["_Ppost"]))]
    for s in range(1, 7):
        o, zm, _ = pipeline(s); ens.append({k: v for k, v in o.items() if not k.startswith("_")})
        for Rr in zm:
            if isinstance(Rr, tuple): zic[Rr[1]].append(zm[Rr])
            else: zms[Rr].append(zm[Rr])
        stk.append((np.array(o["_k"]), np.array(o["_Ppre"]), np.array(o["_Ppost"])))
        print("mock", s, o["fit_pre"]["Sigma_nl"], o["fit_post"]["Sigma_nl"], flush=True)
    R["peak_sharpening"] = dict(observed_mock=dict(pre=res0["fit_pre"], post=res0["fit_post"]), ensemble=[dict(seed=e["seed"], pre=e["fit_pre"], post=e["fit_post"]) for e in ens],
        ensemble_mean=dict(Sigma_pre=float(np.mean([e["fit_pre"]["Sigma_nl"] for e in ens])), Sigma_post=float(np.mean([e["fit_post"]["Sigma_nl"] for e in ens])), alpha_pre_mean=float(np.mean([e["fit_pre"]["alpha"] for e in ens])), alpha_post_mean=float(np.mean([e["fit_post"]["alpha"] for e in ens])), alpha_pre_scatter=float(np.std([e["fit_pre"]["alpha"] for e in ens])), alpha_post_scatter=float(np.std([e["fit_post"]["alpha"] for e in ens]))),
        reference="Padmanabhan et al. 2012 (SDSS-like, with redshift-space distortions and a survey mask): Sigma_nl 8.1 -> 4.4 Mpc/h and scatter 3.3 -> 2.1 percent. The twin is real-space and maskless, so the numbers are not comparable one to one.", assumptions=dict(box=L0, grid=N, sigma_psi_1D=sigpsi, n_gal=ngal, bias_E=bE, smoothing_R=Rs, P_toy="BBKS-like + damped sine wiggles, ASSUMED"))
    kk_ = stk[0][0]; ok_ = all(len(a[0]) == len(kk_) for a in stk)
    if ok_:
        mpre = np.mean([a[1] for a in stk], 0) * pk_nw(kk_); mpost = np.mean([a[2] for a in stk], 0) * pk_nw(kk_)
        Nm_ = np.full(len(kk_), 1.0)  # mode counts unknown here: use large-box scaling from a single pk_est call
        k0, P0, Nm0 = pk_est(np.zeros((N, N, N)) + 1e-3 * np.random.default_rng(0).standard_normal((N, N, N)), (L0, L0, L0), 0.0)
        Nstack = Nm0[:len(kk_)] * len(stk) if len(Nm0) >= len(kk_) else Nm_ * 1e4
        R["stacked_fit_7_mocks"] = dict(pre=fit_bao(kk_, mpre, Nstack), post=fit_bao(kk_, mpost, Nstack), note="average of P(k)/P_nw over 7 mocks fit once (equivalent to ~7 Gpc/h^3): per-mock fits are noisy (1 Gpc/h box, weak damped wiggles); the stack gives a stable Sigma_nl")
    else: R["stacked_fit_7_mocks"] = "k bins differ between mocks; skipped"
    R["displacement_recovery"] = dict(variance_recovered_obs=res0["displacement_variance_recovered"], corr=res0["corr_est_true_displacement"], rms_residual=res0["rms_residual_displacement_Mpc_h_3D"], rms_true=res0["rms_true_displacement_Mpc_h_3D"], ensemble_variance_recovered=[e["displacement_variance_recovered"] for e in ens])
    R["forward_replay"] = dict(corr_vs_smoothing_obs=res0["replay_vs_observed_corr"], corr_ensemble_mean={k: float(np.mean([e["replay_vs_observed_corr"][k] for e in ens])) for k in res0["replay_vs_observed_corr"]}, note="rewind -> forward Zel'dovich replay with the estimated displacement; correlation with the observed (bias-scaled) field vs smoothing; Zel'dovich fails inside collapsed structure so small smoothing correlates worst")
    # residual z-map vs ensemble null; hot spots; look-elsewhere
    hot = {}; zm0 = {k: v for k, v in zm0.items()}
    for Rr in (15, 20, 30, 40):
        sd = float(np.std(np.concatenate([z.reshape(-1) for z in zms[Rr]]))); z = zm0[Rr] / sd; npix = z.size; Nind = L0**3 / (4 * np.pi * Rr**2) ** 1.5
        thr_local = lambda pg: float(__import__("scipy.stats").stats.norm.isf(0.5 * (1 - (1 - pg) ** (1 / Nind))))
        hot[str(Rr)] = dict(null_sd=sd, max_abs_z_clean_observed=float(np.abs(z).max()), cells_above_3=int((np.abs(z) > 3).sum()), cells_above_4=int((np.abs(z) > 4).sum()), n_cells=int(npix), N_independent_volumes=float(Nind), local_z_for_3sigma_global=thr_local(0.0027), local_z_for_5sigma_global=thr_local(5.7e-7))
    R["residual_hotspots_clean"] = dict(rows=hot, note="clean mock observed with NO anomaly: any hot spot above the global threshold would be a false alarm; the cells are correlated so the cell counts overstate independent peaks; the effective N is the number of smoothing volumes")
    # injected anomaly recovery
    inj = dict(centre=[500.0, 500.0, 500.0], radius=40.0, amp=0.5)
    resI, zmI, _ = pipeline(0, inject=inj); rec = {}
    for Rr in (15, 20, 30, 40):
        sd = hot[str(Rr)]["null_sd"]; z = zmI[Rr] / sd; n2 = 96; idx = np.unravel_index(np.argmax(np.abs(z)), z.shape); pos = (np.array(idx) + 0.5) * L0 / n2
        rec[str(Rr)] = dict(max_abs_z=float(np.abs(z).max()), peak_position_Mpc_h=pos.tolist(), distance_to_true_Mpc_h=float(np.linalg.norm(pos - 500)), above_global_5sigma=bool(np.abs(z).max() > hot[str(Rr)]["local_z_for_5sigma_global"]))
    R["injected_anomaly_recovery"] = dict(injection=inj, rows=rec, note="a +50 percent galaxy-density sphere of 40 Mpc/h radius, i.e. a real structure NOT in the displacement model; a standard overdensity would be absorbed into the rewind; this is a non-Zel'dovich residual")
    ic = {}
    for Rr in (15, 20, 30, 40):
        sd = float(np.std(np.concatenate([z.reshape(-1) for z in zic[Rr]]))); maxes = [float(np.abs(z / sd).max()) for z in zic[Rr]]
        zc = zm0[("ic", Rr)] / sd; zi = zmI[("ic", Rr)] / sd; idx = np.unravel_index(np.argmax(zi), zi.shape); pos = (np.array(idx) + 0.5) * L0 / N
        ic[str(Rr)] = dict(null_sd=sd, null_max_abs_z_per_mock=maxes, clean_observed_max_abs_z=float(np.abs(zc).max()), injected_max_z=float(zi.max()), injected_peak_position=pos.tolist(), distance_to_true_Mpc_h=float(np.linalg.norm(pos - 500)), injected_exceeds_all_null_maxima=bool(zi.max() > max(maxes)), gaussian_local_z_5sigma_global=hot[str(Rr)]["local_z_for_5sigma_global"])
    R["IC_peak_anomaly_test"] = dict(rows=ic, note="BETTER TEST: the rewound initial-condition (linear) field estimate delta_s/b is compared with the LCDM-like Gaussian-field null (mock ensemble sd, empirical max distribution); an anomaly appears as an extreme peak in the initial conditions. The self-referential replay residual (IC-independent Zel'dovich replay of the same field) CANNOT detect large-scale density anomalies, see self_replay_failure.")
    R["self_replay_failure"] = dict(finding="The rewind-then-replay residual only measures where first-order Lagrangian dynamics fails (collapsed structure); the injected +50 percent sphere was absorbed in the replay (the replay uses the displacement estimated from the same observed field) and NOT recovered above the clean-mock maximum (v1 run). Residual tails are non-Gaussian (clean mock max z 8.1 at R=15 vs Gaussian 5-sigma-global threshold 6.5): Gaussian look-elsewhere is invalid for the residual, use the empirical ensemble maximum.", v1_file="bao_rewind_v1_selfreplay.json")
    # anisotropy injection: stretch z by 1 percent, fit alpha in mu bins pre/post
    xg, Psi_true, dlin, psi, xall = make_catalog(0, stretch=1.01); Ls = (L0, L0, L0 * 1.01); rng = np.random.default_rng(777); drec, dg, *_ = recon(xg, Ls, rng); V = Ls[0] * Ls[1] * Ls[2]; nd = len(xg); an = {}
    for lab, mu in (("transverse_mu<0.4", (0, 0.4)), ("line_of_sight_mu>0.8", (0.8, 1.0))):
        k, P, Nm = pk_est(dg, Ls, V / nd, mu=mu); kr, Pr, Nr_ = pk_est(drec, Ls, V / nd * 1.2, mu=mu); an[lab] = dict(alpha_pre=fit_bao(k, P, Nm), alpha_post=fit_bao(kr, Pr, Nr_))
    R["anisotropy_injection"] = dict(injected_stretch_z=1.01, expected_alpha_los=1.01, expected_alpha_transverse=1.0, rows=an, note="reconstruction should keep the injected 1 percent AP-like stretch (it is geometric, not dynamical); sensitivity set by the fit scatter in the ensemble; ties to BAO-ISOTROPY")
    sp = R["stacked_fit_7_mocks"]["pre"]["Sigma_nl"] if isinstance(R["stacked_fit_7_mocks"], dict) else 7.0
    path = [dict(D=D, Sigma_nl_model=float(sp * D)) for D in (0.0, 0.25, 0.5, 0.75, 1.0)]
    R["growth_path_Sigma_vs_D"] = dict(rows=path, note="MODEL, not a fit: in the Zel'dovich picture the BAO damping Sigma_nl scales with the growth D (the first direct fit of Sigma on evolved matter fields FAILED: fits collapsed to the Sigma=0 bound, so the measured path was dropped). Anchored to the stacked-mock pre-reconstruction Sigma_nl.")
    # save arrays for the PNG/audio
    np.savez(os.path.join(HERE, "twin-results", "bao_rewind_arrays.npz"), k=np.array(res0["_k"]), Ppre=np.array(res0["_Ppre"]), Ppost=np.array(res0["_Ppost"]), path_D=np.array([p["D"] for p in path]), path_S=np.array([p["Sigma_nl_model"] for p in path]), z20=(zm0[20] / hot["20"]["null_sd"]).astype(np.float32), z20inj=(zmI[20] / hot["20"]["null_sd"]).astype(np.float32), ic20inj=(zmI[("ic", 20)] / ic["20"]["null_sd"]).astype(np.float32))
    R["REAL_DATA_STATUS"] = "see bao_rewind_real.py / bao_rewind_real.json (BOSS DR12 CMASS+LOWZ North catalogs fetched from data.sdss.org when completed); otherwise PENDING with the method above"
    R["labels"] = dict(label="Twin only. Zel'dovich (first-order Lagrangian) reconstruction, ASSUMED toy P(k); the real test needs the survey mask, redshift-space distortions and mocks with the survey geometry (e.g. MultiDark-Patchy or AbacusSummit).", look_elsewhere_trials=dict(smoothings=4, independent_volumes_R15=float(L0**3 / (4 * np.pi * 15**2) ** 1.5), anisotropy_patches=14, fits=2))
    json.dump(R, open(os.path.join(HERE, "twin-results", "bao_rewind.json"), "w"), indent=1, default=float); print(json.dumps(R["stacked_fit_7_mocks"]), json.dumps(R["peak_sharpening"]["ensemble_mean"]), json.dumps(R["displacement_recovery"])[:400], json.dumps(R["forward_replay"]), json.dumps(R["residual_hotspots_clean"]["rows"]["20"]), json.dumps(R["injected_anomaly_recovery"]["rows"]), json.dumps(R["anisotropy_injection"]["rows"]), json.dumps(path))
