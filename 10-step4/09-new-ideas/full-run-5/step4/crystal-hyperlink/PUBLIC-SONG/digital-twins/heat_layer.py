#!/usr/bin/env python3
"""HEAT-LAYER twin (): known heat spot on oil -> Marangoni, plume, photophoresis, schlieren; light-type sweep; acoustic residual at the still point;
talc/lycopodium floaters; Chladni plate; insulation; laser readers. Usage: python heat_layer.py -> twin-results/heat_layer.json (+ heat_layer2.py adds thermal still point/vortex).
ASSUMED values are flagged; the spot calibration (power meter/thermopile) replaces every assumed absorption number. Twin only."""
import json, math
from pathlib import Path
import numpy as np
OUT = Path("twin-results"); rng = np.random.default_rng(4460); g = 9.81; c = 2.998e8
oil = dict(rho=950.0, cp=1500.0, k=0.15, beta=9.5e-4, dsig=-6.5e-5, nu=20e-6, n=1.40, h=5e-3); oil["mu"] = oil["rho"]*oil["nu"]; oil["alpha"] = oil["k"]/(oil["rho"]*oil["cp"])
air = dict(k=0.026, alpha=2.2e-5, nu=1.5e-5, beta=3.4e-3, eta=1.85e-5, rho=1.2, M=0.029, p=1e5, T=300.0); a = 2.5e-3
def spot_response(P_surf, P_bottom=0.0):
    dT = P_surf/(math.pi*a*oil["k"]); tau = abs(oil["dsig"])*dT/a; u_s = tau*oil["h"]/(4*oil["mu"])          # thermocapillary shear over a closed layer: u ~ tau h/(4 mu)
    dTb = P_bottom/(math.pi*a*oil["k"])*0.3                                                                     # bottom heat spreads in the tray: 0.3 is ASSUMED
    u_b = g*oil["beta"]*dTb*a**2/oil["nu"]/10                                                                    # Stokes buoyant-plume scale, /10 ASSUMED geometry factor
    w_air = 0.5*math.sqrt(g*air["beta"]*max(0.3*dT, 1e-12)*a)                                                    # air plume over the spot, air dT ~ 0.3 oil dT (ASSUMED)
    return dict(dT_surface_K=dT, marangoni_stress_Pa=tau, marangoni_surface_speed_m_s=u_s, bottom_buoyant_speed_m_s=u_b, air_plume_speed_m_s=w_air, air_dT_K=0.3*dT)
R = dict(label="Twin only; cannot prove new physics.", constants=dict(oil=oil, air=air, spot_radius_m=a))
R["power_ladder"] = {("%g mW" % (p*1e3)): spot_response(p) for p in (1e-4, 1e-3, 1e-2, 2e-2)}
R["note_power"] = "Conduction-only dT overestimates (surface cooling, convection); calibrate with the thermopile and IR pyrometer. Keep absorbed power <= 20 mW: dT >> 10 K breaks the model. Safety: class-2 or lower lasers; LED spot only for heating."
# photophoresis (Hettner continuum, Rubinowitz gradient; Ehrenhaft 1917 discovered the effect)
def photophoresis(I, d=0.5e-6, ks=0.3):
    G = I/(2*(ks + air["k"])); F = 3*math.pi*air["eta"]**2*d*8.314*G/(air["p"]*air["M"]); v = F/(3*math.pi*air["eta"]*d); W = 1000*math.pi*d**3/6*g
    return dict(irradiance_W_m2=I, grad_K_m=G, force_N=F, speed_m_s=v, weight_N=W, over_weight=F/W)
R["photophoresis"] = dict(ref="Ehrenhaft, Phys. Z. 18, 352 (1917); Hettner (1926); Rohatschek, J. Aerosol Sci. 26, 717 (1995)", assumptions="0.5 um soot-like particle, k_s = 0.3 W/m/K ASSUMED, continuum regime order-of-magnitude (Hettner with Rubinowitz gradient)",
  cases={("%g mW over spot" % (p*1e3)): photophoresis(p/(math.pi*a**2)) for p in (1e-3, 1e-2, 1e-1, 1.0)})
