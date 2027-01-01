#!/usr/bin/env python3
"""LUNAR twin: (1) moonlight as a CONTROL (irradiance, radiation pressure, heating); (2) lunar tide as a known gravity CALIBRATION.
Usage: python lunar.py -> twin-results/lunar.json/.png. Twin only. Numbers derived here from stated constants; ASSUMED values flagged."""
import json, math
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = Path("twin-results"); rng = np.random.default_rng(4460)
S = 1361.0; Rm = 1.7374e6; dm = 3.844e8; c = 2.998e8; g0 = 9.81; GM_m = 4.9028e12; Re = 6.371e6
# ---- (1) moonlight irradiance
E_geom = S*0.12*(Rm/dm)**2                                      # geometric albedo 0.12 x S x (R/d)^2: upper, opposition-like
E_lux = 0.25/93.0                                               # full moon ~0.25 lux; solar-spectrum luminous efficacy ~93 lm/W
E = 0.5*(E_geom + E_lux)
optic = dict(D_m=0.10, f_m=0.30, throughput=0.7)                # focusing optic (lens, or gold-coated mirror/prism ~0.7 mean reflectivity), ASSUMED
P = E*math.pi*(optic["D_m"]/2)**2*optic["throughput"]; img_d = optic["f_m"]*2*math.atan(math.radians(0.52)/2); a = img_d/2
I_focus = P/(math.pi*a**2); F_rad = P/c                           # absorbed light: F = P/c; reflected up to 2P/c
conc = I_focus/E; etendue_limit = 1/math.sin(math.radians(0.26))**2
k_oil, dsig_dT, sigma, alpha_abs = 0.15, -6.5e-5, 0.0206, 1.0     # silicone oil k, dsigma/dT (~ -6.5e-5 N/m/K, typical PDMS), worst case: black absorber
dT = alpha_abs*P/(math.pi*a*k_oil)                               # uniform disc on semi-infinite medium, centre
tau = abs(dsig_dT)*dT/a; F_marangoni = tau*math.pi*a**2          # thermocapillary stress x spot area
res1 = dict(E_geometric_W_m2=E_geom, E_from_lux_W_m2=E_lux, E_used_W_m2=E, note="Full-moon irradiance ~1e-3 to 3e-3 W/m2 (1e5-1e6 times weaker than sunlight). Sources: S=1361 W/m2, lunar geometric albedo ~0.12, R_moon/d; luminous-efficacy check (Kieffer & Stone, AJ 129, 2887 (2005) for lunar radiometry).",
  optic=optic, collected_power_W=P, focal_image_diameter_mm=img_d*1e3, focus_irradiance_W_m2=I_focus, concentration=conc, etendue_max_concentration=etendue_limit,
  radiation_force_N=F_rad, radiation_force_if_reflected_N=2*F_rad, deltaT_K_black_absorber=dT, marangoni_stress_Pa=tau, marangoni_force_N=F_marangoni,
  heating_over_radiation_force_ratio=F_marangoni/F_rad, droplet_weight_N=4.88e-6, radiation_over_weight=F_rad/4.88e-6,
  deltaT_for_1m_aperture_K=dT*100, conclusion="Radiation pressure from focused moonlight is ~1e-13 N (1e-8 of a 1 mm droplet's weight, ~1e4 below the node-trap force resolution). Heating (thermocapillary) is ~1e5 times larger than radiation pressure, so any oddity that follows the moonlight is heat/light until proven otherwise.",
  prereg_rule="A shutter (servo, 17 s ON/OFF, a period different from the 13 s drive lock-in) interrupts the focused light. Anything that tracks the shutter is a thermal/light artifact. Anything that tracks lunar phase (illuminance ~ 0 at new moon) but not the shutter is not light.")
