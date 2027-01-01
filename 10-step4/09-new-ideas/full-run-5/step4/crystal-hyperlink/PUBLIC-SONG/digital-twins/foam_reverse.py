#!/usr/bin/env python3
"""FOAM-REVERSE () - the project idea. LABEL: FRINGE (foam interpretation); standard optics in the twin; public Fermi data on the cosmic side.
Idea: a phase-conjugate (time-reversed) retrace removes ordinary, reciprocal and slowly varying aberration/turbulence blur; the RESIDUAL irreducible blur is the foam candidate.
Cosmic side: energy-dependent GRB arrival times ('the sky as the prism'): GRB 090510 (z = 0.903; Abdo et al. 2009 Nature 462, 331; verified), Fermi GBM TTE + LAT LLE
public photon lists (HEASARC FTP). Linear Lorentz-violation delay (Jacob & Piran 2008 JCAP 01, 031; verified):
  dt = (dE / E_QG) (1/H0) int_0^z (1+z') dz' / sqrt(Om (1+z')^3 + OL).
Intrinsic spectral lags of GRBs are of the same order as any foam effect and of either sign; a measured lag is a LIMIT on foam, not evidence for it.
Twin: bench double-pass phase conjugation with injected turbulence (evolving between passes) plus an injected non-reciprocal 'foam' screen; recovery of the foam variance by
extrapolating the retrace residual to zero inter-pass delay. Parameters CHOSEN."""
import numpy as np, json, os
from astropy.io import fits
from scipy.integrate import quad
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(446144); R = {}
GRB = os.environ.get("GRB_DIR", "/workspace/baorewind-/grb")
# ---------------- bench twin ----------------
N = 128
def screen(seed_noise, r0=8.0):
    k = np.fft.fftfreq(N)[:, None] ** 2 + np.fft.fftfreq(N)[None, :] ** 2; k[0, 0] = 1e-6
    amp = k ** (-11 / 12); amp[0, 0] = 0; ph = np.fft.ifft2(amp * seed_noise).real; return ph / ph.std()
def evolve_noise(n0, rho): return rho * n0 + np.sqrt(1 - rho**2) * (rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)))
yy, xx = np.mgrid[:N, :N]; pupil = ((xx - N / 2) ** 2 + (yy - N / 2) ** 2) < (N / 2.2) ** 2
def strehl(phi): return float(np.abs(np.mean(np.exp(1j * phi[pupil]))) ** 2)
rows = []
for foam_rms in (0.0, 0.05, 0.1):
    for turb_rms in (1.0, 2.0):
        res = []
        for lag_rho in (0.9999, 0.9995, 0.999, 0.995):         # turbulence correlation between the two passes (larger lag -> lower rho)
            vals = []
            for k in range(30):
                n0 = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)); t1 = turb_rms * screen(n0); t2 = turb_rms * screen(evolve_noise(n0, lag_rho))
                f1 = foam_rms * rng.normal(size=(N, N)); f2 = foam_rms * rng.normal(size=(N, N))     # non-reciprocal, uncorrelated between passes (white 'foam' CHOSEN)
                resid = (t1 + f1) - (t2 + f2)                 # phase conjugation cancels what is common to both passes
                vals.append(np.var(resid[pupil]))
            res.append(dict(rho=lag_rho, one_minus_rho=1 - lag_rho, resid_var=float(np.mean(vals))))
        x = np.array([r["one_minus_rho"] for r in res]); y = np.array([r["resid_var"] for r in res]); b = np.polyfit(x, y, 1)
        rows.append(dict(foam_rms=foam_rms, turb_rms=turb_rms, strehl_uncorrected=strehl(turb_rms * screen(rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)))), residual_vs_lag=res,
                         intercept_recovered_var=float(b[1]), true_irreducible_var=float(2 * foam_rms**2), recovered_foam_rms=float(np.sqrt(max(b[1], 0) / 2))))
