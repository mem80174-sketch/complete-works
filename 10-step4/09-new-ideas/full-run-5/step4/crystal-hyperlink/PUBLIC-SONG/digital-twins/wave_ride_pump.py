#!/usr/bin/env python3
"""WAVE-RIDE + INFLATION-PUMP (). the project what-ifs, LABEL: HYPOTHESIS.
WAVE-RIDE: 'light rides gravitational waves, pausing in the dips then shooting forward'. Physics: light's LOCAL speed is always c; a GW only modulates ARRIVAL TIMES
(and directions) at order h / (2 pi f). Verified citations: NANOGrav 15-yr (Agazie et al. 2023 ApJL 951, L8): A_GWB = 2.4 (+0.7 -0.6) e-15 at 1/yr, Omega_gw = 9.3e-9 in band;
LVK O3 isotropic (Abbott et al. 2021 PRD 104, 022004): Omega_GW <= 5.8e-9 (flat, 95%, 20-76.6 Hz); h_c = (3 H0^2 Omega / (4 pi^2 f^2))^(1/2) (Domcke & Garcia-Cely 2021 PRL 126, 021104 eq. 11);
GW170817/GRB 170817A (Abbott et al. 2017 ApJL 848, L13): delay +1.74 +- 0.05 s, -3e-15 < (v_GW - v_EM)/v_EM < +7e-16; Gertsenshtein 1962 Sov. Phys. JETP 14, 84;
Domcke & Garcia-Cely 2021: EDGES h_c < 1e-21 (1e-12) at 78 MHz, ARCADE 2 h_c < 1e-24 (1e-14) at 3-30 GHz for the strongest (weakest) allowed cosmic fields.
INFLATION-PUMP: Turner & Widrow 1988 PRD 37, 2743; Ratra 1992 ApJL 391, L1 (e^{alpha phi} F^2; up to ~1e-9 G, large effective coupling); Demozzi, Mukhanov & Rubinstein 2009 JCAP 08, 025
(weak coupling + backreaction: <= 1e-32 G on Mpc today; ~1e-7 G only with n ~ 2.2 in an untrustworthy strong-coupling regime); Planck 2015 XIX (B_1Mpc < 4.4 nG non-helical, < 5.6 nG maximally helical);
Minami & Komatsu 2020 PRL 125, 221301 (EB birefringence beta = 0.35 +- 0.14 deg, 2.4 sigma; parity-odd but not specific to magnetic helicity);
Tashiro, Chen, Ferrer & Vachaspati 2014 MNRAS 445, L41 (Fermi Q statistic, p ~ 0.2%, left-handed ~1e-14 G; DISPUTED) -> Asplund, Johannesson & Brandenburg 2020 ApJ 898, 124 and
Kachelriess & Martinez 2020 PRD 102, 083001: signal non-significant (underestimated errors / fluctuation)."""
import numpy as np, json, os
from astropy.io import fits
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(446155); R = {}
GRB = os.environ.get("GRB_DIR", "/workspace/baorewind-/grb")
H0 = 67.36e3 / 3.0857e22
def hc(Omega, f): return np.sqrt(3 * H0**2 * Omega / (4 * np.pi**2 * f**2))
rows = []
for lab, Om, f in (("LVK O3 flat limit at 25 Hz", 5.8e-9, 25.0), ("LVK O3 at 100 Hz (flat-spectrum extrapolation)", 5.8e-9, 100.0), ("NANOGrav band, 1/yr (A_GWB directly)", None, 1 / 3.15576e7)):
    h = 2.4e-15 if Om is None else hc(Om, f); dt = h / (2 * np.pi * f); rows.append(dict(case=lab, f_Hz=f, h_c=float(h), timing_modulation_s=float(dt), relative_to_1ms=float(dt / 1e-3)))
R["WAVE_RIDE_EXPECTED_GR_TIMING"] = dict(rows=rows, formula="delta t ~ h / (2 pi f) (order of magnitude; geometric factor <= 1)",
    verdict="UNDETECTABLE in GRB/FRB light curves: at burst-relevant frequencies (1-1000 Hz) the allowed background gives timing modulations ~1e-27 s; the nanohertz background gives ~10 ns over a YEAR, i.e. no effect within a sub-second burst. GWs cannot lengthen bursts measurably, and GW170817 shows light and gravity arrive together (fractional speed difference -3e-15 .. +7e-16).")
