"""VIRTUAL-BENCH part B: DARK-PORT (still point as null detector): null depth vs mismatch at 72 Hz and 40 kHz, leak budget, thermal floors, dark vs bright MDE, HIDDEN-FUEL numbers, DARK-PORT.png."""
import json, math, os, sys
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch
sys.path.insert(0, str(Path(__file__).parent))
from ch_detector_phys_a_t4460u import *
VB = Path("PUBLIC-SONG/virtual-bench")
def wnew(p, b):
    fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, b.encode); os.close(fd)
def png(fig, name): fig.savefig(VB/name, dpi=125, bbox_inches="tight"); plt.close(fig); os.chmod(VB/name, 0o600)
def null_amp(da, ph):  # exact: |1-(1+da)e^{i ph}| (formally checked in PUBLIC-SONG/lean)
    return np.sqrt(da**2 + 2*(1+da)*(1-np.cos(ph)))
R = dict(credit="the project, with the AI assistant review (Project-tooling Bot)",
         precedents=["LIGO dark-fringe (dark-port) readout: the interferometer is held near destructive interference so the carrier is suppressed and a differential arm signal appears at the antisymmetric port (Abbott et al., PRL 116, 061102 (2016); Fricke et al., Class. Quantum Grav. 29, 065005 (2012) on DC readout)",
                     "Bracewell nulling interferometry: starlight cancelled on axis by a pi phase shift so a faint off-axis planet can be seen (Bracewell, Nature 274, 780 (1978))",
                     "Wheatstone bridge null method (Christie 1833; Wheatstone 1843): balance to zero, then the detector only sees the imbalance"],
         principle="A null removes the carrier and carrier-proportional noise. It does NOT remove thermal noise or room noise at the sensor, and it removes any fingerprint that is itself proportional to the local pressure. The true floor at the dark port is thermal, not absolute nothing.")
# ---- leak budget (ASSUMED values labeled) ----
def budget(f, L, dx, dT, u, da, dph_deg, refl):
    k = 2*math.pi*f/C_A
    terms = dict(amp_mismatch=da, phase_mismatch_rad=math.radians(dph_deg), position_error_rad=2*k*dx,
                 temperature_gradient_rad=k*L*dT/(2*T), air_current_rad=k*L*u/C_A)
    ph = math.sqrt(sum(v**2 for kk, v in terms.items if kk != "amp_mismatch"))
    direct = float(null_amp(da, ph)); tot = math.sqrt(direct**2+refl**2)
    return dict(inputs=dict(f_Hz=f, path_m=L, mic_position_error_m=dx, path_temperature_difference_K=dT, air_current_m_s=u, amp_mismatch=da, phase_mismatch_deg=dph_deg, reflection_leak=refl),
                terms=terms, combined_phase_rad=ph, direct_null_dB=20*math.log10(direct), reflection_leak_dB=20*math.log10(refl) if refl else None, total_null_dB=20*math.log10(tot),
                dominant=max(list(terms.items)+[("reflections", refl)], key=lambda kv: kv[1])[0])
R["leak_budget"] = {
 "72Hz_room_tone_trimmed": budget(72, 0.5, 1e-3, 0.1, 0.05, 0.01, 0.5, 0.03),
 "72Hz_outdoors_or_damped_corner": budget(72, 0.5, 1e-3, 0.1, 0.05, 0.003, 0.2, 0.005),
 "40kHz_levitator_scale": budget(40e3, 0.02, 1e-5, 0.1, 0.05, 0.01, 0.5, 0.01),
 "40kHz_position_100um": budget(40e3, 0.02, 1e-4, 0.1, 0.05, 0.01, 0.5, 0.01),
 "broadband_song_5kHz_edge_room": budget(5000, 0.5, 1e-3, 0.1, 0.05, 0.01, 0.5, 0.03)}
