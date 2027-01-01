#!/usr/bin/env python3
"""DENT-SEESAW (). the idea: broaden/stretch the harmonic dent, then seesaw it.
(A) ANALOG (public; analog, not quantum): the dent as an effective curved metric for surface waves. Linear long-wave (shallow-water/acoustic) equation  eta_tt = div(c^2 grad eta),  c^2 = g h(x,y,t); the dent is a local depth change (c^2 = c0^2 (1 - delta*G)). Precedents: Unruh 1981 (sonic analog black holes), Weinfurtner et al. 2011 PRL 106, 021302 (water-tank stimulated Hawking emission), Steinhauer 2016 Nat. Phys. 12, 959 (BEC). Twin = 2D finite-difference solver (units: dx=1, c0=1).
KEY HONESTY: a time-varying medium emits nothing in the linear classical theory unless an ambient/stimulating wave (or an external forcing) is present. So the seesaw is tested two ways: (i) modulation scattering of a probe wave (sidebands at f_p +- f_drive), (ii) a forced quadrupole source (a real radiator). A scalar surface wave has no plus/cross polarization: the analog of 'plus/cross-like' is the m=2 four-lobe angular pattern.
(B) REAL (lab tier): quadrupole-formula estimate and the near-field Newtonian signal for a seesawing/rotating dumbbell, computed from the CHOSEN (assumed) parameters below. Lab GW strain is ~1e-40 or less: far below any detector."""
import numpy as np, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); R = {}
N = 161; c0 = 1.0; dt = 0.5; fp = 1 / 12.0; cx = cy = N // 2
X, Y = np.meshgrid(np.arange(N, dtype=float), np.arange(N, dtype=float), indexing="ij")
sponge = np.ones((N, N)); L = 18
for k in range(L): f = 1 - 0.18 * ((L - k) / L) ** 2; sponge[k, :] *= f; sponge[N - 1 - k, :] *= f; sponge[:, k] *= f; sponge[:, N - 1 - k] *= f
def dent(delta, a, b, theta):
    x = X - cx; y = Y - cy; xr = np.cos(theta) * x + np.sin(theta) * y; yr = -np.sin(theta) * x + np.cos(theta) * y
    return 1 - delta * np.exp(-0.5 * (xr**2 / a**2 + yr**2 / b**2))
def run(delta, a, b, thetafun, T, rings, force=None, noise=0.0, seed=0, probe=True):
    rng = np.random.default_rng(seed); nstep = int(T / dt); e0 = np.zeros((N, N)); e1 = np.zeros((N, N)); ts = np.zeros((nstep, len(rings[0])))
    for n in range(nstep):
        t = n * dt; c2 = c0**2 * dent(delta, a, b, thetafun(t)) if delta else c0**2 * np.ones((N, N))
        # div(c2 grad eta) with face-averaged c2
        cxp = 0.5 * (c2[1:-1, 1:-1] + c2[2:, 1:-1]); cxm = 0.5 * (c2[1:-1, 1:-1] + c2[:-2, 1:-1]); cyp = 0.5 * (c2[1:-1, 1:-1] + c2[1:-1, 2:]); cym = 0.5 * (c2[1:-1, 1:-1] + c2[1:-1, :-2])
        lap = cxp * (e1[2:, 1:-1] - e1[1:-1, 1:-1]) - cxm * (e1[1:-1, 1:-1] - e1[:-2, 1:-1]) + cyp * (e1[1:-1, 2:] - e1[1:-1, 1:-1]) - cym * (e1[1:-1, 1:-1] - e1[1:-1, :-2])
        e2 = np.zeros((N, N)); e2[1:-1, 1:-1] = 2 * e1[1:-1, 1:-1] - e0[1:-1, 1:-1] + dt**2 * lap
        if probe: e2[22, :] += dt**2 * 4.0 * np.sin(2 * np.pi * fp * t) * np.exp(-0.5 * ((np.arange(N) - cy) / 40.0) ** 2) * min(1.0, t / 60.0)   # line source = plane-ish wave along +x
        if force is not None: e2 += dt**2 * force(t)
        e2 *= sponge; e0, e1 = e1, e2
        ts[n] = e1[rings[0], rings[1]] + (noise * rng.standard_normal(len(rings[0])) if noise else 0)
    return ts