# periodicity search in GRB 090510 GBM NaI TTE (n6, n7, n9: the brightest, as chosen by foam_reverse.py)
def load(det):
    h = fits.open(os.path.join(GRB, f"glg_tte_{det}_bn090510016_v00.fit")); return h["EVENTS"].data["TIME"] - h[0].header["TRIGTIME"]
t = np.sort(np.concatenate([load(d) for d in ("n6", "n7", "n9")])); win = (t > 0.0) & (t < 1.2); tt = t[win]
freqs = np.arange(5.0, 500.0, 0.5)
def Z2(times, f): ph = 2 * np.pi * f * times; return (np.sum(np.cos(ph)) ** 2 + np.sum(np.sin(ph)) ** 2) * 2 / len(times)
def scan(times): return np.array([Z2(times, f) for f in freqs])
# null: inhomogeneous Poisson from the smoothed (20 ms) light curve - keeps the burst envelope, removes any periodicity
edges = np.arange(0, 1.2 + 0.001, 0.001); c, _ = np.histogram(tt, edges); k = np.ones(20) / 20; rate = np.convolve(c, k, mode="same")
def sim(rate, mod=0.0, fm=None):
    lam = rate.copy()
    if mod: lam = lam * (1 + mod * np.sin(2 * np.pi * fm * (edges[:-1] + 0.0005)))
    n = rng.poisson(lam); return np.repeat(edges[:-1], n) + rng.uniform(0, 0.001, n.sum())
obs = scan(tt); NNULL = int(os.environ.get("WR_NNULL", "200")); nullmax = np.array([scan(sim(rate)).max() for _ in range(NNULL)])
# the smoothing window (20 ms) suppresses power below ~50 Hz in the null: report the 50-500 Hz range as the clean band
clean = freqs >= float(os.environ.get("WR_FMIN", "50")); obs_c = obs[clean]; null_c = np.array([scan(sim(rate))[clean].max() for _ in range(NNULL)])
inj = []
for m in (0.02, 0.05, 0.1):
    det = np.mean([scan(sim(rate, m, 137.0))[clean].max() > np.quantile(null_c, 0.99) for _ in range(40)]); inj.append(dict(mod_fraction=m, f_Hz=137.0, power_at_p01=float(det)))
R["WAVE_RIDE_GRB090510_PERIODICITY"] = dict(n_photons=int(len(tt)), window_s=[0, 1.2], band_Hz=[float(freqs[clean][0]), 500], max_Z2_obs=float(obs_c.max()), f_at_max=float(freqs[clean][np.argmax(obs_c)]),
    null_max_quantiles_50_95_99=np.percentile(null_c, [50, 95, 99]).tolist(), p_global=float((1 + np.sum(null_c >= obs_c.max())) / (1 + NNULL)), injection=inj,
    note="Z^2_1 Rayleigh scan of photon times; null = envelope-preserving inhomogeneous Poisson sims; global p is the max-statistic over the 900 scanned frequencies. FRB light curves (CHIME/FRB) PENDING.")
# Gertsenshtein conversion (coherent, no plasma mass) P ~ (4 pi G / c^4) B^2 L^2 in Gaussian units - order of magnitude, from memory; the plasma mass suppresses it further (Domcke & Garcia-Cely)
G = 6.674e-8; cc = 2.998e10; Mpc = 3.0857e24
conv = []
for lab, B, L in (("filament mean field (Carretti 2023 39-84 nG; 55 nG used), L = 1 Mpc CHOSEN coherence", 55e-9, 1 * Mpc), ("cluster ~1 uG (Carilli & Taylor 2002), L = 10 kpc CHOSEN", 1e-6, 0.01 * Mpc), ("primordial at Planck limit 4.4 nG, L = 1 Mpc", 4.4e-9, 1 * Mpc)):
    conv.append(dict(case=lab, B_G=B, L_cm=L, P_conv=float(4 * np.pi * G * B**2 * L**2 / cc**4)))
