#!/usr/bin/env python3
"""PUMP-ECHO (the term; HYPOTHESIS): primordial GWs arrive 'late'/shifted as a peaked or broken spectrum.
Fit to the real NANOGrav 15-yr HD free spectrum (ceffyl KDE, Zenodo 8060824, first 14 bins), with BK18 r and BBN/CMB Neff bounds,
plus a LISA forecast, twins, blind injections (sealed key) and look-elsewhere. Formula constants marked FM are from memory.
Modes: fit | salt | analyze | unseal (default: all in sequence, analysis never reads the key)."""
import json, sys, os, hashlib, secrets
import numpy as np
from scipy.optimize import minimize
from scipy.integrate import quad
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results")
KEYDIR = os.path.abspath(os.path.join(HERE, "../../PRIVATE-LAYER/twin-salt-keys")); KEY = os.path.join(KEYDIR, "PUMP-ECHO-SALT-KEY-.json")
NB = 14
def load(var):
    d = os.path.join(HERE, "data-ng15", var)
    f = np.load(d + "/freqs.npy")[:NB]; g = np.load(d + "/log10rhogrid.npy"); den = np.load(d + "/density.npy")[0, :NB]
    return f, g, den
F, G, DEN = load("30f_fs{hd}_ceffyl"); T = 1 / F[0]
H100 = 3.2408e-18; FYR = 1 / (365.25 * 86400)
# FM constants
OMG_GAMMA_H2 = 2.47e-5; OMR_H2 = 4.18e-5; AS = np.exp(3.044) / 1e10; FSTAR = 0.05 / 3.0857e22 * 2.998e8 / (2 * np.pi); FEQ = 0.0103 / 3.0857e22 * 2.998e8 / (2 * np.pi)
NEFF_COEF = OMG_GAMMA_H2 * 7 / 8 * (4 / 11) ** (4 / 3); DNEFF_MAX = 0.3; R_MAX = 0.036; F_BBN = 1e-11
def rho_from_omh2(f, om):
    hc2 = 3 * H100 ** 2 * om / (2 * np.pi ** 2 * f ** 2)
    return 0.5 * np.log10(np.maximum(hc2 / (12 * np.pi ** 2 * f ** 3 * T), 1e-300))
def om_pl(f, la, gam):
    hc2 = (10 ** la * (f / FYR) ** ((3 - gam) / 2)) ** 2; return 2 * np.pi ** 2 * f ** 2 * hc2 / (3 * H100 ** 2)
def om_bpl(f, lo, lfp, b, a=3.0):
    x = f / 10 ** lfp; return 10 ** lo * (a + b) / (b * x ** (-a) + a * x ** b)
def om_ln(f, lo, lfp, dl):
    return 10 ** lo * np.exp(-np.log(f / 10 ** lfp) ** 2 / (2 * dl ** 2))
def om_inf(f, r, nt, lfc):
    return 3 / 128 * OMR_H2 * r * AS * (f / FSTAR) ** nt * (0.5 * (FEQ / f) ** 2 + 16 / 9) * np.exp(-f / 10 ** lfc)
MODELS = {
 "SMBHB_PL": (lambda f, p: om_pl(f, *p), [(-16, -13.5), (2, 6.5)], [-14.6, 13 / 3]),
 "SMBHB_PL_fixed13/3": (lambda f, p: om_pl(f, p[0], 13 / 3), [(-16, -13.5)], [-14.6]),
 "ECHO_BPL": (lambda f, p: om_bpl(f, *p), [(-12, -4), (-9.5, -6), (0.1, 6)], [-8, -7.8, 2]),
 "ECHO_LOGNORMAL": (lambda f, p: om_ln(f, *p), [(-12, -4), (-9.5, -6), (0.1, 3)], [-8, -7.8, 1]),
 "ECHO_BLUE_INFLATION": (lambda f, p: om_inf(f, 10 ** p[0], p[1], p[2]), [(-6, np.log10(R_MAX)), (0, 4), (-9.5, 3)], [-2, 2.5, -7]),
 "HYB_PL13/3+LOGNORMAL": (lambda f, p: om_pl(f, p[0], 13 / 3) + om_ln(f, *p[1:]), [(-17, -13.5), (-12, -4), (-9.5, -6), (0.1, 3)], [-15, -8, -7.8, 1]),
}
def loglike(rho, den=None, shift=None):
    den = DEN if den is None else den; out = 0.0
    for i in range(NB):
        x = rho[i] if shift is None else rho[i] - shift[i]
        out += np.interp(np.clip(x, G[0], G[-1]), G, den[i])
    return out