def ring(r, n=24, shift=0.0): ang = np.arange(n) * 2 * np.pi / n + shift; return (np.rint(cx + r * np.cos(ang)).astype(int), np.rint(cy + r * np.sin(ang)).astype(int)), ang
def amp_at(ts, f, t0=0.0):
    t = np.arange(len(ts)) * dt; m = t > t0; w = np.hanning(m.sum())[:, None]; z = (ts[m] * w * np.exp(-2j * np.pi * f * t[m])[:, None]).sum(0) * 2 / w.sum(); return z
# (1) static dent: lensing delay of the probe (ray integral vs simulation phase), sweep width/depth
T1 = 800; (rg, ang) = ring(55)
base = run(0, 0, 0, lambda t: 0, T1, rg)
zb = amp_at(base, fp, 300); lens = []
cen = np.where(np.abs(ang - np.pi) < 1e-9)[0]; back = int(np.argmin(np.abs(np.cos(ang) - 1)))     # point behind the dent (angle 0, +x)
for delta in (0.15, 0.3):
    for w in (6, 12, 20):
        ts = run(delta, w, w, lambda t: 0, T1, rg); z = amp_at(ts, fp, 300)
        ph_sim = float(np.angle(z[back] / zb[back])); xs = np.linspace(-80, 80, 4001)
        c = np.sqrt(1 - delta * np.exp(-0.5 * (xs / w) ** 2)); delay = float(np.trapezoid(1 / c - 1, xs)); ph_ray = -2 * np.pi * fp * delay * -1  # phase lag of the received wave = 2 pi f delay (the sign convention of the FFT picks e^{-i...})
        lens.append(dict(delta=delta, width=w, ray_delay_time_units=delay, ray_phase_rad=float(2 * np.pi * fp * delay), sim_phase_rad_signed=ph_sim, sim_amp_ratio=float(abs(z[back] / zb[back]))))
R["static_dent_lensing"] = dict(note="the ray-integral delay int(1/c - 1/c0) dl is accurate for width >> wavelength (12 cells); for narrow dents the simulation departs (diffraction). RESULT (honest): the simulated phase at a point behind the dent does NOT match the ray-integral phase quantitatively (differences 0.2-1.5 rad; the widest, deepest dent even flips the wrapped sign) and the received amplitude is 1.2-2.0x the no-dent amplitude: the dent focuses the beam (lensing) and diffracts it, so the geometric-optics delay is only a rough guide here. Signed phase: a slower region delays the wave so the received phase lags (negative in this e^{-i} convention is expected).", rows=lens)
# (2) seesaw / rotation modulation of a probe: sidebands
fd = fp / 6.0; T2 = 1500; a_, b_ = 14.0, 7.0; out = {}
(rg2, ang2) = ring(55); wgt = None
def sidepow(ts, f0, fd, k):
    z0 = amp_at(ts, f0, 300); zp = amp_at(ts, f0 + k * fd, 300); zm = amp_at(ts, f0 - k * fd, 300); return z0, zp, zm
def mharm(z, m): return complex((z * np.exp(-1j * m * ang2)).mean())
ref = run(0, 0, 0, lambda t: 0, T2, rg2)
stat = run(0.3, a_, b_, lambda t: 0.0, T2, rg2)
rows = []
for delta in (0.1, 0.2, 0.3):
    ts = run(delta, a_, b_, lambda t: 0.5 * np.sin(2 * np.pi * fd * t), T2, rg2); d = ts - stat if False else ts - run(delta, a_, b_, lambda t: 0.0, T2, rg2)
    z0, zp, zm = sidepow(d, fp, fd, 1); z2p = amp_at(d, fp + 2 * fd, 300)
    rows.append(dict(delta=delta, rocking_theta0=0.5, sideband_amp_mean_f1=float(np.abs(zp).mean()), sideband_amp_mean_2f=float(np.abs(z2p).mean()), carrier_amp=float(np.abs(amp_at(ref, fp, 300)).mean()),
                     m_content_plus=[float(abs(mharm(zp, m))) for m in (0, 1, 2, 3, 4)]))