R["photophoresis"]["verdict"] = "Photophoretic speed of a 0.5 um soot-like particle is ~4 um/s per mW over the 2.5 mm spot and grows linearly (4 mm/s at 1 W). The buoyant plume over a 1 mW ABSORBED spot is ~2 mm/s, so photophoresis is ~500x below buoyancy there. It only shows when the light heats the oil little: use a band the oil does not absorb (visible, alpha ~0.005/cm) over a WHITE tray bottom, so the oil stays cold and the smoke sees light without a heat plume. Note Ehrenhaft reported anomalous ('negative/positive') photophoresis of particles; the modern explanation is the particle asymmetry factor J1, not new physics."
# schlieren
dn_dT = -(1.00029 - 1)/air["T"]; L = 2*a; res = []
for dTa in (0.01, 0.03, 0.1, 0.3, 1.0):
    eps = L*abs(dn_dT)*dTa/2e-3; shift = 1.0*eps; contrast = shift/1e-3
    res.append(dict(air_dT_K=dTa, deflection_rad=eps, image_shift_um_f1m=shift*1e6, knife_edge_contrast=contrast))
R["schlieren"] = dict(setup="spherical mirror f = 1 m, LED + 1 mm slit image, razor knife edge, phone camera; path through the warm layer L = 5 mm, layer thickness 2 mm (ASSUMED)", rows=res,
  min_detectable_air_dT_K=dict(single_frame_8bit=float(4e-3/ (res[3]["knife_edge_contrast"]/0.3)), averaged_100_frames=float(4e-4/(res[3]["knife_edge_contrast"]/0.3))), reading="With f = 1 m and a 1 mm slit image, a 0.3 K warm layer gives ~7e-4 contrast: invisible in one 8-bit frame (min detectable ~1.7 K) and ~0.17 K after 100-frame averaging. A 0.1 mm slit gives ~10x more contrast; a longer path (a 5 cm warm sheet) adds another 10x.")
# acoustic still point: pressure null vs velocity null
def field(cfg, f=72.0, p5=5.0, d=0.5, delta=0.02, phi=0.02):
    k = 2*math.pi*f/343.0; w = 2*math.pi*f; A = p5*0.5*math.exp(0)
    srcs = [(-d, 1.0), (d, (-1.0 if cfg == "antiphase" else 1.0)*(1+delta)*np.exp(1j*phi))] if cfg != "single" else [(-d, 1.0)]
    p = 0j; ux = 0j
    for x0, amp in srcs:
        r = abs(x0); sgn = 1 if x0 < 0 else -1                                   # observer at origin; direction from source to origin
        pr = amp*A/ 1.0*np.exp(-1j*k*r)/(r/d)**1; p += pr
        ur = pr*(1 + 1/(1j*k*r))/(1.2*343.0); ux += sgn*ur
    return abs(p), abs(ux)
ac = {}
for cfg in ("single", "antiphase", "inphase"):
    pp, uu = field(cfg); ac[cfg] = dict(p_Pa=pp, u_m_s=uu, streaming_m_s=0.375*uu**2/343.0, rad_pressure_Pa=pp**2/(2*1.2*343.0**2))
R["acoustic_still_point"] = dict(model="two point sources 1 m apart, 72 Hz, one source gives 2.5 Pa at the midpoint; 2% amplitude and 0.02 rad phase mismatch; streaming ~ 3/8 u^2/c (ORDER OF MAGNITUDE)", rows=ac,
  key_finding="The antiphase 'still point' is a PRESSURE null; the particle VELOCITY there is about twice the single-source value, so streaming is NOT minimal. The in-phase pair makes a velocity null (pressure doubled): that is the calm point for streaming and for flow tracers. Use the velocity null for the heat-spot flow work and the pressure null for droplet trapping and Gor'kov.",
  vs_heat=dict(marangoni_stress_1mW_Pa=R["power_ladder"]["1 mW"]["marangoni_stress_Pa"], acoustic_rad_pressure_antiphase_Pa=ac["antiphase"]["rad_pressure_Pa"],
               marangoni_over_acoustic_streaming=R["power_ladder"]["1 mW"]["marangoni_surface_speed_m_s"]/max(ac["inphase"]["streaming_m_s"], 1e-30)))