R["leak_budget_notes"] = "Reflection leak ASSUMED: -30 dB in a room after trimming at the mic position (trim cancels the total field only at the trim frequency and point), -46 dB outdoors/damped, -40 dB at levitator scale with absorber. Position error dominates at 40 kHz (lambda 8.6 mm): 10 um of mic/droplet offset already costs ~-37 dB. A broadband song null is limited by the highest frequencies."
# ---- null depth maps ----
da = np.geomspace(1e-4, 0.3, 300); ph = np.radians(np.geomspace(1e-3, 30, 300)); DA, PH = np.meshgrid(da, ph)
ND = 20*np.log10(null_amp(DA, PH))
fig, axs = plt.subplots(1, 2, figsize=(13, 4.8))
cs = axs[0].contourf(da*100, np.degrees(ph), ND, levels=np.arange(-90, 1, 6), cmap="viridis"); plt.colorbar(cs, ax=axs[0], label="null depth (dB)")
axs[0].set_xscale("log"); axs[0].set_yscale("log"); axs[0].set_xlabel("amplitude mismatch (%)"); axs[0].set_ylabel("phase error (deg)")
for nm, b in R["leak_budget"].items:
    axs[0].plot(b["inputs"]["amp_mismatch"]*100, max(math.degrees(b["combined_phase_rad"]), 1e-3), "o", label="%s: %.0f dB" % (nm, b["total_null_dB"]))
axs[0].legend(fontsize=7); axs[0].set_title("achievable null depth |1-(1+da)e^{i phi}|")
dxs = np.geomspace(1e-6, 1e-2, 200)
for f, L in ((72, 0.5), (40e3, 0.02)):
    axs[1].semilogx(dxs*1e3, [budget(f, L, x, 0.1, 0.05, 0.01, 0.5, 0)["direct_null_dB"] for x in dxs], label="%g Hz" % f)
axs[1].set_xlabel("sensor position error (mm)"); axs[1].set_ylabel("direct null depth (dB)"); axs[1].legend; axs[1].set_title("position tolerance: 72 Hz vs 40 kHz (1% amp, 0.5 deg)")
png(fig, "DARK-PORT-NULL-DEPTH-.png")
# ---- thermal floors ----
def mellen(f): return math.sqrt(4*math.pi*KB*T*RHO_A*f**2/C_A)  # Pa/rtHz, omnidirectional receiver, Mellen (1952)
fl = {str(f): dict(Pa_per_rtHz=mellen(f), dB_SPL_per_rtHz=20*math.log10(mellen(f)/2e-5)) for f in (72, 1000, 40000)}
band = math.sqrt(4*math.pi*KB*T*RHO_A/C_A*((2e4)**3-20**3)/3)
R["thermal_floor_air"] = dict(formula="p_n^2 per Hz = 4 pi k T rho f^2 / c (thermal radiation noise of the medium seen by a small omnidirectional receiver; Mellen, J. Acoust. Soc. Am. 24, 478 (1952), derived for water; the same mode-counting result applies to air. Sivian & White, J. Acoust. Soc. Am. 4, 288 (1933) give a piston-in-wall value 3 dB higher. Check: the Mellen form reproduces the textbook sea thermal-noise level of -15 dB re 1 uPa^2/Hz at 1 kHz)",
    per_frequency=fl, band_20Hz_20kHz_dB_SPL=20*math.log10(band/2e-5),
    note="Real microphones are limited by their own membrane/electronics noise first: good measurement MEMS/electret mics are ~20-30 dBA SPL self-noise, about 45 dB above the air's thermal floor per root-Hz at 1 kHz (25 dBA spread over ~20 kHz is about -18 dB SPL/rtHz vs -63.5). So the practical dark-port floor is the mic, then room noise, and finally air thermal noise.")