R["rocking_seesaw_sidebands"] = dict(note="ROCKING (small-angle) seesaw of an elliptical dent: sidebands at f_p +- f_d (first order in theta0; quadrupole Q_xy ~ sin 2theta) and a weak 2 f_d term (Q_xx - Q_yy ~ cos 2theta, second order). Full ROTATION gives the 2 f_rot line. RESULT (honest): sideband amplitude grows ~linearly with depth delta (0.064, 0.118, 0.180 at delta 0.1, 0.2, 0.3). The scattered sideband's angular content is NOT a clean m=2 (m=2, 3 and 4 harmonics are comparable) because scattering of a plane probe wave imprints the incident direction; the clean m=2 four-lobe signature is only seen for the forced quadrupole radiator (m=2 amplitude 0.79 at the emission frequency vs 9e-5 for the dipole control). Probe sideband needs a probe wave: a time-varying dent alone radiates nothing.", rows=rows)
# full rotation at f_rot = fd/2 so 2 f_rot = fd
frot = fd / 2.0; ts = run(0.3, a_, b_, lambda t: 2 * np.pi * frot * t, T2, rg2); d = ts - run(0.3, a_, b_, lambda t: 0.0, T2, rg2)
rot = {k: float(np.abs(amp_at(d, fp + k * frot, 300)).mean()) for k in (-3, -2, -1, 1, 2, 3)}
R["rotating_dent_sidebands"] = dict(f_rot=frot, mean_abs_sideband_amp_at_fp_plus_k_frot=rot, expectation="elliptical dent has 2-fold symmetry so sidebands appear at k = +-2 (even) only; odd k suppressed", quadrupole_line_ratio=float((rot[2] + rot[-2]) / (rot[1] + rot[-1] + 1e-30)))
# (3) forced quadrupole source: real radiator; rotating cos(2(phi - Omega t)) at 2 Omega, m=2; and a dipole control at Omega, m=1
Om = 2 * np.pi * (fp / 2) / 2  # forcing at 2 Omega = fp/2 /... choose emission frequency fe = 2*Om/2pi
fe = fp * 0.6; Om = np.pi * fe; g = np.exp(-0.5 * ((X - cx) ** 2 + (Y - cy) ** 2) / 5.0**2); phi = np.arctan2(Y - cy, X - cx); rr = np.hypot(X - cx, Y - cy)
quad = lambda t: 0.8 * g * np.cos(2 * (phi - Om * t)) * min(1, t / 60.0)
dip = lambda t: 0.8 * g * np.cos(1 * (phi - 2 * Om * t)) * min(1, t / 60.0)           # dipole rotating at fe too (same emitted frequency, m=1)
(rg3, ang3) = ring(50); T3 = 600
qts = run(0, 0, 0, lambda t: 0, T3, rg3, force=quad, probe=False); dts = run(0, 0, 0, lambda t: 0, T3, rg3, force=dip, probe=False)
fam = lambda ts, f: amp_at(ts, f, 250)
fq = [float(abs(complex((fam(qts, f) * np.exp(-1j * 2 * ang3)).mean()))) for f in (fe, fe / 2, 2 * fe)]
fdp = [float(abs(complex((fam(dts, f) * np.exp(-1j * 1 * ang3)).mean()))) for f in (fe, fe / 2, 2 * fe)]
R["forced_quadrupole_radiator"] = dict(emission_frequency_fe=fe, drive_rotation_frequency=Om / (2 * np.pi), emitted_at_twice_rotation=True, m2_amp_at_fe_halfFe_2fe=fq, dipole_control_m1_amp_at_fe_halfFe_2fe=fdp,
    reading="The rotating quadrupole forcing radiates at 2x its rotation rate with an m=2 four-lobe pattern; a rotating dipole radiates at 1x with m=1. This is ordinary classical wave emission by a real source (not curved-metric emission); a scalar field has no plus/cross polarization.")
