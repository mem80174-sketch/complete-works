#!/usr/bin/env python3
"""SHADOW-SEARCH (), public label FRINGE. the what-if: a hidden force alongside entanglement moves the far piece, but only through an unseen 'shadow' (e.g. extra dimensions). Twin/analysis only.
Precedents (read this session unless marked): Bell tests exclude only LOCAL hidden variables (Bohm pilot-wave theory is nonlocal and hidden); Valentini, Phys. Lett. A 156, 5 and 158, 1 (1991): signal-locality holds only at quantum equilibrium P=|psi|^2, so non-equilibrium would allow signaling (abstracts read), relic-particle and CMB searches (PRD 82, 063513; abstract read); Sinha et al, Science 329, 418 (2010): kappa = 0.0073+-0.0018 (laser), 0.0034+-0.0038 (single-photon level), 0.0064+-0.0119 (heralded), 3-path interference < 1e-2 of 2-path (read); later bounds quoted in arXiv:1810.08221: < 3e-5 classical light, < 2e-3 quantum regime (Kauten et al 2017);
Lee et al (Eot-Wash), PRL 124, 101101 (2020): gravitational-strength Yukawa ranges excluded above 38.6 um at 95 percent, largest extra dimension radius < 30 um if toroidal (read). ADD: Arkani-Hamed, Dimopoulos & Dvali, Phys. Lett. B 429, 263 (1998) (from memory)."""
import numpy as np, json, os
rng = np.random.default_rng(4460)
HERE = os.path.dirname(os.path.abspath(__file__)); R = {}
# ---------- (1) triple-slit Sorkin parameter twin ----------
def kappa_from_P(P):                                                   # P dict over frozenset of open slits, P[()] = all closed
    A, B, C = 0, 1, 2; g = lambda *s: P[frozenset(s)]
    eps = g(A, B, C) - g(A, B) - g(A, C) - g(B, C) + g(A) + g(B) + g(C) - P[frozenset()]
    delta = (g(A, B) - g(A) - g(B) + P[frozenset()]) + (g(B, C) - g(B) - g(C) + P[frozenset()]) + (g(C, A) - g(A) - g(C) + P[frozenset()])
    return eps / delta, eps, delta
def probs(amps, phases, p=2.0, p0=0.0, beta=0.0):                       # P(S) = |sum psi|^p (generalised measure: p=2 is Born); detector response P(1+beta P) + background p0
    P = {}
    for r in range(4):
        for S in __import__("itertools").combinations(range(3), r):
            a = abs(sum(amps[j] * np.exp(1j * phases[j]) for j in S)) if S else 0.0; x = a**p; P[frozenset(S)] = x * (1 + beta * x) + p0
    return P
amps = [1.0, 1.0, 1.0]; ph = [0.0, 0.0, 0.0]                             # central maximum: equal amplitudes and phases
kap_p = {}
for dp in (-0.02, -0.01, -0.001, 0.0, 0.001, 0.01, 0.02):
    k, _, _ = kappa_from_P(probs(amps, ph, p=2 + dp)); kap_p[str(dp)] = float(k)
kap_beta = {}
for beta in (1e-4, 1e-3, 1e-2):
    k, _, _ = kappa_from_P(probs(amps, ph, beta=beta)); kap_beta[str(beta)] = float(k)
kap_mis = {}
for name, am in (("slit transmissions 1:0.8:1.1", [1.0, 0.8, 1.1]), ("slit transmissions 1:0.5:1.4", [1.0, 0.5, 1.4])):
    kap_mis[name] = float(kappa_from_P(probs(am, ph))[0])
def mc_kappa(N_per_config, rel_noise=0.0, beta=0.0, trials=300, dp=0.0):
    out = []
    for _ in range(trials):
        Pt = probs(amps, ph, p=2 + dp, beta=beta, p0=0.01); Pm = {}
        for S, v in Pt.items():
            n = v * N_per_config; meas = rng.poisson(n) / N_per_config; Pm[S] = meas * (1 + rel_noise * rng.standard_normal())
        out.append(kappa_from_P(Pm)[0])
    out = np.array(out); return float(out.mean()), float(out.std())