# ---- (2) tides
dm_fac = 1.16                                                    # gravimetric factor (elastic Earth)
a_max = 2*GM_m*Re/dm**3
H = dict(M2=0.2423, S2=0.1128, N2=0.0464, K1=0.1416, O1=0.1005)  # equilibrium tide amplitudes (m), Cartwright-Tayler-Edden; latitude factors NOT applied (<= these)
per_h = dict(M2=12.4206, S2=12.0000, N2=12.6583, K1=23.9345, O1=25.8193, S1=24.0)
dg = {k: dm_fac*2*g0*h/Re/g0 for k, h in H.items()}              # dg/g
res2 = dict(lunar_vertical_tidal_accel_max_m_s2=a_max, lunar_over_g=a_max/g0, constituent_dg_over_g=dg, periods_h=per_h,
  note="Peak lunar tide ~1.1e-7 g; M2 ~9e-8 g (equatorial maximum; mid-latitude values are lower by cos^2(phi) or sin(2phi)). Superconducting gravimeters resolve ~1e-10 g (nGal) and see it at SNR>100.")
f_lin = 0.5; Gam_slope = 0.51
rows = []
for name, sig1 in (("inverted-oil threshold, 1% per reading", 1e-2), ("node-trap sag, jitter-limited per 60 s", 1.63e-9/4.88e-6), ("node-trap sag, ideal 3 um centroid per 60 s", 3.86e-10/4.88e-6)):
    per_hour = sig1/math.sqrt(60 if "60 s" in name else 1); sens = 1.0 if "node" in name else Gam_slope   # threshold ~ g^0.5 so dGamma/Gamma = 0.5 dg/g
    for days in (1, 30, 365, 3650):
        N = days*24; sigA = per_hour/sens*math.sqrt(2/N); rows.append(dict(sensor=name, days=days, sigma_dg_over_g=sigA, MDE_5sigma=5*sigA, M2_over_MDE=dg["M2"]/(5*sigA)))
res2["home_rig_visibility"] = rows
res2["verdict"] = "Not visible at home. Even with ideal white noise the M2 tide (~9e-8 g) sits below the 5-sigma limit after 10 years for the oil-threshold readout, and drift/temperature (24 h) make it worse. The node-trap sag is the more promising readout in principle (see rows) but still needs years of white-noise averaging. Use the tide as a TEMPLATE and a gap statement, not as a measurement."
res2["template"] = dict(rule="A gravity-linked candidate must carry M2 (12.4206 h), O1 (25.8193 h) and K1 (23.9345 h) lines with the tidal amplitude ratios and the lunar-transit phase. Solar thermal sits at S1 24.000 h and S2 12.000 h; sidereal sits at K1's frequency (23.9345 h) but has no M2 or O1.",
  separation_days={"M2 vs S2": 1/abs(1/12.0 - 1/12.4206)/24, "O1 vs K1": 1/abs(1/23.9345 - 1/25.8193)/24, "K1 vs S1 (sidereal vs solar)": 1/abs(1/23.9345 - 1/24.0)/24, "M2 vs N2": 1/abs(1/12.4206 - 1/12.6583)/24},
  moon_discriminators="Tide has a fortnightly (MSf) spring-neap beat with maxima at new AND full moon; moonlight peaks at full moon only (29.53 d). The shutter removes light, not gravity.")
for r in rows: print(r["sensor"], r["days"], "MDE %.2e" % r["MDE_5sigma"], "M2/MDE %.2e" % r["M2_over_MDE"])
# ---- tide-fit twin: inject tide x X on a 24 h thermal nuisance + drift, fit all lines, check separation
def fit_lines(t, y):
    names = list(per_h); cols = [np.ones_like(t), t/t.max()]
    for n in names: w = 2*np.pi/per_h[n]; cols += [np.cos(w*t), np.sin(w*t)]
    X = np.stack(cols, 1); b, *_ = np.linalg.lstsq(X, y, rcond=None); r = y - X@b; cov = np.linalg.inv(X.T@X)*r.var()
    return {n: (math.hypot(b[2+2*i], b[3+2*i]), math.sqrt(cov[2+2*i, 2+2*i])) for i, n in enumerate(names)}
