#!/usr/bin/env python3
"""LPI-ANNUAL + CLOCK-MOVE + home Sagnac demo (). Twin only. Home tier cannot reach the needed level: demo/calibration only.
Lab tier: projected bounds from ASSUMED clock stabilities (stated)."""
import numpy as np, json
from scipy.stats import norm
rng = np.random.default_rng(4460)
GMs = 1.32712440018e20; AU = 1.495978707e11; c = 2.99792458e8; e = 0.0167; g0 = 9.80665
R = dict(label="Twin only. Home tier: demo/calibration. Lab tier: projections from assumed stabilities. A null is the expected result (every published test so far is null).")
# ---------------- LPI-ANNUAL ----------------
U0 = GMs / AU / c**2; dU_pp = U0 * 2 * e / (1 - e**2); dU_amp = dU_pp / 2
bounds = {"Ashby 2007 PRL 98, 070802 (H maser vs Cs fountains, 7 yr)": (0.1e-6, 1.4e-6, "|beta_H - beta_Cs|"),
          "Guena 2012 PRL 109, 080801 (Rb vs Cs fountains, 14 yr)": (0.11e-6, 1.04e-6, "beta_Rb - beta_Cs"),
          "Peil 2013 PRA 87, 010102 (continuously running clocks, 1.5 yr)": (-1.6e-6, 1.3e-6, "beta_Rb - beta_Cs; also beta_Rb - beta_H = (-2.7 +- 4.9)e-7")}
def mde_amp(sig_y_tau, tau_s, T_s, duty=1.0): return 5 * np.sqrt(2.0) * sig_y_tau / np.sqrt(duty * T_s / tau_s)      # 5-sigma sinusoid amplitude, white-FM noise at the averaging time tau
home = []
for name, sig_1h in [("droplet WGM vs Rb, 1 mK control", np.hypot(2.5e-4 * 1e-3, 2e-11 / np.sqrt(3600.0))), ("droplet WGM vs Rb, 10 uK control", np.hypot(2.5e-4 * 1e-5, 2e-11 / np.sqrt(3600.0))),
                     ("ideal Rb-disciplined reference only (3e-13 floor)", 3e-13)]:
    a = mde_amp(sig_1h, 3600.0, 365.25 * 86400); home.append(dict(config=name, sigma_y_1h=float(sig_1h), annual_amp_MDE=float(a), beta_diff_MDE=float(a / dU_amp), orders_weaker_than_1e6_bound=float(np.log10(a / dU_amp / 1e-6))))
lab = []
for name, s1, floor in [("Sr/Yb optical clock pair, white FM 3e-16/sqrt(tau), 50 pct uptime", 3e-16, 0.0), ("same with 1e-17 annual systematic floor (blackbody/lattice temperature)", 3e-16, 1e-17)]:
    a_stat = mde_amp(s1 / np.sqrt(86400.0), 86400.0, 365.25 * 86400, duty=0.5); a = np.hypot(a_stat, 5 * floor)
    lab.append(dict(config=name, annual_amp_MDE=float(a), beta_diff_MDE=float(a / dU_amp), improvement_over_1e6=float(1e-6 / (a / dU_amp))))