R["BENCH_TWIN_phase_conjugate_retrace"] = dict(rows=rows, reading="Phase conjugation removes the reciprocal turbulence (Strehl restored); the residual grows with inter-pass delay as the turbulence evolves; the zero-delay intercept recovers the injected non-reciprocal variance (2 x foam_rms^2 for two independent passes). Real benches add detector noise, imperfect conjugation fidelity and polarization effects; any of these also leave an irreducible residual, so a nonzero intercept is a CANDIDATE only after controls (vary path, colour, conjugator).")
# ---------------- cosmic side: GRB 090510 energy-dependent timing ----------------
def load_tte(det):
    h = fits.open(os.path.join(GRB, f"glg_tte_{det}_bn090510016_v00.fit")); t0 = h[0].header["TRIGTIME"]; eb = h["EBOUNDS"].data; ev = h["EVENTS"].data
    E = 0.5 * (eb["E_MIN"] + eb["E_MAX"])[ev["PHA"]]; return ev["TIME"] - t0, E
lle = fits.open(os.path.join(GRB, "gll_lle_bn090510016_v01.fit")); T0 = lle[0].header["TRIGTIME"]; lt = lle["EVENTS"].data["TIME"] - T0; lE = lle["EVENTS"].data["ENERGY"] * 1e3   # MeV -> keV
dets = [f"n{i}" for i in "0123456789ab"]; exc = {}
for d in dets:
    t, E = load_tte(d); on = np.sum((t > 0) & (t < 1)); off = np.sum((t > -20) & (t < -5)) / 15; exc[d] = float(on - off)
best_n = sorted(exc, key=exc.get, reverse=True)[:3]; bexc = {}
for d in ("b0", "b1"):
    t, E = load_tte(d); bexc[d] = float(np.sum((t > 0) & (t < 1)) - np.sum((t > -20) & (t < -5)) / 15)
best_b = max(bexc, key=bexc.get)
tn = np.concatenate([load_tte(d)[0] for d in best_n]); En = np.concatenate([load_tte(d)[1] for d in best_n]); tb, Eb = load_tte(best_b)
bands = [("NaI 8-50 keV", tn, En, 8, 50), ("NaI 50-260 keV", tn, En, 50, 260), ("BGO 0.26-1 MeV", tb, Eb, 260, 1000), ("BGO 1-5 MeV", tb, Eb, 1000, 5000), ("BGO 5-40 MeV", tb, Eb, 5000, 40000), ("LLE 30-100 MeV", lt, lE, 3e4, 1e5), ("LLE 100 MeV-1 GeV", lt, lE, 1e5, 1e6)]
DT = 0.01; edges = np.arange(-0.3, 1.5 + DT, DT)
def lc(t, E, lo, hi, rs=None):
    m = (E >= lo) & (E < hi); tt = t[m]
    if rs is not None: tt = tt[rs.integers(0, len(tt), len(tt))]
    c, _ = np.histogram(tt, edges); bg = np.sum((tt > -20) & (tt < -5)) / 15 * DT; return c - bg, m.sum()
def ccf_lag(a, b, maxlag=40):
    a = a - a.mean(); b = b - b.mean(); lags = np.arange(-maxlag, maxlag + 1); v = [np.sum(a[max(0, -l):len(a) - max(0, l)] * b[max(0, l):len(b) - max(0, -l)]) for l in lags]
    i = int(np.argmax(v)); 
    if 0 < i < len(v) - 1: y0, y1, y2 = v[i - 1], v[i], v[i + 1]; d = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2)
    else: d = 0
    return (lags[i] + d) * DT
