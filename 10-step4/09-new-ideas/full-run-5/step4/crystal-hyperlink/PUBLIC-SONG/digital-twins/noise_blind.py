#!/usr/bin/env python3
"""NOISE-AS-SIGNAL, PULSAR-LINK (FRINGE what-if), DRIVE-RESPONSE (FRINGE what-if) and BLIND-INJECTION twins (). Twin only; cannot prove physics.
RULE (project, ): noise is NOT thrown away. All raw streams are archived; noise spectra, Allan deviation and drift are tracked per channel as a science channel; vetoes FLAG, they never delete.
BLIND-INJECTION (captain, ): LIGO-style blind injections (2010 'Big Dog', GW100916, from memory: verify before citing). The answer key is sealed in PRIVATE-LAYER; only its SHA-256 is public.
Every assumption is labelled ASSUMED; nothing here is a real bench or NANOGrav result."""
import numpy as np, json, os, hashlib, math
from scipy.stats import norm
rng = np.random.default_rng(4460)
HERE = os.path.dirname(os.path.abspath(__file__)); PRIV = os.path.normpath(os.path.join(HERE, "..", "..", "PRIVATE-LAYER")); R = {}
def pink(n, rr=rng):
    f = np.fft.rfftfreq(n); s = np.ones_like(f); s[1:] = 1 / np.sqrt(f[1:] * n / 8 + 1); s[0] = 0; x = np.fft.irfft(np.fft.rfft(rr.standard_normal(n)) * s, n); return x / x.std()
# ---------- 1. NOISE-AS-SIGNAL ----------
def adev(y, taus):
    out = []
    for m in taus:
        k = len(y) // m
        if k < 3: out.append(np.nan); continue
        ym = y[:k * m].reshape(k, m).mean(1); out.append(float(np.sqrt(0.5 * np.mean(np.diff(ym)**2))))
    return out
n = 2**17; taus = [1, 4, 16, 64, 256, 1024, 4096]
chan = dict(white=rng.standard_normal(n), flicker=pink(n), random_walk=np.cumsum(rng.standard_normal(n)) / 300.0)
ad = {k: adev(v, taus) for k, v in chan.items()}
def psd_slope(y):
    f = np.fft.rfftfreq(len(y))[1:]; P = np.abs(np.fft.rfft(y - y.mean()))[1:]**2; m = (f > 1e-3) & (f < 0.3); return float(np.polyfit(np.log(f[m]), np.log(P[m]), 1)[0])
R["tracking"] = dict(taus_samples=taus, allan_deviation=ad, psd_log_slope={k: psd_slope(v) for k, v in chan.items()}, expected_slopes=dict(white=0.0, flicker="about -0.5 to -1 (this generator)", random_walk=-2.0),
    policy="Per channel and per run: raw stream archived (never discarded), PSD slope, Allan deviation curve, drift rate and the veto-flag fraction are written to a noise ledger and analysed as a science channel (lock-in against lunar phase, season, time of day, drive state, other channels).")
# noise-variance modulation MDE (the noise itself carrying a signal)
def var_mod(m, nwin=1440, nsamp=3600, trials=200):
    t = np.arange(nwin); ph = rng.uniform(0, 2 * np.pi, trials); stats = []
    for i in range(trials):
        s2 = (1 + m * np.sin(2 * np.pi * t / 96.0 + ph[i]))                # variance modulation, 96-window period
        v = s2 * rng.chisquare(nsamp, nwin) / nsamp                         # window variance estimates
        X = np.stack([np.sin(2 * np.pi * t / 96.0), np.cos(2 * np.pi * t / 96.0), np.ones(nwin)], 1); b, *_ = np.linalg.lstsq(X, v, rcond=None); stats.append(np.hypot(b[0], b[1]))
    return np.array(stats)
null = var_mod(0.0); sd = float(np.sqrt(np.mean(null**2) / 2)); mde = float(5 * sd); det = float(np.mean(var_mod(2 * mde) > np.percentile(null, 99.9)))
R["noise_variance_modulation"] = dict(n_windows=1440, samples_per_window=3600, sigma_amp_relative=sd, MDE_5sigma_relative_variance_modulation=mde, detect_at_2xMDE_p1e3=det,
    reading="A ~%.2f percent modulation of the noise VARIANCE (white, ideal) is detectable in 60 days of 1 Hz data per channel; with 1/f drift inflate by the harness factor (2.5-3x). This is the 'noise measures' channel: an effect that changes only the noise, not the mean, is invisible to a mean-only lock-in." % (100 * mde))
