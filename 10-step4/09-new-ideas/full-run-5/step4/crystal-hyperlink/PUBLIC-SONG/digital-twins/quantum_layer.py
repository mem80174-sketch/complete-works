#!/usr/bin/env python3
"""QUANTUM-LAYER (twin only). Quantum noise floors of the laser readouts, phase-conjugate retrace concept, entanglement as a CONTROL (CHSH twin, no-signaling),
Sun-link templates via real messengers (solar-neutrino 1/r^2 annual modulation, day/night), gravitational light bending as a known tiny term.
No radioactive source is part of the tier-1 build; positron-annihilation pairs are lab tier only, under institutional radiation-safety rules.
A twin validates sensitivity and pipeline; it cannot prove new physics.  Usage: python quantum_layer.py   (writes twin-results/quantum_layer.json/.png)"""
import json, math
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HBAR, C, H, G = 1.054571817e-34, 2.99792458e8, 6.62607015e-34, 6.674e-11
OUT = Path("twin-results"); OUT.mkdir(exist_ok=True); rng = np.random.default_rng(4460)
R = dict(label="A twin validates sensitivity and the pipeline; it cannot prove new physics. Entanglement cannot carry a signal (no-signaling theorem).")
# (1) quantum floors of the laser lever
P, lam, eff, fps, L, spot = 1e-3, 650e-9, 0.01, 240, 2.0, 1e-3
Nph = eff*P/fps/(H*C/lam); x_shot = spot/math.sqrt(Nph); x_pix = 2.1e-5
F_rp = 2*P/C; m_d, w0 = 950*math.pi/6*1e-9, math.sqrt(0.01545/(950*math.pi/6*1e-9))
R["quantum_floors"] = dict(photons_per_frame=Nph, shot_noise_centroid_m=x_shot, camera_pixel_floor_m=x_pix, shot_over_pixel=x_shot/x_pix,
    radiation_pressure_force_N=F_rp, droplet_zero_point_m=math.sqrt(HBAR/(2*m_d*w0)),
    squeezing="LIGO squeezed-light injection: up to ~2 dB shot-noise reduction (LIGO Scientific Collaboration, Nat. Photon. 7, 613 (2013)); ~3 dB in Advanced LIGO O3 (Tse et al., PRL 123, 231107 (2019)). On this rig the camera floor is ~%.0e x the shot noise, so squeezing would change nothing until the readout is ~4 orders better." % (x_pix/x_shot))
R["phase_conjugate_retrace"] = "Optional readout concept: a phase-conjugate mirror (e.g. stimulated Brillouin scattering, Zel'dovich et al., JETP Lett. 15, 109 (1972)) sends light back along its own path and undoes static aberrations, the optical cousin of the acoustic time-reversal mirror (TIME-MIRROR). Lab tier: needs a pulsed high-power laser or photorefractive crystal; not in the home BOM."
# (2) CHSH Bell-test twin (photon pairs, visibility V) + no-signaling check
def chsh(V=0.92, N=20000):
    A = [0, math.pi/4]; B = [math.pi/8, 3*math.pi/8]; E = {}; marg = {}
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            pc = (1 + V*math.cos(2*(a-b)))/2              # P(outcomes equal), polarization-entangled |HH>+|VV>
            same = rng.random(N) < pc; xa = rng.integers(0, 2, N)*2-1; xb = np.where(same, xa, -xa)
            E[(i, j)] = float(np.mean(xa*xb)); marg[(i, j)] = float(np.mean(xa == 1))
    S = E[(0, 0)] - E[(0, 1)] + E[(1, 0)] + E[(1, 1)]
    sig = max(abs(marg[(i, 0)]-marg[(i, 1)]) for i in range(2))
    return S, sig, E
S, sig, E = chsh(); S_cl, _, _ = chsh(V=0.6)
R["chsh_twin"] = dict(S=S, classical_bound=2.0, tsirelson=2*math.sqrt(2), S_low_visibility=S_cl, alice_marginal_shift_vs_bob_setting=sig,
    no_signaling="Alice's outcome statistics do not depend on Bob's setting (shift above is pure sampling noise, ~1/sqrt(N)). Correlations appear only when the two records are compared over a classical channel.",
    lab_tier="Positron-annihilation gamma pairs (Wu & Shaknov, Phys. Rev. 77, 136 (1950)) need a sealed radioactive source and licensed handling: lab tier only, institutional radiation-safety rules, not part of any home build.",
    prereg_rule="Any apparent entanglement-mediated signal in the bench data is classified as a leak or systematic (no-signaling theorem).")
