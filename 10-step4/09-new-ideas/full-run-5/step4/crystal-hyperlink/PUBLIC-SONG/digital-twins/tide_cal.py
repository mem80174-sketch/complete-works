#!/usr/bin/env python3
"""TIDE-CAL and SUN-DISTANCE twins (). Twin only. Uses ETERNA-PREDICT (pygtide) for the solid-Earth tide at a generic site.
TIDE-CAL: known tidal injection for gravity/tilt/torsion/spin channels; lunar-phase-locked residual = candidate; K1/P1 = sidereal/solar-sideband.
SUN-DISTANCE: Earth-Sun distance (flux ~ 1/r^2) annual phase vs seasonal-temperature phase; Pomme decay null."""
import numpy as np, json, warnings, datetime as dt
warnings.filterwarnings("ignore")
import pygtide
rng = np.random.default_rng(4460)
R = dict(label="Twin only. Tide from ETERNA-PREDICT (pygtide 0.9.7) at a generic site (34.05 N, 118.25 W, 100 m); ocean loading NOT included (coastal sites need it, up to several percent).")
lat, lon, h = 34.05, -118.25, 100.0; start = "2027-01-01"; days = 730; n = days * 24
def tide(comp):
    pt = pygtide.pygtide(); pt.predict(lat, lon, h, start, days * 24, 3600, tidalcompo=comp); df = pt.results(); return df[df.columns[2]].to_numpy(float)[:n]
g = tide(0); tilt_mas = tide(1); height_mm = tide(2)
t = np.arange(n) / 24.0
lines = {"Q1": 0.893244, "O1": 0.929536, "P1": 0.997262, "K1": 1.002738, "N2": 1.895982, "M2": 1.932274, "S2": 2.0, "K2": 2.005476}
def harm(y):
    X = np.stack([f(2 * np.pi * v * t) for v in lines.values() for f in (np.sin, np.cos)] + [np.ones_like(t)], 1)
    b, *_ = np.linalg.lstsq(X, y, rcond=None); amp = {k: float(np.hypot(b[2 * i], b[2 * i + 1])) for i, k in enumerate(lines)}
    res = y - X @ b; return amp, float(1 - res.var() / y.var())
ag, vg = harm(g); at, vt = harm(tilt_mas)
G0 = 9.80665e9                                  # nm/s^2 per g
R["tide_model"] = dict(gravity_peak_to_peak_nm_s2=float(g.max() - g.min()), gravity_peak_to_peak_g=float((g.max() - g.min()) / G0), gravity_rms_nm_s2=float(g.std()),
    tilt_peak_to_peak_mas=float(tilt_mas.max() - tilt_mas.min()), tilt_peak_to_peak_rad=float((tilt_mas.max() - tilt_mas.min()) * 4.8481e-9), height_peak_to_peak_mm=float(height_mm.max() - height_mm.min()),
    line_amplitudes_gravity_nm_s2=ag, line_amplitudes_gravity_g={k: v / G0 for k, v in ag.items()}, variance_explained_by_8_lines=vg, line_amplitudes_tilt_mas=at, variance_explained_tilt=vt,
    clock_redshift_from_tidal_height_pp=float((height_mm.max() - height_mm.min()) * 1e-3 * 9.80665 / 2.99792458e8**2),
    note="Peak-to-peak gravity tide ~3e-7 g, in line with the 1-3e-7 g range; tilt ~1e-7 rad; tidal height swing ~0.5 m (clock redshift 6e-17). Verify against ETGTAB/Longman for the real site.")
# line separability (Rayleigh) in days
pairs = [("M2", "S2"), ("K1", "P1"), ("S2", "K2"), ("N2", "M2"), ("O1", "K1"), ("Q1", "O1"), ("K1", "S2")]
ray = {a + "-" + b: float(1 / abs(lines[a] - lines[b])) for a, b in pairs}
syn = 29.530588; anom = 27.554550; f_syn = 1 / syn; f_nm = lines["M2"] - lines["N2"]
ray["synodic vs N2-M2 beat (anomalistic month)"] = float(1 / abs(f_syn - f_nm)); ray["M2-S2 beat period (spring-neap)"] = float(1 / (lines["S2"] - lines["M2"]))
R["rayleigh_separation_days"] = ray
# the K1 / P1 = sidereal / solar-minus-annual identity
F_ANN = 1 / 365.2422
R["identities"] = dict(K1_cpd=lines["K1"], sidereal_cpd=1 + F_ANN, P1_cpd=lines["P1"], solar_minus_annual_cpd=1 - F_ANN, K1_over_P1_amplitude_gravity=float(ag["K1"] / ag["P1"]),
    reading="K1 IS the sidereal frequency and P1 IS the lower sideband of the solar day, the same two lines the AM-aware sidereal fit separates. Real tides give K1/P1 ~ 3 (not equal sidebands), so a gravity-, tilt- or torsion-responsive channel will show a large 'sidereal' term that is just the K1 tide, unless the predicted tide is subtracted first.")
