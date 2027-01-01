#!/usr/bin/env python3
"""HEAT-CONTROL twins (). Twin only; cannot prove physics. Public references / public physics.
(1) optical cooling (2) thermal diode + cloak (3) thermoacoustics/Rijke (4) flames: sensitive flame, coupled candles (5) Leidenfrost (+ratchet) (6) nuclear spin temperature."""
import numpy as np, json
from scipy.optimize import brentq
rng = np.random.default_rng(4460)
kB = 1.380649e-23; hbar = 1.054571817e-34; h = 6.62607015e-34; muN = 5.0507837e-27
R = dict(label="Twin only. No discovery claim. Safety: flames, hot plates and oil combustion are lab/hood tier or tightly limited at home; see notes.")
# ---- (1) optical refrigeration (anti-Stokes) ----
# eta_c(lam) = eta_ext * eta_abs(lam) * lam/lam_f - 1 ; eta_abs = a_r/(a_r + a_b); resonant absorption falls off exponentially to the red (Boltzmann tail)
lam_f = 995e-9; a_b = 4e-4; eta_ext = 0.99; a_peak = 2.0   # /cm at the 1020 nm-class peak (assumed Yb:YLF-like, doped sample)
rows = []
for lam_nm in [960, 990, 1000, 1010, 1020, 1030, 1040, 1050, 1060]:
    lam = lam_nm * 1e-9
    a_r = a_peak * np.exp(-max(lam_nm - 1020.0, 0) / 12.0) * (1.0 if lam_nm >= 1000 else 1.0 / (1 + (1000 - lam_nm) / 30.0)) if lam_nm >= 1000 else a_peak * 0.9
    eta_abs = a_r / (a_r + a_b); eta_c = eta_ext * eta_abs * lam / lam_f - 1.0
    frac = 1 - np.exp(-(a_r + a_b) * 1.0)
    rows.append(dict(pump_nm=lam_nm, absorption_per_cm=float(a_r), eta_abs=float(eta_abs), eta_cooling=float(eta_c), absorbed_fraction_1cm_single_pass=float(frac), net_cooling_per_incident_W=float(frac * eta_c)))
best = max(rows, key=lambda r: r["net_cooling_per_incident_W"])
R["optical_cooling"] = dict(refs="Epstein et al., Nature 377, 500 (1995); Seletskiy et al., Nature Photonics 4, 161 (2010) (Yb:YLF to ~155 K); Doppler limit T_D = hbar Gamma/(2 kB)", model_assumptions="a_b=4e-4/cm, eta_ext=0.99, lam_f=995 nm: ASSUMED Yb:YLF-like values", eta_vs_pump=rows, best=best,
    heat_spot_compare=dict(heat_spot_W=1e-3, cooling_per_incident_W=float(best["net_cooling_per_incident_W"]), incident_pump_needed_W_to_cancel_1mW=float(1e-3 / max(best["net_cooling_per_incident_W"], 1e-9)), reading="In the twin a 1 cm single-pass crystal pumped at the best wavelength (1030 nm in this assumed absorption model) has cooling efficiency 2.4 percent per absorbed photon and absorbs 58 percent, i.e. 1.4 percent net cooling per INCIDENT watt, so cancelling a 1 mW heat spot needs ~0.07 W of class-4 pump (more for a real, non-ideal sample), in a crystal that must sit near the spot: lab tier only, and scattered 1 um light heats the oil more than the crystal cools it. The absorption curve is ASSUMED (Yb:YLF-like), not a fit."),
    doppler=dict(Rb87_T_D_uK=float(hbar * 2*np.pi*6.07e6 / (2*kB) * 1e6), note="Doppler cooling needs isolated atoms in vacuum (lab tier): it cannot cool oil or a droplet; it is NAMED only. Not an analog of anything on the bench."))
# ---- (2) thermal diode + cloak ----
def diode(a_hot, a_cold, dT, T0=300.0, n=400):
    """two segments in series, k1(T)=k0(1+a1 (T-T0)/T0), k2(T)=k0(1+a2 (T-T0)/T0): steady heat flow forward (hot on 1) and reversed."""
    def flux(Th, Tc, a1, a2):
        def f(Tm):  # continuity at junction: integral k1 dT over [Tm,Th] = integral k2 dT over [Tc,Tm] (equal lengths)
            def I(T1, T2, a): return (T2 - T1) + a * ((T2 - T0)**2 - (T1 - T0)**2) / (2 * T0)
            return I(Tm, Th, a1) - I(Tc, Tm, a2)
        Tm = brentq(f, Tc, Th); I1 = (Th - Tm) + a1 * ((Th - T0)**2 - (Tm - T0)**2) / (2 * T0); return I1
    Th, Tc = T0 + dT / 2, T0 - dT / 2
    Qf = flux(Th, Tc, a_hot, a_cold); Qb = flux(Th, Tc, a_cold, a_hot)
    return (Qf - Qb) / Qb