# (3) Sun link via real messengers
e, yr = 0.0167, 365.25
days = np.arange(0, 3*365); t_peri = 3.0  # perihelion ~ Jan 3
r = 1 - e*np.cos(2*np.pi*(days - t_peri)/yr); flux = 1/r**2
R["sun_templates"] = dict(annual_flux_peak_to_peak=float(flux.max()/flux.min()-1), perihelion_day_of_year=3,
    day_night="Super-Kamiokande 8B solar-neutrino day-night asymmetry A_DN = -3.2 +/- 1.1(stat) +/- 0.5(syst) % (Renshaw et al., PRL 112, 091805 (2014)), from Earth-matter regeneration.",
    rule="A sun-linked candidate must follow the 1/r^2 annual template with maximum near Jan 3 (and, for neutrino-linked claims, the measured day/night pattern); other phases are systematics (temperature, humidity, season).",
    fringe="Claims of decay-rate modulation with Earth-Sun distance (Jenkins, Fischbach et al., Astropart. Phys. 32, 42 (2009), first circulated 2008) are fringe and were not confirmed by later dedicated tests (e.g. Pomme et al., Phys. Lett. B 761, 281 (2016)).")
# twin: recover an injected annual 1/r^2-phased component from a daily series with seasonal confound
def annual_fit(y):
    X = np.stack([np.ones_like(days, float), np.cos(2*np.pi*(days-t_peri)/yr), np.sin(2*np.pi*(days-t_peri)/yr)], 1); b, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X@b; cov = np.linalg.inv(X.T@X)*res.var(); return b, np.sqrt(np.diag(cov))
season = 0.01*np.cos(2*np.pi*(days-200)/yr)  # summer-peaked temperature confound (wrong phase)
y0 = season + 0.005*rng.standard_normal(len(days)); y1 = y0 + 0.004*(flux-1)/((flux-1).max())
b0, s0 = annual_fit(y0); b1, s1 = annual_fit(y1)
R["sun_template_twin"] = dict(null_cos=float(b0[1]), null_sin=float(b0[2]), injected_cos=float(b1[1]), injected_sin=float(b1[2]), sd=float(s0[1]),
    injected_shift_in_cos=float(b1[1]-b0[1]),
    note="Honest result: a Northern-summer-peaked confound (peak ~day 200) is almost exactly anti-phase to perihelion, so it loads onto the perihelion cosine with the opposite sign and can mimic or mask a 1/r^2 term. Phase alone is not enough. The discriminators are the sign (a real term peaks near Jan 3), logged temperature/humidity regressors, and a Southern-hemisphere replica (seasons flip, perihelion does not). The injected component is recovered as the shift in the cosine coefficient.")
# (4) gravitational light bending
R["light_bending"] = dict(sun_limb_arcsec=4*G*1.989e30/(C**2*6.96e8)*206265, lab_1kg_at_1cm_rad=4*G*1.0/(C**2*0.01), lever_floor_rad=1e-7,
    ref="Dyson, Eddington & Davidson, Phil. Trans. R. Soc. A 220, 291 (1920); theta = 4GM/(c^2 b)", verdict="A 1 kg lab mass bends the beam by ~3e-25 rad, about 18 orders below the lever floor: a known term with no effect on the rig.")
fig, axs = plt.subplots(1, 3, figsize=(14, 3.8))
axs[0].bar(["shot", "camera"], [x_shot, x_pix]); axs[0].set_yscale("log"); axs[0].set_title("laser-lever floors (m per frame)")
axs[1].bar(["S (V=0.92)", "S (V=0.6)"], [S, S_cl]); axs[1].axhline(2, c="k", ls="--"); axs[1].axhline(2*math.sqrt(2), c="r", ls=":"); axs[1].set_title("CHSH twin (control)")
axs[2].plot(days, flux); axs[2].set_title("solar-neutrino flux template (1/r^2, peak ~Jan 3)"); axs[2].set_xlabel("day")
fig.suptitle("QUANTUM-LAYER twin: floors and controls only", fontsize=9); fig.savefig(OUT/"quantum_layer.png", dpi=110, bbox_inches="tight"); plt.close(fig)
(OUT/"quantum_layer.json").write_text(json.dumps(R, indent=1, default=float)); print(json.dumps({k: R[k] for k in ("quantum_floors", "light_bending")}, indent=1, default=float)); print(S, S_cl, sig, R["sun_templates"]["annual_flux_peak_to_peak"], R["sun_template_twin"])

# ---------------- SIGNALING-eps dial, nested double null, phase-reversal ABBA ----------------
fs, dur = 8000.0, 10.0; n = int(fs*dur); t = np.arange(n)/fs
def carrier(sign=1.0):
    x = sum(a*np.sin(2*np.pi*f*t + p) for f, a, p in ((72, 1, .3), (144, .7, 1.1), (233, .5, 2.0), (377, .4, .7)))
    return sign*x/np.std(x)
