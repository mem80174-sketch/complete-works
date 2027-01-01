"""VIRTUAL-BENCH part A: digital twin noise model, HYPOTHETICAL terms, fingerprints, injection-recovery MDE, sensitivity PNGs. Sensitivity/signature study, not proof."""
import json, math, os, sys
from pathlib import Path
import numpy as np
from scipy import stats
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from ch_detector_phys_a_t4460u import *
G_N = 6.674e-11
VB = Path("PUBLIC-SONG/virtual-bench"); SEED = 44600
B1 = json.load(open("PUBLIC-SONG/detector/DETECTOR-B1-RESULTS-.json")); B2 = json.load(open("PUBLIC-SONG/detector/DETECTOR-B2-NODE-TRAP-RESULTS-.json"))
def wnew(p, b):
    fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, b.encode if isinstance(b, str) else b); os.close(fd)
def png(fig, name): fig.savefig(VB/name, dpi=125, bbox_inches="tight"); plt.close(fig); os.chmod(VB/name, 0o600)
ZA = stats.norm.isf(0.0125/2)  # two-sided, alpha 0.05 split over 4 channels (Bonferroni)
ZB = stats.norm.isf(0.2)
NRUN = 10  # runs per arm (BOM-limited evening sessions)
# ---- baseline digital twin (standard physics) noise per channel; ASSUMED values are labeled ----
m1 = OIL["rho"]*math.pi*(1e-3)**3/6; K1 = B2["droplet_trap"]["0.001_m"]["at_40kHz_2p5kPa"]["K_N_per_m"]
gam1 = 6*math.pi*1.81e-5*0.5e-3
NOISE = dict(
  lever=dict(slope_lockin_10s_rad=B1["optical_lever"]["min_slope_lockin_10s_240fps_rad"], baseline_slope_rad=1e-3, repeat_frac=0.01,
             src="B1 optical-lever model (0.1 px centroid, 2 m screen); baseline subthreshold slope 1e-3 rad ASSUMED operating point; 1% run-to-run repeatability ASSUMED"),
  faraday=dict(threshold_g=4.0, repeat_frac=0.01, src="threshold ~4 g (Harris et al. 2013 class); 1% repeatability ASSUMED (literature walker rigs report ~0.1-1% control)"),
  piv=dict(avg_res_m_s=B1["smoke_streaming"]["PIV_resolution"]["averaged_2400_pairs_m_s"], baseline_m_s=B1["smoke_streaming"]["tray_3.0g"]["rim_streaming_m_s"], repeat_frac=0.03,
           src="B1 PIV model (2400 pairs averaged); baseline rim streaming from B1; 3% repeatability ASSUMED (incense plume drift)"),
  droplet=dict(K_N_per_m=K1, mass_kg=m1, brownian_rms_m=math.sqrt(KB*T/K1), air_jitter_rms_m=2e-6, centroid_m=1e-5/3, fps=240, repeat_frac=0.02, spin_res_rev_s=0.02,
               src="1 mm silicone-oil droplet in a 40 kHz node (B2, 2.5 kPa ASSUMED); 2 um air-current jitter ASSUMED; centroid ~3 um ASSUMED; spin resolution 0.02 rev/s per 60 s run ASSUMED"))
def mde(sig1):  # minimum detectable effect for a per-arm-mean estimator with per-run sd sig1 (two arms, NRUN each)
    return (ZA+ZB)*sig1*math.sqrt(2/NRUN)
def lockin_amp_noise(rms, fs, Tsec): return rms*math.sqrt(2/(fs*Tsec))
d = NOISE["droplet"]; xpos_rms = math.sqrt(d["brownian_rms_m"]**2+d["air_jitter_rms_m"]**2+d["centroid_m"]**2)
# ---- HYPOTHETICAL terms; each: eps -> expected signal in each channel, sd per run in that channel ----
w72 = 2*math.pi*72; w0 = math.sqrt(K1/m1)
resp72 = 1/abs(K1 - m1*w72**2 + 1j*gam1*w72)
TERMS = {}
TERMS["T1_note_locked_force"] = dict(label="HYPOTHETICAL extra force on droplets locked to the song's notes: F = eps * m g * sin(2 pi f_note t)",
  channels=dict(
    droplet=dict(signal_per_eps=m1*G*resp72, sd=lockin_amp_noise(xpos_rms, d["fps"], 60), unit="m displacement at 72 Hz (lock-in, 60 s)"),
    lever=dict(signal_per_eps=NOISE["lever"]["baseline_slope_rad"]/4.0, sd=NOISE["lever"]["slope_lockin_10s_rad"]/math.sqrt(6), unit="rad slope (acts like an extra eps*g shake on the oil; scaled from 1e-3 rad at the ~4 g operating point)"),
    piv=dict(signal_per_eps=G*1e-6, sd=NOISE["piv"]["avg_res_m_s"], unit="m/s oscillating smoke drift (eps*g*tau_p, tau_p~1 us); not resolvable"),
    faraday=dict(signal_per_eps=1.0*0, sd=NOISE["faraday"]["repeat_frac"]*4.0, unit="g threshold shift: none unless a note equals the drive frequency")),
  limits="unknown (no published search for note-locked forces); any eps*g force on all matter would also be an equivalence-principle-class effect: Eot-Wash torsion balances bound composition-dependent accelerations to ~1e-13 g (Schlamminger et al., PRL 100, 041101, 2008), but only for static or daily-modulated forces, not 72 Hz.")
