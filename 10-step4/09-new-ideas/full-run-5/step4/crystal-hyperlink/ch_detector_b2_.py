"""Detector B2: NODE-TRAP (ion/electron vs droplet, 72 Hz vs 40 kHz, kHz sweep 38-42, Millikan-in-node, Paul trap), ferrofluid spin, double helix vortex; stems."""
import json, math, os, sys, wave, subprocess
from pathlib import Path
import numpy as np
from scipy import special
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from ch_detector_phys_a_t4460u import *
DD = Path("PUBLIC-SONG/detector"); PUB = Path("PUBLIC-SONG"); SR = 44100
def wnew(p, b):
    if Path(p).exists: return
    fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600); os.write(fd, b if isinstance(b, bytes) else b.encode); os.close(fd)
def png(fig, name):
    p = DD/name; tmp = str(p)+".tmp.png"; fig.savefig(tmp, dpi=130, bbox_inches="tight"); plt.close(fig)
    if not p.exists: wnew(p, Path(tmp).read_bytes)
    os.remove(tmp)
def wav(path, L, R, seed):
    rng = np.random.default_rng(seed)
    def q(x): return np.clip(np.round(np.clip(x, -1, 1)*32767 + rng.uniform(-.5, .5, len(x)) + rng.uniform(-.5, .5, len(x))), -32767, 32767).astype(np.int16)
    tmp = str(path)+".tmp.wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.stack([q(L), q(R)], 1).tobytes)
    wnew(path, Path(tmp).read_bytes); os.remove(tmp)
    mp3 = str(path)[:-4]+".mp3"
    if not Path(mp3).exists:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(path), "-q:a", "2", "-f", "mp3", mp3+".tmp.mp3"], check=True)
        wnew(mp3, Path(mp3+".tmp.mp3").read_bytes); os.remove(mp3+".tmp.mp3")
R = {"credit": "the project, with the AI assistant review (Project-tooling Bot)", "privacy": "the numbers: 41, 18, 7, 9, 13. No date and no origin is recorded."}
P_LEV = 2500.0  # ASSUMED node-region pressure amplitude for a TinyLev-class levitator (order of kPa; Marzo, Barnes & Drinkwater, Rev. Sci. Instrum. 88, 085105, 2017)
# (1) ion / electron vs droplet
ion = gorkov_K(2e-10, P_LEV, 40e3, rho_p=2000, c_p=3000)
R["ion_electron"] = dict(ion_radius_m=1e-10, trap_depth_over_kT=ion["kT_ratio"], mean_free_path_air_m=6.8e-8,
    reading="An ion is molecule-sized: its acoustic trap depth is ~1e-8 kT or less, and it collides with gas molecules ~1e9-1e10 times per second, so it simply moves with the air. The continuum radiation-force picture does not even apply. A free electron in air attaches to O2 within ~10-100 ns and is then an ion. Neither can be acoustically trapped; charged particles are trapped with electric/magnetic fields (Paul/Penning traps).")
drop = {}
for d in (2e-6, 10e-6, 100e-6, 0.5e-3, 1e-3, 2e-3):
    g72 = gorkov_K(d, 1.0, 72.0); g40 = gorkov_K(d, P_LEV, 40e3)
    drop["%g_m" % d] = dict(at_72Hz_1Pa=dict(K_N_per_m=g72["K"], Fmax_over_weight=g72["Fmax"]/g72["weight"], depth_kT=g72["kT_ratio"]),
                            at_40kHz_2p5kPa=dict(K_N_per_m=g40["K"], Fmax_over_weight=g40["Fmax"]/g40["weight"], depth_kT=g40["kT_ratio"], ka=g40["ka"]))
R["droplet_trap"] = drop
R["levitation_threshold_P0_Pa_small_sphere_40kHz"] = math.sqrt(4*RHO_A*C_A**2*OIL["rho"]*G/(2.5*2*math.pi*40e3/C_A))
# (2) kHz sweep 38-42
fs = np.arange(38.0, 42.001, 0.25)*1e3
rows = []
for f in fs:
    resp = transducer_resp(f); P0 = P_LEV*resp; lam = C_A/f
    alpha = iso_alpha(f)
    rr = dict(f_kHz=f/1e3, transducer_amp_rel=resp, P0_Pa=P0, lambda_mm=lam*1e3, node_spacing_mm=lam/2*1e3,
              air_abs_dB_per_m=alpha, abs_over_6cm_dB=alpha*0.06, levitates_small_drop=bool(P0 > R["levitation_threshold_P0_Pa_small_sphere_40kHz"]))
    for d in (0.5e-3, 1e-3, 2e-3):
        g = gorkov_K(d, P0*10**(-alpha*0.03/20), f)
        rr["K_%gmm" % (d*1e3)] = g["K"]; rr["ka_%gmm" % (d*1e3)] = g["ka"]; rr["F_over_W_%gmm" % (d*1e3)] = g["Fmax"]/g["weight"]
    rows.append(rr)