m1 = OIL["rho"]*math.pi*(1e-3)**3/6; B2 = json.load(open("PUBLIC-SONG/detector/DETECTOR-B2-NODE-TRAP-RESULTS-.json")); K1 = B2["droplet_trap"]["0.001_m"]["at_40kHz_2p5kPa"]["K_N_per_m"]
gam = 6*math.pi*1.81e-5*0.5e-3
R["droplet_brownian_floor"] = dict(x_rms_m=math.sqrt(KB*T/K1), force_noise_N_per_rtHz=math.sqrt(4*KB*T*gam), note="1 mm oil droplet in the 40 kHz node (equipartition; fluctuation-dissipation with Stokes drag)")
# laser lever: shot noise vs pixel floor
P_l, lam_l, fps, Tint = 1e-3, 650e-9, 240, 10.0
photons_per_frame = 0.01*P_l/fps/(6.626e-34*3e8/lam_l)  # 1% of 1 mW reaches the sensor ASSUMED
spot = 1e-3; shot_px = spot/math.sqrt(photons_per_frame)
pix = B1 = json.load(open("PUBLIC-SONG/detector/DETECTOR-B1-RESULTS-.json"))["optical_lever"]["spot_precision_m"]
R["laser_lever_floor"] = dict(photons_per_frame=photons_per_frame, shot_noise_centroid_m=shot_px, pixel_centroid_floor_m=pix,
    slope_floor_shot_rad_single=shot_px/(2*2.0), slope_floor_pixel_rad_single=pix/(2*2.0),
    verdict="Pixel/centroid limit (~2e-5 m) dominates the shot-noise limit (~%.0e m) by orders of magnitude; the phone camera, not light quanta, sets the floor." % shot_px)
# ---- dark vs bright MDE (honest gain) ----
def gain_db(null_db, carrier_noise_rel, additive_rel, drift_rel_dark):
    nb = math.sqrt(carrier_noise_rel**2 + additive_rel**2)
    nd = math.sqrt((carrier_noise_rel*10**(null_db/20))**2 + additive_rel**2 + drift_rel_dark**2)
    return 20*math.log10(nb/nd)
cases = {}
for nm, b in R["leak_budget"].items:
    nd = b["total_null_dB"]
    cases[nm] = dict(null_dB=nd,
        gain_fingerprint_independent_of_drive_dB=gain_db(nd, 1e-2, 10**(-59/20), 0.3*10**(nd/20)),
        gain_fingerprint_proportional_to_local_pressure_dB="<= 0 (the null removes the fingerprint too; no gain)",
        gain_fingerprint_on_velocity_or_gradient_dB="same as drive-independent (pressure node = velocity antinode: velocity-coupled terms survive)")
R["dark_vs_bright"] = dict(model="noise_bright^2 = (sigma_carrier*A)^2 + n_add^2; noise_dark^2 = (sigma_carrier*A*null)^2 + n_add^2 + leak_drift^2. sigma_carrier (calibration/fluctuation) = 1% ASSUMED; n_add = room noise 35 dB SPL vs 94 dB carrier (-59 dB) ASSUMED; leak drift = 30% of the leak ASSUMED.", cases=cases,
    per_term={"T1_note_locked_force": "drive-independent -> dark-port gain applies", "T2_non_reciprocal": "proportional to drive -> no gain (measure at bright port)",
              "T3_still_point_damping": "defined at the still point; damping read from ring-down/threshold, gain from removing carrier fluctuation", "T4_B_acoustic_coupling": "spin readout, carrier-independent -> small benefit (less acoustic streaming torque at the null)",
              "T5_yukawa": "carrier-independent but excluded anyway", "T6_timing_locked_streaming": "streaming ~ |v|^2, maximal at a pressure node -> survives; dark port is natural place"})
# ---- HIDDEN-FUEL numbers ----
flux, sigma, Edep = 6.5e10, 1e-44, 0.2e6  # /cm2/s, cm2, eV mean deposited (order; pp neutrinos <=0.42 MeV)
rate = flux*sigma; E_per_s = rate*Edep
R["hidden_fuel"] = dict(label="HYPOTHETICAL what-if, analogy level",
    solar_nu_flux_cm2_s=flux, cross_section_cm2=sigma, mean_deposit_eV_ASSUMED=Edep,
    interactions_per_atom_per_s=rate, years_between_interactions_per_atom=1/rate/3.156e7,
    energy_per_atom_eV_per_s=E_per_s, ratio_to_13p6eV_per_s=E_per_s/13.6,
    per_kg_water_interactions_per_s=rate*3.34e25*3, per_kg_W=rate*3.34e25*3*Edep*1.602e-19,
    clocks=["Aeppli et al., PRL 133, 023401 (2024): JILA Sr lattice clock, total systematic uncertainty 8.1e-19", "Brewer et al., PRL 123, 033201 (2019): NIST Al+ quantum-logic clock, 9.4e-19 systematic uncertainty, 1.2e-15/sqrt(tau) stability"],
    annual_modulation=["Clock-comparison searches for an annual (Sun-distance) modulation of the electron-proton mass ratio: best existing amplitude constraint ~2.3e-16, with projections to ~1e-17 (summarized in arXiv:2504.07179, Table 1)",
                       "Claims of annual modulation of nuclear decay rates correlated with Sun distance have been tested and not confirmed (e.g., Pomme et al., Phys. Lett. B 761, 281 (2016))"],
    sr_clock_energy_eV=6.626e-34*429.228e12/1.602e-19, clock_bound_eV=8.1e-19*6.626e-34*429.228e12/1.602e-19)