def residual(sign, eps, stage2, rng):
    x = carrier(sign); L1 = 10**(-29.6/20)*(1+0.3*np.sin(2*np.pi*t/7.0))      # leak with 30% slow drift
    drift_abs = 1e-3*np.sin(2*np.pi*t/5.3 + 0.4)                                # absolute drift (temperature, reflections)
    r1 = (L1 + drift_abs)*x + 3e-4*0.2*x**2                                     # linear leak + even-order distortion difference
    if stage2 == "static":   r1 = r1 - 10**(-29.6/20)*(1-10**(-25/20))*x         # stage-2 trimmed once on the mean leak (-25 dB match)
    if stage2 == "adaptive":                                                     # stage-2 re-trims every 1 s (tracks drift to 10%)
        seg = int(fs); est = np.zeros(n)
        for s0 in range(0, n, seg):
            sl = slice(s0, s0+seg); est[sl] = np.dot(r1[sl], x[sl])/np.dot(x[sl], x[sl])
        r1 = r1 - 0.9*est*x
    p_sig = np.sign(np.roll(x, int(0.005*fs)))                                  # HYPOTHETICAL drive-locked term (flips with drive)
    return r1 + eps*p_sig + 10**(-59/20)*rng.standard_normal(n), x, p_sig
dn = {}
for st in ("single", "static", "adaptive"):
    r, x, p = residual(1, 0.0, st, rng); dn[st] = dict(residual_rms_re_carrier_dB=float(20*np.log10(np.std(r))))
def abba_estimate(eps, st, rng):
    ests = []
    for sgn in (1, -1, -1, 1):
        r, x, p = residual(sgn, eps, st, rng); num = den = 0.0
        for s0 in range(0, n, int(fs)):                     # same pipeline as the bench: per-1 s nuisance fit of the drive x
            sl = slice(s0, s0+int(fs)); xs = x[sl]; pp = p[sl] - np.dot(p[sl], xs)/np.dot(xs, xs)*xs; rr = r[sl] - np.dot(r[sl], xs)/np.dot(xs, xs)*xs
            num += np.dot(rr, pp); den += np.dot(pp, pp)
        ests.append(num/den)   # template flips with the drive, so a drive-locked term keeps its sign; even-order terms cancel over ABBA
    return float(np.mean(ests)), ests
e0, _ = abba_estimate(0.0, "adaptive", rng); e1, raw = abba_estimate(1e-3, "adaptive", rng)
sd = float(np.std([abba_estimate(0.0, "adaptive", rng)[0] for _ in range(12)], ddof=1))
R["signaling_eps"] = dict(label="HYPOTHETICAL nonlinear-QM / signaling term (eps). The link to cosmic expansion is SPECULATIVE / fringe.",
    refs=["Weinberg, Ann. Phys. 194, 336 (1989) and PRL 62, 485 (1989): nonlinear quantum mechanics", "Gisin, Phys. Lett. A 143, 1 (1990): nonlinear QM permits superluminal signaling", "Polchinski, PRL 66, 397 (1991): Weinberg's nonlinear QM and the EPR paradox"],
    existing_bound="Bollinger, Heinzen, Itano, Gilbert & Wineland, PRL 63, 1031 (1989): 9Be+ rf spectroscopy bounds a Weinberg-type nonlinear term to ~4e-27 of the transition's energy scale (relative).",
    nested_double_null=dict(rows=dn, note="Stage 2 nulls the stage-1 residual (cf. nested/double Bracewell nullers proposed for exoplanet interferometers). A static stage 2 removes the mean leak but not its drift; an adaptive stage 2 that re-trims each second removes most of the drift. The floor then becomes room noise (-59 dB re carrier), which no null can cancel."),
    abba=dict(null_estimate=e0, injected_eps_0p001_estimate=e1, sd_null=sd, min_detectable_eps_10_ABBA_blocks=float(max((2.5+0.84)*sd/math.sqrt(10), abs(e0))), bias_null=abs(e0), recovered_injection=e1-e0,
        honest="Reversing the drive phase flips EVERY drive-linear term, ordinary linear leaks included, so the flip alone cannot separate a candidate from a leak. It removes even-order distortion and linear-in-time drift (ABBA). What separates a candidate is: flips with the drive AND survives the adaptive double null AND the calibration pattern is recovered AND it appears in >= 2 senses."),
    versus_bound="The rig's minimum detectable eps (~%.0e of the carrier, an acoustic residual) is not even the same observable as Bollinger's bound on an atomic energy level. Taken at face value it is ~23 orders of magnitude weaker. The tabletop rig cannot test nonlinear QM or signaling; this dial is a pipeline control only." % max((2.5+0.84)*sd/math.sqrt(10), abs(e0)))
(OUT/"quantum_layer.json").write_text(json.dumps(R, indent=1, default=float)); print(dn, e0, e1, sd, R["signaling_eps"]["abba"]["min_detectable_eps_10_ABBA_blocks"])