R["khz_sweep"] = dict(transducer_model="ASSUMED-from-datasheet: 10-16 mm 40 kHz air transducers (MA40S4S-class / TCT40-16-class) are specified at a nominal 40.0 kHz (+/-1 kHz typical tolerance) with a narrow resonance; modeled as Q=20 (about 2 kHz -3 dB bandwidth). Measure your own units' resonance.",
                      P_node_assumed_Pa=P_LEV, rows=rows)
r40 = [r for r in rows if abs(r["f_kHz"]-40) < 1e-9][0]; r41 = [r for r in rows if abs(r["f_kHz"]-41) < 1e-9][0]
R["khz_sweep"]["compare_40_vs_41"] = dict(K1mm_ratio_41_over_40=r41["K_1mm"]/r40["K_1mm"], P0_41=r41["P0_Pa"], P0_40=r40["P0_Pa"],
    verdict="41 kHz (one of the the numbers) is WORSE than 40 kHz for transducers that resonate at 40.0 kHz: the drive response falls to ~%.0f%% amplitude, so stiffness falls to ~%.0f%% despite the 5%% larger k^2, and the node pressure drops toward the levitation threshold (%.0f Pa vs threshold %.0f Pa). If your transducer batch actually resonates near 41 kHz, 41 would be better for that batch: tune to the measured resonance, not to a number." % (100*r41["transducer_amp_rel"], 100*r41["K_1mm"]/r40["K_1mm"], r41["P0_Pa"], R["levitation_threshold_P0_Pa_small_sphere_40kHz"]),
    gorkov_validity="Gor'kov needs ka << 1. At 40 kHz: 0.5 mm droplet ka=%.2f (ok), 1 mm ka=%.2f (marginal), 2 mm ka=%.2f (beyond small-particle limit; numbers are indicative only). Droplet diameter vs lambda/2 = %.2f mm." % (r40["ka_0.5mm"], r40["ka_1mm"], r40["ka_2mm"], r40["node_spacing_mm"]))
fig, axs = plt.subplots(1, 3, figsize=(15, 4))
axs[0].plot(fs/1e3, [r["transducer_amp_rel"] for r in rows], "o-"); axs[0].set_title("transducer response (ASSUMED Q=20 at 40.0 kHz)")
for d in ("0.5", "1", "2"): axs[1].semilogy(fs/1e3, [r["K_%smm" % d] for r in rows], "o-", label=d+" mm")
axs[1].legend; axs[1].set_title("node trap stiffness K (N/m)")
axs[2].plot(fs/1e3, [r["P0_Pa"] for r in rows], "o-"); axs[2].axhline(R["levitation_threshold_P0_Pa_small_sphere_40kHz"], ls="--", c="k", label="levitation threshold"); axs[2].legend; axs[2].set_title("node pressure (Pa)")
for a in axs: a.axvline(41, c="r", alpha=.3); a.set_xlabel("kHz")
png(fig, "NODE-TRAP-KHZ-SWEEP.png")
# (3) Millikan in the node
mk = []
for d in (2e-6, 5e-6, 10e-6, 20e-6):
    g = gorkov_K(d, P_LEV, 40e3)
    for E in (2e4, 5e4):
        mk.append(dict(d_um=d*1e6, E_V_per_m=E, dz_per_e_um=E_CH*E/g["K"]*1e6, brownian_rms_um=math.sqrt(KB*T/g["K"])*1e6, gravity_sag_um=g["weight"]/g["K"]*1e6))
