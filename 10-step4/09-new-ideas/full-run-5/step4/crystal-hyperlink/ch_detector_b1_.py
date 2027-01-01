"""Detector B1: oil (Faraday, optical lever, Franklin, thin film, Rosensweig), smoke (streaming, charge, campfire, schlieren, Kundt vs Chladni), gases, Millikan. PNGs + JSON."""
import json, math, os, sys
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from ch_detector_phys_a_t4460u import *
DD = Path("PUBLIC-SONG/detector")
def wnew(p, b):
    if Path(p).exists: return
    fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600); os.write(fd, b if isinstance(b, bytes) else b.encode); os.close(fd)
def png(fig, name):
    p = DD/name; tmp = str(p)+".tmp.png"; fig.savefig(tmp, dpi=130, bbox_inches="tight"); plt.close(fig)
    if not p.exists: wnew(p, Path(tmp).read_bytes)
    os.remove(tmp)
R = {"credit": "the project, with the AI assistant review (Project-tooling Bot)", "principle": "Known-physics predictions; a simulation cannot show new physics."}
# ---- oil: Faraday wavelength (subharmonic f/2 = 40 Hz for an 80 Hz drive) ----
kF = k_capgrav(40.0); lamF = 2*math.pi/kF
k80 = k_capgrav(80.0)
R["faraday"] = dict(drive_Hz=80, faraday_wave_Hz=40, lambda_F_mm_computed=lamF*1e3, lambda_F_mm_published=4.75,
                    threshold_g="about 4 g class for 20 cSt at 80 Hz (literature operating point, e.g. Harris et al. PRE 88 011001 2013; Bush, Annu. Rev. Fluid Mech. 47, 269, 2015). LABEL: literature-class, measure your own.",
                    walking_regime="just below the Faraday threshold (Couder et al. Nature 437, 208, 2005; Protiere, Boudaoud & Couder JFM 554, 85, 2006)",
                    edge_wave_lambda_mm_at_80Hz=2*math.pi/k80*1e3)
# ---- optical lever ----
Lscr = 2.0; fov = 0.40; px = 1920; cent = 0.1
dx = fov/px*cent; slope_min = dx/(2*Lscr)
N_lock = 240*10
R["optical_lever"] = dict(screen_distance_m=Lscr, phone_fov_m=fov, pixels=px, centroid_precision_px=cent,
                          spot_precision_m=dx, min_slope_single_frame_rad=slope_min,
                          min_slope_lockin_10s_240fps_rad=slope_min/math.sqrt(N_lock),
                          min_amplitude_at_faraday_wave_nm_single=slope_min/kF*1e9,
                          min_amplitude_at_faraday_wave_nm_lockin=slope_min/math.sqrt(N_lock)/kF*1e9,
                          caveat="Beam spot (~1 mm) averages over part of a 5 mm wavelength (reduces response by ~10-30%); centroid precision 0.1 px assumes a stable tripod and a sharp spot; phone rolling shutter and 240 fps limit the readable frequency to <120 Hz (aliasing above). Prediction for P item 1 is the linear scaling slope ∝ drive (exponent 1.0 ± 0.1) after calibration, not an absolute value.")
# ---- Franklin / Rayleigh ----
V_tsp = 5e-6; A_half_acre = 0.5*4046.86
R["franklin"] = dict(teaspoon_m3=V_tsp, half_acre_m2=A_half_acre, film_thickness_nm=V_tsp/A_half_acre*1e9,
                     rayleigh_1890="Rayleigh estimated an olive-oil film of about 1.6 nm (order of one molecule)",
                     marangoni="Monolayer films damp short capillary-gravity waves (Marangoni / Gibbs elasticity); field slicks show strong damping of cm-scale ripples (Alpers & Huehnerfuss, JGR 94, 6251, 1989). Damping ratio here is a SWEEP (2-5x energy), not a measured value.",
                     snr_effect="If surface-ripple noise dominates a hydrophone band, cutting ripple energy by D improves that band's noise power by up to D (SNR in dB up to 10 log10 D: 3-7 dB for D=2-5). If other noise dominates, the gain is smaller.")