dio = [dict(k_slope_1=a1, k_slope_2=a2, dT_K=dT, rectification=float(diode(a1, a2, dT))) for a1, a2 in [(1.0, -1.0), (2.0, -2.0), (0.5, -0.5)] for dT in [10, 20, 40]]
R["thermal_diode"] = dict(refs="Chang et al., Science 314, 1121 (2006) (mass-loaded nanotube rectifier, ~2-7%)", rows=dio, thermistor_rect_MDE=float(5 * np.sqrt(2) * 0.001 / 20.0), reading="With opposing thermal-conductivity temperature slopes of order 1 per kelvin-ratio (assumed; real oils/solids give k(T) slopes of a few 1e-3/K) the rectification is 2-8% at 10-40 K across the pair; the home measurement (two thermistors, 1 mK, dT 20 K) can detect ~1e-3 rectification, so a thermal diode of ~1% is readily checked; a song-locked rectification change is the candidate and must be compared with the reversed sample.")
def cloak_D(k_s, r1, r2, k_c, k_m=1.0):
    # 2D coated cylinder in a uniform field E: potential phi = cos(theta)*(A r) core, (B r + C/r) shell, (-E r + D/r) matrix (E=1). Match phi and k dphi/dr at r1, r2.
    M = np.array([[r1, -r1, -1/r1, 0],
                  [k_c, -k_s, k_s/r1**2, 0],
                  [0, r2, 1/r2, -1/r2],
                  [0, k_s, -k_s/r2**2, k_m/r2**2]])
    b = np.array([0, 0, -r2, -k_m])
    A, B, C, D = np.linalg.solve(M, b); return D
r1, r2 = 1.0, 2.0
ks_formula = (r2**2 + r1**2) / (r2**2 - r1**2)
ks_scan = np.linspace(0.5, 10, 200); D_scan = [cloak_D(k, r1, r2, 1e-6) for k in ks_scan]
ks_zero = ks_scan[int(np.argmin(np.abs(D_scan)))]
D_no = cloak_D(1.0, r1, r2, 1e-6); D_off10 = cloak_D(ks_formula * 1.1, r1, r2, 1e-6); D_ideal = cloak_D(ks_formula, r1, r2, 1e-6)
R["thermal_cloak"] = dict(refs="Schittny, Kadic, Guenneau, Wegener, PRL 110, 195901 (2013) (bilayer: insulating core + high-conductivity shell in a matrix)", analytic_ks_over_km=float(ks_formula), numeric_scan_ks_at_D0=float(ks_zero), D_dipole_uncloaked=float(D_no), D_dipole_cloaked=float(D_ideal), D_dipole_shell_10pct_off=float(D_off10),
    cloak_residual_fraction_at_10pct_error=float(abs(D_off10 / D_no)), reading="The coated-cylinder solution gives zero external dipole at k_shell/k_matrix = (r2^2+r1^2)/(r2^2-r1^2) = 1.67 for r2 = 2 r1 (matches the numeric scan), and a 10 percent shell error leaves a residual field distortion of ~%.0f percent of the uncloaked one. Around the heat spot/still point the cloak is steady-state conduction only (no convection, no radiation, and the oil convects): the twin states the geometry and measurement (thermal camera of the isotherms outside), not an oil result." % (100 * abs(D_off10 / D_no)))