# veto: delete vs flag. Common glitch = signal (e.g. a common transient driven by an external effect)
N = 200000; a = rng.standard_normal(N); b = rng.standard_normal(N); g = rng.random(N) < 0.01; burst = rng.standard_normal(N) * 5.0; a = a + g * burst; b = b + g * burst * 0.8
def rho(x, y): return float(np.corrcoef(x, y)[0, 1])
flagged = (np.abs(a) > 4) | (np.abs(b) > 4)
rho_all = rho(a, b); rho_deleted = rho(a[~flagged], b[~flagged]); rho_flagged_only = rho(a[flagged], b[flagged]); sig = lambda r, n_: float(r * math.sqrt(n_))
R["veto_flag_not_delete"] = dict(common_glitch_fraction=0.01, rho_raw=rho_all, snr_raw=sig(rho_all, N), rho_after_DELETING_vetoed=rho_deleted, snr_after_deleting=sig(rho_deleted, int((~flagged).sum())), n_flagged=int(flagged.sum()),
    rho_in_flagged_set_only=rho_flagged_only, snr_flagged_set=sig(rho_flagged_only, int(flagged.sum())),
    reading="Deleting the glitchy samples removes the common-mode correlation; keeping everything and analysing the FLAGGED set as its own stream recovers it. Hence vetoes flag only; the raw stream is archived; the flagged set is analysed separately (it is where cross-channel common noise lives).")
# ---------- 2. Hellings-Downs-style common-noise search; PULSAR-LINK ----------
def hd(theta):
    x = (1 - np.cos(theta)) / 2; x = np.clip(x, 1e-12, 1); return 1.5 * x * np.log(x) - x / 4 + 0.5
Np = 67; v = rng.standard_normal((Np, 3)); v /= np.linalg.norm(v, axis=1)[:, None]                      # 67 pulsars (NANOGrav 15-yr count, abstract); positions here are RANDOM ISOTROPIC, not the real ones
iu = np.triu_indices(Np, 1); cth = np.clip(np.sum(v[iu[0]] * v[iu[1]], axis=1), -1, 1); th = np.arccos(cth)
G = {"HD": hd(th), "monopole": np.ones_like(th), "dipole": cth}
def overlap(a, b): return float(np.sum(a * b) / np.sqrt(np.sum(a * a) * np.sum(b * b)))
ov = {k + "~" + k2: overlap(G[k], G[k2]) for k in G for k2 in G if k < k2}
def os_stat(rho_ab, sig, tmpl, others=()):
    X = np.stack([tmpl] + list(others), 1) / sig; yv = rho_ab / sig; b, *_ = np.linalg.lstsq(X, yv, rcond=None); cov = np.linalg.inv(X.T @ X); return float(b[0]), float(np.sqrt(cov[0, 0]))
sig_pair = 1.0
A_hd1, s_hd1 = os_stat(np.zeros_like(th), sig_pair, G["HD"]); snr_per_unit = 1.0 / s_hd1
# calibrate pair noise so that an HD amplitude of 1 gives ~4 sigma (ASSUMED, loosely the 3.5-4 sigma frequentist number of NANOGrav 15-yr)
sig_cal = (1.0 / s_hd1) / 4.0 * 1.0; sig_pair = sig_cal if False else 4.0 * 0 + 1.0 / (s_hd1) * 0 + (1.0 * (1 / s_hd1)) / 4.0
def sim_pair(Ahd, Amono, Adip=0.0, sig=None):
    sg = sig_pair if sig is None else sig; return Ahd * G["HD"] + Amono * G["monopole"] + Adip * G["dipole"] + sg * rng.standard_normal(len(th))
trials = []
for case, (a_, m_) in dict(null=(0, 0), HD_only=(1.0, 0), monopole_only=(0, 0.6), HD_plus_monopole=(1.0, 0.6)).items():
    rs = []
    for _ in range(300):
        y = sim_pair(a_, m_); h_, sh = os_stat(y, sig_pair, G["HD"]); m__, sm = os_stat(y, sig_pair, G["monopole"]); jh, sj = os_stat(y, sig_pair, G["HD"], (G["monopole"],))
        res = y - jh * G["HD"] - os_stat(y, sig_pair, G["monopole"], (G["HD"],))[0] * G["monopole"]; chi = float(np.sum((res / sig_pair)**2) / (len(th) - 2))
        rs.append((h_ / sh, m__ / sm, jh / sj, chi))
    rs = np.array(rs); trials.append(dict(case=case, snr_HD_only_template_mean=float(rs[:, 0].mean()), snr_monopole_template_mean=float(rs[:, 1].mean()), snr_HD_with_monopole_fitted_mean=float(rs[:, 2].mean()), reduced_chi2_residual_mean=float(rs[:, 3].mean())))