tp = 2.75; temp_peak = 205.0
tt = np.linspace(0, 365.25, 8766, endpoint=False); fx = np.cos(2 * np.pi * (tt - tp) / 365.25); tm = np.cos(2 * np.pi * (tt - temp_peak) / 365.25)
X = np.stack([np.ones_like(tt), tt / 365.25, fx, tm], 1); cov = np.linalg.inv(X.T @ X); X0 = X[:, :3]; cov0 = np.linalg.inv(X0.T @ X0)
R["lpi_annual"] = dict(refs="Ashby et al., PRL 98, 070802 (2007); Guena et al., PRL 109, 080801 (2012); Peil et al., PRA 87, 010102 (2013); Will 2006 (Living Rev. Relativity) for the beta parameterization: d nu/nu = (1+beta) dU/c^2",
    U_over_c2=float(U0), DeltaU_over_c2_peak_to_peak=float(dU_pp), DeltaU_over_c2_amplitude=float(dU_amp), published_bounds={k: dict(value=v[0], sigma=v[1], quantity=v[2]) for k, v in bounds.items()},
    note="GM_sun/(r c^2) = 9.87e-9; the 1.67 percent eccentricity swing is 3.30e-10 peak-to-peak (1.65e-10 amplitude, as in Guena 2012); potential is maximal at perihelion (about Jan 3).",
    home_twin=home, lab_projection=lab, phase_trap=dict(inflation_with_free_temperature_covariate=float(np.sqrt(cov[2, 2] / cov0[2, 2])), reading="Peil et al. note the LPI phase is close to the seasonal cycle: the potential peaks at perihelion (Jan 3) and NH seasonal temperature peaks ~19 degrees away from exact antiphase, so a free temperature term costs ~4.6x in amplitude sensitivity. Environmental covariates (temperature, humidity, pressure) must be logged for BOTH clocks; a differential comparison cancels common-mode terms."),
    reading="Local position invariance (Einstein equivalence principle): the gravitational redshift should be (1+beta) dU/c^2 with beta the same for every clock type. The annual swing of the solar potential (3.3e-10 peak to peak) is the largest cheap modulation available. A null means no composition dependence at the 1e-6 level in beta (not that space-time 'bending' is absent: the redshift itself, beta = 0, is confirmed); a candidate would be a violation of the equivalence principle. HOME: the twin MDE is beta ~ 115 (droplet WGM vs Rb, 1 mK) to ~1 (10 uK), i.e. 8 to 6 orders weaker than the 1e-6 published bounds: demo/calibration only. LAB: optical clocks with assumed 3e-16/sqrt(tau) projected to beta MDE of ~3e-9 statistically, ~3e-7 with a 1e-17 (1 sigma) annual systematic floor (5 sigma = 5e-17), i.e. 3x to 300x past the 1e-6 bound IF the assumed stability and a clean annual systematic budget hold (not a measurement).")
# ---------------- CLOCK-MOVE ----------------
k_h = g0 / c**2
rows_h = []
for h_a in [0.001, 0.33, 1.0, 10.0]:
    for T in [1e5, 1e6, 1e7]:
        for s1 in [3e-16, 1e-15]:
            a = mde_amp(s1, 1.0, T); rows_h.append(dict(modulation_amplitude_m=h_a, signal_per_unit_beta=float(k_h * h_a), integration_s=T, sigma_y_1s=s1, amp_MDE=float(a), beta_diff_MDE=float(a / (k_h * h_a))))
v_rows = [dict(v_m_s=v, time_dilation_fraction=float(v**2 / (2 * c**2))) for v in [1, 3, 10, 30]]
G = 6.674e-11
src = []
for name, M, d in [("lead 100 kg at 0.3 m", 100, 0.3), ("tungsten 100 kg at 0.1 m", 100, 0.1), ("lead 1000 kg at 0.5 m", 1000, 0.5)]:
    Up = G * M / d / c**2; src.append(dict(source=name, newtonian_potential_over_c2=float(Up), ratio_to_1m_height_shift=float(Up / k_h), alphaYukawa_MDE_with_1e19_amp=float(1e-19 / Up)))
# phase offsets and pattern look-elsewhere
def pattern_threshold(N_patterns, N_phases, alpha_g=0.0027):
    N = N_patterns * N_phases; return float(norm.isf(alpha_g / N / 2))
pat = []
for n_song, n_spin, n_mat, n_phase in [(2, 2, 1, 1), (2, 2, 3, 4), (2, 2, 3, 8)]:
    Np = n_song * n_spin * n_mat; pat.append(dict(song=n_song, spin=n_spin, materials=n_mat, phases=n_phase, trials=Np * n_phase, z_local_for_global_3sigma=pattern_threshold(Np, n_phase), z_local_for_global_5sigma=pattern_threshold(Np, n_phase, 5.7e-7)))
