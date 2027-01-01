#!/usr/bin/env python3
"""PREFERRED-FRAME test (), FRINGE label. Extension of SHADOW-SEARCH and DRIVE-RESPONSE: if signaling worked, time messages would become possible (Tolman 1917, 'tachyonic antitelephone', from memory: The Theory of the Relativity of Motion). Valentini's argument (from memory except where noted): in pilot-wave non-equilibrium, signaling defines an absolute simultaneity (a preferred frame), so a residual would be tied to a frame (the CMB frame is the natural candidate), and would modulate with the sidereal day and the annual velocity.
Any drive-response or Sorkin residual is passed through the EXTRA-FORCES sidereal pipeline (AM-aware fit; Herrmann et al 2009, PRD 80, 105011 style). Twin only. No numbers invented: the CMB-dipole velocity and direction are from the arXiv:2403.14580 table (369.8 km/s, l = 264.02 deg, b = 48.253 deg)."""
import numpy as np, json, os
rng = np.random.default_rng(4460)
HERE = os.path.dirname(os.path.abspath(__file__)); R = {}
F_SID = 366.2422 / 365.2422; F_ANN = 1 / 365.2422
def sc(t, f): return [np.sin(2 * np.pi * f * t), np.cos(2 * np.pi * f * t)]
def cols(t, variant):
    base = [np.ones_like(t), t / t.max()] + sc(t, F_ANN) + sc(t, 1.0) + sc(t, 2.0)
    return (np.array(base + sc(t, F_SID)).T, len(base)) if variant == "naive" else (np.array(base + sc(t, 1.0 - F_ANN) + sc(t, F_SID)).T, len(base) + 2)
def fit_sid(y, t, variant):
    X, k = cols(t, variant); b, *_ = np.linalg.lstsq(X, y, rcond=None); u = b[-2:]; amp_u = float(np.hypot(*u))
    if variant == "am":
        l = b[-4:-2]; c1, s1 = b[2 + 2 + 0], b[2 + 2 + 1]                                        # carrier at 1 cpd: indices after [1, t, ann_s, ann_c]
        car = b[6:8]; th = np.arctan2(car[1], car[0])                                          # carrier phase from (sin, cos) coefficients
        # AM prediction for the upper sideband = conj-rotated lower sideband; excess = U - pred
        Lc = l[1] + 1j * l[0]; Uc = u[1] + 1j * u[0]; pred = np.conj(Lc) * np.exp(2j * (np.pi / 2 - th)) if False else None
        return amp_u, (l, u)
    return amp_u, (None, u)
# --- sidereal vs solar vs annual twin (365 d, hourly) ---
n = 365 * 24; t = np.arange(n) / 24.0
def sim(case, a):
    y = rng.standard_normal(n)
    if case == "sidereal": y = y + a * np.sin(2 * np.pi * F_SID * t + 0.9)
    elif case == "solar_with_envelope": y = y + a * (1 + 0.3 * np.cos(2 * np.pi * F_ANN * t + 1.0)) * np.sin(2 * np.pi * t + 0.4)
    elif case == "annual_only": y = y + a * np.sin(2 * np.pi * F_ANN * t + 0.2)
    return y
# AM-aware statistic: lower-sideband-predicted excess. With carrier phase known, an AM term gives U = conj(L) rotated; use direct least squares with the constraint instead:
def am_constrained(y):
    # step 1: carrier at 1 cpd from a base fit; step 2: envelope regressors = carrier_series x (sin, cos of annual), 2 free envelope parameters (not 4), plus sidereal
    car = sc(t, 1.0); ann = sc(t, F_ANN); B = np.array([np.ones(n), t / t.max()] + ann + car + sc(t, 2.0)).T; b0, *_ = np.linalg.lstsq(B, y, rcond=None)
    cs = b0[4] * car[0] + b0[5] * car[1]
    X = np.array([np.ones(n), t / t.max()] + ann + car + sc(t, 2.0) + [cs * ann[0], cs * ann[1]] + sc(t, F_SID)).T; b, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ b; cov = np.linalg.inv(X.T @ X) * res.var(); u = b[-2:]
    sig = np.sqrt((cov[-2, -2] + cov[-1, -1]) / 2); return float(np.hypot(*u)), float(sig)
def naive(y):
    X = np.array([np.ones(n), t / t.max()] + sc(t, F_ANN) + sc(t, 1.0) + sc(t, 2.0) + sc(t, F_SID)).T; b, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ b; cov = np.linalg.inv(X.T @ X) * res.var(); u = b[-2:]
    return float(np.hypot(*u)), float(np.sqrt((cov[-2, -2] + cov[-1, -1]) / 2))