# ---- (3) thermoacoustics ----
gam, c, p0, rho, cp = 1.4, 343.0, 101325.0, 1.2, 1005.0
Lt = 0.5; f_res = c / (2 * Lt); xs = np.linspace(0.02, 0.48, 24)
rayleigh = np.sin(2 * np.pi * xs / Lt)       # (open-open fundamental) pressure*heat-release coupling ~ sin(2 pi x/L): positive in the lower half
onset = [dict(x_over_L=float(x / Lt), gain_sign="grow" if r > 0 else "damped", relative_gain=float(r)) for x, r in zip(xs, rayleigh)]
T1_per_Pa = 1 / (rho * cp)
pump = [dict(spl_dB=s, p1_Pa=float(2e-5 * 10**(s / 20)), T1_adiabatic_K=float(2e-5 * 10**(s / 20) * T1_per_Pa), stack_dT_max_K=float(2 * 2e-5 * 10**(s / 20) * T1_per_Pa)) for s in [100, 120, 140, 150]]
thermistor_sd = 0.5e-3
R["thermoacoustics"] = dict(refs="Rijke 1859; Rayleigh criterion; Swift, Thermoacoustics (stack heat pumping)", rijke=dict(L_m=Lt, f_res_Hz=float(f_res), best_heater_position_over_L="~0.25 (lower quarter of an open-open tube); no growth for x>L/2", rows=onset),
    pumping=pump, lockin=dict(thermistor_sd_K_per_sample=thermistor_sd, MDE_dT_K_1h_at_1Hz_samples=float(5 * np.sqrt(2) * thermistor_sd / np.sqrt(3600))),
    reading="Heat pumping by sound is real but small in air: the adiabatic temperature swing is p1/(rho cp) = 0.8 mK/Pa, ~1.7 mK at 100 dB and ~0.17 K at 140 dB, so a two-way lock-in (swap stack orientation or drive phase; require the sign of the song-locked temperature difference to flip) has a statistical MDE of ~0.06 mK in an hour with 0.5 mK thermistors, so even 100 dB (up to ~3 mK across an ideal stack) is far above the statistical floor; the limit is systematics (drift, convection, speaker heating), which is why the stack-orientation swap and sign-flip are mandatory; 130+ dB needs a sealed resonator and hearing protection. Rijke oscillation is a self-sustained flame/heater acoustic instability: a heated gauze at L/4; hot elements must be shielded and the tube kept away from the oil.")
# ---- (4) flames ----
def locking(F, df, K=0.0, T=300.0, dt=0.002, noise=0.15):
    """phase model of one flame (f0 = 10 Hz) driven by a modulation of strength F (rad/s) at detuning df (Hz): d phi/dt = 2 pi df - F sin(phi) + noise"""
    n = int(T / dt); phi = 0.0; th = np.zeros(n)
    for i in range(n):
        phi += dt * (2*np.pi*df - F * np.sin(phi)) + np.sqrt(dt) * noise * rng.standard_normal(); th[i] = phi
    ph = np.exp(1j * th); return float(abs(ph.mean())), float(np.std(np.diff(th[::int(0.1/dt)])))
flame_rows = []
for F in [0.0, 0.2, 0.5, 1.0, 2.0, 4.0]:
    r, _ = locking(F, 0.05, T=200.0); flame_rows.append(dict(drive_strength_rad_per_s=F, detuning_Hz=0.05, phase_locking_R=r))
cc = []
for d_mm in [8, 12, 16, 22, 30]:
    K = 6.0 * np.exp(-d_mm / 9.0)            # ASSUMED exponential coupling vs separation (Kitahata-style); in-phase at small d, anti-phase at larger d is an experiment result, not modeled
    for ddf in [0.0, 0.1, 0.3]:
        lock_range = K / (2 * np.pi)
        cc.append(dict(separation_mm=d_mm, coupling_rad_per_s=float(K), detuning_Hz=ddf, locked=bool(abs(ddf) < lock_range), lock_range_Hz=float(lock_range)))
R["flames"] = dict(refs="Tyndall, On Sound (1867) (sensitive flame); Kitahata et al., J. Phys. Chem. A 113, 8164 (2009) (candle-flame oscillation and synchronization)", forced_locking=flame_rows, coupled_candles=cc,
    reading="A flickering flame (~10 Hz) is a noisy limit-cycle oscillator; forced locking appears when the drive strength exceeds the detuning pull (2 pi x 0.05 Hz = 0.31 rad/s) plus noise: phase-locking R is 0.02 at no drive, 0.38 at 0.2 rad/s and 0.99 at 0.5 rad/s. Song/spin/light modulation of flicker is therefore detectable only if it injects ~0.3-0.5 rad/s or more of phase pull at the flicker frequency; a speaker at 10 Hz or a light modulation of the flame's own air supply does that easily and is a KNOWN effect (acoustic and draught forcing), so the candidate must survive a no-song, sham-modulation, and draught-shield control. Coupling parameters are ASSUMED; whether pairs lock in- or anti-phase is an experimental result. Safety: home = ONE small candle pair on a separate stable table, supervised, snuffed after, no oil/solvent within ~1 m, fire extinguisher at hand; larger flames and oil combustion = lab tier in a fume hood.")