def chi2(name, p, den=None, shift=None):
    fn, b, _ = MODELS[name]
    for v, (lo, hi) in zip(p, b):
        if v < lo or v > hi: return 1e9
    return -2 * loglike(rho_from_omh2(F, fn(F, p)), den, shift)
def fit(name, den=None, shift=None, starts=8, rng=None):
    fn, b, p0 = MODELS[name]; rng = rng or np.random.default_rng(1); best = None
    for k in range(starts):
        s = np.array(p0) if k == 0 else np.array([rng.uniform(lo, hi) for lo, hi in b])
        r = minimize(lambda p: chi2(name, p, den, shift), s, method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-4, maxiter=4000))
        if best is None or r.fun < best.fun: best = r
    return float(best.fun), [float(v) for v in best.x]
def neff_of(name, p):
    fn = MODELS[name][0]
    if name.startswith("HYB"): fn = lambda f, q: om_ln(f, *q[1:])
    I = quad(lambda lf: fn(np.array([np.exp(lf)]), p)[0], np.log(F_BBN), np.log(1e10), limit=400)[0]
    return I / NEFF_COEF
# LISA (Robson, Cornish & Liu 2019 CQG 36 105011 analytic curve; FM), 4 yr, SNR 10
def lisa_omn(f):
    L = 2.5e9; fs = 19.09e-3
    poms = (1.5e-11) ** 2 * (1 + (2e-3 / f) ** 4); pacc = (3e-15) ** 2 * (1 + (0.4e-3 / f) ** 2) * (1 + (f / 8e-3) ** 4)
    sn = 10 / (3 * L ** 2) * (poms + 2 * (1 + np.cos(f / fs) ** 2) * pacc / (2 * np.pi * f) ** 4) * (1 + 0.6 * (f / fs) ** 2)
    return 2 * np.pi ** 2 * f ** 3 * sn / (3 * H100 ** 2)
TLISA = 4 * 3.156e7
def lisa_snr(omfun):
    fg = np.logspace(-5, 0, 2000); return float(np.sqrt(TLISA * np.trapezoid((omfun(fg) / lisa_omn(fg)) ** 2, fg)))