TERMS["T2_non_reciprocal"] = dict(label="HYPOTHETICAL forward-vs-inverse asymmetry: response(forward) - response(inverse) = eps * response",
  channels={c: dict(signal_per_eps=1.0, sd=NOISE[c]["repeat_frac"], unit="fractional response difference") for c in ("lever", "faraday", "piv", "droplet")},
  limits="Linear acoustics is reciprocal; the twin predicts ~0 asymmetry for rms metrics because the TRM inverse has the same power spectrum. Nonlinear streaming and Faraday hysteresis can give standard-physics asymmetry, so eps is measured as excess over the twin. No dedicated published limit in this setting: unknown.")
TERMS["T3_still_point_damping"] = dict(label="HYPOTHETICAL extra damping (eps>0) or anti-damping (eps<0) only at the still point: gamma -> gamma(1+eps)",
  channels=dict(
    faraday=dict(signal_per_eps=1.0, sd=NOISE["faraday"]["repeat_frac"], unit="fractional threshold shift (threshold ~ proportional to damping)"),
    lever=dict(signal_per_eps=1.0, sd=NOISE["lever"]["repeat_frac"], unit="fractional sub-threshold amplitude change (amplitude ~ 1/damping)"),
    droplet=dict(signal_per_eps=1.0, sd=0.03, unit="fractional trap linewidth change (3% per-run linewidth fit ASSUMED)"),
    piv=dict(signal_per_eps=0.0, sd=NOISE["piv"]["repeat_frac"], unit="none at leading order (outer streaming is viscosity-independent)")),
  limits="unknown (no published search). Standard viscometry of PDMS agrees with tabulated viscosity to ~1%, which indirectly bounds a location-independent change, not a still-point-only one.")
eps_spin_unit = 2*math.pi/(6*(4e-7*math.pi)*1.81e-5)  # Omega = eps * B^2/(6 mu0 eta) ; eps per (rev/s per T^2)
B_coil = 5e-3
TERMS["T4_B_acoustic_coupling"] = dict(label="HYPOTHETICAL coupling of the rotating B-field to the acoustic node beyond ferrofluid torque: extra torque eps * B^2 V / mu0 on a plain (non-magnetic) oil droplet",
  channels=dict(
    droplet=dict(signal_per_eps=B_coil**2/(6*(4e-7*math.pi)*1.81e-5)/(2*math.pi), sd=d["spin_res_rev_s"], unit="rev/s spin, sign flips with field rotation (B = 5 mT coil set)"),
    lever=dict(signal_per_eps=0.0, sd=1.0, unit="none"), faraday=dict(signal_per_eps=0.0, sd=1.0, unit="none"), piv=dict(signal_per_eps=0.0, sd=1.0, unit="none (0.3 um smoke spin unresolvable)")),
  limits="unknown as a specific term. Plausibility check: the effect is equivalent to an anomalous imaginary magnetic susceptibility of PDMS; liquid susceptibilities are measured to ~1e-8 SI or better by Gouy/SQUID methods, so values far above that would already look anomalous (not a published bound on this parameterization). Systematic: acoustic streaming torques spin levitated drops at rad/s level; forward/reverse field rotation separates them.")