ref, _ = lc(*bands[0][1:3], bands[0][3], bands[0][4]); out = []
for name, t, E, lo, hi in bands:
    c, n = lc(t, E, lo, hi); lag = ccf_lag(ref, c)
    boots = []
    for k in range(200):
        r1, _ = lc(*bands[0][1:3], bands[0][3], bands[0][4], rs=rng); r2, _ = lc(t, E, lo, hi, rs=rng); boots.append(ccf_lag(r1, r2))
    # pulse width (rms of the background-subtracted light curve over 0-1.2 s)
    tc = 0.5 * (edges[1:] + edges[:-1]); w = np.clip(c, 0, None); wm = (tc > -0.1) & (tc < 1.2); mu = np.sum(tc[wm] * w[wm]) / max(w[wm].sum(), 1); wid = np.sqrt(np.sum((tc[wm] - mu) ** 2 * w[wm]) / max(w[wm].sum(), 1))
    out.append(dict(band=name, E_geo_keV=float(np.sqrt(lo * hi)), n_events=int(n), lag_vs_NaI_8_50_s=float(lag), lag_boot_sd_s=float(np.std(boots)), centroid_s=float(mu), rms_width_s=float(wid)))
# LIV: fit lag = a + b * E (b in s/keV) on bands with enough counts; E_QG,1 = K / b
H0 = 67.36; Om = 0.3153; z = 0.903
I = quad(lambda zp: (1 + zp) / np.sqrt(Om * (1 + zp) ** 3 + 1 - Om), 0, z)[0]; Kfac = I / (H0 * 1e3 / 3.0857e22)   # seconds; dt = (dE/E_QG) * Kfac
Ev = np.array([o["E_geo_keV"] for o in out]); lg = np.array([o["lag_vs_NaI_8_50_s"] for o in out]); sd = np.array([max(o["lag_boot_sd_s"], DT / 3) for o in out])
W = 1 / sd**2; X = np.column_stack([np.ones_like(Ev), Ev]); cov = np.linalg.inv(X.T @ (X * W[:, None])); beta = cov @ X.T @ (W * lg); bsd = np.sqrt(cov[1, 1])
b95 = abs(beta[1]) + 1.96 * bsd; EQG_lower_keV = Kfac / b95; EPL_GeV = 1.2209e19
R["GRB090510_ENERGY_DEPENDENT_TIMING"] = dict(trigger_MET=float(T0), nai_used=best_n, bgo_used=best_b, bands=out, linear_fit=dict(intercept_s=float(beta[0]), slope_s_per_keV=float(beta[1]), slope_sd=float(bsd)),
    jacob_piran_K_s=float(Kfac), E_QG1_lower_95_GeV=float(EQG_lower_keV / 1e6), in_Planck_units=float(EQG_lower_keV / 1e6 / EPL_GeV),
    published_for_comparison="Abdo et al. 2009: E_QG,1 > 1.2 E_Planck (from the 31 GeV photon at 0.829 s, most conservative method varies); my band-lag method uses only LLE/GBM (no LAT >1 GeV photons) and is far weaker.",
    caveats=["intrinsic GRB spectral lags (either sign) are degenerate with LIV at this level", "energies are channel centres, not deconvolved photon energies", "lags from a single bright pulse complex, 10 ms bins, bootstrap errors on photon resampling"],
    blur_reading="Energy-dependent PULSE WIDTH (rms_width) is the 'blur' channel; a foam blur growing with energy would widen the high-energy pulses. Widths are listed; intrinsic pulse narrowing with energy is the known GRB trend, opposite to a foam blur.")
R["look_elsewhere_trials"] = dict(bench=0, grb_bands=len(out), grb_stats=2, total=len(out) * 2, note="shares the GRB cell count with QUANTUM-FISSION (8x10 EST)")
json.dump(R, open(os.path.join(HERE, "twin-results", "foam_reverse.json"), "w"), indent=1, default=float)
for r in rows: print(r["foam_rms"], r["turb_rms"], round(r["strehl_uncorrected"], 3), round(r["intercept_recovered_var"], 4), r["true_irreducible_var"], round(r["recovered_foam_rms"], 3))
for o in out: print(o)
print(R["GRB090510_ENERGY_DEPENDENT_TIMING"]["linear_fit"], R["GRB090510_ENERGY_DEPENDENT_TIMING"]["E_QG1_lower_95_GeV"], R["GRB090510_ENERGY_DEPENDENT_TIMING"]["in_Planck_units"], best_n, best_b)