def bic(c, k): return c + k * np.log(NB)
K = {n: len(MODELS[n][1]) for n in MODELS}
def do_fit():
    res = {}
    for var in ["30f_fs{hd}_ceffyl", "30f_fs{cp}_ceffyl"]:
        f, g, den = load(var); rows = {}
        for n in MODELS:
            c, p = fit(n, den, starts=40 if n == "ECHO_BLUE_INFLATION" else 8); fn = MODELS[n][0]
            om_peak = float(np.max(fn(F, p)))
            astro = n.startswith("SMBHB")
            row = dict(chi2=c, k=K[n], BIC=float(bic(c, K[n])), params=p, NG15_band_max_Omh2=om_peak,
                       dNeff=None if astro else float(neff_of(n, p)), LISA_SNR_4yr=None if astro else lisa_snr((lambda x: om_ln(x, *p[1:])) if n.startswith("HYB") else (lambda x: fn(x, p))),
                       note="SMBHB power law is astrophysical and cuts off well below LISA/BBN frequencies: no extrapolation" if astro else "")
            if n == "ECHO_BLUE_INFLATION": row["r"] = 10 ** p[0]
            rows[n] = row
        ref = rows["SMBHB_PL_fixed13/3"]["BIC"]; ref2 = rows["SMBHB_PL"]["BIC"]
        for n in rows:
            rows[n]["dBIC_vs_SMBHB13/3"] = rows[n]["BIC"] - ref; rows[n]["dBIC_vs_SMBHB_free_gamma"] = rows[n]["BIC"] - ref2
            if rows[n]["dNeff"] is not None: rows[n]["passes_BBN_CMB_Neff"] = bool(rows[n]["dNeff"] < DNEFF_MAX)
        res[var] = rows
    # profile of blue inflation with cutoff forced high (no reheating cutoff below 1e-3 Hz -> BBN check)
    fcon = {}
    for lfc in [-8, -7, -6, -5, -3, 0]:
        best = None
        for nt in np.linspace(0, 4, 81):
            for lr in np.linspace(-6, np.log10(R_MAX), 25):
                c = chi2("ECHO_BLUE_INFLATION", [lr, nt, lfc])
                if best is None or c < best[0]: best = (c, lr, nt)
        p = [best[1], best[2], lfc]; dn = float(neff_of("ECHO_BLUE_INFLATION", p)); fcon[str(lfc)] = dict(chi2=float(best[0]), r=float(10 ** best[1]), nt=float(best[2]), dNeff=dn, passes_Neff=bool(dn < DNEFF_MAX))
    fg = np.logspace(-5, 0, 60)
    out = dict(module="PUMP-ECHO (HYPOTHESIS; the term)", data="NANOGrav 15-yr HD-correlated free spectrum KDE (Zenodo 8060824, ceffyl), first %d bins; CURN variant also" % NB,
               fits=res, blue_inflation_vs_cutoff=fcon,
               bounds=dict(r_max=R_MAX, r_source="BICEP/Keck 2021 PRL 127 151301 (r<0.036, 95%)", dNeff_max=DNEFF_MAX, dNeff_source="Planck 2018 Neff 2.99+-0.17 (FM) -> dNeff<~0.3 adopted",
                           neff_coefficient=NEFF_COEF, note="Omega_gw h^2 integrated over ln f from 1e-11 Hz (BBN, FM) to 1e10 Hz"),
               LISA=dict(curve="Robson, Cornish & Liu 2019 analytic (FM)", T_yr=4, f=fg.tolist(), Omh2_noise=lisa_omn(fg).tolist()),
               constants_FM=dict(Omega_gamma_h2=OMG_GAMMA_H2, Omega_r_h2=OMR_H2, As=AS, f_star_Hz=FSTAR, f_eq_Hz=FEQ, transfer="3/128 Omega_r r As (f/f*)^nt [ (f_eq/f)^2/2 + 16/9 ]"))
    json.dump(out, open(os.path.join(TR, "pump_echo.json"), "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o)); return out
# twins: translate the empirical per-bin likelihood shapes (approximation, labelled)
def mock_shift(truth_name, truth_p, base_rho, sd, rng):
    # v2: realisation scatter only in signal-dominated bins (posterior sd < 1 dex); upper-limit-shaped bins are translated only
    # (v1 scattered every bin by its full posterior sd, which moved the KDE cliffs by up to 2.7 dex: null dchi2 q99 = 283, twin INVALID)
    t = rho_from_omh2(F, MODELS[truth_name][0](F, truth_p)); return (t - base_rho) + np.where(sd < 1.0, sd, 0.0) * rng.standard_normal(NB)
def post_sd():
    sd = []
    for i in range(NB):
        p = np.exp(DEN[i] - DEN[i].max()); p /= p.sum(); m = (p * G).sum(); sd.append(np.sqrt((p * (G - m) ** 2).sum()))
    return np.array(sd)
def stat(shift, rng):
    c0, _ = fit("SMBHB_PL", shift=shift, starts=3, rng=rng)
    d = {}
    for n in ["ECHO_BPL", "ECHO_LOGNORMAL", "HYB_PL13/3+LOGNORMAL"]:
        c, _ = fit(n, shift=shift, starts=3, rng=rng); d[n] = c0 - c
    return d
def twins(out, nnull=40):
    rng = np.random.default_rng(20261205); base_p = out["fits"]["30f_fs{hd}_ceffyl"]["SMBHB_PL"]["params"]
    base = rho_from_omh2(F, MODELS["SMBHB_PL"][0](F, base_p)); sd = post_sd()
    nulls = [stat(mock_shift("SMBHB_PL", base_p, base, sd, rng), rng) for _ in range(nnull)]
    mx = np.array([max(d.values()) for d in nulls])
    real = {n: out["fits"]["30f_fs{hd}_ceffyl"]["SMBHB_PL"]["chi2"] - out["fits"]["30f_fs{hd}_ceffyl"][n]["chi2"] for n in ["ECHO_BPL", "ECHO_LOGNORMAL", "HYB_PL13/3+LOGNORMAL"]}
    p_global = float((1 + (mx >= max(real.values())).sum()) / (nnull + 1))
    inj = []
    for lo in [-9.5, -9.0, -8.5]:
        hits = 0
        for _ in range(8):
            tp = [base_p[0], 13 / 3]; s = mock_shift("SMBHB_PL", tp, base, sd, rng)
            add = rho_from_omh2(F, MODELS["SMBHB_PL"][0](F, tp) + om_ln(F, lo, -8.0, 0.3)) - rho_from_omh2(F, MODELS["SMBHB_PL"][0](F, tp)); s = s + add
            hits += max(stat(s, rng).values()) > np.quantile(mx, 0.99)
        inj.append(dict(lognormal_log10Omh2=lo, f_peak=1e-8, width=0.3, recovered=int(hits), of=8))
    return dict(method="mock = translated empirical NG15 KDE per bin (APPROXIMATION) around the best SMBHB_PL; scatter only where posterior sd < 1 dex (v2)", n_null=nnull,
                null_max_dchi2_q50_95_99=[float(np.quantile(mx, q)) for q in (0.5, 0.95, 0.99)], real_dchi2=real, p_global_max_over_3=p_global, injections=inj, base_sd=sd.tolist()), mx
# blind H9
def salt(out):
    rng = np.random.default_rng(int.from_bytes(secrets.token_bytes(4), "little")); base_p = out["fits"]["30f_fs{hd}_ceffyl"]["SMBHB_PL"]["params"]
    base = rho_from_omh2(F, MODELS["SMBHB_PL"][0](F, base_p)); sd = post_sd(); mocks, key = [], []
    for i in range(12):
        inj = bool(rng.random() < 0.5); lo = float(rng.uniform(-9.0, -8.3)) if inj else None; lfp = float(rng.uniform(-8.5, -7.7)) if inj else None
        s = mock_shift("SMBHB_PL", base_p, base, sd, rng)
        if inj: s = s + rho_from_omh2(F, MODELS["SMBHB_PL"][0](F, base_p) + om_ln(F, lo, lfp, 0.3)) - base
        mocks.append(s.tolist()); key.append(dict(i=i, injected=inj, log10Omh2=lo, log10fp=lfp))
    os.makedirs(KEYDIR, exist_ok=True); kb = json.dumps(dict(H9=key)).encode(); open(KEY, "wb").write(kb); os.chmod(KEY, 0o600)
    h = hashlib.sha256(kb).hexdigest(); open(os.path.join(TR, "PUMP-ECHO-SALT-KEY.sha256"), "w").write(h + "\n")
    json.dump(dict(mocks=mocks), open(os.path.join(TR, "pump-echo-salted.json"), "w")); return h
def analyze(mx):
    m = json.load(open(os.path.join(TR, "pump-echo-salted.json")))["mocks"]; rng = np.random.default_rng(7); thr = float(np.quantile(mx, 0.99))
    calls = [dict(i=i, flagged=bool(max(stat(np.array(s), rng).values()) > thr)) for i, s in enumerate(m)]
    json.dump(dict(rule="max dchi2 over 3 echo models > null 99%% quantile (%.2f), frozen before unseal" % thr, calls=calls), open(os.path.join(TR, "pump-echo-salt-analysis.json"), "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
def unseal(h):
    kb = open(KEY, "rb").read(); assert hashlib.sha256(kb).hexdigest() == h; key = json.loads(kb)["H9"]
    calls = json.load(open(os.path.join(TR, "pump-echo-salt-analysis.json")))["calls"]
    ni = sum(k["injected"] for k in key); tp = sum(k["injected"] and c["flagged"] for k, c in zip(key, calls)); fp = sum((not k["injected"]) and c["flagged"] for k, c in zip(key, calls))
    r = dict(H9=dict(label="PUMP-ECHO log-normal peak inside SMBHB power law (NG15 twin)", injected=ni, recovered=tp, false_flags=fp, nulls=12 - ni,
                     injected_amplitudes_log10Omh2=[k["log10Omh2"] for k in key if k["injected"]]), key_sha256=h)
    json.dump(r, open(os.path.join(TR, "pump-echo-salt-unsealed.json"), "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o)); return r
if __name__ == "__main__":
    out = do_fit(); print(json.dumps({n: (round(v["chi2"], 2), round(v["dBIC_vs_SMBHB13/3"], 2), [round(x, 3) for x in v["params"]], v["dNeff"], v["LISA_SNR_4yr"]) for n, v in out["fits"]["30f_fs{hd}_ceffyl"].items()}, indent=0))
    print(out["blue_inflation_vs_cutoff"])
    tw, mx = twins(out); out["twins"] = tw; json.dump(out, open(os.path.join(TR, "pump_echo.json"), "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    print("twins", tw["null_max_dchi2_q50_95_99"], tw["real_dchi2"], tw["p_global_max_over_3"], tw["injections"])
    h = salt(out); print("salted", h); analyze(mx); print(unseal(h))
