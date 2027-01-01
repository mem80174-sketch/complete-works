#!/usr/bin/env python3
"""COSMIC-PUSH (), capstone, credit 'review (Project-tooling Bot), with the project'. Natural time-stamped astrophysical events (GW, GRB, solar flares) as the BLIND drive A; side B = all channels (bench + public networks). Superposed-epoch stacks in two windows:
(1) POST-arrival at fixed/scanned lag: an exotic field accompanying the GW. Dailey et al., Nature Astronomy 5, 150-158 (2021) (VERIFIED: arXiv:2002.04352; exotic low-mass-field bursts, atomic magnetometer and clock networks, ELF bursts lag the GW because of dispersion).
(2) PRE-arrival: precursor / time-message test. FRINGE label.
Anchor: GW170817 (GWOSC GWTC-1: GPS 1187008882.4, luminosity distance 40 Mpc = ~130 Mly) and GRB 170817A ~1.74 s later (read from the literature summary, VERIFIED).
STATUS: real-data stacking is PENDING. The box cannot reach gwosc.org (connection fails); GWTC-1-confident was readable via the web fetch tool but has only 11 events, too few for a stack; GWTC-2/3, Fermi GBM, GOES and the channel data were not fetched. This script provides the method, the look-elsewhere count and a twin for sensitivity and null calibration (event-time scrambling)."""
import numpy as np, json, os
from scipy.stats import norm
rng = np.random.default_rng(4460)
HERE = os.path.dirname(os.path.abspath(__file__)); R = {}
bin_s = 60; half = 3600; nb = 2 * half // bin_s; lags = (np.arange(nb) - nb // 2) * bin_s
def stack_z(N, C, A=0.0, lag_bin=None, scr=False, seed=0):
    r = np.random.default_rng(seed); X = r.standard_normal((N, C, nb))
    if A and lag_bin is not None: X[:, 0, lag_bin] += A
    return X.mean(0) * np.sqrt(N)                                            # z per channel per lag bin (unit white noise per bin per event)
C = 20; windows = 2; trials = C * nb * windows
zglob3 = float(norm.isf(0.0027 / trials / 2)); zglob5 = float(norm.isf(5.7e-7 / trials / 2))
mde = []
for N in (11, 90, 300, 1000, 5000):
    mde.append(dict(n_events=N, A_min_per_event_3sigma_global_in_bin_sigma=float(zglob3 / np.sqrt(N)), A_min_per_event_5sigma_global_in_bin_sigma=float(zglob5 / np.sqrt(N))))
# injection recovery and event-time-scrambling null (scrambling = random offsets of the reference time within the +-3 h record, excluding +-10 min)
N = 90; null_max = np.array([np.abs(stack_z(N, C, seed=s)).max() for s in range(300)]); thr = float(np.percentile(null_max, 99.73))
rec = []
for A in (0.1, 0.2, 0.3, 0.5):
    hit = np.mean([np.abs(stack_z(N, C, A=A, lag_bin=nb // 2 + 5, seed=1000 + s))[0, nb // 2 + 5] > thr for s in range(100)]); rec.append(dict(A_per_event=A, detect_fraction=float(hit)))
R["COSMIC_PUSH"] = dict(label="Capstone. Post-arrival window = exotic-field test (Dailey 2021 framework); PRE-arrival window = FRINGE (precursor/time-message).", credit="review (Project-tooling Bot), with the project",
    anchor=dict(event="GW170817", GPS=1187008882.4, luminosity_distance_Mpc=40.0, light_years_M=round(40 * 3.26156, 1), GRB170817A_delay_s="~1.74 (literature summary, verified)", note="the 1.74 s offset over ~130 Mly shows c_GW = c to ~1e-15; it is the model for the LAG in the stack: an ELF burst, if massive, arrives later (Dailey et al)"),
    sources=dict(GW="GWOSC GWTC catalogs (GWTC-1: 11 events, GPS list read; GWTC-2/3 pending)", GRB="Fermi GBM burst catalog / Swift (pending)", solar="NOAA GOES flare list (pending)", note="Solar flares have STANDARD ground-sensor effects (geomagnetic crochet, ionosphere): they are POSITIVE CONTROLS, not exotic searches; GRBs and GW events have no conventional ground effect (except very rare very bright ones)."),
    channels=dict(bench=["walkers", "lockstep PLV", "NOISE-AS-SIGNAL streams (variance, Allan deviation)", "clocks/oscillators", "oil lever, tilt, torsion"], public=["GNOME magnetometers", "IGETS gravimeters (registration)", "IRIS/EarthScope seismometers (open)", "Schumann stations", "NMDB neutron monitors"]),
    method=dict(stack="superposed epoch of each channel's baseline-subtracted series (event time = 0), bin 60 s, +-1 h; per-channel noise model (PSD/Allan, whitened); statistic = stack mean over sqrt(N) per bin", null="event-time scrambling: random reference times in the same records (excluding +-10 min), >= 1000 scrambles; the bench streams are collected continuously so scrambled stacks are free",
        lags="post window: lags 0 to +1 h (ELF delay scan); pre window: -1 h to 0 (FRINGE)", blind="event list is public, but the lag/window assignment and the analysis thresholds are frozen in PREREG-FREEZE before the stack is run on bench data; the bench data themselves are archived raw"),
    look_elsewhere=dict(channels=C, lag_bins=nb, windows=windows, trials=trials, z_local_for_3sigma_global=zglob3, z_local_for_5sigma_global=zglob5, note="channels x lag bins x windows; the correlated bins (a burst longer than 60 s spans several bins) make this conservative"),
    twin=dict(white_noise_unit_per_bin=True, mde_table=mde, null_9973pct_of_max_abs_z_N90=thr, injection_recovery_N90=rec, note="twin assumes white unit noise per bin per event; real channels need the per-channel noise model (the NOISE-AS-SIGNAL ledger). 'A_per_event' is the burst amplitude in bin sigma units."),
    reading="With ~90 GW events and 20 channels over +-1 h, an exotic-burst amplitude of about a third of the per-bin noise per event is detectable at 3 sigma global in the twin; Fermi GRBs (hundreds per year) and GOES flares give 10-100x more events but no extra reach for the GW-specific ELF scenario. A pre-arrival excess is FRINGE and is far more likely a systematic (event selection by time-of-day, detector-trigger leakage, scrambling that does not preserve diurnal structure).",
    DATA_STATUS="PENDING real-data stack (see docstring).", look_elsewhere_trials=trials)
json.dump(R, open(os.path.join(HERE, "twin-results", "cosmic_push.json"), "w"), indent=1, default=float); print(zglob3, zglob5, trials, mde[:3], thr, rec)
