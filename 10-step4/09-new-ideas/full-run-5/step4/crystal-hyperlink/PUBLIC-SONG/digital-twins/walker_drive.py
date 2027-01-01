#!/usr/bin/env python3
"""WALKER-DRIVE and COIL-LOOP (), CLOUD-LINK / SHADOW-SEARCH / LOCKSTEP. Public label FRINGE what-if and ANALOG ONLY: classical wave-in-a-medium analogs; they cannot prove or test quantum effects.
the what-if: the hidden wave has a core riding on it (de Broglie 1927 'double solution', from memory, UNVERIFIED). Walking-droplet analogs: Couder et al 2005 Nature 437, 208 and Couder & Fort 2006 PRL 97, 154101 (from memory, UNVERIFIED), Bush 2015 Annu Rev Fluid Mech 47, 269 (from memory).
VERIFIED: Fort, Eddi, Boudaoud, Moukhtar & Couder, PNAS 107, 17515 (2010) 'Path-memory induced quantization of classical orbits': rotating bath, Coriolis force as the analog of a magnetic field (Berry analogy), orbit radii quantized only when path memory is long (abstract read).
VERIFIED but DIFFERENT from the brief: the magnetized-walker work I could read is Perrard, Labousse, Miskin, Fort & Couder (ferrofluid-loaded droplet, magnetic central force from a magnet and Helmholtz coils, eigen-orbits: circles, lemniscates, trefoils; Rencontre du non-lineaire 2013 abstract; journal version Nat. Commun. 5, 3219 (2014) from memory). 'Perrin et al 2017' could NOT be verified and is not cited.
VERIFIED and CORRECTED: the static Bell test in pilot-wave hydrodynamics is Papatryfonos, Vervoort, Nachbin, Labousse & Bush, Phys. Rev. Fluids 9, 084001 (published 1 Aug 2024; not 2022): NUMERICAL, S_max = 2.49 +- 0.04 in a narrow parameter corner, wave-mediated coupling not congruent with Bell's assumptions.
HONESTY: a first-principles nonlinear walker toy was tried and was unstable/untrustworthy, and was DISCARDED. What follows is a linear-response TEMPLATE GENERATOR: the fingerprints are built in by assumption (delay d/c, sign oscillation cos(kd), memory tail), not an emergent result. All parameters are dimensionless ASSUMED values."""
import numpy as np, json, os, hashlib
from scipy.stats import norm
rng = np.random.default_rng(4460)
HERE = os.path.dirname(os.path.abspath(__file__)); PRIV = os.path.normpath(os.path.join(HERE, "..", "..", "PRIVATE-LAYER")); R = {}
K = 2 * np.pi; TAU = 15.0; LAM = 4.0; CG = 1.5; GAIN = 0.05; SIGV = 1.0; NS = 3000; BLK = 5
key_seed = int(rng.integers(1, 2**31)); kr = np.random.default_rng(key_seed); sched = kr.choice([-1.0, 1.0], NS); s_step = np.repeat(sched, BLK); N = len(s_step)
dkey = dict(seed=key_seed, block_steps=BLK, n_blocks=NS); open(os.path.join(PRIV, "walker_drive_twin_key.json"), "w").write(json.dumps(dkey)); os.chmod(os.path.join(PRIV, "walker_drive_twin_key.json"), 0o600)
hash_ = hashlib.sha256(json.dumps(dkey, sort_keys=True).encode()).hexdigest()
def respond(d, coupled=True, var_eps=0.0, swap=False):
    lag = d / CG; amp = GAIN * np.cos(K * d) * np.exp(-d / LAM) if coupled else 0.0
    n = np.arange(N); kern = np.zeros(N); m = n >= lag; kern[m] = np.exp(-(n[m] - lag) / TAU) * (1 - np.exp(-1.0 / TAU))
    drive = np.convolve(s_step, kern)[:N] if not swap else np.zeros(N)
    return SIGV * (1 + var_eps * np.where(np.roll(s_step, int(round(lag))) > 0, 1, -1) * (1 if coupled else 0)) * rng.standard_normal(N) + amp * drive * 1.0 / np.sqrt(1.0) * 20.0
def lag_resp(v, maxlag=40):
    y = v - v.mean(); return np.array([float(np.sum(s_step[:N - l] * y[l:]) / np.sum(s_step[:N - l]**2)) for l in range(maxlag + 1)])
runs = {}; noise_scale = float(SIGV / np.sqrt(N))
for name, kw in (("coupled d=3.0", dict(d=3.0)), ("uncoupled control", dict(d=3.0, coupled=False)), ("swapped roles (A not driven)", dict(d=3.0, swap=True)), ("coupled with variance coupling 2 percent", dict(d=3.0, var_eps=0.02))):
    v = respond(**kw); lr = lag_resp(v); i = int(np.argmax(np.abs(lr))); runs[name] = dict(peak_lag_steps=i, expected_lag_steps=3.0 / CG, peak_response=float(lr[i]), noise_scale=noise_scale, z=float(lr[i] / noise_scale), var_plus=float(v[s_step > 0].var()), var_minus=float(v[s_step < 0].var()))