R["PULSAR_LINK"] = dict(label="FRINGE what-if (public). Twin of the method; the real NANOGrav 15-yr cross-correlation test is PENDING.",
    context="NANOGrav 15-yr (arXiv:2306.16213, ApJL 951 L8; VERIFIED abstract): 67 pulsars, inter-pulsar correlations follow the Hellings-Downs pattern; Bayes factor >1e14 vs independent noise, 200-1000 vs uncorrelated common spectrum; p=1e-3 (~3 sigma) Bayesian and 5e-5 to 1.9e-4 (~3.5-4 sigma) frequentist. The standard explanation is a gravitational-wave background from supermassive-black-hole binaries; more exotic sources are not excluded. HD is a QUADRUPOLAR angular pattern; a zero-lag common-mode term independent of separation is a MONOPOLE (clock-error-like) pattern and is a known systematic that PTAs model explicitly.",
    ER_EPR="Maldacena & Susskind 2013 (Fortschr. Phys. 61, 781, 'Cool horizons for entangled black holes'; ER=EPR) is an UNPROVEN conjecture. Entanglement cannot transmit signals (no-signaling theorem; all Bell tests are consistent with it); nothing here tests or relies on it.",
    template_overlaps=ov, n_pulsars=Np, n_pairs=int(len(th)), sky_positions="random isotropic placeholders (NOT the real pulsar positions)",
    calibration="pair noise set so HD amplitude 1 gives SNR 4 in the HD-only template (ASSUMED, to mimic the quoted significance); everything else follows from geometry",
    simulated=trials,
    monopole_MDE_5sigma_in_HD_units=float(5.0 / (1.0 / os_stat(np.zeros_like(th), sig_pair, G["monopole"])[1]) ), 
    DATA_STATUS="PENDING: the per-pair cross-correlations require the NANOGrav 15-yr timing data and the PTA pipeline (enterprise / optimal statistic), which are not installed on the box; the public Zenodo record fetched here (8060824) is the free-spectrum KDE release, not pair correlations. Method: fit HD amplitude and a monopole term jointly, test the monopole and the residual chi-square against the angular bins, with a look-elsewhere count of 3 templates x 14 Fourier frequencies = 42.",
    plan_look_elsewhere_trials=42)