# ---- thin film colours ----
lam = np.linspace(380, 750, 371)*1e-9; d = np.linspace(0, 1000, 501)*1e-9
n0, n1, n2 = 1.0, 1.40, 1.33
r01 = (n0-n1)/(n0+n1); r12 = (n1-n2)/(n1+n2)
Lg, Dg = np.meshgrid(lam, d)
dl = 4*np.pi*n1*Dg/Lg
Rf = np.abs((r01 + r12*np.exp(1j*dl))/(1 + r01*r12*np.exp(1j*dl)))**2
def cmf(l):
    l = l*1e9
    x = 1.056*np.exp(-0.5*((l-599.8)/37.9)**2) + 0.362*np.exp(-0.5*((l-442)/16)**2) - 0.065*np.exp(-0.5*((l-501.1)/20.4)**2)
    y = 0.821*np.exp(-0.5*((l-568.8)/46.9)**2) + 0.286*np.exp(-0.5*((l-530.9)/16.3)**2)
    z = 1.217*np.exp(-0.5*((l-437)/11.8)**2) + 0.681*np.exp(-0.5*((l-459)/26)**2)
    return x, y, z
xb, yb, zb = cmf(lam)
X = Rf@xb; Y = Rf@yb; Z = Rf@zb
M = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
rgb = np.clip((M@np.stack([X, Y, Z]))/max(Y.max, 1e-9)*1.6, 0, 1).T
fig, ax = plt.subplots(figsize=(8, 2.4)); ax.imshow(np.repeat(rgb[None], 40, 0), aspect="auto", extent=[0, 1000, 0, 1])
ax.set_yticks([]); ax.set_xlabel("oil film thickness on water (nm), n=1.40 on 1.33"); ax.set_title("Thin-film interference colours (computed; approximate CIE-to-sRGB)")
png(fig, "OILS-THIN-FILM-COLOURS-.png")
pk = lam[np.argmax(Rf[250])]*1e9
R["thin_film"] = dict(model="single film n=1.40 on water n=1.33 in air, normal incidence", peak_reflect_nm_at_500nm_film=float(pk),
                      octave_map="the peak wavelength maps onto the song's visible-light octave (380-750 nm onto one octave, red=220 Hz) as a voice")
# ---- Rosensweig (oil-based ferrofluid, ASSUMED datasheet-class properties) ----
ff = dict(rho=1210.0, sigma=0.0275, mu_r=1.9, source="ASSUMED: typical oil-based ferrofluid datasheet class (density ~1.2 g/cm3, surface tension ~28 mN/m, initial relative permeability ~1.9); replace with your fluid's datasheet.")
lam_c = 2*math.pi*math.sqrt(ff["sigma"]/(ff["rho"]*G))
Mc = math.sqrt((2/(4e-7*math.pi))*(1+1/ff["mu_r"])*math.sqrt(ff["rho"]*G*ff["sigma"]))
R["rosensweig"] = dict(fluid=ff, spike_wavelength_mm=lam_c*1e3, critical_magnetization_A_per_m=Mc,
                       ref="Cowley & Rosensweig, J. Fluid Mech. 30, 671 (1967)",
                       note="Applied tesla stays SWEPT. Spikes appear when the fluid's magnetization reaches M_c. Magnetic readout: spike count and spacing vs the MAG-HELIX field sweep.")
# ---- smoke: streaming scales ----
for g_level in (3.0, 3.8):
    U0 = g_level*G/(2*math.pi*80)
    a_rim = 1e-3
    us_rim = 0.75*U0**2/(2*math.pi*80*a_rim)
    R.setdefault("smoke_streaming", {})["tray_%.1fg" % g_level] = dict(tray_velocity_m_s=U0, rim_radius_m=a_rim,
        rim_streaming_m_s=us_rim)
for spl in (94, 110, 120):
    p = 20e-6*10**(spl/20); U = p/(RHO_A*C_A)
    R["smoke_streaming"]["rayleigh_free_air_%ddB" % spl] = dict(U0_m_s=U, rayleigh_outer_streaming_m_s=3*U**2/(16*C_A))
R["smoke_streaming"]["refs"] = "Rayleigh outer streaming u=3U0^2/(16c) (Rayleigh 1884; Lighthill 1978); steady streaming near an oscillating body ~ (3/4) U0^2/(omega a) (Schlichting 1932; Riley, Annu. Rev. Fluid Mech. 33, 43, 2001). Eckart bulk streaming in air at these levels is smaller still."
pivres = 0.1*(0.10/1920)*240
R["smoke_streaming"]["PIV_resolution"] = dict(single_pair_m_s=pivres, averaged_2400_pairs_m_s=pivres/math.sqrt(2400),
    tools="PIVlab (free, MATLAB-based; Thielicke & Stamhuis 2014) or OpenPIV (Python)")