# ---- (a) light-type sweep: absorption per band; a real anomaly should NOT scale with absorbed power
bands = [("UV 365", 365, 0.05), ("blue 450", 450, 0.01), ("green 520", 520, 0.005), ("red 650", 650, 0.005), ("NIR 850", 850, 0.03), ("NIR 940", 940, 0.08), ("SWIR 1450", 1450, 3.0)]  # oil alpha in 1/cm: ASSUMED, measure with the thermopile
def fresnel(n, th, pol):
    ti = math.radians(th); tt = math.asin(math.sin(ti)/n)
    rs = ((math.cos(ti) - n*math.cos(tt))/(math.cos(ti) + n*math.cos(tt)))**2; rp = ((n*math.cos(ti) - math.cos(tt))/(n*math.cos(ti) + math.cos(tt)))**2
    return 1 - {"s": rs, "p": rp, "unpolarized": 0.5*(rs + rp)}[pol]
rows = []
for name, lam, al in bands:
    tau_s = min(0.05*(550/lam)**2, 0.5); T = {pol: fresnel(oil["n"], 45, pol) for pol in ("s", "p", "unpolarized")}
    abs_top = 1 - math.exp(-al*0.1); abs_all = 1 - math.exp(-al*oil["h"]*100)
    rows.append(dict(band=name, oil_alpha_per_cm_ASSUMED=al, frac_absorbed_top_1mm=abs_top, frac_absorbed_oil_layer=abs_all, frac_reaching_black_bottom=1 - abs_all, smoke_optical_depth_ASSUMED=tau_s,
                     smoke_absorbed_frac=1 - math.exp(-tau_s), fresnel_T_45deg=T))
brew = math.degrees(math.atan(oil["n"]))
R["light_sweep"] = dict(bands=rows, brewster_deg=brew, radiation_pressure_N_per_W=1/c, radiation_pressure_N_per_W_reflected=2/c,
  rule="Conventional response y = a*P_surface + c*P_bottom, where the P's come from the band absorption table times the Fresnel transmission. Normalize each measurement by the absorbed power; a conventional effect gives a constant ratio across bands and polarizations. Radiation pressure P/c = 3.34 nN/W is a known additive term (1e-13 N for a 20 uW spot).")
# injection-recovery: extra term b*P_incident (independent of absorption), 3% noise, 7 bands x 3 polarizations x 3 powers
X = []; 
for _, lam, al in bands:
    for pol in ("s", "p", "unpolarized"):
        for P in (1e-3, 3e-3, 1e-2):
            T = fresnel(oil["n"], 45, pol); ab = 1 - math.exp(-al*0.1); X.append((P*T*ab, P*T*math.exp(-al*oil["h"]*100)*0.9, P))
X = np.array(X); a_true, c_true = 1.0, 0.2; sd_rel = 0.03
def fitb(b):
    y = (a_true*X[:, 0] + c_true*X[:, 1] + b*X[:, 2])*(1 + sd_rel*rng.standard_normal(len(X))); coef, *_ = np.linalg.lstsq(X, y, rcond=None); return coef[2]
