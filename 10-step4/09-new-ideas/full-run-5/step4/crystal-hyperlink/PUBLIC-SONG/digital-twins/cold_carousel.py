#!/usr/bin/env python3
"""COLD-CAROUSEL twins (). Twin only; cannot prove physics. Analog/engineering sensitivity studies with public references.
(1) levitated nanoparticle cooling (coherent scattering + feedback) (2) dark-core bottle beam (3) light-driven GHz rotor
(4) cavity-finesse force multiplier vs optical diodes (5) MAQRO-like space analog (scaling only)."""
import numpy as np, json
kB = 1.380649e-23; hbar = 1.054571817e-34; c = 2.99792458e8; amu = 1.66053907e-27
R = dict(label="Twin only. No discovery claim. Laser, vacuum and high-voltage safety: lab/enclosed tier; see notes.")
# ---- (1) levitated nanoparticle cooling ----
Rp = 71.5e-9; rho = 2200.0; m = 4 / 3 * np.pi * Rp**3 * rho; mgas = 29 * amu; T = 300.0
vbar = lambda T: np.sqrt(8 * kB * T / (np.pi * mgas))
def gamma_gas(P): return 15.8 * Rp**2 * P / (m * vbar(T))             # Beresnev/Epstein-type free-molecule damping (1/s)
Omega = 2 * np.pi * 305e3; nth = kB * T / (hbar * Omega)
rows = []
for P_mbar in [1e-3, 1e-5, 1e-7, 1e-9, 1e-10]:
    P = P_mbar * 100.0; g = gamma_gas(P); heat = g * nth
    rows.append(dict(P_mbar=P_mbar, gamma_gas_per_s=float(g), n_thermal=float(nth), gas_heating_quanta_per_s=float(heat),
                     cooling_rate_needed_for_n_below_1_per_s=float(heat), feedback_gamma_needed_for_Teff_below_1K=float(g * T / 1.0), coherent_time_gas_s=float(1 / g)))
R["nanoparticle_cooling"] = dict(refs="Delic et al., Science 367, 892 (2020) (cavity cooling by coherent scattering to n=0.43, 143 nm silica, ~300 kHz); Tebbenjohanns et al. 2021 (feedback to the ground state); Gieseler et al. 2012 (feedback cooling)", particle=dict(R_nm=71.5, mass_kg=float(m), Omega_Hz=305e3, assumed="silica sphere, 1550/1064 nm class trap, room-temperature gas"),
    pressure_scan=rows, home_vacuum_jar=dict(P_mbar_typical=1e-3, gamma_gas_per_s=float(gamma_gas(0.1)), feedback_Teff_K_for_gamma_fb_1e4=float(T * gamma_gas(0.1) / (gamma_gas(0.1) + 1e4)), reading="At ~1e-3 mbar a feedback loop with gamma_fb ~1e4/s cools the centre-of-mass to ~mK-class effective temperature (T_eff = T gamma_gas/(gamma_gas+gamma_fb)), far above the ground state (n_th 2e7): home tier is a small vacuum-jar trap (or a charged microparticle in a Paul trap at 10 to 1e-3 mbar) with feedback cooling, a rotation/temperature probe, NOT the quantum regime."),
    reading="Gas heating is ~5e-7 /s x n_th 2e7 = ~10 quanta/s at 1e-10 mbar, which a coherent-scattering cooler (rate >> 10 /s, in practice ~kHz) beats by orders: ground-state cooling is a ~1e-10 mbar, cavity or active-feedback experiment (lab tier, laser class 4 enclosed, UHV). Rates scale linearly with pressure; each decade of pressure is a decade of required cooling rate. Heating by the trapping laser (absorption, recoil) is not in this table.")
