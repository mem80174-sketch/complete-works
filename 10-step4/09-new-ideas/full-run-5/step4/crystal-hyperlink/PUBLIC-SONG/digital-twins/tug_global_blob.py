#!/usr/bin/env python3
"""TUG-OF-WAR (exact tidal redshift), GLOBAL-NET (coincidence false-alarm scaling), BLOB-MAP (geometry limits of accelerator beams for mantle structure). Twin/calculation only."""
import numpy as np, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); c = 299792458.0; R = 6.371e6; R_ = {}
GM = dict(moon=4.9028e12, sun=1.32712e20); d = dict(moon=3.844e8, sun=1.496e11)
phi = {k: GM[k] * R**2 / d[k]**3 for k in GM}                       # max l=2 tidal potential at the surface, m2/s2 (P2 = 1)
red = {k: v / c**2 for k, v in phi.items()}
love = dict(h2=0.6, k2=0.3, note="degree-2 Love numbers ~0.60 and ~0.30 (standard values, round)")
f = 1 + love["k2"] - love["h2"]
R_["TUG_OF_WAR"] = dict(label="exact tidal redshift for a clock on the crust (analytic, not simulated)", potential_max_m2s2=phi, fractional_freq_max=red, ratio_moon_to_sun=red["moon"] / red["sun"], factor_1_plus_k_minus_h=f, crust_clock_fractional_freq_max={k: v * f for k, v in red.items()},
    check="height-based pp: 1 m of height = 1.09e-16; solid-Earth tide of ~0.3-0.5 m x (h) gives ~5e-17 peak: the same order as the sum of lunar + solar above. Consistent.",
    reading="tidal redshift modulations of ~3e-17 (lunar) and ~1.3e-17 (solar) are at the 1e-17 floor of today's best optical lattice clocks (lab/partner only); the home dissimilar-clock demo (LPI-ANNUAL) cannot see them. TUG-OF-WAR is therefore a CALIBRATION target for lab clocks and TIDE-CAL, not a home discovery test; the Sun/Moon amplitude ratio and the K1/O1 (semi-/diurnal) phases are the checks.")
# GLOBAL-NET: n independent networks, each with false-alarm rate r (per day), coincidence window w (s), duration T (yr)
rows = []
for n in (2, 3, 4, 5):
    for r in (1.0, 10.0):
        rate = r / 86400.0; w = 60.0; T = 365.25 * 86400
        N = n * rate * (rate * w) ** (n - 1) * T / n * n / n if False else rate * (rate * w) ** (n - 1) * T * n   # n choices of the 'trigger' network
        rows.append(dict(n_networks=n, alarms_per_day_each=r, window_s=w, expected_false_coincidences_per_year=float(N)))
R_["GLOBAL_NET"] = dict(label="cross-network coincidence (IGETS, GNOME, IRIS, Schumann, NMDB): false-alarm scaling; Poisson, independent networks", rows=rows,
    schumann=dict(fundamental_lossless_Hz=c / (2 * np.pi * R), observed_fundamental_Hz=7.83, note="the Earth-ionosphere cavity is a natural ELF resonator; it is the 'Tesla tower' ANALOG only, with no energy-transmission claim; lightning drives it (standard)."),
    reading="Requiring 4+ independent networks at 1 alarm/day each in a 60 s window gives ~5e-7 false coincidences per year, but the networks are NOT independent (shared lightning, solar, earthquake and geomagnetic drivers): the estimate is a floor, and COSMIC-PUSH-style scrambled-time nulls are the real calibration.")
# BLOB-MAP: chord depth of a beam of baseline L: depth = R - sqrt(R^2 - (L/2)^2)
dep = lambda L: R - np.sqrt(R**2 - (L / 2.0)**2)
dmantle = 2800e3; Lneed = 2 * np.sqrt(R**2 - (R - dmantle)**2)
R_["BLOB_MAP"] = dict(label="can neutrino beams map the LLSVP 'blobs'? geometry only", chord_depth_km={"DUNE 1300 km": dep(1300e3) / 1e3, "T2HK 295 km": dep(295e3) / 1e3},
    baseline_to_reach_2800km_depth_km=float(Lneed / 1e3), reading="Long-baseline accelerator beams only dip ~33 km (1300 km) and ~1.7 km (295 km) below the surface, so they cannot reach the core-mantle boundary (LLSVPs at ~2800 km). Reaching that depth needs a ~1.06e4 km baseline (chord), i.e. atmospheric or other natural neutrinos, whose matter-effect tomography is coarse. Geoneutrinos are real (KamLAND, Borexino) and constrain crust vs mantle radiogenic heat only; their momentum transfer to the planet is negligible against any Slichter-displacement signal. Source-specific attenuation numbers are not in this public file.",
    context="LLSVPs (large low-shear-velocity provinces), Theia/giant-impact hypothesis and true polar wander are context only; fringe linkage to bench channels is not claimed.")
json.dump(R_, open(os.path.join(HERE, "twin-results", "tug_global_blob.json"), "w"), indent=1, default=float); print(red, f, rows[:3], R_["BLOB_MAP"]["chord_depth_km"], Lneed / 1e3)