sig = np.std([fitb(0.0) for _ in range(500)]); rec = [fitb(0.05) for _ in range(200)]
R["light_sweep"]["anomaly_fit"] = dict(model="extra term b*P_incident (does not follow absorbed power); a = 1 (arbitrary units), 3% noise per run", sigma_b=float(sig), MDE_5sigma_b_over_a=float(5*sig), injected_b_0p05_recovered=dict(mean=float(np.mean(rec)), sd=float(np.std(rec))))
# ---- (b) reverse light: handled in heat_layer2.py. (c) floaters
def settle(d, rho_p): return (1/18)*(rho_p - oil["rho"])*g*d**2/oil["mu"]
R["floaters"] = dict(lycopodium_30um_ASSUMED_rho1050=settle(30e-6, 1050), talc_10um_rho2700=settle(10e-6, 2700), fine_sand_100um_rho2500=settle(100e-6, 2500),
  marangoni_speed_1mW=R["power_ladder"]["1 mW"]["marangoni_surface_speed_m_s"], tracking_min_speed_m_s_phone=0.1*20e-6*60,
  reading="Lycopodium (30 um) sinks at ~2.6 um/s, so it rides the surface for tens of minutes (5 mm takes ~30 min); talc (10 um) sinks at ~5 um/s; sand sinks ~170x faster than lycopodium (use it on the Chladni plate, not the oil). Phone at 20 um/pixel, 60 fps, 0.1 px tracking resolves 0.12 mm/s: the 1 mm/s Marangoni flow is easily seen, the acoustic streaming (<1e-6 m/s) is not. Capillary clumping of floaters is a nuisance: use sparse dust.")
# ---- (d) Chladni plate
E_, h_, nu_, rho_ = 69e9, 1.5e-3, 0.33, 2700.0; D = E_*h_**3/(12*(1 - nu_**2)); coef = math.sqrt(D/(rho_*h_))
L0 = 0.2; f_first = 13.5/(2*math.pi*L0**2)*coef; L72 = L0*math.sqrt(f_first/72.0)
R["chladni"] = dict(ref="Chladni, Entdeckungen ueber die Theorie des Klanges (1787)", plate="aluminum 1.5 mm", first_free_square_mode_Hz_at_200mm=f_first, plate_side_for_72Hz_first_mode_m=L72,
  sand_threshold_Gamma="0.3-1 (sand moves when plate acceleration exceeds friction) ASSUMED", node_resolution_um_at_72Hz=0.5*g/(2*math.pi*72)**2*1e6,
  use="Cheap still-point mapper for the MECHANICAL null of the tray plate (not the air-pressure null). Sand collects where plate acceleration is below ~0.5 g: amplitude ~24 um at 72 Hz. Coefficient 13.5 is the textbook first free-plate eigenvalue (verify with the sand).")
# ---- (e) insulation: room temperature -> tray temperature
N = 24*3600; t = np.arange(N); room = 1.0*np.sin(2*np.pi*t/86400) + 0.15*np.sign(np.sin(2*np.pi*t/900)) + 0.05*np.cumsum(rng.standard_normal(N))/math.sqrt(N)*10
def lowpass(x, tau):
    y = np.zeros_like(x); al = 1/tau
    for i in range(1, len(x)): y[i] = y[i-1] + al*(x[i] - y[i-1])
    return y
cfgs = {"bare tray": 600/0.5, "foam box": 600/0.28, "foam box + 5 kg aluminum block": 5100/0.28}
ins = {}
for k, tau in cfgs.items:
    y = lowpass(room, tau); hr = y[3600:]-y[:-3600]; cyc = y - lowpass(y, 3600)
    ins[k] = dict(tau_s=tau, rms_dT_per_hour_K=float(hr.std), p2p_15min_cycle_K=float(np.ptp(cyc[20000:])), viscosity_drift_pct_per_hr=float(100*0.017*hr.std), Gamma_F_drift_pct_per_hr=float(100*0.017*hr.std))
