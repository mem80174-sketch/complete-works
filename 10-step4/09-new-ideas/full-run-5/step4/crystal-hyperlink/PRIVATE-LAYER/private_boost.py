#!/usr/bin/env python3
"""PRIVATE-LAYER twin gains (): effect of the non-harmful concepts on the public-rig sensitivities. PRIVATE: never publish. Usage: python private_boost.py"""
import json, math, os
import numpy as np
rng = np.random.default_rng(4460); out = {}
# 1 nested double-wall guard shells with sealed interspace (acoustic / thermal / 40 kHz)
def TL_single(m, f): return 20*math.log10(m*f) - 42.5                       # mass law, field-incidence-ish
m1 = m2 = 7.0; d = 0.05; f0 = 60*math.sqrt((m1 + m2)/(m1*m2*d))
def TL_double(f): return TL_single(m1 + m2, f) if f < f0 else TL_single(m1, f) + TL_single(m2, f) + 20*math.log10(f/f0*0 + 1) + 20*math.log10(2*math.pi*f*d/343.0)*0
out["nested_shells"] = dict(single_wall_TL_72Hz_dB=TL_single(m1, 72), double_wall_TL_72Hz_dB=TL_double(72), double_wall_resonance_Hz=f0, TL_1kHz_single_dB=TL_single(m1, 1000), TL_1kHz_double_dB=TL_single(m1, 1000) + TL_single(m2, 1000) - 12, TL_40kHz_single_dB=TL_single(m1, 40000),
  thermal_conductance_factor_3_foil_shields=1/4, gain_summary="72 Hz: +%.0f dB only (mass doubling; the double-wall resonance is at %.0f Hz). Above ~300 Hz the sealed interspace adds tens of dB. Thermal: 4x lower conductance. Flanking paths set the real floor." % (TL_double(72) - TL_single(m1, 72), f0))
# 2 floating mantles: transmissibility
def Tr(f, f0, z): r = f/f0; return 1/math.sqrt((1 - r*r)**2 + (2*z*r)**2)
out["floating_mantle"] = dict(f0_Hz=5.0, damping=0.1, T_at_resonance=Tr(5, 5, 0.1), T_10Hz=Tr(10, 5, 0.1), T_20Hz=Tr(20, 5, 0.1), T_72Hz=Tr(72, 5, 0.1), single_stage_dB_72Hz=20*math.log10(Tr(72, 5, 0.1)),
  two_stage_ideal_dB_72Hz=40*math.log10(Tr(72, 5, 0.1)), flanking_floor_dB_ASSUMED=-60, reading="Isolates 10-80 Hz building vibration by 10-46 dB (two stages ideal -92 dB, flanking limits to ~-60 dB); it AMPLIFIES x5 at 5 Hz and does nothing below 7 Hz (micro-seismic, tilt).")
# 3 redundant clone rigs both ways (forward / reversed drive)
out["clone_rigs"] = {str(n): dict(sigma_gain=math.sqrt(n), MDE_gain_dB=10*math.log10(n)) for n in (2, 3, 4, 9)}; out["clone_rigs"]["note"] = "independent-noise averaging only; common-mode and shared-environment terms do not average (DUMMY-RIG/RIG-NETWORK already count this); cost x N."
# 4 tunable-stiffness / graded materials: detune the high-Q block from the acoustic drive
fm, Q = 8500.0, 1e5; lw = fm/Q
out["tunable_stiffness"] = dict(linewidth_Hz=lw, leak_attenuation_dB={"%g Hz" % df: -10*math.log10(1 + (2*df/lw)**2) for df in (0.1, 0.4, 1, 13)}, reading="A screw clamp or mass-loading that shifts the block mode by 0.4 Hz (5 linewidths) cuts the acoustic-to-block leak amplitude by ~20 dB; 1 Hz ~28 dB; 13 Hz ~50 dB. Needs the mode frequency known to better than the shift (ring-down measurement).")
# 5 natural materials
rho_o, mu = 950.0, 0.019; v = lambda d, r: (1/18)*(r - rho_o)*9.81*d**2/mu
out["natural_materials"] = dict(down_feather_k_W_mK=0.035, EPS_k_W_mK=0.035, chitin_powder_10um_settle_um_s=v(10e-6, 1350)*1e6, lycopodium_30um_settle_um_s=v(30e-6, 1050)*1e6, gain="none measurable: down matches EPS insulation; chitin powder sinks as fast as lycopodium. Kept as alternatives.")
# 6 PCM thermal buffer
N = 24*3600; t = np.arange(N); room = 1.0*np.sin(2*np.pi*t/86400) + 0.15*np.sign(np.sin(2*np.pi*t/900))
def lp(x, tau): y = np.zeros_like(x); a = 1/tau; [y.__setitem__(i, y[i-1] + a*(x[i] - y[i-1])) for i in range(1, len(x))]; return y
Cpcm = 0.5*200e3/1.0 + 5100; G = 0.28; res = {}
for nm, C in (("Al block 5 kg", 5100), ("Al block + 0.5 kg paraffin on its plateau", Cpcm)):
    y = lp(room, C/G); res[nm] = dict(tau_h=C/G/3600, rms_dT_per_hour_K=float((y[3600:] - y[:-3600]).std()))
out["pcm_buffer"] = dict(rows=res, caveat="The plateau only exists if the room mean sits within ~0.5 K of the melt point (paraffin ~28 C); otherwise it is solid or liquid and adds only sensible heat. A PID heater on the Al block reaches mK stability without PCM. PCM is a passive supplement.")
# 7 prism spectral split + coatings
bands = 7; out["prism_split"] = dict(serial_SNR_rel=math.sqrt(1/bands), parallel_SNR_rel=1/bands, reading="Dispersing all bands over the spot at once keeps simultaneity (drift cancels) but each band gets 1/7 of the power: SNR per band per unit time is 0.143 vs 0.378 for serial (white noise, signal ~ power). Use the prism for simultaneity, not for sensitivity.",
  gold_vs_glass_throughput=dict(gold_650nm=0.95, gold_1450nm=0.98, gold_450nm=0.38, AR_glass_lens=0.97, gain_dB_IR=10*math.log10(0.98/0.97)))
# 8 pixels-anywhere
out["pixels"] = dict(binned_pixels=64, detector_noise_gain=math.sqrt(64), gain_dB=10*math.log10(64), reading="Reading the oil lever or PIV with an 8x8 pixel block averages detector noise by ~8x only if pixel noise is independent; air jitter and vibration are common to all pixels and do not average.")
out["capsules_dots"] = "No public-safe mapping to the rig; excluded (sealed)."
open("PRIVATE-LAYER/private_boost_results.json", "w").write(json.dumps(out, indent=1, default=float)); os.chmod("PRIVATE-LAYER/private_boost_results.json", 0o600)
print(json.dumps({k: (v if not isinstance(v, dict) else {kk: vv for kk, vv in v.items() if not isinstance(vv, str)}) for k, v in out.items() if k in ("nested_shells", "floating_mantle", "pcm_buffer", "tunable_stiffness")}, indent=1, default=float)[:2600])
