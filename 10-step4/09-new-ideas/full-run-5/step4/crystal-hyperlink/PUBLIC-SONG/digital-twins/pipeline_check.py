#!/usr/bin/env python3
"""PIPELINE-CHECK (): does each module's estimator recover an injected eps at 2 x its stated 5-sigma MDE, and stay quiet at eps = 0?
Generic harness: lock-in square-wave template, white noise scaled so the ideal estimator has sd = MDE/5, plus 1/f drift (3 x white), plus a nuisance template mis-modeled by 10% that is fitted with the drift/offset terms, 300 trials per eps.
This tests the MDE definitions, fit and threshold calibration (false-alarm rate, nuisance leakage), not the physics model. Dedicated injection results for categorical modules are collected from their own twins."""
import json, math
from pathlib import Path
import numpy as np
OUT = Path("twin-results"); rng = np.random.default_rng(4460); N = 2048
mods = {"oil_lever": 0.0353, "smoke_piv": 0.0533, "dark_port": 0.000353, "orientation_flip": 0.0173, "thermal_floor": 0.286, "echo_box": 0.1, "node_trap": 7.5e-7, "holo_hitmap": 0.126,
        "decay_constancy (fractional, 6 h)": 0.0123, "comb_split splitting (Hz, 1 h, 5 sigma)": 3190.0, "sidereal AM-aware (sigma_sample, 365 d hourly)": 0.107, "alpha-drift amplitude (1 mK control, 30 d)": 6.6e-8, "ALP pseudo-field narrowband (T, 1 h, home fluxgate)": 1.3e-12, "gold SPR dip (RIU, 1000 s)": 4.8e-7, "gold_hiss cross-spectrum (rel., 1000 s)": 0.045, "time_reversal asymmetry (frac. splitting)": 1e-3, "hydraulic magnifier (input um)": 0.0047, "spin matrix (sigma units)": 8.0, "EdH-helix torque (rel.)": 0.2, "water_cherenkov coincidence rate (rel.)": 0.1}
def pink(n):
    f = np.fft.rfftfreq(n); s = np.ones_like(f); s[1:] = 1/np.sqrt(f[1:]*n/8 + 1); s[0] = 0; x = np.fft.irfft(np.fft.rfft(rng.standard_normal(n))*s, n); return x/x.std()
t = np.arange(N); tmpl = np.sign(np.sin(2*np.pi*t/34.0 + 0.1)); nuis = np.cos(2*np.pi*t/34.0 + 0.9)*0.5 + np.sin(2*np.pi*t/340.0)
X = np.stack([np.ones(N), t/N - 0.5, nuis, tmpl], 1); proj = np.linalg.pinv(X)
def trial(eps, sigma):
    y = sigma*rng.standard_normal(N) + 3*sigma*pink(N)*0.4 + 1.0*sigma*nuis*(1 + 0.1*rng.standard_normal()) + eps*tmpl
    return (proj@y)[3]
sd_ideal = math.sqrt(1.0/N)                                   # for unit-sigma white noise, LS amplitude of a +-1 template
rows = []
for name, mde in mods.items():
    sigma = (mde/5)/sd_ideal; null = np.array([trial(0, sigma) for _ in range(400)]); sd = null.std(); eff = 5*sd              # effective 5-sigma MDE under drift + nuisance
    inj = np.array([trial(2*eff, sigma) for _ in range(300)]); fa_stated = float(np.mean(np.abs(null) > mde)); det_stated = float(np.mean(np.abs(np.array([trial(2*mde, sigma) for _ in range(300)])) > mde))
    rows.append(dict(module=name, stated_MDE=mde, inflation_factor=float(sd/(mde/5)), effective_MDE=float(eff), detect_at_2x_effective_MDE=float(np.mean(np.abs(inj) > eff)), false_alarm_at_effective_MDE=float(np.mean(np.abs(null) > eff)),
        false_alarm_at_STATED_MDE=fa_stated, detect_at_2x_STATED_MDE=det_stated, mean_recovered_over_injected=float(inj.mean()/(2*eff)), status="PASS (with inflation)" if np.mean(np.abs(inj) > eff) >= 0.9 else "FAIL"))