R["insulation"] = dict(model="room: 1 K daily + 0.15 K 15-min HVAC square + random walk; tray C = 600 J/K, G bare 0.5 W/K (ASSUMED), foam box G 0.28 W/K (25 mm EPS)", results=ins,
  reading="The tray's own thermal mass already filters the 15-min HVAC cycle: a foam box alone changes the rms hourly drift only from 0.225 to 0.218 K. A 5 kg aluminum block inside halves it (0.115 K/h) because the daily 1 K swing is slow. The foam box's larger benefit is stopping drafts (room air 0.05-0.2 m/s vs <1e-4 m/s needed for smoke streaming work): ASSUMED 100-1000x reduction, measure with a smoke test.",
  note_Gamma_F="Faraday threshold scales with viscosity (~1.7%/K for silicone oil): 0.1 K drift = 0.17% shift, small against a 1% readout but not against the 1e-7 tide.")
# ---- (f) laser readers
def amp_sigma(dens, T): return dens*math.sqrt(2/T)
rd = [dict(name="MLX90614 thermopile pyrometer (5 deg FOV)", measures="temperature", noise="0.05-0.1 K RMS (datasheet table, BAA/ACF types)", dens=0.05/math.sqrt(5), unit="K", cost="$6-25", tier=1),
      dict(name="MLX90640 32x24 IR array", measures="temperature map", noise="NETD 0.1-0.25 K RMS at 1 Hz (BAA/BAB)", dens=0.14/math.sqrt(0.5), unit="K", cost="$35-45", tier=1),
      dict(name="Panasonic HG-C1030 laser triangulation", measures="displacement", noise="10 um repeatability, 50 um beam, 1.5-10 ms response", dens=10e-6/math.sqrt(100), unit="m", cost="~$430", tier=2),
      dict(name="DIY self-mixing laser-diode vibrometer", measures="displacement", noise="35 nm (published analog design) to 129 nm average error (DIY, ~$50)", dens=129e-9/math.sqrt(1000), unit="m", cost="~$50-100", tier=1),
      dict(name="Commercial self-mixing/LDV (VSM-1000 class)", measures="displacement", noise="<5 pm/sqrt(Hz) (maker spec)", dens=5e-12, unit="m", cost="$$$$ (lab tier 3)", tier=3)]
for r_ in rd:
    r_["sigma_amp_60s"] = amp_sigma(r_["dens"], 60.0); r_["sigma_amp_600s"] = amp_sigma(r_["dens"], 600.0)
R["laser_readers"] = dict(rows=rd, refs="Melexis MLX90614/90640 datasheets; Panasonic HG-C1030 datasheet; Giuliani/Donati-class self-mixing vibrometers (IEEE Sensors 2010, 35 nm); Julight VSM datasheet",
  readout_checks=dict(min_detectable_absorbed_power_mW_MLX90614_600s=float(5*amp_sigma(0.05/math.sqrt(5), 600)*math.pi*a*oil["k"]*1e3), faraday_amplitude_example_um=10.0,
                      reading="The pyrometer sees the predicted 0.85 K at 1 mW easily (SNR ~200 in 60 s for white noise) and resolves ~0.008 mW absorbed in 10 min if emissivity (oil ~0.9) is calibrated and drift is controlled (real drift will be several times worse). The HG-C1030's 0.18 um (60 s) is enough for 10 um Faraday waves, not for a threshold-level search; the self-mixing reader (0.7 nm in 60 s) is the one to co-locate with the oil lever. Colocation: the pyrometer and the vibrometer beam should hit the same 2.5 mm spot; the laser sensors add their own heat (<1 mW, negligible vs the 1 mW heat spot, but check)."))
# ---- (3)+(b) THERMAL STILL POINT and optical-vortex donut: thermal waves (Mandelis, Diffusion-Wave Fields, Springer 2001; photothermal thermal-wave interference)
def mu_of(f, al): return math.sqrt(2*al/(2*math.pi*f))
def Gk(r, f, k=oil["k"], al=oil["alpha"]): m = mu_of(f, al); return np.exp(-(1 + 1j)*r/m)/(2*math.pi*k*r)
def pair_field(x, y, d, f, delta=0.0, phi=0.0):
    r1 = np.hypot(x + d/2, y); r2 = np.hypot(x - d/2, y); return Gk(r1, f) - (1 + delta)*np.exp(1j*phi)*Gk(r2, f)