rows = []
for case, a in (("null", 0.0), ("sidereal", 0.15), ("sidereal", 0.4), ("solar_with_envelope", 50.0), ("solar_with_envelope", 100.0), ("annual_only", 0.3)):
    zn = []; za = []; an = []; aa = []
    for _ in range(40):
        y = sim("null" if case == "null" else case, a); an_, sn = naive(y); aa_, sa = am_constrained(y); zn.append(an_ / sn); za.append(aa_ / sa); an.append(an_); aa.append(aa_)
    rows.append(dict(case=case, amplitude=a, naive_sidereal_amp_mean=float(np.mean(an)), naive_z_mean=float(np.mean(zn)), am_aware_sidereal_amp_mean=float(np.mean(aa)), am_aware_z_mean=float(np.mean(za))))
    print(rows[-1], flush=True)
R["sidereal_pipeline_check"] = dict(label="365 d hourly, unit white noise; amplitudes in units of the sample sigma", rows=rows,
    reading="A solar-day signal with a seasonal envelope gives a large FALSE sidereal amplitude in the naive fit, but not in the envelope-aware (product-regressor) fit; a true sidereal term is recovered by both. The residual of a drive-response or Sorkin series is therefore checked ONLY with the envelope-aware fit, or with a turntable at a non-solar rate (preferred).")
# --- CMB-frame prediction (vector effect along the CMB dipole direction) ---
l, b = np.radians(264.02), np.radians(48.253)
g = np.array([np.cos(b) * np.cos(l), np.cos(b) * np.sin(l), np.sin(b)])
# galactic -> equatorial J2000 rotation (standard matrix)
M = np.array([[-0.0548755604, -0.8734370902, -0.4838350155], [0.4941094279, -0.4448296300, 0.7469822445], [-0.8676661490, -0.1980763734, 0.4559837762]])
eq = M.T @ g if False else np.linalg.inv(M) @ g
ra = float(np.degrees(np.arctan2(eq[1], eq[0])) % 360); dec = float(np.degrees(np.arcsin(eq[2])))
lat = np.radians(34.05)                                                                       # generic site latitude (same as TIDE-CAL); change for the real site
axes = {"vertical": (np.cos(lat), np.sin(lat)), "horizontal_north": (-np.sin(lat), np.cos(lat))}
dr = np.radians(dec)
pred = {}
pred["vertical_axis"] = dict(sidereal_modulation_fraction_of_v=float(np.cos(lat) * np.cos(dr)), constant_part_fraction_of_v=float(np.sin(lat) * np.sin(dr)))
pred["horizontal_north_axis"] = dict(sidereal_modulation_fraction_of_v=float(np.hypot(-np.sin(lat) * np.cos(dr), 0.0) + 0), constant_part_fraction_of_v=float(np.cos(lat) * np.sin(dr)))
pred["horizontal_east_axis"] = dict(sidereal_modulation_fraction_of_v=float(np.cos(dr)), constant_part_fraction_of_v=0.0)
v_cmb = 369.8; v_earth = 29.78
R["cmb_frame_prediction"] = dict(cmb_dipole_velocity_km_s=v_cmb, cmb_l_b_deg=[264.02, 48.253], ra_dec_deg_J2000=[ra, dec], lab_latitude_deg=34.05, axes_prediction=pred,
    annual_velocity_modulation=dict(earth_orbital_speed_km_s=v_earth, fraction_of_cmb_speed=float(v_earth / v_cmb), note="the annual term adds the Earth's orbital velocity (29.78 km/s, standard value) to the CMB-frame velocity: a ~8 percent annual modulation of the speed, phase set by the angle between the orbit and the dipole direction; SUN-DISTANCE/LPI-ANNUAL phase templates are NOT valid here (this is a velocity, not a 1/r^2 flux or potential), so an annual signal with this vector phase is the frame signature, one with the flux phase is solar."),
    note="The amplitude of any effect is unknown (no model); the test is the PHASE and the three-frequency pattern (sidereal, solar, annual), with look-elsewhere over 3 axes x 3 frequencies. Valentini-type preferred-frame signaling would be fixed to the sidereal pattern, an ordinary EM pickup to solar/daytime, a thermal leak to solar/annual-flux.")
R["look_elsewhere_trials"] = 3 * 3
R["citations_status"] = dict(Tolman_1917="from memory, UNVERIFIED (The Theory of the Relativity of Motion; the tachyonic-antitelephone argument is usually credited to Tolman 1917 and Bell's relativity-of-simultaneity chain)", Valentini_preferred_frame="Valentini 1991 PLA 156/158 and 2002 PLA 297, 273 verified by title/abstract; the explicit preferred-frame statement is from memory, UNVERIFIED", Herrmann_2009="PRD 80, 105011 as cited in extra_forces (from earlier session)", CMB_dipole="arXiv:2403.14580 table (read)")
json.dump(R, open(os.path.join(HERE, "twin-results", "preferred_frame.json"), "w"), indent=1, default=float); print(R["cmb_frame_prediction"]["ra_dec_deg_J2000"], pred)