R["millikan_in_node"] = dict(rows=mk, note="Delta z per electron = eE/K. 2e4 V/m = 200 V across 10 mm (current-limited supply). Single-e steps are resolvable when dz_per_e exceeds a few times the Brownian rms after averaging; smaller droplets give bigger steps. Gravity sag must stay well inside lambda/4 (2.1 mm).")
# (4) Paul trap cousin (optional; HV safety in NODE-TRAP.md)
pt = []
for f in (55.0, 60.0, 72.0):
    for Qe in (1e4, 1e5, 1e6):
        m = 1000*math.pi*(20e-6)**3/6; V0 = 1500.0; r0 = 5e-3; Om = 2*math.pi*f
        qM = 4*Qe*E_CH*V0/(m*r0**2*Om**2)
        pt.append(dict(drive_Hz=f, charge_e=Qe, q_mathieu=qM, stable=bool(qM < 0.908)))
R["paul_trap"] = dict(particle="20 um dust, density 1000 kg/m3 (ASSUMED); charge range ASSUMED", V0_V=1500, r0_m=0.005, rows=pt,
                      note="Ideal-quadrupole Mathieu criterion q<0.908 (ring trap approximately). Drive frequency can be set to a song note (55 Hz Fibonacci, 60 Hz mains, 72 Hz the numbers).")
# (5) ferrofluid droplet spin in a rotating field (torque balance in air)
ff = dict(chi0=1.5, eta_carrier=6e-3, d_h=20e-9, source="ASSUMED: oil-based ferrofluid datasheet class (initial susceptibility ~1.5, carrier viscosity ~6 mPa s) and a 20 nm hydrodynamic particle size (typical literature value)")
Vh = math.pi*ff["d_h"]**3/6; tauB = 3*ff["eta_carrier"]*Vh/(KB*T)
spin = []
for fB in (10, 50, 200):
    w = 2*math.pi*fB; chi2 = ff["chi0"]*w*tauB/(1+(w*tauB)**2)
    for Bmt in (0.5, 1, 2, 5):
        H = Bmt*1e-3/(4e-7*math.pi)
        Om = (4e-7*math.pi)*chi2*H**2/(6*1.81e-5)
        spin.append(dict(field_Hz=fB, B_mT_SWEEP=Bmt, chi_imag=chi2, spin_rad_s_air_drag_limit=Om, spin_rev_s=Om/2/math.pi, capped_by_field_rotation=bool(Om > w)))
R["ferrofluid_spin"] = dict(props=ff, brownian_relaxation_s=tauB, rows=spin,
    model="Body torque mu0*chi''*H^2*V (rotating field, Brownian relaxation) vs air rotational drag 8*pi*eta_air*r^3*Omega gives Omega = mu0*chi''*H^2/(6 eta_air), size-independent. Spin cannot exceed the field rotation rate (synchronous limit); acoustic-trap torques and droplet deformation will lower it. Tesla values are a SWEEP, not a claimed magnet value.",
    plain_oil_and_smoke=dict(lorentz_force_N_100e_1mm_s_10mT=100*E_CH*1e-3*1e-2, weight_1mm_droplet_N=OIL["rho"]*math.pi*(1e-3)**3/6*G,
        diamagnetic_B_dBdz_T2_per_m=4e-7*math.pi*OIL["rho"]*G/7.5e-6,
        note="Plain silicone oil chi ~ -7.5e-6 (ASSUMED, water-like). Diamagnetic levitation needs B dB/dz ~ 1.6e3 T^2/m, i.e. ~10-16 T fields (Berry & Geim, Eur. J. Phys. 18, 307, 1997). The field effect on plain oil and smoke is negligible."))
R["penning_tier"] = "Lab-level only, no build: single electrons/ions held by ~1 T plus an electrostatic quadrupole in vacuum (Dehmelt; Nobel Prize 1989 with Paul). Electron cyclotron frequency is 28 GHz per tesla. Rotating-wall compression of non-neutral plasmas (Huang, Anderegg, Hollmann, Driscoll & O'Neil, PRL 78, 875, 1997) is the physics cousin of the forward/reverse rotating-field idea."
# (6) DOUBLE-HELIX vortex vs plain node (same P0)
k = 2*math.pi*40e3/C_A; th = math.radians(30); kr = k*math.sin(th)
xg = np.linspace(-4e-3, 4e-3, 401); X, Y = np.meshgrid(xg, xg); rr_ = np.hypot(X, Y); ph = np.arctan2(Y, X)
def field(l, sign):
    return P_LEV*special.jv(l, kr*rr_)*np.exp(1j*sign*l*ph)