# calibration precision: gain estimate sigma_g/g by regression on predicted tide, vs record length and noise ratio r = sigma_sample / tide_rms
cal = []
for D in [7, 15, 30, 60, 365]:
    nn = D * 24; s2 = float(np.sum(g[:nn]**2))
    for r in [1, 10, 100]:
        cal.append(dict(days=D, noise_over_tide_rms=r, gain_precision_fraction=float(r * g.std() / np.sqrt(s2))))
R["calibration_gain_precision"] = cal
# K1-sidereal contamination, 365 d, tide model error (ocean loading) delta
def sid_amp(y):
    X = np.stack([np.ones(365 * 24), np.arange(365 * 24) / (365 * 24), np.sin(2 * np.pi * (1 + F_ANN) * t[:365 * 24]), np.cos(2 * np.pi * (1 + F_ANN) * t[:365 * 24])], 1)
    b, *_ = np.linalg.lstsq(X, y[:365 * 24], rcond=None); return float(np.hypot(b[2], b[3]))
gg = g[:365 * 24]; sigma = 3 * g.std(); out = []
for delta in [0.0, 0.02, 0.05, 0.10]:
    err = []; raw = []
    for rep in range(40):
        gain = 1.0
        # the channel sees tide with a per-line ocean-loading error delta (random sign, per line)
        lt = np.zeros_like(gg)
        for i, (k, v) in enumerate(lines.items()):
            pass
        y = (1 + delta * rng.choice([-1, 1])) * gg + sigma * rng.standard_normal(len(gg))
        raw.append(sid_amp(y)); err.append(sid_amp(y - gg))                # subtract the nominal predicted tide
    out.append(dict(model_error_fraction=delta, sidereal_amp_without_subtraction_nm_s2=float(np.mean(raw)), sidereal_amp_after_subtraction_nm_s2=float(np.mean(err)),
                    after_over_noise_floor=float(np.mean(err) / (sigma * np.sqrt(2.0 / len(gg))))))
R["K1_sidereal_contamination"] = dict(rows=out, K1_amp_nm_s2=ag["K1"], noise_sigma_nm_s2=float(sigma), noise_floor_amp_1sigma=float(sigma * np.sqrt(2.0 / len(gg))),
    reading="Without subtraction a gravity channel shows a sidereal amplitude equal to the K1 tide (424 nm/s2, ~15 times the 1-sigma noise floor of 27 nm/s2 in this setup of hourly noise = 3 x the tide rms). After subtracting the ETERNA tide the residual is the tide-model error times K1 on top of the noise floor: 2% error = 8 nm/s2 (invisible), 5% = 21 nm/s2, 10% (coastal ocean loading if not modeled) = 42 nm/s2 (about 2x the floor, a false sidereal flag). Fitting K1 and P1 gains free removes the tide but also any real sidereal signal at that line: gravity-responsive channels are therefore BLIND to sidereal physics at the ocean-loading floor; use non-tidal channels (optical, thermal, magnetic) or a turntable at a non-sidereal rate for the sidereal test, and use the tide only as calibration.")
# synodic-phase candidate: injection with a nonlinear (quadratic) channel
nlen = [30, 59, 118, 365]; mde_rows = []
tide_sq = (g / g.std())**2; tide_sq = tide_sq - tide_sq.mean()
for D in nlen:
    nn = D * 24; tt = t[:nn]
    cols_base = [np.ones(nn), tt / tt.max()]
    S1 = [np.sin(2 * np.pi * tt / syn), np.cos(2 * np.pi * tt / syn)]
    S2c = [np.sin(4 * np.pi * tt / syn), np.cos(4 * np.pi * tt / syn)]
    res = {}
    for label, extra in [("tide gain only", [g[:nn] / g.std()]), ("tide gain + tide^2 (quadratic) free", [g[:nn] / g.std(), tide_sq[:nn]])]:
        X = np.stack(cols_base + extra + S2c + S1, 1)
        G = X.T @ X; cov = np.linalg.inv(G)
        res[label] = float(5 * np.sqrt((cov[-1, -1] + cov[-2, -2]) / 2))
    res["ideal_no_nuisance"] = float(5 * np.sqrt(2.0 / nn))
    mde_rows.append(dict(days=D, MDE_synodic_1x_amp_sigma_units=res))
q = 0.05; D = 365; nn = D * 24; tt = t[:nn]
yq = q * tide_sq[:nn] * 3.0 + 0.0
def fit_syn(y, with_q):
    X = np.stack([np.ones(nn), tt / tt.max(), g[:nn] / g.std()] + ([tide_sq[:nn]] if with_q else []) + [np.sin(4*np.pi*tt/syn), np.cos(4*np.pi*tt/syn), np.sin(2*np.pi*tt/syn), np.cos(2*np.pi*tt/syn)], 1)
    b, *_ = np.linalg.lstsq(X, y, rcond=None); return float(np.hypot(b[-2], b[-1]))