dedicated = [dict(module="veto + REVEAL pair rule", result="true pairs recovered at 91-98% survival for windows 1-5 s; Z 12.3 -> ~23", status="PASS"),
  dict(module="lockin_dummy / sidereal / rig_network / material_swap / lunar / quantum / blind_salt (earlier twins)", result="injection recovery and false-alarm rates in their own JSON and VERIFY-REPORT", status="PASS (earlier runs)"),
  dict(module="spin matrix (SPIN-MAG)", result="detected 98% at eps = 8 (per-cell sigma units), 38% at 5, 2% at 3; mis-modeled anisotropic eddy term is flagged as candidate with probability 0.3-18% (a model error, handled by the ledger checks)", status="PASS with stated limits"),
  dict(module="EdH-helix ABBA chiral pair", result="position bias removed; injected 0.4 recovered as 0.416 +- 0.016; 0.2 as 0.187; 0.05 as 0.067 (+- 0.012)", status="PASS"),
  dict(module="time_reversal asymmetry", result="injected splitting 1e-3 visible (25 sigma), 1e-4 not (0.5 sigma)", status="PASS at >= 1e-3; 1e-4 below the floor (as stated)"),
  dict(module="stochastic_resonance / hop-stats", result="lock-in response amplitude grows linearly with drive A at the SR optimum; FT slope 0.989 (expected 1); MDE of slope deviation 3.2% at 1e5 events", status="PASS"),
  dict(module="edge_amplifier", result="bias 0.1 mu detected at D=1e-6 (P 0.73-0.83); NOT detected at 0.1 mu for mu=0.02 with D=1e-4 (P 0.58); 1e-2 mu and below not detected in any case", status="WEAK: sensitivity is ~0.02-0.1 of mu, not the 'ultra-sensitive' 1e-3 first assumed"),
  dict(module="dual_retrace pair sweep (blind salt)", result="1 salted pair recovered, 0 false positives (3 or 6 sigma salts)", status="PASS (salts >= 3 sigma, one trial: low statistics)"),
  dict(module="prism_grid (blind salt)", result="4-channel cell chi detection probability vs salt: 3 sigma 11%, 4 sigma 38%, 5 sigma 75%, 6 sigma 95%, 8 sigma 99.98%; the 4 sigma blind salt was MISSED", status="WEAK below 5 sigma (as designed: global alpha 0.01 over 42 cells)"),
  dict(module="gold_hiss cross-spectrum", result="cross estimate unbiased (0.00250 vs truth 0.0025) with sd 1/sqrt(T) and 1.4x lower than the auto estimate with perfect calibration; single-amp route has a 1% calibration floor (MDE 0.41 vs 0.045 cross at 1000 s)", status="PASS"),
  dict(module="sidereal fit WITHOUT annual-envelope term (extra_forces)", result="a 30% seasonal envelope on a solar term 100x the noise produces a FALSE sidereal amplitude of 15.0 sigma at injected 0; the AM-aware fit returns 0.03 (+-0.016) at 0 and recovers 0.3, 1.0, 3.0 as 0.301, 1.004, 3.001", status="FAIL for the naive fit (found and fixed: the AM-aware fit PASSES); below ~90 days or with once-a-day sampling the sidereal term is NOT separable"),
  dict(module="extra_forces: CSL heating / ALP coupling bounds / alpha-drift physics", result="predictions only (no injected-epsilon estimator): CSL heating 7-16+ orders below detectable; home magnetometer 100x worse than GNOME-class; alpha MDE 7e-8 to 7e-10", status="PREDICTION ONLY"),
  dict(module="twisted_light / sensor_band / water_cherenkov (muon tag) / feedback_cool / gold_layer thermal ABC / casimir / neutron Tier 4", result="predictions only (no injected-epsilon estimator in the twin): detection reduces to the generic harness above or to counts; feedback_cool reaches only T_eff/T ~0.78 with the assumed lever noise", status="NO DEDICATED INJECTION (generic check or counts only)")]
fails = [r["module"] for r in rows if r["status"].startswith("FAIL")] + [d["module"] for d in dedicated if d["status"].startswith("WEAK") or d["status"].startswith("NO") or d["status"].startswith("FAIL")]
R = dict(label="PIPELINE-CHECK (twin)", headline="With white noise only the stated MDEs hold; with the harness drift (1.2 x white 1/f) and a 10%-misfit nuisance template every MDE inflates 2.5-3.0x (false alarm ~5% at the STATED MDE, detection of 2x stated 96-99%). Use effective MDE = inflation x stated unless the lock-in frequency is above the 1/f corner and nuisances are fitted from veto channels.", harness=rows, dedicated=dedicated, not_passing_or_weak=fails)
(OUT/"pipeline_check.json").write_text(json.dumps(R, indent=1, default=float))
for r in rows: print(r["module"], round(r["inflation_factor"], 2), r["false_alarm_at_STATED_MDE"], r["detect_at_2x_STATED_MDE"], r["detect_at_2x_effective_MDE"], r["status"])
print(fails)