print("pulsar", trials, flush=True)
# ---------- 3. DRIVE-RESPONSE (FRINGE what-if) ----------
fs = 1000.0; Nn = 200000; blk = 10                                                       # 1 kHz, 200 s, 10 ms blocks
dist_m = 3.0; v_sound = 343.0; v_ground = 3000.0; c_light = 2.998e8
def make_schedule(seed): rr = np.random.default_rng(seed); s = rr.choice([-1.0, 1.0], Nn // blk); return np.repeat(s, blk)
KEY_SEED = int(rng.integers(1, 2**31)); sched = make_schedule(KEY_SEED)
dkey = dict(seed=KEY_SEED, block_ms=blk, n=Nn); os.makedirs(PRIV, exist_ok=True)
key_bytes = json.dumps(dkey, sort_keys=True).encode(); open(os.path.join(PRIV, "drive_response_twin_key.json"), "w").write(json.dumps(dkey)); os.chmod(os.path.join(PRIV, "drive_response_twin_key.json"), 0o600)
dhash = hashlib.sha256(key_bytes).hexdigest()
def shift(x, k): return np.roll(x, k) if k else x
def run_B(coupling, c, lag_s, sched_true, noise_sig=1.0, flick=1.0):
    noise = noise_sig * rng.standard_normal(Nn) + flick * 0.4 * pink(Nn); k = int(round(lag_s * fs)); return noise + c * shift(sched_true, k)
def lag_scan(B, sch, maxlag=100):
    F = np.fft.rfft(B - B.mean()); S = np.fft.rfft(sch - sch.mean()); cc = np.fft.irfft(F * np.conj(S), Nn) / Nn; lags = np.arange(-maxlag, maxlag + 1)
    return lags, np.array([cc[l % Nn] for l in lags]) / (np.std(B) * np.std(sch) / np.sqrt(Nn))                            # z per lag
def null_z(B, ntr=60):
    zs = []
    for i in range(ntr):
        alt = make_schedule(10**6 + i); zs.append(np.abs(lag_scan(B, alt)[1]).max())
    return np.array(zs)
res = []
for name, c, lag in (("no_drive_control (c=0)", 0.0, 0.0), ("acoustic_through_bench", 0.01, dist_m / v_sound), ("ground_vibration", 0.01, dist_m / v_ground), ("EM_or_hidden_zero_lag", 0.02, 0.0), ("below_MDE_acoustic", 0.002, dist_m / v_sound), ("swapped_roles_control (drive B, read A, true coupling A->B only)", 0.0, 0.0)):
    B = run_B(name, c, lag, sched); lags, z = lag_scan(B, sched); thr = float(np.percentile(null_z(B), 99)); pk = int(np.argmax(np.abs(z)))
    res.append(dict(case=name, coupling=c, true_lag_ms=lag * 1e3, peak_lag_ms=float(lags[pk] / fs * 1e3), peak_abs_z=float(np.abs(z[pk])), null_99pct_of_max_abs_z=thr, detected=bool(np.abs(z[pk]) > thr)))
n_lags = 201; z_glob = float(norm.isf((0.0027 / n_lags) / 2))
c_min = 5.0 * 1.0 / math.sqrt(Nn)                                                           # white-noise 5-sigma coupling in units of noise sd per unit drive
R["DRIVE_RESPONSE"] = dict(label="FRINGE what-if (public wording: 'hidden coupling'). Twin of the method only.",
    no_signaling="Entanglement alone gives NO local change at B when A is acted on (no-signaling theorem; every Bell test is consistent with it). Any effect seen here would therefore NOT be 'entanglement'; it would have to be an ordinary field (travelling at or below c, lag = distance/speed) or an unknown hidden coupling, and a zero-lag signal beyond the light-time would be an extraordinary claim demanding the controls below.",
    design=dict(home="two oscillators or two fiber arms ~3 m apart, A driven by a random +-1 schedule (10 ms blocks), B read at 1 kHz", lab="two clocks or an NV pair, longer baseline", schedule_key="sealed in PRIVATE-LAYER; only the SHA-256 is public", hash_sha256=dhash,
        analysis="cross-correlate B with the sealed schedule over lags +-100 ms; z per lag; global threshold over lags x conditions", controls=["no-drive / shielded run", "swapped roles (drive B, read A)", "distance scaling (move B: lag moves with distance for a field, not for pickup)", "battery isolation, separate grounds", "randomised schedule with a decoy schedule"]),
    twin_params=dict(sample_rate_Hz=fs, duration_s=Nn / fs, noise="white + 0.4 x 1/f (ASSUMED)", distance_m=dist_m, acoustic_lag_ms=dist_m / v_sound * 1e3, ground_lag_ms=dist_m / v_ground * 1e3, light_time_ns=dist_m / c_light * 1e9),
    runs=res, n_lags=n_lags, global_z_threshold_over_lags_3sigma=z_glob, coupling_5sigma_white_noise_sd_units_per_unit_drive=c_min,
    honest_limit="At 1 kHz sampling the light-time over 3 m (10 ns) is far below one sample, so an electromagnetic pickup and a hypothetical zero-lag hidden coupling are INDISTINGUISHABLE at lag zero: the lag scan separates acoustic/ground paths (ms lags) from zero-lag effects, but 'zero lag' itself is only evidence after shielding, grounding, and distance-scaling controls remove pickup. Resolving the light-time needs ~100 MHz timing (lab tier).",
    look_elsewhere_trials=n_lags * 4)
print("drive", [(r["case"][:12], round(r["peak_abs_z"], 1), round(r["null_99pct_of_max_abs_z"], 1), r["detected"]) for r in res], flush=True)
# ---------- 4. BLIND-INJECTION ----------
pc = json.load(open(os.path.join(HERE, "twin-results", "pipeline_check.json")))["harness"]; NB = 2048; K = 40
t_ = np.arange(NB); tmpl = np.sign(np.sin(2 * np.pi * t_ / 34.0 + 0.1)); nuis = np.cos(2 * np.pi * t_ / 34.0 + 0.9) * 0.5 + np.sin(2 * np.pi * t_ / 340.0)
Xd = np.stack([np.ones(NB), t_ / NB - 0.5, nuis, tmpl], 1); proj = np.linalg.pinv(Xd); sd_ideal = math.sqrt(1.0 / NB)
def stream(eps, sigma): return sigma * rng.standard_normal(NB) + 3 * sigma * pink(NB) * 0.4 + sigma * nuis * (1 + 0.1 * rng.standard_normal()) + eps * tmpl
z_thr = float(norm.isf(0.0027 / len(pc) / 2))                                                 # global 3 sigma two-sided over the modules
key = {}; streams = {}; sig_of = {}; thr_of = {}; BIGMOD = pc[int(rng.integers(len(pc)))]["module"]
for h in pc:
    name = h["module"]; sigma = (h["stated_MDE"] / 5) / sd_ideal; sig_of[name] = sigma
    nullv = np.array([(proj @ stream(0.0, sigma))[3] for _ in range(1500)]); thr_of[name] = z_thr * float(nullv.std())          # frozen BEFORE the blind set is looked at
    inj = rng.random(K) < 0.5; eps = np.where(inj, np.exp(rng.uniform(np.log(0.5), np.log(5.0), K)) * h["effective_MDE"], 0.0)
    if name == BIGMOD: inj[0] = True; eps[0] = 10 * h["effective_MDE"]           # one 'Big Dog' style loud injection (position sealed)
    key[name] = dict(inject=inj.tolist(), eps=eps.tolist(), eff_MDE=h["effective_MDE"])
    streams[name] = [(proj @ stream(e, sigma))[3] for e in eps]
det = {nm: [bool(abs(v) > thr_of[nm]) for v in vals] for nm, vals in streams.items()}              # frozen analysis output
det_bytes = json.dumps(dict(det=det, thr=thr_of), sort_keys=True).encode(); det_hash = hashlib.sha256(det_bytes).hexdigest()
kb = json.dumps(key, sort_keys=True).encode(); khash = hashlib.sha256(kb).hexdigest()
open(os.path.join(PRIV, "blind_injection_twin_key.json"), "w").write(json.dumps(key)); os.chmod(os.path.join(PRIV, "blind_injection_twin_key.json"), 0o600)
open(os.path.join(HERE, "..", "BLIND-INJECTION-HASH-.txt"), "w").write("BLIND-INJECTION twin rehearsal (twin key, not the bench key)\nanswer-key SHA-256: %s\ndetections (frozen before unblinding) SHA-256: %s\nkey contents are sealed in PRIVATE-LAYER and are not published.\n" % (khash, det_hash))
# unblind (twin rehearsal)
bins = [(0.5, 1), (1, 2), (2, 3), (3, 5), (5, 20)]; eff = []; fa = 0; nn = 0; hit_big = None
for nm in key:
    for i, (inj, e, d) in enumerate(zip(key[nm]["inject"], key[nm]["eps"], det[nm])):
        r_ = e / key[nm]["eff_MDE"]
        if not inj: nn += 1; fa += int(d)
for lo, hi in bins:
    tot = 0; got = 0
    for nm in key:
        for inj, e, d in zip(key[nm]["inject"], key[nm]["eps"], det[nm]):
            r_ = e / key[nm]["eff_MDE"]
            if inj and lo <= r_ < hi: tot += 1; got += int(d)
    eff.append(dict(eps_over_effective_MDE=[lo, hi], n=tot, efficiency=float(got / tot) if tot else None))
bigs = [(nm, det[nm][i]) for nm in key for i, e in enumerate(key[nm]["eps"]) if e / key[nm]["eff_MDE"] >= 9.5]
R["BLIND_INJECTION"] = dict(procedure="(1) analysis thresholds frozen from background-only trials (global 3 sigma over %d modules, z=%.2f); (2) random injections (50 percent of %d trials per module, log-uniform 0.5-5 x effective MDE, plus one loud 'Big Dog'-style event) added to the twin streams; (3) the blind analyzer writes its detection list and hashes it; (4) only then the key is opened; (5) efficiency vs amplitude and the false-alarm count are measured." % (len(pc), z_thr, K),
    key_sha256=khash, detections_sha256_frozen_before_unblinding=det_hash, key_location="PRIVATE-LAYER/blind_injection_twin_key.json (mode 600), contents unrevealed; the REAL bench key is generated at PREREG-FREEZE and stays sealed until unblinding",
    modules=[h["module"] for h in pc], trials_per_module=K, background_trials=nn, false_alarms=fa, false_alarm_rate=float(fa / nn), expected_false_alarms=float(nn * 0.0027 / len(pc)),
    efficiency_vs_amplitude=eff, loud_injection_recovered=bool(bigs[0][1]) if bigs else None,
    bench_version="Hardware blind injections on the bench: a trusted third party (or a sealed random generator) drives a calibrated actuator (oil lever, magnet coil, LED, heater, E-field) at a random schedule drawn from the sealed key; the analyst never sees the schedule until the unblinding step. Tier-4 channels get NO hardware injections.",
    note="Rehearsal only: the twin shows the machinery recovers injections at the stated efficiency and keeps false alarms at the corrected level; it proves nothing about nature.")
print("blind", eff, fa, nn, flush=True)
json.dump(R, open(os.path.join(HERE, "twin-results", "noise_blind.json"), "w"), indent=1, default=float); print("done")