rows = []
for d in (2e-3, 4e-3, 8e-3):
    for f in (0.01, 0.03, 0.1, 0.3, 1.0, 3.0):
        xs = np.linspace(0, d/2*0.9, 400); y0 = d/2.0
        tot = np.abs(pair_field(xs, y0, d, f)); one = np.abs(Gk(np.hypot(xs + d/2, y0), f)); ratio = tot/one; ok = xs[ratio < 0.1]
        mid = abs(Gk(math.hypot(d/2, y0), f)); eps_ratio = float((np.abs(pair_field(np.array([0.2e-3]), y0, d, f)/Gk(np.hypot(0.2e-3 + d/2, y0), f)))[0])
        rows.append(dict(d_mm=d*1e3, f_Hz=f, diffusion_length_mm=mu_of(f, oil["alpha"])*1e3, quiet_halfwidth_um_at_10pct=float((ok.max if len(ok) else 0.0)*1e6),
                         single_source_amp_K_per_mW_at_null=float(1e-3*mid), residual_ratio_at_0p2mm_offset=eps_ratio))
dl = lambda dd, ph: 20*math.log10(abs(1 - (1 + dd)*np.exp(1j*ph)))
R["thermal_still_point"] = dict(ref="Mandelis, Diffusion-Wave Fields: Mathematical Methods and Green Functions (Springer 2001); Rosencwaig & Gersho (1976); thermal-wave interferometry", model="two surface sources, antiphase intensity modulation, half-space Green function exp(-(1+i)r/mu)/(2 pi k r); mu = sqrt(2 alpha/omega)",
  null_depth_dB_vs_mismatch={"delta=0.02,phi=0": dl(0.02, 0), "delta=0,phi=0.02": dl(0, 0.02), "delta=0.02,phi=0.02": dl(0.02, 0.02), "delta=0.05,phi=0.05": dl(0.05, 0.05)}, rows=rows,
  reading="On the bisector the null depth is set by LED-current and timing mismatch only (same identity as the Lean-verified acoustic null: |1-(1+d)e^{i phi}|^2 = d^2 + 2(1+d)(1-cos phi)); 2% and 0.02 rad give -31 dB. Away from the line the quiet band (<10% of one source) is ~63 um half-width at 0.01 Hz (mu 1.8 mm), 23 um at 0.1 Hz and 13 um at 0.3 Hz (d = 4 mm). A 0.2 mm positioning error destroys the null for f >= 0.1 Hz (residual 1.0-2x one source) and leaves 0.34 at 0.01 Hz. The signal left at the null falls steeply with frequency (2.8e-3 K/mW at 0.1 Hz, 8e-5 at 0.3 Hz), so the usable window is 0.01-0.1 Hz. The 5 mm pyrometer spot cannot resolve this; use a thermistor on the line or the thermal-camera array. Air thermal waves (alpha 2.2e-5) have 14x longer diffusion lengths.",
  double_quiet="Stacking the acoustic null and the thermal null removes two separate disturbances of the same readout. The residuals add in power; they do not multiply into a deeper single null. Value: both known nuisances are suppressed while the oil surface is read.")
# vortex donut: centre temperature vs a dark-centre ring, and antiphase centre cancellation
vr = []
Rr, ac_ = 4e-3, 1e-3
for f in (0.03, 0.1, 0.3, 1.0):
    m = mu_of(f, oil["alpha"]); Tring = np.exp(-(1 + 1j)*Rr/m)/(2*math.pi*oil["k"]*Rr)
    Tdisc = m*(1 - np.exp(-(1 + 1j)*ac_/m))/(oil["k"]*(1 + 1j)*math.pi*ac_**2); ratio = Tring/Tdisc
    vr.append(dict(f_Hz=f, diffusion_length_mm=m*1e3, centre_amp_ratio_Pc_over_Pr=float(abs(ratio)), centre_phase_offset_deg=float(np.degrees(np.angle(ratio))), antiphase_would_be_exact=bool(abs(np.degrees(np.angle(ratio))) < 5)))