# ---- (5) Leidenfrost ----
kv, eta_v, rho_v, Lv, rho_l, g = 0.036, 1.9e-5, 0.35, 2.26e6, 960.0, 9.81     # water vapor near 200-300 C
lid = []
for Rd_mm in [1.0, 2.0, 3.0]:
    for Tp in [250, 300, 400]:
        dT = Tp - 100.0; Rd = Rd_mm * 1e-3
        h = ((eta_v * kv * dT * Rd) / (rho_v * rho_l * g * Lv)) ** 0.25 * 1.0     # lubrication scaling (Biance et al. 2003 form), O(1) prefactor
        A = np.pi * (Rd ** 2) * 1.0; Q = kv * dT * A / h; M = (4/3) * np.pi * Rd**3 * rho_l * 0.55   # puddle-ish mass fraction ASSUMED; sphere-capped
        lid.append(dict(drop_radius_mm=Rd_mm, plate_C=Tp, vapor_gap_um=float(h * 1e6), heat_in_W=float(Q), lifetime_s=float(M * Lv / Q)))
R["leidenfrost"] = dict(refs="Leidenfrost 1756; Biance, Clanet, Quere, Phys. Fluids 15, 1632 (2003) (lifetime/vapor layer); Linke et al., PRL 96, 154502 (2006) (self-propelled drops on a ratchet)", rows=lid,
    reading="The lubrication scaling gives a vapor gap of ~60-70 micrometers and lifetimes of ~10-60 s for 1-3 mm drops on a 250-400 C plate, the right order of magnitude (published mm-scale water drops last of order a minute). Ratchet self-propulsion needs an asymmetric saw-tooth plate; the song bench can test whether a song-locked sound (vapor-film modulation, star-mode oscillations) changes lifetime or speed relative to an identical drop on the same plate, silent vs song, A/B randomized; any lifetime change must be compared with plate-temperature drift (lifetime depends strongly on T). Home tier: water only, on a covered/guarded hot plate with a heat-proof cover and splash guard, no oil. OIL drops: lab tier in a hood only (oil Leidenfrost occurs at temperatures near its flash point and decomposition; smoke and fire hazard); named only.")
# ---- (6) nuclear spin temperature ----
gp = 2.675221874e8; B = [50e-6, 0.01, 1.0, 5.0, 9.4]
sp = [dict(B_T=b, polarization_300K=float(np.tanh(muN * 2.793 * b / (kB * 300.0)))) for b in B]
barnett = [dict(rot_Hz=f, equivalent_field_T_protons=float(2 * np.pi * f / gp), polarization=float(np.tanh(muN * 2.793 * (2 * np.pi * f / gp) / (kB * 300.0)))) for f in [1, 5, 50, 500]]
R["nuclear_spin_temperature"] = dict(refs="Purcell & Pound, Phys. Rev. 81, 279 (1951) (nuclear spin system at negative temperature in LiF by field reversal); Barnett 1915; Chudo/Matsuo (nuclear Barnett effect)", equilibrium_polarization=sp, barnett_equivalent=barnett,
    negative_T_example=dict(P_equilibrium_proton_1T=float(np.tanh(muN * 2.793 * 1.0 / (kB * 300.0))), T_spin_after_inversion_K=-300.0, note="Inverting the field (or a pi pulse) maps P -> -P, i.e. spin temperature T -> -T; population inversion, not a hot gas."),
    reading="Proton polarization at 300 K is 3.4e-6 in 1 T and 1.7e-10 at 50 uT (Earth); a rotation of 50 Hz is equivalent to a proton field of ~1.2 uT (polarization 4e-12): any nuclear Barnett polarization on the bench is far below an NMR/SQUID detection floor, so nuclear spin temperature is a LAB-TIER (partner NMR/low-field NMR) test tied to SPIN-MAG: pre-polarize/invert, measure T1 and the spin-temperature relaxation with and without rotation/song. It is named, not built at home.")
json.dump(R, open("twin-results/heat_control.json", "w"), indent=1, default=float)
print(best); print(R["thermal_diode"]["rows"][:3]); print("cloak", ks_formula, ks_zero, D_no, D_ideal, D_off10)
print(R["thermoacoustics"]["pumping"], R["thermoacoustics"]["lockin"])
print(flame_rows); print([(r["separation_mm"], r["detuning_Hz"], r["locked"]) for r in cc][:9])
print(lid[:4]); print(sp[:3], barnett)