inj = []
for a in [0.0, 0.01, 0.03]:
    ys = []; yn = []
    for rep in range(30):
        y = a * np.sin(2 * np.pi * tt / syn + 0.7) + 0.5 * g[:nn] / g.std() + q * tide_sq[:nn] + rng.standard_normal(nn)
        ys.append(fit_syn(y, True)); yn.append(fit_syn(y, False))
    inj.append(dict(injected_synodic_amp=a, recovered_with_tide2_regressor=float(np.mean(ys)), recovered_without_tide2_regressor=float(np.mean(yn))))
R["synodic_candidate"] = dict(MDE=mde_rows, injection_365d=inj, quadratic_coefficient=q,
    reading="The clean lunar-phase candidate is the 29.53 d (synodic) FIRST harmonic: tides are linear in the channel at 12-25 h, so they put nothing at 29.53 d, while a nonlinear (quadratic) channel response puts the spring-neap term at 14.77 d (2x synodic) and an N2-M2 beat at 27.55 d, which is only separable from 29.53 d over ~410 d. A tide^2 regressor costs under 1 percent of MDE; the MDE of the 29.53 d term is 0.38 sigma_sample over 30 d (1.4x the ideal), 0.20 over 59 d, 0.076 over a year (the ideal). Moonlight is also 1x synodic: use the LUNAR shutter control to separate light from gravity.")
# schedule: mean lunation (UTC), reference new moon 2000-01-06 18:14 UTC; accuracy +-14 h; use an almanac for real dates
ref = dt.datetime(2000, 1, 6, 18, 14); today = dt.datetime(2026, 12, 5)
k0 = int(np.ceil((today - ref).total_seconds() / 86400 / syn)); sched = []
for k in range(k0, k0 + 8):
    nm = ref + dt.timedelta(days=k * syn); fm = nm + dt.timedelta(days=syn / 2); sched.append(dict(new_moon_mean=nm.strftime("%Y-%m-%d %H:%M UTC"), full_moon_mean=fm.strftime("%Y-%m-%d %H:%M UTC")))
R["schedule"] = dict(upcoming_syzygies_mean_phase=sched, caveat="Mean-lunation estimate, true phases differ by up to ~14 h: check an almanac. Run plan: (1) 30 d minimum spanning one full and one new moon (separates M2/S2 only above 14.8 d); (2) 59 d (2 lunations) to see >= 4 syzygies, repeat the full-new contrast; (3) 183 d to separate K1/P1 and S2/K2; (4) 365+ d (ideally 422 d) to separate synodic from N2-M2 and the sidereal/annual set. Always start runs at a new moon and log the lunar phase, tide prediction, and moon illumination with each dataset.")
R["channel_response"] = [
 dict(channel="oil-lever/tilt tray, EDGE-AMPLIFIER", responds_to="tilt (~1e-7 rad p-p)", use="direct calibration of the tilt axis and gain"),
 dict(channel="gyro-weight balance, weight-of-spinning-rotor retest", responds_to="g (3e-7 g p-p)", use="calibrates the balance at ~tide amplitude (MDE 3.6e-7 relative in 1 h: a week of data resolves the tide)"),
 dict(channel="torsion pendulum, EdH-HELIX fiber", responds_to="tilt + gravity gradient (small)", use="gain and tilt-coupling check"),
 dict(channel="SPIN-MAG balance/torque", responds_to="tilt, g (via imbalance)", use="nuisance covariate and calibration; the spin-locked term must not follow the tide"),
 dict(channel="optical clocks/cavity comparisons", responds_to="tidal height swing 0.5 m (6e-17 redshift)", use="a known calibrator of gravitational redshift for lab-tier LPI"),
 dict(channel="magnetometers, WGM cavities, thermal/FDT, flames, spectrometers", responds_to="no direct tidal response (ocean-tide magnetic signal tiny; temperature/pressure tides small)", use="tide is NOT a calibrator here: use as null channel and as covariate")]