R["GERTSENSHTEIN_NOTE"] = dict(rows=conv, formula_status="P ~ 4 pi G B^2 L^2 / c^4 (Gaussian) for coherent conversion without plasma mass: textbook order-of-magnitude form recalled FROM MEMORY (O(1) factor uncertain); the plasma frequency limits the coherence length and suppresses P further, which Domcke & Garcia-Cely handle in full.",
    reading="Coherent no-plasma conversion fractions come out ~1e-16 to ~3e-14 (computed above) - tiny, and the plasma mass suppresses them further; this is why the existing CMB/radio limits (EDGES, ARCADE 2) constrain only very high-frequency GW backgrounds. No measurable 'light from GWs' in filaments or clusters at astrophysical GW frequencies.")
R["WAVE_RIDE_look_elsewhere"] = dict(freqs=int(clean.sum()), handled_by_maxstat=True)
# INFLATION-PUMP: helicity/parity comparison
R["INFLATION_PUMP"] = dict(label="HYPOTHESIS (project: the first inflation pumped out magnetic fields because the new force counteracted ours)",
    theory=["Conformal invariance of electromagnetism must be broken (f(phi) F^2, Ratra 1992; gravitational/axion couplings, Turner & Widrow 1988).",
            "Backreaction + strong coupling (Demozzi, Mukhanov & Rubinstein 2009): trustworthy models give <= 1e-32 G on Mpc today; ~1e-7 G needs a strongly coupled regime that is not trustworthy. A 'new force' in this language is the f(phi) coupling itself."],
    data=dict(PMF_CMB="Planck 2015 XIX: B_1Mpc < 4.4 nG (non-helical), < 5.6 nG (maximally helical)", filaments="Carretti 2023 favour primordial stochastic B_Mpc 0.04-0.11 nG (helicity not measured)",
              voids="Neronov & Vovk 2010 / Fermi-LAT 2018: B > 3e-16 G (helicity not measured)", parity_CMB="Minami & Komatsu 2020: EB beta = 0.35 +- 0.14 deg (2.4 sigma); dust EB / calibration caveats; not a magnetic-helicity measurement",
              parity_gamma="Tashiro et al. 2014 Q hint (p ~ 0.2%) -> Asplund et al. 2020 and Kachelriess & Martinez 2020: not significant"),
    template_comparison="Primordial HELICAL template predicts a nonzero, sky-coherent Q (and helical-PMF TB/EB); AGN-seeded NON-HELICAL template predicts Q consistent with 0 (random jet helicity signs average out). Current data: Q consistent with 0, EB hint not specific -> the data do NOT discriminate; Bayes factor ~1 unless the helical fraction is large.")
qrows = []
for N in (1e3, 1e4, 1e5, 1e6):
    for hfrac in (0.01, 0.05, 0.2):
        q0 = 0.3     # CHOSEN per-triplet handedness response for a fully helical field
        qrows.append(dict(N_triplets=int(N), helical_fraction=hfrac, expected_Q_over_sigma=float(hfrac * q0 * np.sqrt(N))))
R["INFLATION_PUMP_TWIN_Q_power"] = dict(rows=qrows, note="toy: each triplet's triple-product sign is + with probability (1 + h q0)/2, q0 CHOSEN; sigma_Q from binomial; realistic exposure/background (Asplund 2020) inflate sigma substantially")
R["INFLATION_PUMP_look_elsewhere"] = dict(trials=3, note="Q, EB and PMF-spectrum comparisons; no new data fit")
json.dump(R, open(os.path.join(HERE, "twin-results", os.environ.get("WR_OUT", os.environ.get("WR_OUT", "wave_ride_pump.json"))), "w"), indent=1, default=float)
print(rows); print({k: R["WAVE_RIDE_GRB090510_PERIODICITY"][k] for k in ("n_photons", "max_Z2_obs", "f_at_max", "null_max_quantiles_50_95_99", "p_global", "injection")}); print(conv)