# unknown-phase detection: amplitude of I/Q (2-dof) vs known-phase (1-dof): extra threshold cost
z1 = norm.isf(0.0027 / 2); a2 = float(np.sqrt(-2 * np.log(0.0027))); R["clock_move"] = dict(
    refs="Chou et al., Science 329, 1630 (2010) (Al+ ion clocks: 33 cm height, ~10 m/s velocity); Bothwell et al., Nature 602, 420 (2022) (redshift across mm within one Sr sample); Will 2006",
    height=dict(shift_per_m=float(k_h), rows=rows_h, reading="Moving a clock by 1 m changes its frequency by only 1.1e-16, about 1.5e6 times LESS than the annual solar-potential swing, so a height-modulation LPI test is less sensitive in beta than the annual one at equal stability (table: beta MDE ~1e-2 to 1e-1 at 1 m): its merits are lock-in at a chosen frequency (no 1/f and no seasonal systematics), sign reversals and arbitrary phases, and calibration of each clock's absolute redshift; single-sample mm-scale comparisons (Bothwell 2022) remove the clock-to-clock transfer."),
    velocity=dict(rows=v_rows, reading="Time dilation v^2/2c^2: 5.6e-16 at 10 m/s (Chou 2010), 5e-18 at 1 m/s: quadratic in v (so a drive at f_m shows at 2 f_m): a known term to subtract, and a test of Lorentz invariance for composition-dependent coefficients."),
    source_mass=dict(rows=src, reading="The Newtonian potential of a lab source mass is ~1e-25 of c^2: ~1e-9 of a 1 m height shift. A lead/tungsten near-far modulation therefore tests only an EXOTIC short-range, composition- or density-dependent coupling of the clock transition itself (a Yukawa/chameleon-like scalar), not general relativity; with an assumed 1e-19 amplitude floor the allowed coupling strength is > ~1e5 of gravity unless the scalar couples directly to alpha (then compare with the d_e bounds of Kennedy 2020)."),
    predicted_vs_residual="Predicted drift (every term subtracted before looking for a residual): gravitational redshift g h/c^2 per clock; second-order Doppler v^2/2c^2; blackbody and lattice shifts from the thermometers; tidal height 6e-17 (TIDE-CAL); annual potential 1.65e-10 amplitude; magnetic Zeeman from the field logs. Residual = measured differential ratio minus the sum, at the modulation frequency and its harmonics, I and Q components.",
    patterns=pat, unknown_phase=dict(z_known_phase_global_3sigma=float(z1), z_unknown_phase_rayleigh_global_3sigma_amp_in_sigma_units=a2, reading="An unknown phase costs a modest threshold increase (2-dof Rayleigh amplitude threshold 3.4 vs 3.0 for a single known phase); the pattern grid (song x spin x material x phase) multiplies trials, see rows."))
# ---------------- Sagnac ----------------
OmE = 7.2921159e-5; lat = np.radians(34.05)
sag = []
for Rl, L in [(0.05, 100.0), (0.10, 1000.0), (0.15, 3000.0)]:
    lam = 1.55e-6; K = 2 * np.pi * L * 2 * Rl / (lam * c)
    phi = K * OmE * np.sin(lat)
    for phase_noise in [1e-5, 1e-6]:
        Omin_1h = phase_noise / K / np.sqrt(3600.0)
        sag.append(dict(loop_radius_m=Rl, fiber_length_m=L, scale_factor_rad_per_rad_s=float(K), earth_vertical_phase_rad=float(phi), phase_noise_rad_per_rtHz=phase_noise, rate_resolution_1h_rad_s=float(Omin_1h), earth_vertical_SNR_1h=float(OmE * np.sin(lat) / Omin_1h)))
R["sagnac_home"] = dict(earth_rate_deg_per_h=float(np.degrees(OmE) * 3600), earth_rate_rad_s=OmE, vertical_component_at_lat_34=float(OmE * np.sin(lat)), horizontal_component=float(OmE * np.cos(lat)), rows=sag,
    reading="A fibre-optic Sagnac loop (10 cm radius, 1 km, 1.55 um) turns Earth's rotation into 1.1e-4 rad of vertical-axis phase (15.04 deg/h x sin 34 deg = 8.4 deg/h); with 1e-6 rad/rtHz phase noise it resolves ~6e-9 rad/s in 1 h: Earth's rate is a ~7000-sigma signal, a robust DEMO and CALIBRATION of the rotation channel (flip the loop 180 degrees about the vertical or about the horizontal axis to remove bias drift: the Earth-rate term flips sign, bias does not). It is not an LPI test; use it to calibrate SPIN turntable rates, check loop tilt against Earth axis, and verify the sidereal turntable analysis. Typical hobby bias drift of ~0.01 deg/h is ~1e-3 of the Earth rate, so only flips give a clean number.")
json.dump(R, open("twin-results/lpi_clock.json", "w"), indent=1, default=float)
print(U0, dU_pp, dU_amp); print(home); print(lab); print(R["lpi_annual"]["phase_trap"]["inflation_with_free_temperature_covariate"])
print([r for r in rows_h if r["integration_s"] == 1e6 and r["sigma_y_1s"] == 3e-16]); print(v_rows); print(src); print(pat, a2, z1)
for s in sag[:6]: print(s)