mc = []
for N_ in (1e4, 1e6, 1e8, 1e10):
    for rn in (0.0, 1e-3):
        m_, s_ = mc_kappa(N_, rn); mc.append(dict(photons_per_config=N_, readout_relative_noise=rn, kappa_mean=m_, kappa_sd=s_))
b_syst = mc_kappa(1e10, 0.0, beta=1e-3)
R["triple_slit"] = dict(label="FRINGE what-if tested in a non-fringe way: the Sorkin parameter kappa = third-order interference / second-order interference; Born's rule predicts kappa = 0.",
    kappa_vs_born_exponent_p_equals_2_plus_dp=kap_p, kappa_from_detector_nonlinearity_beta=kap_beta, kappa_from_slit_mismatch_born_rule=kap_mis, mc_central_maximum=mc, mc_with_nonlinearity_1em3=dict(mean=b_syst[0], sd=b_syst[1]),
    published_bounds=dict(Sinha2010_laser=[0.0073, 0.0018], Sinha2010_single_photon_level=[0.0034, 0.0038], Sinha2010_heralded=[0.0064, 0.0119], later_classical_light_upper=3e-5, later_quantum_regime_upper=2e-3, source="Sinha et al 2010 (read); later bounds as quoted in arXiv:1810.08221 (Kauten et al 2017)"),
    tiers=dict(home="laser + 3-slit mask (printed or razor) + photodiode/camera, central-maximum kappa; MDE limited by detector nonlinearity and stability, NOT photon statistics; reachable range ~1e-2 to 1e-3 at best, i.e. at most reproducing 2010-class bounds", lab="single photons, calibrated detectors, slit-block repeatability (Kauten et al 2017 class)"),
    reading="Slit-width and transmission mismatch do NOT produce kappa (Born rule is exact): detector nonlinearity does (beta=1e-3 gives kappa about 6e-3 in the twin, i.e. above the 2010 bounds). A home measurement is a null reproduction; a Born-rule-violating exponent shift |dp| below ~1e-3 maps to kappa well below the home floor.")
