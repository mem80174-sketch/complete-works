"""VIRTUAL-BENCH part D: THERMAL-FLOOR-TOOL (noise thermometry, Lorentzian PSD fit), KICK-VS-HISS FDT test (T_eff/T), stochastic resonance, fixed anti-wave vs random noise, feedback cooling with phone latency."""
import json, math, os, sys
from pathlib import Path
import numpy as np
from scipy import signal, optimize
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
VB = Path("PUBLIC-SONG/virtual-bench"); SEED = 44620; rng = np.random.default_rng(SEED)
KB, T, ETA, RHO = 1.380649e-23, 293.15, 1.81e-5, 950.0
def wnew(p, b):
    fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, b.encode); os.close(fd)
def png(fig, name): fig.savefig(VB/name, dpi=125, bbox_inches="tight"); plt.close(fig); os.chmod(VB/name, 0o600)
R = dict(credit="the project, with the AI assistant review (Project-tooling Bot)", seed=SEED,
  thermometry_refs=["2019 SI: k_B fixed at 1.380649e-23 J/K from CODATA 2017 (Newell et al., Metrologia 55, L13 (2018)); inputs reviewed in Fischer et al., 'The Boltzmann project', Metrologia 55, R1 (2018)",
                    "Acoustic gas thermometry (speed of sound in a resonator) gave the most precise k_B inputs (review: Moldover, Gavioso, Mehl, Pitre, de Podesta & Zhang, Metrologia 51, R1 (2014))",
                    "Johnson-noise thermometry gave an independent electronic k_B value (Qu et al., Metrologia 54, 549 (2017))"])
# ---- droplet chosen so thermal motion is visible: 6 um oil droplet near the levitation minimum ----
d = 6e-6; r = d/2; m = RHO*math.pi/6*d**3; gam = 6*math.pi*ETA*r; Kt = 1.0e-9
tau = gam/Kt; xrms = math.sqrt(KB*T/Kt); fs = 60.0; dt = 1/fs; sig_meas = 0.3e-6
R["droplet_for_fdt"] = dict(diameter_m=d, mass_kg=m, gamma_kg_s=gam, K_N_per_m=Kt, relax_time_s=tau, thermal_rms_m=xrms, gravity_sag_m=m*9.81/Kt, readout="USB microscope or phone + macro lens, 60 fps, 0.3 um centroid noise ASSUMED",
    why="A 1 mm droplet in a stiff 40 kHz node moves only ~0.5 nm thermally (invisible to a camera). A ~6 um droplet held just above the levitation minimum moves ~2 um, which a cheap microscope can see.")
def ou(n, F=None, Teff=T, seed_rng=rng):
    a = math.exp(-dt/tau); s = math.sqrt(KB*Teff/Kt*(1-a**2)); x = np.zeros(n)
    for i in range(1, n):
        x[i] = a*x[i-1] + s*seed_rng.standard_normal + ((1-a)*F[i-1]/Kt if F is not None else 0)
    return x