fit_rows = []
for days in (14, 30, 60, 180):
    t = np.arange(0, days*24.0, 1.0); out = []
    for X in (0.0, 1e5):
        accs = {n: [] for n in per_h}
        for _ in range(30):
            y = 3e-3*np.cos(2*np.pi*t/24.0 + 0.4) + 1e-3*np.cos(2*np.pi*t/12.0)*(1 + 0.3*np.cos(2*np.pi*t/(365.25*24)))   # solar thermal S1+S2 nuisance (in dg/g-equivalent units)
            for n in H: y += X*dg[n]*np.cos(2*np.pi*t/per_h[n] + rng.uniform(0, 6.28))
            y += 1e-3*rng.standard_normal(len(t)) + 5e-4*np.cumsum(rng.standard_normal(len(t)))/math.sqrt(len(t))
            fr = fit_lines(t, y)
            for n in per_h: accs[n].append(fr[n][0])
        out.append({n: float(np.median(v)) for n, v in accs.items()})
    fit_rows.append(dict(days=days, null_median_amp=out[0], injected_x1e5_median_amp=out[1], expected_x1e5={n: 1e5*dg[n] for n in H}))
    print(days, "M2 null %.2e inj %.2e (true %.2e)" % (out[0]["M2"], out[1]["M2"], 1e5*dg["M2"]), flush=True)
res2["tide_fit_twin"] = dict(model="hourly series: solar thermal S1 (3e-3) + S2 (1e-3, seasonally modulated) + white 1e-3 + random-walk drift 5e-4; tide injected x1e5 so it is visible; fit M2,S2,N2,K1,O1,S1 plus offset and drift", rows=fit_rows,
  reading="With a 1e5 enhancement the lines separate once the record exceeds their beat periods (table in separation_days); at x1 the tide is ~1e-7 of units that are already limited by 1e-3 noise, so it is invisible. This is the 'gap statement'.")
R = dict(moonlight=res1, tide=res2, label="Twin only; cannot prove new physics. Gold prism = 'focusing optic' (public-safe).")
(OUT/"lunar.json").write_text(json.dumps(R, indent=1, default=float))
fig, ax = plt.subplots(1, 3, figsize=(15, 4))
ax[0].barh(["radiation force\n(focused moonlight)", "thermocapillary force\n(same spot, heat)", "node-trap force resolution\n(ideal, 60 s)", "droplet weight"], [F_rad, F_marangoni, 3.86e-10, 4.88e-6], color=["tab:blue", "tab:red", "gray", "k"]); ax[0].set_xscale("log"); ax[0].set_xlabel("N"); ax[0].set_title("LUNAR control: heat >> light pressure", fontsize=9)
ks_ = list(dg); ax[1].bar(ks_, [dg[k] for k in ks_]); ax[1].set_yscale("log"); ax[1].set_ylabel("dg/g (equatorial max)")
for name, ls in (("inverted-oil 1% readout", 1e-2/0.51/math.sqrt(24*365*10)*math.sqrt(2)*5), ("node-trap jitter-limited", 1.63e-9/4.88e-6/math.sqrt(60)*math.sqrt(2/(24*365*10))*5)): ax[1].axhline(ls, ls="--", label=name+" 5σ, 10 y")
ax[1].legend(fontsize=7); ax[1].set_title("tidal lines vs home-rig 10-year limits", fontsize=9)
d = [r["days"] for r in fit_rows]; ax[2].semilogy(d, [r["null_median_amp"]["M2"] for r in fit_rows], "o-", label="M2 null fit"); ax[2].semilogy(d, [r["injected_x1e5_median_amp"]["M2"] for r in fit_rows], "s-", label="M2 injected x1e5"); ax[2].axhline(1e5*dg["M2"], c="k", ls=":"); ax[2].legend(fontsize=8); ax[2].set_xlabel("days"); ax[2].set_title("tide-line fit twin", fontsize=9)
fig.savefig(OUT/"lunar.png", dpi=110, bbox_inches="tight")