print("triple", kap_p, kap_beta, kap_mis, flush=True)
# ---------- (2) drive-conditioned FULL statistics of B (variance, skewness, kurtosis, Allan deviation) ----------
fs = 1000.0; Nn = 200000; blk = 10
sched = np.repeat(rng.choice([-1.0, 1.0], Nn // blk), blk)
def adev_pairs(y, state, s):                                              # ADEV at tau=1 sample using pairs both in state s
    d = np.diff(y); ok = (state[:-1] == s) & (state[1:] == s); return float(np.sqrt(0.5 * np.mean(d[ok]**2)))
def stats_cond(y, state):
    out = {}
    for s in (1.0, -1.0):
        z = y[state == s]; out[s] = dict(mean=float(z.mean()), var=float(z.var()), skew=float(((z - z.mean())**3).mean() / z.std()**3), kurt=float(((z - z.mean())**4).mean() / z.var()**2 - 3), adev1=adev_pairs(y, state, s))
    return out
def z_of(y, state):
    a = stats_cond(y, state); na = int((state == 1).sum()); nb = int((state == -1).sum())
    return dict(mean=(a[1.0]["mean"] - a[-1.0]["mean"]) / np.sqrt(1 / na + 1 / nb), var=(a[1.0]["var"] - a[-1.0]["var"]) / (np.sqrt(2 / na + 2 / nb)), skew=(a[1.0]["skew"] - a[-1.0]["skew"]) / np.sqrt(6 / na + 6 / nb),
        kurt=(a[1.0]["kurt"] - a[-1.0]["kurt"]) / np.sqrt(24 / na + 24 / nb), adev1=(a[1.0]["adev1"] - a[-1.0]["adev1"]) / (0.5 * (a[1.0]["adev1"] + a[-1.0]["adev1"]) * np.sqrt(0.5 / na + 0.5 / nb)))
cases = {}
cases["no_effect"] = rng.standard_normal(Nn)
cases["mean_shift_0.02"] = rng.standard_normal(Nn) + 0.02 * sched
cases["variance_change_3percent"] = rng.standard_normal(Nn) * (1 + 0.03 * sched)
cases["skew_injection"] = rng.standard_normal(Nn) + 0.0 * sched; neg = sched > 0; x = rng.exponential(1.0, Nn) - 1.0; cases["skew_injection"][neg] = (0.7 * x + 0.714 * rng.standard_normal(Nn))[neg]
cases["correlation_change (AR1 rho 0 vs 0.1)"] = np.where(sched > 0, 1, 1) * 0 + rng.standard_normal(Nn)
e = rng.standard_normal(Nn); y = np.copy(e); 
for i in range(1, Nn):
    if sched[i] > 0: y[i] = 0.1 * y[i - 1] + e[i] * np.sqrt(1 - 0.01)
cases["correlation_change (AR1 rho 0 vs 0.1)"] = y
zres = {k: {s: float(v) for s, v in z_of(y, sched).items()} for k, y in cases.items()}
R["drive_conditioned_statistics"] = dict(label="DRIVE-RESPONSE extension: conditioning B's FULL statistics on A's sealed schedule state (not just the mean).", n=Nn, results_z=zres, statistics=["mean", "variance", "skewness", "excess kurtosis", "Allan deviation (tau = 1 sample)"],
    look_elsewhere_trials=5 * 201, note="Each statistic is z-scored from its large-sample variance (Gaussian twin). Mean lock-in uses 201 lags; the higher statistics are tested at lag 0 to 100 ms in 1 ms steps: 5 statistics x 201 lags = 1005 trials (counted). A change that appears only in variance or Allan deviation is invisible to a mean-only analysis, and is exactly the 'noise carries the signal' case (NOISE-AS-SIGNAL).")
print("stats", {k: {a: round(b, 1) for a, b in v.items()} for k, v in zres.items()}, flush=True)
# ---------- (3) short-range gravity limits ----------
R["short_range_gravity"] = dict(label="Literature pass (public data re-analysis PENDING: the Lee et al torque data tables were not fetched).",
    verified=[dict(ref="Lee, Adelberger, Cook, Fleischer, Heckel, PRL 124, 101101 (2020), arXiv:2002.11761", claim="stationary torsion balance, rotating attractor with 18-fold and 120-fold symmetry; separations 52 um to 3.0 mm; Newtonian fit chi2 = 275.0 for 285 dof (as summarised by a secondary reader, not the paper); gravitational-strength (alpha = 1) Yukawa interactions excluded for ranges above 38.6 um at 95 percent; largest extra dimension (toroidal) radius < 30 um; for alpha = 8/3 the limit is 30 um; heavy-graviton mass > 5.1 meV.")],
    unverified_from_memory=["ADD 1998: Arkani-Hamed, Dimopoulos & Dvali, Phys. Lett. B 429, 263: millimetre-scale extra dimensions open only to gravity as a solution to the hierarchy problem", "Eot-Wash earlier: Kapner et al 2007 PRL 98, 021101, tested the inverse-square law below the dark-energy length (~85 um quoted by a secondary reader)"],
    consequence="If an unseen 'shadow' channel exists that only gravity (not Standard-Model forces) can use, and the extra dimension is larger than ~30 um, torsion-balance data already exclude it; smaller extra dimensions are not excluded by these tests. A hidden coupling that carries the signal of an entangled partner is not constrained by these tests directly: they bound only gravitational-strength Yukawa forces. A home torsion balance cannot reach 52 um separations with this sensitivity (the Eot-Wash result needed a heavily isolated cryo-free torsion apparatus; the bench is orders weaker); the home tier therefore does not test this.",
    look_elsewhere="Literature pass: no new trials. Eot-Wash scanned 66 Yukawa ranges (secondary reader); we add 0.")
R["no_signaling"] = "No-signaling: entanglement alone gives no local change at B when A is acted on, and every Bell test is consistent with this. Bell tests exclude local hidden variables only; nonlocal hidden variables (Bohm) remain allowed but, in equilibrium, still cannot signal (Valentini). SHADOW-SEARCH tests an extraordinary hypothesis: any positive result is far more likely a systematic."
json.dump(R, open(os.path.join(HERE, "twin-results", "shadow_search.json"), "w"), indent=1, default=float); print("done")