pv = field(1, 1); pdh = field(1, 1) + field(1, -1)
def gorkov_map(p):
    dpx = np.gradient(p, xg, axis=1); dpy = np.gradient(p, xg, axis=0)
    w = 2*math.pi*40e3; vx = dpx/(1j*w*RHO_A); vy = dpy/(1j*w*RHO_A)
    V = math.pi*(0.5e-3)**3/6
    return V*(np.abs(p)**2/2/(2*RHO_A*C_A**2) - 0.75*RHO_A*(np.abs(vx)**2+np.abs(vy)**2)/2)
Uv = gorkov_map(pv); Udh = gorkov_map(pdh); c = 200; h = xg[1]-xg[0]
Kv = (Uv[c, c+1]-2*Uv[c, c]+Uv[c, c-1])/h**2
Kdh_x = (Udh[c, c+1]-2*Udh[c, c]+Udh[c, c-1])/h**2; Kdh_y = (Udh[c+1, c]-2*Udh[c, c]+Udh[c-1, c])/h**2
Kplain = gorkov_K(0.5e-3, P_LEV, 40e3)["K"]
R["double_helix"] = dict(attribution="Chambord's double-helix staircase is commonly attributed to Leonardo da Vinci's influence (attribution, not proven).",
    refs="Marzo et al., Nat. Commun. 6, 8661 (2015) (twin trap, vortex, bottle); Baresch, Thomas & Marchiano, PRL 116, 024301 (2016) (single-beam tweezers)",
    cone_angle_deg=30, l=1, K_radial_single_vortex=float(Kv), K_x_counter_twisted=float(Kdh_x), K_y_counter_twisted=float(Kdh_y), K_axial_plain_node=Kplain,
    verdict="The +l/-l sum is an azimuthal standing pattern (cos(l phi)) with a nodal plane through the axis; it confines along one transverse direction only. A single vortex confines radially at its on-axis null. Both are weaker and more complex than the plain standing-wave node at the same pressure, so DOUBLE-HELIX stays an EXTENSION (song layer + optional), not a science-layer secondary.")
fig, axs = plt.subplots(1, 3, figsize=(15, 4.4))
for a, p, t in zip(axs, [np.abs(pv), np.abs(pdh), np.angle(pv)], ["|p| single vortex l=+1 (on-axis null)", "|p| counter-twisted +1/-1 (azimuthal standing)", "phase of l=+1 (helix)"]):
    im = a.imshow(p, extent=[xg[0]*1e3, xg[-1]*1e3, xg[0]*1e3, xg[-1]*1e3], origin="lower", cmap="twilight" if "phase" in t else "magma"); a.set_title(t, fontsize=9); a.set_xlabel("mm")
png(fig, "DOUBLE-HELIX-VORTEX-.png")
# node trap PNG: 72 Hz vs 40 kHz, force/weight vs size
ds = np.geomspace(1e-6, 2e-3, 60)
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.loglog(ds*1e3, [gorkov_K(d, 1.0, 72.0)["Fmax"]/gorkov_K(d, 1.0, 72.0)["weight"] for d in ds], label="72 Hz still point, 1 Pa")
ax.loglog(ds*1e3, [gorkov_K(d, P_LEV, 40e3)["Fmax"]/gorkov_K(d, P_LEV, 40e3)["weight"] for d in ds], label="40 kHz node, 2.5 kPa (ASSUMED)")
ax.axhline(1, ls="--", c="k"); ax.set_xlabel("oil droplet diameter (mm)"); ax.set_ylabel("max acoustic force / weight"); ax.legend; ax.set_title("Node trap: who can be held (force/weight > 1)")
png(fig, "NODE-TRAP-FORCE-VS-SIZE-.png")
# stems: ultrasonic still-point audible proxy (40 kHz and the-number 41 kHz pair divided by 2^8), double helix, smoke voice, oil voice + walker percussion
n = 60*SR; t = np.arange(n)/SR
def fade(a=1.0):
    e = np.ones(n); m = int(a*SR); e[:m] *= np.linspace(0, 1, m); e[-m:] *= np.linspace(1, 0, m); return e
f40, f41 = 40000/256, 41000/256
xl = np.linspace(-0.6, 0.6, n)
def pair(xp, f):
    ra = np.abs(xp+0.5)+0.05; rb = np.abs(xp-0.5)+0.05
    return np.sin(2*np.pi*f*(t-ra/C_A))/ra - np.sin(2*np.pi*f*(t-rb/C_A))/rb