# ---- (2) dark-core bottle beam ----
def lg_p0(p, r, z, w0, lam):
    from scipy.special import eval_laguerre
    k = 2 * np.pi / lam; zR = k * w0**2 / 2; w = w0 * np.sqrt(1 + (z / zR)**2); psi = np.arctan(z / zR)
    Rz = np.where(np.abs(z) < 1e-30, 1e30, z * (1 + (zR / np.where(z == 0, 1e-30, z))**2)) if False else None
    amp = (np.sqrt(2 / np.pi) / w) * eval_laguerre(p, 2 * r**2 / w**2) * np.exp(-r**2 / w**2)
    # curvature phase
    zz = np.where(z == 0, 1e-30, z); Rc = zz * (1 + (zR / zz)**2)
    ph = np.exp(1j * (k * r**2 / (2 * Rc) - (2 * p + 1) * psi))
    return amp * ph
lam = 1064e-9; w0 = 1.5e-6; zR = np.pi * w0**2 / lam
rr = np.linspace(0, 4 * w0, 161); zz = np.linspace(-3 * zR, 3 * zR, 361); Rg, Zg = np.meshgrid(rr, zz)
best = None
for c3 in np.linspace(0.6, 1.4, 17):
    E = lg_p0(0, Rg, Zg, w0, lam) - c3 * lg_p0(3, Rg, Zg, w0, lam)
    I = np.abs(E)**2
    # dark volume near origin: min intensity at (0,0); barrier = min over the enclosing walls approx: axial max within +-1.2 zR and radial max within 1.2 w0 at z=0
    i0 = I[len(zz)//2, 0]; ax = I[:, 0]; zi = np.where(np.abs(zz) < 1.2 * zR)[0]
    wall_ax = ax[zi].max(); rad = I[len(zz)//2, :]; ri = np.where(rr < 1.5 * w0)[0]; wall_rad = rad[ri].max()
    score = min(wall_ax, wall_rad) / max(i0, 1e-30) if i0 > 0 else 1e30
    if best is None or (min(wall_ax, wall_rad) / (i0 + 1e-6 * I.max())) > best[0]: best = (min(wall_ax, wall_rad) / (i0 + 1e-6 * I.max()), c3, i0, wall_ax, wall_rad, I.max())
I0 = np.abs(lg_p0(0, np.array([0.0]), np.array([0.0]), w0, lam))[0]**2
R["bottle_beam"] = dict(refs="Ozeri, Khaykovich, Davidson, PRA 59, R1750 (1999) (atoms in a dark trap); Arlt & Padgett, Opt. Lett. 25, 191 (2000) (LG00 + LG03 dark-focus beam); Shvedov/Desyatnikov et al., Opt. Express 17, 8201 (2009) (photophoretic trapping of absorbing aerosol in optical bottles; verify volume)",
    construction=f"E = LG00 - c LG03 (equal-power-class, relative phase pi at focus; Gouy phases differ by 6 psi so the on-axis zeros are at z=0 and z=+-zR tan(pi/3) = +-{np.tan(np.pi/3):.2f} zR); search over c in 0.6-1.4",
    best_c=float(best[1]), center_intensity_over_peak=float(best[2] / best[5]), wall_axial_over_peak=float(best[3] / best[5]), wall_radial_over_peak=float(best[4] / best[5]),
    w0_um=1.5, zR_um=float(zR * 1e6),
    reading=("The twin finds an ideal zero on the focus with an axial wall at the peak and a radial wall at 0.34 of the peak (a real beam has an aberration-filled core of order 1e-2 to 1e-3 of the peak, ASSUMED). A dark trap holds only particles repelled by light: blue-detuned atoms, low-index particles (air droplet in liquid), and ABSORBING particles in air through photophoresis (the 'canceling spotlight'); an ordinary high-index nanoparticle in vacuum is attracted INTO bright regions and is NOT held by a bottle beam. "
             "The benefit for a lossy or hot particle is that it sits where intensity (and absorption heating, scattering recoil) is minimal. Real beams need an SLM or phase plate and have aberration-filled cores; the twin is ideal."))
# ---- (3) light-driven rotor ----
def rot_fric(P, Rr=Rp, T=300.0):  # free-molecule torque coefficient (8 pi/3) delta rho_g vbar R^4, delta = 1+pi/8
    rg = P * mgas / (kB * T); return (8 * np.pi / 3) * (1 + np.pi / 8) * rg * vbar(T) * Rr**4
I_s = 2 / 5 * m * Rp**2                  # sphere; a dumbbell has a larger I about its axis but friction scales too; order of magnitude
lamL = 1064e-9; wL = 2 * np.pi * c / lamL
rot = []
burst = (1 / Rp) * np.sqrt(1.0e9 / rho) / (2 * np.pi)       # centrifugal (hoop-stress ~1 GPa, ASSUMED silica strength) limit in Hz
for eta in [1e-6, 1e-7, 1e-8]:
    for P_mbar in [1e-1, 1e-2, 1e-3, 1e-4, 1e-5]:
        P = P_mbar * 100.0; gr = rot_fric(P); tau = eta * 0.5 / wL     # 0.5 W incident; eta = torque efficiency (fraction of P/omega_L), ASSUMED sweep
        f_hz = tau / gr / (2 * np.pi)
        rot.append(dict(torque_efficiency=eta, P_mbar=P_mbar, laser_W=0.5, free_terminal_rotation_Hz=float(f_hz), rotation_Hz=float(min(f_hz, burst)), centrifugal_limit_Hz=float(burst), limited_by="centrifugal" if f_hz > burst else "gas friction"))
dOm_over_T = -0.5      # d ln Omega / d ln T at fixed pressure (vbar ~ sqrt(T), rho_g ~ 1/T at fixed P -> friction ~ T^-1/2 -> Omega ~ T^{+1/2})
R["light_rotor"] = dict(refs="Reimann et al., PRL 121, 033602 (2018) (1 GHz rotation of an optically trapped silica dumbbell in vacuum, circular polarization); Ahn et al., PRL 121, 033603 (2018) (nanodumbbell GHz rotor/torsion balance)", torque="circular polarization: each absorbed/scattered photon can transfer up to hbar of spin angular momentum, tau <= P_abs/omega_L (omega_L 1.77e15 rad/s at 1064 nm); OAM adds l hbar per photon (twisted-light twin); a rotor needs an ANISOTROPIC particle (dumbbell) to turn polarization into torque; efficiency ASSUMED 5e-4",
    rows=rot, friction_scaling="rotation rate Omega = tau/gamma_rot, gamma_rot ~ P: terminal speed ~ 1/P (until the centrifugal limit); rotational friction is therefore a pressure/temperature/gas-flow gauge",
    heat_dial=dict(dlnOmega_dlnT=0.5, T_resolution_K_for_1e6_stability=float(2 * 1e-6 * 300.0)),
    reading="The torque efficiency is the unknown (ASSUMED sweep 1e-8 to 1e-6 of P/omega_L; an anisotropic dumbbell, not the sphere used for the friction coefficient). Terminal rotation is friction-limited (Omega = tau/gamma_rot, ~1/P) until it reaches the ~1.5 GHz centrifugal limit of silica, so at fixed efficiency each decade of pressure is a decade of rotation rate (rows): GHz-class rotation needs both a good anisotropic rotor and high vacuum, consistent in kind with the published GHz rotors, which the twin does not claim to reproduce quantitatively. The rotor frequency is a gauge of gas friction: locking to song/spin/heat means demodulating its frequency, which responds to pressure (1/P) and gas temperature (friction ~ T^-1/2 at fixed P so Omega ~ T^1/2; 1e-6 relative stability resolves ~0.6 mK of gas temperature). Any song-locked shift must be tested against pressure (Pirani) and temperature (thermistor) covariates first. Home tier: micron-scale particle in a Paul or optical trap at ~1 mbar with Hz-kHz rotation read by camera; GHz rotors are lab tier.")
# ---- (4) cavity finesse force multiplier vs diode ----
def finesse(T1, T2, loss): return 2 * np.pi / (T1 + T2 + loss)
T1 = T2 = 100e-6; L0 = 50e-6
fm = []
for name, extra in [("no diode", 0.0), ("low-loss non-reciprocal element 0.1%", 1e-3), ("Faraday isolator 0.3 dB (6.7%)", 1 - 10**(-0.03)), ("Faraday isolator 0.8 dB (17%)", 1 - 10**(-0.08))]:
    rr_ = np.sqrt((1 - T1) * (1 - T2) * (1 - (L0 + extra))); F = np.pi * np.sqrt(rr_) / (1 - rr_)
    Pc = T1 / (1 - rr_) ** 2          # exact P_circ/P_in of a two-mirror cavity on resonance
    T1s = np.logspace(-6, -0.5, 400); rr2 = np.sqrt((1 - T1s) * (1 - T2) * (1 - (L0 + extra))); Pm = (T1s / (1 - rr2) ** 2).max()
    fm.append(dict(config=name, finesse=float(F), P_circ_over_P_in=float(Pc), P_circ_over_P_in_if_input_mirror_rematched=float(Pm), force_multiplier_vs_single_pass=float(Pc)))
R["finesse_diode"] = dict(rows=fm, statement="A force multiplier is the CAVITY: a photon bounces ~F/pi times, so the radiation force on a mirror or particle in the cavity is ~F/pi x the single-pass force. An optical diode/isolator does NOT multiply force: it only enforces one propagation direction, protects the laser from back-reflection, and keeps a ring cavity unidirectional and clean. An in-cavity isolator ADDS round-trip loss and cuts finesse (table); put the diode between the laser and the cavity, or accept the finesse loss (re-matching the input mirror to the new loss recovers only P_circ/P_in of order 1/loss, see table). Intracavity power is limited by mirror absorption and thermal/Kerr bistability (e.g. 1 ppm absorbed at 3 kW circulating is 3 mW).",
    thermal=dict(P_in_W=1.0, circulating_W_at_best=float(max(r["P_circ_over_P_in"] for r in fm)), absorbed_1ppm_W=float(max(r["P_circ_over_P_in"] for r in fm) * 1e-6)))
# ---- (5) MAQRO space analog (scaling only) ----
Tlab, Tsp = 300.0, 20.0; Plab, Psp = 1e-10, 1e-13   # ILLUSTRATIVE analog values, not a MAQRO spec
R["maqro_analog"] = dict(refs="Kaltenbaek et al., Exp. Astron. 34, 123 (2012); Kaltenbaek et al., EPJ Quantum Technol. 3, 5 (2016) (MAQRO: macroscopic quantum resonators; space-based, cold, high-vacuum, long free fall)", illustrative_values=dict(T_lab_K=Tlab, T_space_analog_K=Tsp, P_lab_mbar=Plab, P_space_analog_mbar=Psp, note="ILLUSTRATIVE ratios, not the MAQRO spec; check the proposal for its actual temperature/pressure/time"),
    gas_decoherence_ratio=float(Plab / Psp * np.sqrt(Tsp / Tlab)), blackbody_scattering_ratio=float((Tlab / Tsp)**6), blackbody_emission_ratio=float((Tlab / Tsp)**5),
    reading="Space (or cryogenic, vibration-free, free-fall) conditions help because gas decoherence scales with pressure (x sqrt T), blackbody scattering ~T^6 and emission/absorption ~T^5, and free fall removes the trap's heating and noise. Ground analog: cold, dark, high vacuum, trap-free interferometry is the direction; the home bench only reproduces the COOLING and ROTATION physics classically (analog, not quantum).")
json.dump(R, open("twin-results/cold_carousel.json", "w"), indent=1, default=float)
print(json.dumps(R["nanoparticle_cooling"]["pressure_scan"][2:], default=float)[:600]); print({k: R["bottle_beam"][k] for k in ["best_c", "center_intensity_over_peak", "wall_axial_over_peak", "wall_radial_over_peak"]})
for r in rot: print(r["torque_efficiency"], r["P_mbar"], "%.3g" % r["free_terminal_rotation_Hz"], r["limited_by"])
for r in fm: print(r)
print(R["maqro_analog"]["gas_decoherence_ratio"], R["maqro_analog"]["blackbody_scattering_ratio"])