# (4) noise and MDE for the sideband (bench-like): additive white noise at 5 percent of the carrier amplitude on each ring point
nz = 0.05 * float(np.abs(amp_at(ref, fp, 300)).mean()); Tm = (T2 - 300) * 1.0
sig = nz * np.sqrt(2 / (len(ref) * 0.375)) / np.sqrt(len(ang2))    # amplitude sigma of a Hann-windowed FFT bin averaged over ring points (approx)
base_row = rows[0]; slope = base_row["sideband_amp_mean_f1"] / base_row["delta"]
R["sideband_mde"] = dict(noise_sd_vs_carrier=0.05, amplitude_sigma_per_bin_approx=float(sig), delta_5sigma_estimate=float(5 * sig / slope), note="linear scaling sideband ~ delta (checked by the three-delta sweep); approximate sigma; bench needs a per-channel noise model (NOISE-AS-SIGNAL ledger)")
# walker / lockstep interaction: sideband field at two radii (a walker at the ring feels this extra modulation)
(rgA, _) = ring(40); (rgB, _) = ring(70); tsA = run(0.3, a_, b_, lambda t: 0.5 * np.sin(2 * np.pi * fd * t), T2, rgA); sA = run(0.3, a_, b_, lambda t: 0.0, T2, rgA)
tsB = run(0.3, a_, b_, lambda t: 0.5 * np.sin(2 * np.pi * fd * t), T2, rgB); sB = run(0.3, a_, b_, lambda t: 0.0, T2, rgB)
aA = float(np.abs(amp_at(tsA - sA, fp + fd, 300)).mean()); aB = float(np.abs(amp_at(tsB - sB, fp + fd, 300)).mean())
R["walker_lockstep_interaction"] = dict(sideband_amp_r40=aA, sideband_amp_r70=aB, ratio_r70_over_r40=aB / aA, cylindrical_expectation_sqrt40over70=float(np.sqrt(40 / 70)), note="A walker or lockstep oscillator sitting in the bath sees a dent-modulated carrier with sidebands at f_p +- f_d; the analog LOCKSTEP test is whether the pair's phase offset shows a line at f_d in the drive-on vs drive-off comparison. Template only (walker coupling not simulated).")
# (B) REAL: quadrupole formula + near-field Newtonian signal, CHOSEN parameters (ASSUMED, stated)
G = 6.674e-11; c = 299792458.0
def gw(m, a, f_rot, d):
    mu = m / 2; w = 2 * np.pi * f_rot; h = 4 * G * mu * a**2 * w**2 / (c**4 * d); P = 32 / 5 * G * mu**2 * a**4 * w**6 / c**5; return dict(m_each_kg=m, separation_m=a, f_rot_Hz=f_rot, f_gw_Hz=2 * f_rot, tip_speed_m_s=float(np.pi * f_rot * a), distance_m=d, strain_h=float(h), power_W=float(P))
gws = [gw(1.0, 0.5, 1.0, 1.0), gw(1.0, 0.5, 10.0, 1.0), gw(100.0, 1.0, 10.0, 1.0)]
def newton(m, a, f_rot, d, mode="rot", th0=0.3, T=40.0, fs=2000):
    t = np.arange(0, T, 1 / fs); th = (2 * np.pi * f_rot * t) if mode == "rot" else th0 * np.sin(2 * np.pi * f_rot * t); ax = np.zeros_like(t)
    for s in (+1, -1):
        px = s * a / 2 * np.cos(th); py = s * a / 2 * np.sin(th); rx = d - px; ry = -py; r3 = (rx**2 + ry**2) ** 1.5; ax += G * m * rx / r3
    ay = np.zeros_like(t)
    for s in (+1, -1):
        px = s * a / 2 * np.cos(th); py = s * a / 2 * np.sin(th); rx = d - px; ry = -py; r3 = (rx**2 + ry**2) ** 1.5; ay += G * m * ry / r3
    F = lambda x, f: float(2 * abs((x * np.exp(-2j * np.pi * f * t)).mean()))
    return dict(mode=mode, f_Hz=f_rot, static_ax=float(ax.mean()), ax_amp_f=F(ax - ax.mean(), f_rot), ax_amp_2f=F(ax - ax.mean(), 2 * f_rot), ay_amp_f=F(ay, f_rot), ay_amp_2f=F(ay, 2 * f_rot))
near = [newton(1.0, 0.5, 1.0, 0.5, "rot"), newton(1.0, 0.5, 1.0, 0.5, "rock", 0.3), newton(1.0, 0.5, 10.0, 0.5, "rot")]
for n_ in near:
    A = max(n_["ax_amp_2f"], n_["ay_amp_2f"]) if n_["mode"] == "rot" else max(n_["ax_amp_f"], n_["ay_amp_f"], n_["ax_amp_2f"], n_["ay_amp_2f"])
    n_["line_amp_m_s2"] = A; n_["needed_noise_ASD_for_5sigma_1h_m_s2_per_rtHz"] = float(A * np.sqrt(3600.0) / (5 * np.sqrt(2)))
    n_["_note"] = "5 sigma amplitude in 1 h of white noise: ASD <= A sqrt(T)/(5 sqrt 2). Compare to the sensor's ACTUAL noise at the drive harmonic (1/f raises it; the pipeline_check inflation 2.5-3x applies)."