half = n//2
L = np.concatenate([pair(xl-0.09, f40)[:half], pair(xl-0.09, f41)[half:]]); Rr = np.concatenate([pair(xl+0.09, f40)[:half], pair(xl+0.09, f41)[half:]])
e = fade; s = 10**(-3/20)/max(np.max(np.abs(L*e)), np.max(np.abs(Rr*e)))
wav(PUB/"PUBLIC-STEM-ULTRASONIC-STILL-POINT-PROXY-.wav", L*e*s, Rr*e*s, 7001)
# double helix stem: rising and falling Shepard strands, counter-rotating pans
def shep(sign):
    out = np.zeros(n)
    for kk in range(4):
        frac = (sign*t/15 + 0.25*kk) % 1.0; fi = 110*2**(frac*3); ph_ = 2*np.pi*np.cumsum(fi)/SR
        out += (0.5-0.5*np.cos(2*np.pi*frac))*np.sin(ph_)
    return out
up, dn = shep(1), shep(-1); rot = 2*np.pi*0.1*t
L = up*(0.5+0.5*np.cos(rot)) + dn*(0.5+0.5*np.cos(-rot+np.pi)); Rr = up*(0.5+0.5*np.sin(rot)) + dn*(0.5+0.5*np.sin(-rot+np.pi))
e = fade; s = 10**(-3/20)/max(np.max(np.abs(L*e)), np.max(np.abs(Rr*e)))
wav(PUB/"PUBLIC-STEM-DOUBLE-HELIX-.wav", L*e*s, Rr*e*s, 7002)
# smoke voice: Brownian (brown) noise shaped by streaming cells (slow spatial-to-time modulation) + oil voice (Faraday 40 Hz subharmonic heard at 80/160 Hz) + walker percussion taps
rng = np.random.default_rng(7003)
brown = np.cumsum(rng.standard_normal(n)); brown -= np.convolve(brown, np.ones(4410)/4410, "same"); brown /= np.std(brown)
stream = 0.5+0.5*np.sin(2*np.pi*t/8.0)**2
smoke = brown*stream*0.5
oil = 0.3*np.sin(2*np.pi*80*t)*(0.6+0.4*np.sin(2*np.pi*0.25*t)) + 0.15*np.sin(2*np.pi*160*t)
taps = np.zeros(n); tt_ = 0.5
while tt_ < 59.5:
    i0 = int(tt_*SR); m_ = min(2000, n-i0); taps[i0:i0+m_] += np.exp(-np.arange(m_)/250)*np.sin(2*np.pi*1800*np.arange(m_)/SR)*0.6
    tt_ += rng.exponential(1.1)
L = smoke*0.8 + oil + taps*0.7; Rr = smoke*0.8 + oil*0.8 + taps
e = fade; s = 10**(-3/20)/max(np.max(np.abs(L*e)), np.max(np.abs(Rr*e)))
wav(PUB/"PUBLIC-STEM-SMOKE-OIL-WALKER-.wav", L*e*s, Rr*e*s, 7004)
R["stems"] = ["PUBLIC-STEM-ULTRASONIC-STILL-POINT-PROXY- (40 kHz and the-number 41 kHz antiphase pairs divided by 256 into 156.25 and 160.16 Hz; first half 40, second half 41)",
              "PUBLIC-STEM-DOUBLE-HELIX- (rising and falling Shepard strands, counter-rotating pans)",
              "PUBLIC-STEM-SMOKE-OIL-WALKER- (SMOKE: Brownian noise shaped by an 8 s streaming-cell swell; OIL: Faraday 40 Hz subharmonic heard via 80/160 Hz; walker percussion taps, mean interval 1.1 s)"]
wnew(DD/"DETECTOR-B2-NODE-TRAP-RESULTS-.json", json.dumps(R, indent=1))
print(json.dumps({k: R[k] for k in ("levitation_threshold_P0_Pa_small_sphere_40kHz",)}, indent=1))
print(json.dumps(R["khz_sweep"]["compare_40_vs_41"], indent=1)); print(json.dumps(R["double_helix"], indent=1)); print(json.dumps(R["millikan_in_node"]["rows"][:4], indent=1)); print(json.dumps(R["ferrofluid_spin"]["rows"][:4], indent=1))
print(json.dumps(R["droplet_trap"]["1e-05_m"], indent=1), R["ion_electron"]["trap_depth_over_kT"])