dp = 0.3e-6; Cc = 1 + (2*0.068e-6/dp)*(1.257 + 0.4*math.exp(-1.1*dp/(2*0.068e-6)))
eta = 1.81e-5; Bm = Cc/(3*math.pi*eta*dp); Dbr = KB*T*Bm
R["smoke_particles"] = dict(diameter_m=dp, cunningham=Cc, mobility_m_per_Ns=Bm, brownian_D_m2_s=Dbr, brownian_rms_1s_m=math.sqrt(2*Dbr),
    charge="Boltzmann-equilibrium aerosols of ~0.3 um carry on average about 1-2 elementary charges (Hinds, Aerosol Technology, 2nd ed. 1999, ch. 15)",
    electrostatic_drift_1e_at_2kV_per_m=E_CH*2000*Bm, electrostatic_drift_2e_at_20kV_per_m=2*E_CH*20000*Bm,
    radiation_force_vs_brownian="Gor'kov trap depth for a 0.3 um particle at 120 dB, 1 kHz: %.2e kT (far below 1 kT, so not trapped; streaming carries it)." % (gorkov_K(dp, 20, 1000, rho_p=1500, c_p=2000)["kT_ratio"]),
    campfire="Smoke 'following' a person is dominated by the fire's convective draw and the low-pressure wake/blocked entrainment around a body (plume speeds ~0.1-1 m/s). Electrostatic drift of weakly charged smoke at kV/m fields is ~1e-5 to 1e-4 m/s, so electrostatics is secondary. Said honestly: charge is not the main cause.")
# Millikan quantization check (sim)
rng = np.random.default_rng(1913)
nq = rng.integers(1, 12, 400); meas = nq*E_CH*(1 + rng.normal(0, 0.04, 400))
grid = np.linspace(1.4e-19, 1.8e-19, 801)
score = [np.mean(np.cos(2*np.pi*meas/g)) for g in grid]
R["millikan"] = dict(ref="Millikan, Phys. Rev. 2, 109 (1913)", recovered_e_C=float(grid[int(np.argmax(score))]), true_e_C=E_CH, n_drops=400, noise="4% per-drop")
# schlieren
for lab, p, f, Lp in (("levitator_40kHz_2.5kPa", 2500, 40000, 0.05), ("song_94dB_1kHz", 1.0, 1000, 0.3)):
    dn = 2.7e-4*p/(GAM*P_ATM); k = 2*math.pi*f/C_A
    R.setdefault("schlieren", {})[lab] = dict(delta_n=dn, deflection_rad=k*dn*Lp, visible=bool(k*dn*Lp > 1e-5))
R["schlieren"]["note"] = "A typical lens schlieren resolves ~1e-5 rad (order). Ultrasonic levitator standing waves are visible; the audible song at normal level is not."
# gases
gas = dict(air=343.2, helium=1007.0, CO2=267.0, SF6=136.0, O2=326.0)
R["gases"] = {k: dict(c_m_s=v, pipe_pitch_ratio=v/343.2, cents=1200*math.log2(v/343.2)) for k, v in gas.items}
R["gases"]["note"] = "Sound speeds near 20 C (standard tables, rounded). A pipe or cavity resonance scales with c. SF6 is a pitch note only: a very potent greenhouse gas (100-yr GWP ~23,500 in IPCC AR5; ~24,300 in AR6). Not for release."
# PNGs: Faraday patterns vs Chladni; smoke Kundt vs Chladni
xg = np.linspace(-3, 3, 400); XX, YY = np.meshgrid(xg, xg)
def faraday(nw):
    th = np.arange(nw)*np.pi/nw; return sum(np.cos(2*np.pi*(XX*np.cos(t)+YY*np.sin(t))) for t in th)
fig, axs = plt.subplots(1, 4, figsize=(16, 4))
axs[0].imshow(faraday(2), cmap="gray"); axs[0].set_title("Faraday squares (2 waves)")
axs[1].imshow(faraday(3), cmap="gray"); axs[1].set_title("Faraday hexagons (3 waves)")
xs = np.linspace(0, 1, 400); X2, Y2 = np.meshgrid(xs, xs)
axs[2].contour(np.sin(3*np.pi*X2)*np.sin(5*np.pi*Y2) - np.sin(5*np.pi*X2)*np.sin(3*np.pi*Y2), levels=[0], colors="k"); axs[2].set_title("Chladni-type plate nodal lines (3,5)")
kx = 2*np.pi*3; dens = 1 + 0.9*np.cos(2*kx*X2)**2*np.exp(-((Y2-0.5)/0.35)**2)
axs[3].imshow(dens, cmap="Greys", origin="lower"); axs[3].set_title("Smoke tracer bands in a standing wave (model)")
for a in axs: a.set_xticks([]); a.set_yticks([])
png(fig, "OILS-FARADAY-VS-CHLADNI-VS-SMOKE-.png")
wnew(DD/"DETECTOR-B1-RESULTS-.json", json.dumps(R, indent=1))
print(json.dumps({k: R[k] for k in ("faraday", "optical_lever", "smoke_streaming", "rosensweig")}, indent=1))