gwacc = lambda g_: g_["strain_h"] * (2 * np.pi * g_["f_gw_Hz"]) ** 2 * 0.5 * 0.5                    # GW-induced differential acceleration over L = 0.5 m (h omega^2 L / 2... order of magnitude)
R["REAL_lab_tier"] = dict(label="LAB TIER, REAL near-field Newtonian dynamic gravity plus the quadrupole estimate. Parameters are ASSUMED and stated: two equal masses on a bar rotating or rocking at a chosen frequency; detector at the stated distance.",
    quadrupole_formula=dict(h="h = 4 G mu a^2 w^2 / (c^4 d); P = (32/5) G mu^2 a^4 w^6 / c^5 (mu = m/2, w = orbital/rotation angular frequency; GW frequency = 2 f_rot)", cases=gws, reading="Strain at 1 m is 1.6e-43 (1 Hz, tip 1.6 m/s) to 6.5e-39 (100 kg, 10 Hz, tip 31 m/s): 15-20 orders below the ~1e-23 /sqrt(Hz) scale of LIGO-class detectors (and at 2-20 Hz, where they are less sensitive). Radiated power is 1.7e-49 W to 2.7e-38 W for the three cases."),
    near_field_newtonian=near, GW_induced_acceleration_over_0p5m_for_case_2=float(gwacc(gws[1])), ratio_near_field_to_GW_acc_case_2=float(near[2]["line_amp_m_s2"] / gwacc(gws[1])),
    precedent=dict(Brack_2022="T. Brack et al., 'Dynamic measurement of gravitational coupling between resonating beams in the hertz regime', Nature Physics (11 July 2022), doi 10.1038/s41567-022-01642-8: beams vibrating at 42 Hz, detector motion up to 1e-11 m, inverse-square law within ~3 percent (VERIFIED)", Brack_2023="Brack, Fankhauser, Zybach et al., 'Dynamic gravitational excitation of structural resonances in the hertz regime using two rotating bars', Communications Physics (25 Sept 2023), doi 10.1038/s42005-023-01389-5: two tungsten bars, 42 Hz detector, up to 370 pm, near-field energy transfer ~1e25 times the propagating GW part (VERIFIED). The 2023 paper is in Communications Physics, NOT Nature Physics; the Nature Physics paper is 2022.", Westphal_2021="Westphal et al., Nature 591, 225 (2021) mm-scale source-mass gravity (from memory, UNVERIFIED)"),
    honesty="Lab-made GW strain is unobservable; what IS measurable is the near-field (non-radiative) Newtonian dynamic coupling at the drive harmonics, as the ETH Zurich experiments show. A residual beyond that Newtonian model (volume-integral model, phase and amplitude) would be the signal; any excess is a systematic first (vibration/crosstalk through the floor, magnetic/electrostatic coupling, thermal).")
R["labels"] = dict(analog="ANALOG, not quantum: effective-metric surface waves (Unruh 1981; Weinfurtner et al. 2011; Steinhauer 2016). No spacetime is bent by the dent.", real="REAL near-field gravity only; replica GW from the lab is not a prospect; the dent/seesaw in the oil analog cannot produce gravitational waves.", twin="Twin cannot prove physics. Linear solver, assumed c0, dent shape and noise.")
R["look_elsewhere_trials"] = dict(analog=3 * 2 * 5, real=3 * 6, note="analog: delta x w x harmonic lines tested ~ 30; real: configurations x harmonic lines ~ 18; ring-angle harmonics m=0..4 counted inside the line")
json.dump(R, open(os.path.join(HERE, "twin-results", "dent_seesaw.json"), "w"), indent=1, default=float)
print(json.dumps({k: R[k] for k in ("static_dent_lensing", "rocking_seesaw_sidebands", "rotating_dent_sidebands", "forced_quadrupole_radiator", "sideband_mde", "walker_lockstep_interaction")}, default=float)[:3500]); print(json.dumps(R["REAL_lab_tier"]["quadrupole_formula"]["cases"]), json.dumps(R["REAL_lab_tier"]["near_field_newtonian"]), R["REAL_lab_tier"]["ratio_near_field_to_GW_acc_case_2"])