TERMS["T6_timing_locked_streaming"] = dict(label="HYPOTHETICAL (BREAKTHROUGH-SHORTLIST-motivated): extra streaming at the still point locked to the song's timing, u_extra = eps * u_standard, present for the song but not for the timing-scrambled control",
  channels=dict(
    piv=dict(signal_per_eps=1.0, sd=NOISE["piv"]["repeat_frac"], unit="fractional streaming change, song minus scrambled"),
    droplet=dict(signal_per_eps=0.5, sd=NOISE["droplet"]["repeat_frac"], unit="fractional mean-drift change (half coupling ASSUMED)"),
    lever=dict(signal_per_eps=0.0, sd=1.0, unit="none"), faraday=dict(signal_per_eps=0.0, sd=1.0, unit="none")),
  limits="unknown. Standard physics predicts streaming depends on the time-averaged intensity, so song vs scrambled (same spectrum) differ only through transients; the twin's predicted difference is the baseline.")
# ---- Monte Carlo injection-recovery (per term, per channel) ----
rng = np.random.default_rng(SEED); out = {}
def power_curve(sig_per_eps, sd, eps_grid, nmc=400):
    p = []
    for e in eps_grid:
        a = rng.normal(e*sig_per_eps, sd, (nmc, NRUN)).mean(1); b = rng.normal(0, sd, (nmc, NRUN)).mean(1)
        z = (a-b)/(sd*math.sqrt(2/NRUN)); p.append(float((np.abs(z) > ZA).mean))
    return p
def recovery(sig_per_eps, sd, e_true, nmc=400):
    a = rng.normal(e_true*sig_per_eps, sd, (nmc, NRUN)).mean(1) - rng.normal(0, sd, (nmc, NRUN)).mean(1)
    est = a/sig_per_eps; return float(est.mean), float(est.std)
for name, TT in TERMS.items:
    res = {}; fig, ax = plt.subplots(figsize=(6.5, 4.2))
    for ch, c in TT["channels"].items:
        if c["signal_per_eps"] <= 0:
            res[ch] = dict(fingerprint="none", unit=c["unit"], mde_eps=None); continue
        e_mde = mde(c["sd"])/c["signal_per_eps"]
        grid = e_mde*np.geomspace(0.05, 20, 25); pc = power_curve(c["signal_per_eps"], c["sd"], grid)
        rm, rs = recovery(c["signal_per_eps"], c["sd"], 3*e_mde)
        res[ch] = dict(fingerprint=c["unit"], signal_per_unit_eps=c["signal_per_eps"], sd_per_run=c["sd"], mde_eps_80pct_power=e_mde,
                       injection_3xMDE_recovered_mean=rm, injection_3xMDE_recovered_sd=rs, injected=3*e_mde)
        ax.semilogx(grid, pc, label="%s (MDE %.2g)" % (ch, e_mde))
    ax.axhline(0.8, ls="--", c="k", lw=.8); ax.set_xlabel("coupling dial eps (HYPOTHETICAL)"); ax.set_ylabel("detection power, %d runs/arm" % NRUN)
    ax.set_title(name+"\nHYPOTHETICAL term - sensitivity only, not a claim", fontsize=9); ax.legend(fontsize=8)
    png(fig, "VB-SENSITIVITY-%s-.png" % name)
    best = min([v["mde_eps_80pct_power"] for v in res.values if v.get("mde_eps_80pct_power")], default=None)
    out[name] = dict(label=TT["label"], channels=res, best_mde_eps=best, existing_limits=TT["limits"])
# ---- T5 Yukawa fifth force: droplet in 40 kHz node, tungsten attractor sphere modulated in distance ----
def sphere_form(R, lam):
    x = R/lam
    return 3*(np.cosh(x)*x - np.sinh(x))/x**3 if x < 300 else 3*np.exp(x)/(2*x**2)  # large-x asymptote
Ra, rho_W = 0.01, 19300.0; Ma = rho_W*4/3*math.pi*Ra**3; gap = 2e-3; r = Ra+gap+0.5e-3
lams = np.geomspace(1e-5, 10, 120)
Tint = 3600.0
Fth = math.sqrt(4*KB*T*gam1/Tint)                      # thermal force noise floor, 1 h
Fair = 3e-11/math.sqrt(Tint)*math.sqrt(1)              # ASSUMED air-current force noise 3e-11 N/rtHz
Fn = math.sqrt(Fth**2+Fair**2)
Fnewt = G_N*Ma*m1/r**2
amin = []
for lam in lams:
    x1, x2 = Ra/lam, 0.5e-3/lam
    if x1 < 300:
        fy = Fnewt*(1+r/lam)*np.exp(-r/lam)*sphere_form(Ra, lam)*sphere_form(0.5e-3, lam)
    else:  # both form factors in asymptotic form, combined exponent (r - Ra - Rd) = gap
        f2 = sphere_form(0.5e-3, lam) if x2 < 300 else None
        lg = math.log(Fnewt*(1+r/lam)) - (r-Ra)/lam + math.log(3/(2*x1**2))
        lg += math.log(f2) if f2 is not None else (x2 + math.log(3/(2*x2**2)))
        fy = math.exp(lg) if lg > -700 else 0.0
    amin.append((ZA+ZB)*Fn/fy if fy > 0 else np.inf)