scan = []
for d in np.arange(1.0, 5.01, 0.25):
    v = respond(float(d)); lr = lag_resp(v); i = int(np.argmax(np.abs(lr))); scan.append(dict(d=float(d), peak_lag=i, expected_lag=float(d / CG), peak_response=float(lr[i]), z=float(lr[i] / noise_scale)))
signs = int(np.sum(np.diff(np.sign([s["peak_response"] for s in scan])) != 0))
# LOCKSTEP vs distance in the shared bath: Kuramoto with distance-dependent coupling K(d) = K0 cos(kd) exp(-d/lambda) (ASSUMED form)
dt = 0.01; w0 = 2 * np.pi * 5.0
def plv_for(Kd, dw=0.2, n=20000):
    pa = np.zeros(n); pb = np.zeros(n); pa[0] = 1.0; pb[0] = 3.0
    for i in range(n - 1):
        pa[i + 1] = pa[i] + dt * (w0 + Kd * np.sin(pb[i] - pa[i])) + np.sqrt(dt) * 0.1 * rng.standard_normal(); pb[i + 1] = pb[i] + dt * (w0 * (1 + dw) + Kd * np.sin(pa[i] - pb[i])) + np.sqrt(dt) * 0.1 * rng.standard_normal()
    return float(np.abs(np.mean(np.exp(1j * (pa - pb)))))
lock = [dict(d=float(d), K_eff=float(6.0 * np.cos(K * d) * np.exp(-d / LAM)), PLV=plv_for(6.0 * np.cos(K * d) * np.exp(-d / LAM))) for d in (1.0, 1.25, 1.5, 2.0, 2.5, 3.25, 4.0)]
R["WALKER_DRIVE"] = dict(label="ANALOG ONLY / FRINGE what-if / template generator (see module docstring: the fingerprints are assumed, not emergent).", key_sha256_twin_rehearsal=hash_, params_ASSUMED=dict(k_2pi_per_lambdaF=K, memory_tau_bounces=TAU, spatial_decay_lambdaF=LAM, group_speed_lambdaF_per_bounce=CG, gain=GAIN, noise=SIGV, samples=N),
    runs=runs, distance_scan=scan, sign_changes_vs_distance=signs, lockstep_vs_distance=lock,
    fingerprints=["F1 LAG = d/c_wave, linear in distance (field in a medium), not zero lag (pickup)", "F2 SIGN of the response alternates with distance on the wavelength scale (interference in a shared standing-wave bath); EM pickup and simple acoustic decay are monotonic. Distance-scan sign changes here: %d" % signs,
        "F3 MEMORY: exponential tail in lag (time constant ~ tau)", "F4 STATISTICS: conditioned variance/skew change, not only the mean", "F5 CONTROLS: vanishes with no shared medium, no nudge, or swapped roles", "F6 LOCKSTEP: PLV and kick-to-phase transfer both high in a shared bath and both ~0 without one; common-source pickup gives PLV without transfer (lockstep.json)",
        "F7 NO-SIGNALING DISCRIMINATOR: nothing here exceeds the medium's wave speed; a zero-lag (beyond light-time) effect with no medium is not reproduced by any walker analog"],
    citations_status=dict(verified=["Fort et al PNAS 107, 17515 (2010)", "Papatryfonos et al PRFluids 9, 084001 (2024)", "Perrard et al (ferrofluid walker, 2013 abstract)"], unverified=["de Broglie 1927", "Couder et al 2005", "Couder & Fort 2006", "Bush 2015", "Perrard et al Nat. Commun. 5, 3219 (2014) journal reference", "'Perrin et al 2017' (not found)"]),
    look_elsewhere_trials=41 * 3 + 17)
# ---------- COIL-LOOP ----------
mu0 = 4e-7 * np.pi; Nt = 100; Rc = 0.05; a_w = 0.5e-3; Rw = 1.5; Ib = 0.5; f_abs = 0.2; hconv = 10.0; Atray = np.pi * 0.1**2                  # ALL ASSUMED coil/tray numbers
def B0(I): return mu0 * Nt * I / (2 * Rc)
L = mu0 * Nt**2 * Rc * (np.log(8 * Rc / a_w) - 2)
P_joule = Ib**2 * Rw; dT = f_abs * P_joule / (hconv * Atray)
ac = []
for f in (0.1, 1.0, 10.0, 100.0, 1e3, 1e4):
    X = 2 * np.pi * f * L; Z = np.hypot(Rw, X); ac.append(dict(f_Hz=f, reactance_ohm=float(X), impedance_ohm=float(Z), Vpk_for_Ipk_0p5A=float(Ib * Z), P_joule_rms_W=float(0.5 * Ib**2 * Rw), eddy_heating_scaling="grows ~ f^2 in any conducting part (not computed, sample-specific)"))
