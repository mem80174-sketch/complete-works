#!/usr/bin/env python3
"""BOUNCE-CHECK (). Bouncing cosmologies vs standard inflation on public Planck low-l TT + the BICEP/Keck r limit.
Citations (verified earlier this run): Khoury, Ovrut, Steinhardt & Turok 2001 PRD 64, 123522 (ekpyrotic); Ashtekar, Pawlowski & Singh 2006 PRL 96, 141301 (LQC bounce);
Steinhardt & Turok 2002 Science 296, 1436 (cyclic); BICEP/Keck 2021 PRL 127, 151301 (r_0.05 < 0.036, 95% CL).
the interpretation (the pre-inflation pull-back brought in the hidden/dark ingredient): LABEL HYPOTHESIS; not testable by this fit.
DATA: Planck 2018 COM_PowerSpect_CMB-TT-full_R3.01 (l = 2..29 used; the published asymmetric low-l errors are converted to an effective number of modes nu_l
so that the likelihood is the inverse-gamma/chi2 shape of a cosmic-variance-limited estimate; this approximates, but is not, the Planck Commander likelihood).
THEORY: CAMB 2.0.5 with Planck 2018 base-LCDM best-fit parameters (ombh2 0.02237, omch2 0.1200, H0 67.36, tau 0.0544, ln10^10As 3.044, ns 0.9649; Planck 2018 VI).
MODELS: (0) power-law (standard inflation) with free amplitude; (1) generic bounce-like large-scale suppression P(k) -> P(k)[1 - exp(-(k/kc)^lam)] (phenomenological
exponential cutoff; specific LQC / ekpyrotic predictions are NOT fitted), free kc, lam, amplitude.
NULL: simulated LCDM skies (chi2 draws with nu_l modes) refitted on the same grid -> look-elsewhere-corrected p for the suppression.
r: ekpyrotic/cyclic models predict negligible primordial tensors; simple inflation models span r from ~0 up; the r < 0.036 limit therefore does not yet separate the classes."""
import numpy as np, json, os, camb
from scipy.optimize import minimize_scalar
from scipy.stats import chi2 as chi2d, norm
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(446111); R = {}
PL = os.environ.get("PLANCK_DIR", "/workspace/baorewind-/planck")
d = np.loadtxt(os.path.join(PL, "COM_PowerSpect_CMB-TT-full_R3.01.txt")); L = d[:, 0].astype(int); m = (L >= 2) & (L <= 29)
ell = L[m]; Dd = d[m, 1]; sig = 0.5 * (d[m, 2] + d[m, 3])
def camb_cl(kc=None, lam=None, lmax=40):
    p = camb.set_params(H0=67.36, ombh2=0.02237, omch2=0.1200, tau=0.0544, As=np.exp(3.044) * 1e-10, ns=0.9649, lmax=lmax, WantTensors=False)
    if kc is not None:
        k = np.logspace(-6, 1, 800); P0 = np.exp(3.044) * 1e-10 * (k / 0.05) ** (0.9649 - 1); P = P0 * (1 - np.exp(-(k / kc) ** lam))
        ip = camb.initialpower.SplinedInitialPower(); ip.set_scalar_table(k, P); ip.effective_ns_for_nonlinear = 0.9649; p.set_initial_power(ip); p.NonLinear = camb.model.NonLinear_none
    p.Want_CMB_lensing = False; res = camb.get_results(p); cl = res.get_cmb_power_spectra(p, CMB_unit="muK", raw_cl=False, lmax=lmax)["unlensed_scalar"][:, 0]
    return cl[ell]
D0 = camb_cl()
nu = 2 * (D0 / sig) ** 2        # effective modes from the published error bars at the best-fit model (sigma ~ D sqrt(2/nu))
def m2lnL(Dobs, Dth):           # chi2_nu likelihood: nu Dobs/Dth ~ chi2(nu)
    x = Dobs / Dth; return float(np.sum(nu * (x - np.log(x) - 1)))