dc_center_over_spot = (1/(2*math.pi*oil["k"]*Rr))/(1/(math.pi*a*oil["k"]))
R["optical_vortex"] = dict(beam="l = 1 Laguerre-Gauss donut (spiral phase plate, q-plate or SLM; or a simple ring mask/axicon as the cheap variant) with a dark centre", DC_centre_over_single_spot_dT=float(dc_center_over_spot),
  marangoni_direction="Spot: surface flow outward from the hot spot (sigma falls with T). Ring: outward outside the ring AND inward toward the colder centre, converging there (a testable sign difference; floaters collect at the centre).",
  centre_cancellation=vr, reading="Steady heating of a ring still warms its dark centre to ~30% of a single spot's rise (diffusion fills it). Modulate the ring and add an antiphase-modulated centre spot with amplitude ratio and phase offset above to null the thermal wave at the centre: at f where the phases agree it is a true antiphase pair; otherwise it needs a phase offset. Needs a second small LED or a split beam.")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 3, figsize=(15, 4)); d0, f0 = 4e-3, 0.1
xx, yy = np.meshgrid(np.linspace(-6e-3, 6e-3, 240), np.linspace(1e-3, 7e-3, 160)); Tm = np.abs(pair_field(xx, yy, d0, f0, 0.02, 0.02))*1e-3
im = ax[0].pcolormesh(xx*1e3, yy*1e3, np.log10(Tm + 1e-12), shading="auto"); ax[0].set_xlabel("x (mm)"); ax[0].set_ylabel("y (mm)"); ax[0].set_title("thermal still point: log10|T| K/mW (0.1 Hz, d = 4 mm)", fontsize=8); fig.colorbar(im, ax=ax[0])
for dd in (2e-3, 4e-3, 8e-3): rr = [r for r in rows if abs(r["d_mm"] - dd*1e3) < 1e-9]; ax[1].loglog([r["f_Hz"] for r in rr], [max(r["quiet_halfwidth_um_at_10pct"], 1e-1) for r in rr], "o-", label="d = %g mm" % (dd*1e3))
ax[1].set_xlabel("modulation frequency (Hz)"); ax[1].set_ylabel("quiet half-width (um)"); ax[1].legend(fontsize=7); ax[1].set_title("null width vs thermal diffusion length", fontsize=8)
ax[2].semilogx([v["f_Hz"] for v in vr], [v["centre_amp_ratio_Pc_over_Pr"] for v in vr], "o-", label="amplitude ratio Pc/Pr"); ax2 = ax[2].twinx; ax2.semilogx([v["f_Hz"] for v in vr], [v["centre_phase_offset_deg"] for v in vr], "s--", c="r"); ax2.set_ylabel("phase offset (deg)")
ax[2].set_xlabel("f (Hz)"); ax[2].legend(fontsize=7); ax[2].set_title("donut: centre-cancel spot", fontsize=8)
fig.savefig(OUT/"heat_layer.png", dpi=110, bbox_inches="tight")
(OUT/"heat_layer.json").write_text(json.dumps(R, indent=1, default=float))
print({k: R["thermal_still_point"]["null_depth_dB_vs_mismatch"][k] for k in R["thermal_still_point"]["null_depth_dB_vs_mismatch"]}); print(rows[3], rows[9]); print(vr); print(R["light_sweep"]["anomaly_fit"]); print(R["insulation"]["results"]); print(R["chladni"]); print(R["floaters"]); print(R["schlieren"]["min_detectable_air_dT_K"], R["photophoresis"]["cases"]["10 mW over spot"]); print(R["laser_readers"]["readout_checks"]["min_detectable_absorbed_power_mW_MLX90614_600s"], [ (r["name"][:12], r["sigma_amp_60s"]) for r in rd])