# ---- DARK-PORT.png diagram ----
fig, ax = plt.subplots(figsize=(11, 6)); ax.set_xlim(0, 11); ax.set_ylim(0, 6.5); ax.axis("off")
for x, lab, ph_ in ((1.2, "speaker A\n(+ song)", "+"), (9.8, "speaker B\n(- song, antiphase)", "-")):
    ax.add_patch(Rectangle((x-0.5, 2.6), 1.0, 1.4, fc="#ddd", ec="k")); ax.text(x, 2.2, lab, ha="center", fontsize=9)
for rr in np.arange(0.4, 4.4, 0.45):
    ax.add_patch(Circle((1.7, 3.3), rr, fill=False, ec="tab:red", alpha=.35, lw=1)); ax.add_patch(Circle((9.3, 3.3), rr, fill=False, ec="tab:blue", alpha=.35, lw=1))
ax.add_patch(Circle((5.5, 3.3), 0.55, fc="black", ec="gold", lw=2)); ax.text(5.5, 3.3, "DARK\nPORT", color="gold", ha="center", va="center", fontsize=8, weight="bold")
ring = [("oil tray +\nlaser lever", 5.5, 5.3), ("incense smoke\n+ PIV camera", 3.4, 4.9), ("droplet in\n40 kHz node", 7.6, 4.9), ("NOSE\n(MOS/VOC)", 3.4, 1.4), ("TONGUE\n(impedance, pH)", 5.5, 1.0), ("SKIN\n(PVDF, thermistor)", 7.6, 1.4)]
for lab, x, y in ring:
    ax.text(x, y, lab, ha="center", va="center", fontsize=8, bbox=dict(boxstyle="round", fc="#eef", ec="#88a"))
    ax.add_patch(FancyArrowPatch((x, y), (5.5, 3.3), arrowstyle="-", ls=":", color="grey"))
ax.text(5.5, 6.25, "DARK-PORT: carrier cancelled at the still point; sensors read the residual = known leaks + noise + any fingerprint", ha="center", fontsize=10)
ax.text(5.5, 0.15, "Precedents: LIGO dark fringe  |  Bracewell 1978 nulling  |  Wheatstone bridge null.  Floor is thermal (air ~%.0f dB SPL/rtHz at 1 kHz), not absolute nothing." % fl["1000"]["dB_SPL_per_rtHz"], ha="center", fontsize=8)
ax.text(5.5, 2.45, "known faint calibration pattern\ninjected below the null each run", ha="center", fontsize=7, color="darkgreen")
png(fig, "DARK-PORT.png")
wnew(VB/"VB-B-DARK-PORT-RESULTS-.json", json.dumps(R, indent=1, default=float))
for nm, b in R["leak_budget"].items: print(nm, round(b["total_null_dB"], 1), b["dominant"], {k: round(v["gain_fingerprint_independent_of_drive_dB"], 1) for k, v in cases.items if k == nm})
print(json.dumps(R["thermal_floor_air"]["per_frequency"]), R["thermal_floor_air"]["band_20Hz_20kHz_dB_SPL"])
print(R["droplet_brownian_floor"], R["laser_lever_floor"]["verdict"])
print({k: R["hidden_fuel"][k] for k in ("interactions_per_atom_per_s", "years_between_interactions_per_atom", "energy_per_atom_eV_per_s", "per_kg_water_interactions_per_s", "per_kg_W", "clock_bound_eV")})