amin = np.array(amin, dtype=float)
lit = [(38.6e-6, 1.0, "Lee et al. PRL 124, 101101 (2020): |alpha|=1 excluded for lambda>38.6 um"),
       (1.5e-3, 7.9e-3, "Kapner/Hoyle Eot-Wash combined, hep-ph/0405262 Table XIII: |alpha|<7.9e-3 at 1.5 mm"),
       (2.5e-3, 1.0e-2, "same table: |alpha|<1.0e-2 at 2.5 mm"),
       (1e-2, 1e-3, "Irvine 2-5 cm null experiment, ~1e-3 near 1 cm (reviewed in Long, Chan & Price hep-ph/9805217; Murata & Tanaka CQG 32, 033001 (2015))"),
       (1.0, 5e-4, "Maryland superconducting gravity gradiometer ~5e-4 at 1 m (Murata & Tanaka review)")]
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.loglog(lams, amin, label="this rig, 1 h, MDE |alpha| (HYPOTHETICAL search)")
ax.loglog([l[0] for l in lit], [l[1] for l in lit], "ks--", label="existing lab limits (excluded above)")
ax.fill_between([l[0] for l in lit], [l[1] for l in lit], 1e40, color="grey", alpha=.25)
ax.set_xlabel("range lambda (m)"); ax.set_ylabel("|alpha| (Yukawa strength vs gravity)"); ax.set_ylim(1e-4, 1e30); ax.legend(fontsize=8)
ax.set_title("T5 Yukawa fifth force: rig sensitivity vs existing limits\nHYPOTHETICAL term - entire rig range is already excluded", fontsize=9)
png(fig, "VB-SENSITIVITY-T5_yukawa-.png")
i1 = np.argmin(np.abs(lams-1e-2)); i2 = np.argmin(np.abs(lams-1e-3))
out["T5_yukawa"] = dict(label="HYPOTHETICAL Yukawa-style extra force V = -G m1 m2/r (1 + alpha exp(-r/lambda)) (standard fifth-force parameterization)",
    setup="tungsten sphere R=1 cm (%.3f kg), 2 mm gap to a 1 mm oil droplet held in the 40 kHz node, attractor position modulated, 1 h integration" % Ma,
    newtonian_force_N=Fnewt, displacement_newtonian_m=Fnewt/K1, thermal_force_noise_N_1h=Fth, air_force_noise_N_1h_ASSUMED=Fair,
    mde_alpha_at_1cm=float(amin[i1]), mde_alpha_at_1mm=float(amin[i2]), min_mde_alpha=float(np.nanmin(amin)),
    existing_limits=[l[2] for l in lit],
    verdict="Excluded: the rig's best reach is |alpha| ~ %.1e, many orders of magnitude above existing torsion-balance limits (|alpha| < 1e-2 to 1e-3 at mm-cm). The droplet trap is too soft-noisy and the test mass too small. Keep the term only as a teaching example of how a fifth-force search is parameterized." % float(np.nanmin(amin)))
out["noise_model"] = NOISE; out["runs_per_arm"] = NRUN; out["alpha_two_sided_per_channel"] = 0.0125; out["power"] = 0.8; out["seed"] = SEED
out["principle"] = "The simulation cannot prove any of these terms exist. It shows where the real bench should look and how small an effect it could catch."
out["credit"] = "the project, with the AI assistant review (Project-tooling Bot)"
wnew(VB/"VB-A-TERMS-RESULTS-.json", json.dumps(out, indent=1, default=float))
for k, v in out.items:
    if isinstance(v, dict) and "channels" in v: print(k, {c: (None if x.get("mde_eps_80pct_power") is None else "%.3g" % x["mde_eps_80pct_power"]) for c, x in v["channels"].items})
print(json.dumps({k: out["T5_yukawa"][k] for k in ("newtonian_force_N", "displacement_newtonian_m", "thermal_force_noise_N_1h", "mde_alpha_at_1cm", "mde_alpha_at_1mm", "min_mde_alpha")}, indent=1))