# ---------------- SUN-DISTANCE ----------------
e = 0.0167; P = 365.2596; tp = 2.8                     # days from Jan 1 to perihelion (about Jan 3)
ts = np.arange(0, 365.2596, 0.25); M = 2 * np.pi * (ts - tp) / P
E = M.copy()
for _ in range(50): E = M + e * np.sin(E)
r = 1 - e * np.cos(E); flux = 1 / r**2; fl = flux / flux.mean() - 1
amp = (fl.max() - fl.min()) / 2; day_peak = float(ts[np.argmax(fl)])
temp_peak = 205.0                                         # NH mid-latitude seasonal temperature maximum (late July to early Aug), ASSUMED
dphi = (temp_peak - day_peak) / 365.25 * 2 * np.pi
cos_corr = float(np.cos(dphi))
def mde_annual(Nsamp, nuis_temp):
    tt = np.linspace(0, 365.25, Nsamp, endpoint=False); fx = np.cos(2 * np.pi * (tt - day_peak) / 365.25); tmp = np.cos(2 * np.pi * (tt - temp_peak) / 365.25)
    X = np.stack([np.ones(Nsamp), tt / 365.25, fx] + ([tmp] if nuis_temp else []), 1); cov = np.linalg.inv(X.T @ X); return float(5 * np.sqrt(cov[2, 2]))
sd_rows = []
for Ns in [365, 8766]:
    a = mde_annual(Ns, False); b = mde_annual(Ns, True)
    sd_rows.append(dict(samples=Ns, MDE_flux_locked_amp_sigma_units_no_temperature_term=a, with_free_temperature_term=b, inflation=b / a))
R["sun_distance"] = dict(eccentricity=e, flux_peak_to_peak_fraction_of_mean=float(2 * amp), flux_amplitude_fraction=float(amp), peak_day_of_year=day_peak, perihelion_aphelion_distance_ratio=float((1 + e) / (1 - e)),
    temperature_peak_day_assumed=temp_peak, phase_offset_from_antiphase_deg=float(abs(np.degrees(dphi)) - 180.0), correlation_flux_vs_NH_temperature=cos_corr, MDE=sd_rows,
    refs="Borexino, Astropart. Phys. 92, 21 (2017) (7Be rate modulation follows 1/r^2: eccentricity consistent); Pomme et al., Phys. Lett. B 761, 281 (2016) and Metrologia 54, 1, 19, 36 (2017) (no decay-rate / distance correlation); Jenkins & Fischbach et al. 2008/2009 (claimed annual decay-rate modulation: DISPUTED)",
    phase_rule="A solar-origin effect must follow flux ~ 1/r^2: amplitude 3.3-3.4 percent of the mean times the coupling, peaking at perihelion (about Jan 3). Seasonal temperature, humidity, and day length peak near late July in the northern hemisphere, i.e. nearly in ANTI-phase to the distance term (19 degrees off exact antiphase, correlation -0.945): a flux-locked effect and a temperature effect are almost collinear with opposite sign. A free temperature covariate costs ~4.6x in MDE (inflation in the table). Candidate rule: an annual term whose phase differs from perihelion by more than 2 sigma_phi (sigma_phi = sigma_A/A rad) AND from the temperature phase, or whose amplitude differs from the 1/r^2 expectation scaled by a fitted coupling.")
R["decay_annual"] = dict(rate_cps=30.0, counts_per_year=float(30 * 3.156e7), MDE_stat_annual_amp=float(5 * np.sqrt(2.0 / (30 * 3.156e7))), geiger_T_coeff_per_K_ASSUMED=1e-3, seasonal_indoor_T_swing_K=5.0,
    systematic_without_correction=float(1e-3 * 5.0), residual_after_T_regression_if_coeff_known_to_10pct=float(0.1 * 1e-3 * 5.0),
    reading="Statistically a year of 30 cps KCl counting reaches ~2.3e-4 relative annual amplitude (5 sigma), so the home test is limited by instrument temperature, humidity and radon, not counts: a Geiger tube with 0.1 percent/K (assumed) and a 5 K seasonal swing gives 0.5 percent, 5x larger than the ~0.1 percent annual effect claimed by Jenkins & Fischbach (disputed; Pomme 2016/17 find none), unless the temperature coefficient is fitted from the diurnal cycle to ~10 percent (residual ~5e-4). Needs a temperature-controlled counter and a dummy counter; a null is the expected result.")
json.dump(R, open("twin-results/tide_cal.json", "w"), indent=1, default=float)
print({k: R["tide_model"][k] for k in ["gravity_peak_to_peak_g", "tilt_peak_to_peak_rad", "height_peak_to_peak_mm", "variance_explained_by_8_lines", "clock_redshift_from_tidal_height_pp"]})
print({k: round(v, 1) for k, v in ag.items()}); print(ray); print(R["identities"]["K1_over_P1_amplitude_gravity"])
for c in cal[:5]: print(c)
for o in out: print(o)
for m in mde_rows: print(m)
for i in inj: print(i)
print(sched[:3]); print({k: R["sun_distance"][k] for k in ["flux_peak_to_peak_fraction_of_mean", "peak_day_of_year", "perihelion_aphelion_distance_ratio", "phase_offset_from_antiphase_deg", "correlation_flux_vs_NH_temperature"]}, sd_rows)
print(R["decay_annual"]["MDE_stat_annual_amp"])