FIXA = [os.environ.get("BOUNCE_FIXA", "1") == "1"]
def fitA(Dobs, Dth):
    if FIXA[0]: return m2lnL(Dobs, Dth), 1.0          # amplitude fixed by high-l (As known to ~1 percent): the physically fair comparison
    r = minimize_scalar(lambda a: m2lnL(Dobs, a * Dth), bounds=(0.5, 1.5), method="bounded"); return r.fun, r.x
GRID = [(kc, lam) for kc in np.logspace(-4.3, -2.8, 10) for lam in (1.5, 3.35, 6.0)]
Dg = {g: camb_cl(*g) for g in GRID}
def best(Dobs):
    c0, a0 = fitA(Dobs, D0); bb = min(((fitA(Dobs, Dg[g])[0], g) for g in GRID), key=lambda t: t[0]); return c0, a0, bb
c0, a0, (cb, gb) = best(Dd)
R["DATA_FIT_l2_29"] = dict(m2lnL_powerlaw=c0, amp_powerlaw=a0, m2lnL_cutoff=cb, best_kc_per_Mpc=gb[0], best_lambda=gb[1], dchi2=c0 - cb,
    dBIC=float((cb + 3 * np.log(len(ell))) - (c0 + 1 * np.log(len(ell)))), n_l=int(len(ell)), quadrupole_data_vs_LCDM=[float(Dd[0]), float(D0[0])],
    note="lambda = 3.35 is the exponential-cutoff index I recall from the Contaldi et al. 2003 cutoff model as used in Planck inflation papers (FROM MEMORY, unverified); it is one point of a 3-value grid, so nothing depends on it.")
nulls = []
for i in range(int(os.environ.get("BOUNCE_NNULL", "300"))):
    Ds = D0 * chi2d.rvs(nu, random_state=rng) / nu; a, _, (b, _) = best(Ds); nulls.append(a - b)
nulls = np.array(nulls)
R["NULL_LCDM_skies"] = dict(n=len(nulls), dchi2_quantiles_50_95_99=np.percentile(nulls, [50, 95, 99]).tolist(), p_global=float((1 + np.sum(nulls >= c0 - cb)) / (1 + len(nulls))),
    sigma_equiv=float(norm.isf((1 + np.sum(nulls >= c0 - cb)) / (1 + len(nulls)))))
R["TENSORS"] = dict(BICEP_Keck_2021_r_95=0.036, reading="Ekpyrotic/cyclic: negligible primordial r (consistent with the limit); LQC-bounce + inflation and standard inflation: r model-dependent; the current limit does not discriminate bounce vs inflation. A future detection of r would disfavour the ekpyrotic class.")
R["ANOMALIES_context"] = "Planck 2018 isotropy paper (Planck 2018 VII, A&A 641, A7) discusses low-l power deficit, hemispherical asymmetry, cold spot; their significance is modest and a-posteriori (cited from memory: title/volume not re-verified this run)."
R["interpretation"] = dict(label="HYPOTHESIS for the pull-back reading", reading="A low-l suppression preference that does not beat the LCDM-sky null after the grid look-elsewhere correction is cosmic variance, not evidence for a bounce. Even a strong suppression would not identify a bounce uniquely (fast-roll inflation onsets give similar cutoffs).")
R["look_elsewhere_trials"] = dict(kc_lambda_grid=len(GRID), handled_by_null=True)
R["mode"] = "amplitude FIXED to the Planck best fit (primary)" if FIXA[0] else "amplitude FREE on l = 2-29 (secondary; degenerate with the cutoff)"
json.dump(R, open(os.path.join(HERE, "twin-results", "bounce_check.json" if FIXA[0] else "bounce_check_freeamp.json"), "w"), indent=1, default=float)
print(json.dumps(R["DATA_FIT_l2_29"], default=float)); print(R["NULL_LCDM_skies"])