# (2) Lorentzian PSD fit (Berg-Sorensen & Flyvbjerg 2004): corner frequency fc = K/(2 pi gamma), plateau D/(pi^2 fc^2)
x = ou(int(600*fs)) + sig_meas*rng.standard_normal(int(600*fs))
f, Pxx = signal.welch(x, fs=fs, nperseg=8192)
def lor(f, D, fc, nf): return D/(np.pi**2*(fc**2+f**2)) + nf
pp, pc = optimize.curve_fit(lor, f[1:], Pxx[1:], p0=[KB*T/gam, Kt/(2*np.pi*gam), sig_meas**2/fs*2])
fc = pp[1]; Dfit = pp[0]; K_fit = 2*np.pi*gam*fc; T_fit = Dfit*gam/KB
R["lorentzian_fit_10min"] = dict(fc_true=Kt/(2*np.pi*gam), fc_fit=fc, K_fit=K_fit, T_from_D=T_fit, note="Fit gives stiffness and damping (fluctuation-dissipation); song vs control changes in K or gamma are the readout.")
# (3) KICK-VS-HISS FDT: calibrated step kicks (charged droplet, q E known via Millikan steps) + thermal segments
def fdt_trial(Teff=T, song_force=0.0):
    n = int(600*fs); F = np.zeros(n); per = int(10*fs); on = int(3*fs); q = 20*1.602e-19; Ek = 1e4
    for s0 in range(0, n-per, per): F[s0:s0+on] = q*Ek
    if song_force: F += song_force*np.sin(2*np.pi*0.37*np.arange(n)*dt)  # unmodeled drive (confound)
    xx = ou(n, F, Teff) + sig_meas*rng.standard_normal(n)
    seg = xx[:(n//per)*per].reshape(-1, per); resp = seg.mean(0)
    A = resp[on-1]-resp[int(9.5*fs)]; Fk = q*Ek*(1+rng.normal(0, 0.02))  # 2% charge/field calibration
    K_resp = Fk/(A/(1-math.exp(-3/tau)))
    quiet = seg[:, int(6*fs):int(10*fs)] - resp[int(6*fs):int(10*fs)][None]
    var = quiet.var - sig_meas**2
    return K_resp*var/(KB*T)
tr = np.array([fdt_trial for _ in range(40)]); tr_hot = np.array([fdt_trial(Teff=1.2*T) for _ in range(20)]); tr_song = np.array([fdt_trial(song_force=3e-15) for _ in range(20)])
R["kick_vs_hiss"] = dict(Teff_over_T_mean=float(tr.mean), sd_per_10min_run=float(tr.std(ddof=1)), sd_10_runs=float(tr.std(ddof=1)/math.sqrt(10)),
    injected_20pct_excess_recovered=float(tr_hot.mean), unmodeled_song_drive_3fN=float(tr_song.mean),
    precedents=["Mizuno, Tardin, Schmidt & MacKintosh, Science 315, 370 (2007): FDT violation in active cytoskeletal networks", "Martin, Hudspeth & Julicher, PNAS 98, 14380 (2001): FDT violation in hair-bundle motion", "aging glasses: effective temperatures from FDT ratios (Cugliandolo, Kurchan & Peliti, PRE 55, 3898 (1997))"],
    rule="T_eff/T = 1 is the standard result. A candidate needs |T_eff/T - 1| beyond the error budget in song runs but not in silence/scrambled controls, and in >= 2 independent senses.",
    confounds="Speaker/transducer heating (thermal convection), air currents (enclosure), the song itself driving the droplet (shown: an unmodeled 3 fN drive inflates T_eff), camera-centroid noise bias (subtracted).")
# (3b) stochastic resonance: threshold detector vs linear correlator on a sub-threshold template
nS = 200000; tmpl = np.sign(np.sin(2*np.pi*np.arange(nS)/37.0)); a = 0.3; theta = 1.0
sig_grid = np.geomspace(0.05, 5, 30); z_thr = []; z_lin = []
for s in sig_grid:
    zt, zl = [], []
    for _ in range(6):
        y = a*tmpl + s*rng.standard_normal(nS)
        out_t = (y > theta).astype(float); c = np.corrcoef(out_t, tmpl)[0, 1] if out_t.std > 0 else 0.0
        zt.append(c*math.sqrt(nS)); zl.append(np.corrcoef(y, tmpl)[0, 1]*math.sqrt(nS))
    z_thr.append(np.mean(zt)); z_lin.append(np.mean(zl))
R["stochastic_resonance"] = dict(refs=["Benzi, Sutera & Vulpiani, J. Phys. A 14, L453 (1981)", "Gammaitoni, Hanggi, Jung & Marchesoni, Rev. Mod. Phys. 70, 223 (1998)", "Douglass, Wilkens, Pantazelou & Moss, Nature 365, 337 (1993) (crayfish mechanoreceptors)"],
    threshold_detector_best_noise_sd=float(sig_grid[int(np.argmax(z_thr))]), threshold_detector_peak_z=float(max(z_thr)), linear_detector_z_at_that_noise=float(z_lin[int(np.argmax(z_thr))]), linear_detector_z_lowest_noise=float(z_lin[0]),
    verdict="Added noise helps a THRESHOLD detector (peak at an optimal noise level), but a linear matched filter on the same data is always better with less noise. Our finder is linear, so stochastic resonance does not improve it; it would matter only for an intrinsically threshold sensor (a MOS gas sensor trip, a Faraday onset, a walker transition).")
# (4) fixed anti-wave vs random noise
nz = rng.standard_normal(100000); best_const = nz.mean; per_tmpl = nz.reshape(-1, 100).mean(0)
R["fixed_antiwave"] = dict(var_before=float(nz.var), var_after_best_constant=float((nz-best_const).var), var_after_best_periodic_template_period100=float((nz.reshape(-1, 100)-per_tmpl).var),
    lean="fixed_antiwave_cannot_cancel in PUBLIC-SONG/lean/SongProofs/Stats.lean proves sum (n_i - s)^2 >= sum (n_i - mean)^2 for any fixed s.",
    verdict="A fixed anti-wave removes only the predictable part; random thermal noise is unpredictable, so the residual variance stays (a periodic template removes ~1/(cycles) of it by overfitting). Only feedback (measure-then-act) or squeezing changes the noise.")
# (4b) feedback cold damping of the 6 um droplet with phone latency
def fb_var(g, delay_frames, n=int(300*fs)):
    a = math.exp(-dt/tau); s = math.sqrt(KB*T/Kt*(1-a**2)); x = np.zeros(n); meas = np.zeros(n)
    for i in range(1, n):
        Ffb = -g*Kt*meas[i-1-delay_frames] if i-1-delay_frames >= 0 else 0.0
        x[i] = a*x[i-1] + s*rng.standard_normal + (1-a)*Ffb/Kt
        meas[i] = x[i] + sig_meas*rng.standard_normal
        if abs(x[i]) > 1e-3: return float("inf")
    return float(x[int(20*fs):].var/(KB*T/Kt))
fbrows = []
for dly in (2, 4):  # 33 ms and 67 ms at 60 fps
    for g in (0.5, 1, 2, 4, 8, 16, 32):
        fbrows.append(dict(delay_ms=1000*dly/fs, gain_rel_K=g, Teff_over_T=fb_var(g, dly)))
bestfb = min([r for r in fbrows if np.isfinite(r["Teff_over_T"])], key=lambda r: r["Teff_over_T"])
R["feedback_cooling"] = dict(rows=fbrows, best=bestfb, refs=["Li, Kheifets & Raizen, Nat. Phys. 7, 527 (2011) (feedback cooling of a trapped microsphere)"],
    note="For the overdamped 6 um droplet, cold damping is effectively added stiffness: variance (effective temperature of the coordinate) drops until delay instability and measurement noise fed back (imprecision heating) set a floor. For a 1 mm droplet (underdamped, ~28 Hz trap) a 30-60 ms phone latency exceeds a quarter period, so cold damping fails.",
    squeezing_lab_tier="Squeezed light lowered quantum noise below the shot-noise limit in LIGO (LIGO Scientific Collaboration, Nat. Photon. 7, 613 (2013); Tse et al., PRL 123, 231107 (2019)). Describe-only lab tier: the tabletop rig is limited by camera and room noise long before any quantum limit.")
fig, axs = plt.subplots(1, 3, figsize=(15, 4.2))
axs[0].loglog(f[1:], Pxx[1:], lw=.8, label="simulated PSD"); axs[0].loglog(f[1:], lor(f[1:], *pp), label="Lorentzian fit fc=%.3f Hz" % fc); axs[0].set_xlabel("Hz"); axs[0].legend(fontsize=8); axs[0].set_title("THERMAL-FLOOR: droplet PSD (FDT readout)")
axs[1].hist(tr, 15, alpha=.7, label="standard (T_eff/T=1)"); axs[1].hist(tr_hot, 15, alpha=.7, label="injected +20%"); axs[1].hist(tr_song, 15, alpha=.5, label="unmodeled song drive"); axs[1].legend(fontsize=8); axs[1].set_title("KICK-VS-HISS: T_eff/T per 10 min run")
axs[2].semilogx(sig_grid, z_thr, label="threshold detector"); axs[2].semilogx(sig_grid, z_lin, label="linear matched filter"); axs[2].set_xlabel("added noise sd / threshold"); axs[2].set_ylabel("detection z"); axs[2].legend(fontsize=8); axs[2].set_title("stochastic resonance (honest)")
png(fig, "THERMAL-FLOOR-KICK-VS-HISS-.png")
wnew(VB/"VB-D-THERMAL-FDT-RESULTS-.json", json.dumps(R, indent=1, default=float))
print(json.dumps({k: R[k] for k in ("lorentzian_fit_10min",)}, default=float)); print({k: R["kick_vs_hiss"][k] for k in ("Teff_over_T_mean", "sd_per_10min_run", "sd_10_runs", "injected_20pct_excess_recovered", "unmodeled_song_drive_3fN")})
print({k: v for k, v in R["stochastic_resonance"].items if k not in ("refs", "verdict")}); print(R["fixed_antiwave"]["var_after_best_constant"], R["feedback_cooling"]["best"])