# odd/even separation (magnetic vs Joule) with a 2x2 factorial schedule
def sep_trial(a_odd, b_even, n=4000, noise=1.0):
    I = rng.choice([-1.0, 0.0, 1.0], n); y = a_odd * I + b_even * I**2 + noise * rng.standard_normal(n); X = np.stack([I, I**2, np.ones(n)], 1); b, *_ = np.linalg.lstsq(X, y, rcond=None); cov = np.linalg.inv(X.T @ X) * noise**2; return b[0], b[1], np.sqrt(cov[0, 0]), np.sqrt(cov[1, 1])
sep = {}
for name, (a_, b_) in dict(spin_only=(0.1, 0.0), heat_only=(0.0, 0.1), both=(0.1, 0.1), null=(0.0, 0.0)).items():
    r_ = np.array([sep_trial(a_, b_) for _ in range(200)]); sep[name] = dict(odd_est=float(r_[:, 0].mean()), odd_sd=float(r_[:, 0].std()), even_est=float(r_[:, 1].mean()), even_sd=float(r_[:, 1].std()), odd_sigma_analytic=float(r_[:, 2].mean()), even_sigma_analytic=float(r_[:, 3].mean()))
# coil effect on lockstep: frequency shift odd in I (magnetic) + detuning/noise even in I (heat)
def plv_I(I, a_f=0.2, b_f=0.1, n=20000):
    dw = 0.2 + a_f * I + b_f * I**2; K0 = 4.0; pa = np.zeros(n); pb = np.zeros(n); pa[0] = 1.0; pb[0] = 3.0
    for i in range(n - 1):
        pa[i + 1] = pa[i] + dt * (w0 + K0 * np.sin(pb[i] - pa[i])) + np.sqrt(dt) * 0.1 * rng.standard_normal(); pb[i + 1] = pb[i] + dt * (w0 * (1 + dw) + K0 * np.sin(pa[i] - pb[i])) + np.sqrt(dt) * 0.1 * rng.standard_normal()
    d = pa - pb; return float(np.abs(np.mean(np.exp(1j * d)))), float(np.angle(np.mean(np.exp(1j * d))))
lk = [dict(I=I, PLV=plv_I(I)[0], offset_rad=plv_I(I)[1]) for I in (-1.0, -0.5, 0.0, 0.5, 1.0)]
R["COIL_LOOP"] = dict(label="Generic coil loop through the setup, DC and AC. ANALOG / FRINGE. Twin only. All coil and tray numbers are ASSUMED (N=100, R=5 cm, 0.5 A, 1.5 ohm, 10 W/m2K, 20 percent of the Joule heat reaching the bath).",
    physics=dict(Lorentz="a loop magnetic field acts on charged or ferrofluid-loaded droplets (a force on a magnetic moment) and, in a CONDUCTING liquid (brine), drives MHD stirring j x B; silicone oil is non-conducting so there is no Lorentz stirring in the oil itself", joule="heating P = I^2 R in the wire; in conducting parts eddy heating grows ~ f^2 for AC", rotating_analog="Fort 2010: rotation (Coriolis) is the analog of a magnetic field for the walker; orbits are quantized only at long memory"),
    numbers=dict(B_centre_T_at_0p5A=float(B0(Ib)), inductance_H=float(L), P_joule_W=float(P_joule), steady_bath_temperature_rise_K=float(dT)),
    ac_sweep_table=ac, odd_even_separation=sep, lockstep_vs_coil_current=lk,
    design=["coil ON/OFF on a sealed random schedule (key hash only)", "DC: current reversal +I/-I/0 (odd part = magnetic, even part = Joule heat)", "AC sweep 0.1 Hz to 10 kHz at fixed rms current; log the voltage, bath temperature, and the PLV/transfer, spectrum, Allan deviation", "MATCHED-POWER NON-INDUCTIVE HEATER (bifilar-wound, no net field) at the same I^2R as the heat control", "dummy coil with no field (opposed windings) as the sham", "orbit quantization (Fort 2010) only for a walker rig at long memory: lab tier"],
    separation="Spin (magnetic) contribution is ODD in the current direction; heat is EVEN (I^2): the twin's regression recovers both with the 2x2 schedule (odd_even_separation). Joule heat is matched and subtracted by the non-inductive heater control; any residual odd term is the field-linked candidate.",
    power_source="ordinary bench supply or battery (see build notes)", safety="low voltage, current-limited, fused, covered tray, no coil near oil vapour; keep the coil away from flames and from the oil's heat limit",
    look_elsewhere_trials=6 * 3 * 3, note="6 AC frequencies x 3 metrics x (odd, even, total) = 54 trials, counted")
json.dump(R, open(os.path.join(HERE, "twin-results", "walker_drive.json"), "w"), indent=1, default=float); print(R["WALKER_DRIVE"]["runs"], signs, [(s["d"], round(s["z"], 1)) for s in scan]); print(R["COIL_LOOP"]["numbers"], sep, lk)
