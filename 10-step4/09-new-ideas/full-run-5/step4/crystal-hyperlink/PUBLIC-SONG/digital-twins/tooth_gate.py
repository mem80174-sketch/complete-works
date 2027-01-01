#!/usr/bin/env python3
"""TOOTH-GATE twin (), extension of COMB-SPLIT. (1) per-tooth forward optical diode/isolator: Faraday isolator (home), PT-symmetric coupled-WGM optical diode (lab: Peng et al., Nat. Phys. 10, 394 (2014); Chang et al., Nat. Photonics 8, 524 (2014)).
(2) reverse-only 'anti-diode' lane for the phase-conjugate beam; forward/reverse per-tooth reciprocity test with a Faraday/magnet/spin nonreciprocity control. (3) BOXCAR GATE: carousel-pass-triggered sample-and-hold / boxcar gated integration per tooth; gate width vs SNR; reset between passes. Twin only."""
import json, math
from pathlib import Path
import numpy as np
from scipy import special
OUT = Path("twin-results")
V_TGG = 40.0; L_f = 0.02; B_f = 0.5; faraday_rot_deg = math.degrees(V_TGG*B_f*L_f)                    # rad/(T m) x T x m (TGG at ~1 um, ASSUMED)
diode = dict(home_Faraday_isolator=dict(isolation_dB="30-40", insertion_loss_dB="0.3-0.8", rotation_45deg_condition="V B L = pi/4: TGG V ~ 40 rad/T/m (1 um), 0.5 T, 2 cm gives %.0f deg (design for 45 deg at your wavelength)" % faraday_rot_deg, cost="$150-500 (visible 532 nm isolators exist; check availability)"),
  lab_PT_symmetric_WGM_diode="coupled WGM with gain/loss (PT symmetry) gives nonreciprocal transmission with contrast > 10 dB (Peng 2014; Chang 2014); lab tier", leak="isolator back-reflections and finite isolation (-30 dB) feed the reverse lane: the per-tooth reciprocity test must subtract the measured leak (fit with the Faraday magnet reversed)")
# reciprocity test sensitivity per tooth
Ncounts = {"1e4": 1e4, "1e6": 1e6, "1e8": 1e8}; rec = []
for M in (1, 10, 100):
    for lab, N in Ncounts.items():
        n = N/M; sd = math.sqrt(2/n); z = {1: 2.576, 10: 3.29, 100: 3.89}[M]; rec.append(dict(teeth=M, counts_total=lab, per_tooth_sd_ratio=sd, per_tooth_MDE_nonreciprocity=z*sd))
control = dict(faraday="a Faraday rotator is a known nonreciprocal element: reverse the magnet; the ratio T_f/T_r must flip with the field (calibration of the test)", spin_magnet="SPIN stage and magnets: a nonreciprocity that follows the stage spin sign is a (known magneto-optic/Sagnac) leak first: Sagnac at 60 rpm is ~400 Hz for R=25 um, below the MHz linewidth", rule="passive reciprocal media give ratio = 1 per tooth; a ratio != 1 that follows neither the Faraday magnet nor the spin sign nor temperature is a candidate")
# boxcar gate
def gate_snr(g, sig):
    s = special.erf(g/(2*math.sqrt(2)*sig)); return s/math.sqrt(g)
gt = {}
for tau in (1e-3, 1e-2, 1e-1):
    sig = tau/2.355; gs = np.logspace(math.log10(sig/20), math.log10(sig*30), 200); snr = np.array([gate_snr(g, sig) for g in gs]); i = int(snr.argmax()); lap = 2.0
    cont = gate_snr(lap, sig)
    gt[f"pass FWHM {tau*1e3:g} ms"] = dict(best_gate_ms=gs[i]*1e3, best_gate_over_sigma=gs[i]/sig, SNR_gain_vs_gate_equal_to_lap_2s=snr[i]/cont, SNR_at_gate_FWHM_over_best=gate_snr(tau, sig)/snr[i], SNR_at_5x_FWHM_over_best=gate_snr(5*tau, sig)/snr[i])
droop = dict(sh_capacitor_droop="choose RC >> lap-time/10: droop <1% over the hold; reset (discharge) between passes with a switch driven from the pass trigger; dead time = reset time (~us) negligible vs 2 s laps", timing_jitter="a gate-centre error of 0.5 sigma loses ~12% of the signal; trigger from the beat-note envelope of the same event")
R = dict(label="Twin only.", diode=diode, reciprocity_test_sensitivity=rec, nonreciprocity_controls=control, boxcar_gate=gt, boxcar_gate_notes=droop,
  reading="A pass lasts ~10 ms (2 um coupling zone at 160 um/s) every 2 s lap: integrating continuously wastes 99 percent of the noise bandwidth. A boxcar gate of ~2.8 sigma (1.2 x the pass FWHM) maximizes SNR; a gate equal to the FWHM is within 1 percent of the best; the gain over integrating the whole lap is x%.1f for a 10 ms pass (x%.1f for 1 ms, x%.1f for 100 ms). Gate wider than 5x FWHM loses ~half the SNR; per-tooth gates (one per comb tooth) share the trigger." % (gt["pass FWHM 10 ms"]["SNR_gain_vs_gate_equal_to_lap_2s"], gt["pass FWHM 1 ms"]["SNR_gain_vs_gate_equal_to_lap_2s"], gt["pass FWHM 100 ms"]["SNR_gain_vs_gate_equal_to_lap_2s"]))
(OUT/"tooth_gate.json").write_text(json.dumps(R, indent=1, default=float)); print(gt, rec[:3])
