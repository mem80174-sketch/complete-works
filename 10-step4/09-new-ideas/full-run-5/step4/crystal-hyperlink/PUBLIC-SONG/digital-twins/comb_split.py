#!/usr/bin/env python3
"""COMB-SPLIT twin (), extension of SPLIT-CAPTURE: dual-comb / comb-referenced heterodyne of the carousel backscatter (Coddington, Newbury & Swann, Optica 3, 414 (2016); Hall/Hansch frequency-comb Nobel 2005);
microresonator Kerr comb from the light atom itself as sensor and ruler (Del'Haye et al., Nature 450, 1214 (2007); Kippenberg, Holzwarth & Diddams, Science 332, 555 (2011)); phase-conjugate/time-reversed reference arm to keep per-tooth beats coherent.
SNR per tooth vs number of teeth; shot-noise limit on how fine the splitting can be measured; balanced detection; look-elsewhere across the teeth. Twin only; ASSUMED parameters."""
import json, math
from pathlib import Path
from scipy import stats
OUT = Path("twin-results"); h = 6.626e-34; nu = 2.998e8/532e-9; eta = 0.8; Ps = 1e-12; Gam = 56e6
def N_ph(T): return eta*Ps*T/(h*nu)
rows = []
for M in (1, 10, 100, 1000):
    for T in (1.0, 100.0, 3600.0):
        N = N_ph(T); snr_tooth = math.sqrt(N/M); zthr = float(stats.norm.isf(0.01/(2*M))); rows.append(dict(teeth=M, T_s=T, photons_total=N, SNR_per_tooth=snr_tooth, SNR_all_teeth=math.sqrt(N), per_tooth_z_threshold=zthr, per_tooth_MDE_relative=zthr/snr_tooth))
fine = {f"{T:g} s": dict(photons=N_ph(T), split_precision_Hz_Gamma_over_SNR=Gam/math.sqrt(N_ph(T)), split_precision_5sigma_Hz=5*Gam/math.sqrt(N_ph(T))) for T in (1, 100, 1000, 3600, 86400)}
Iref = 0.43e-3; shot = math.sqrt(2*1.602e-19*Iref); rin_i = Iref*math.sqrt(10**(-14)); cmrr = 10**(-30/20)
bal = dict(shot_noise_A_rtHz=shot, RIN_noise_unbalanced_A_rtHz=rin_i, RIN_after_30dB_CMRR_A_rtHz=rin_i*cmrr, note="a 1 mW reference at RIN -140 dBc/Hz sits 3.6x above shot noise unbalanced; 30 dB common-mode rejection (balanced detection) restores shot-noise limited operation")
pc = {f"sigma_phi={s} rad": dict(coherence_without_PC=math.exp(-s*s), with_PC_residual_0p2_rad=math.exp(-0.04), power_SNR_gain=math.exp(-0.04)/math.exp(-s*s)) for s in (0.3, 0.6, 1.0, 1.5)}
R = dict(label="Twin only.", backscatter_power_W=Ps, passive_linewidth_Hz=Gam, rows=rows, shot_limit_on_splitting=fine,
  key_result="Total photon number sets the shot-noise limit on the splitting (delta(2g) ~ Gamma/sqrt(N_photons)): 1 pW for 1 s gives ~38 kHz, 1 hour ~630 Hz, 1 day ~130 Hz; more teeth do NOT improve it, they spend the same photons over more channels (SNR per tooth falls as 1/sqrt(M)) but give parallel coverage of the line shape, immunity to laser-frequency jitter (common-mode), per-tooth lock-in and a built-in ruler. The look-elsewhere across M teeth raises the per-tooth threshold from z = 2.6 (M=1) to 4.4 (M=1000), so a per-tooth anomaly costs sqrt(M) x z/z0 in MDE.",
  balanced_detection=bal, phase_conjugate_reference=dict(rows=pc, note="the PC/time-reversed reference arm undoes aberration/turbulence phase noise sigma_phi: coherence exp(-sigma^2) restored to exp(-0.04) = 0.96 if the PC residual is 0.2 rad (a 2.6x power-SNR gain at 1 rad of turbulence); requires the conjugator bandwidth to cover the teeth"),
  tiers=dict(home="single heterodyne against a reference tap (AOM-shifted); cheap comb analog: AOM driven by an RF multi-tone (DDS, M tones spaced 1 MHz = f_rep) gives M reference teeth; per-tooth lock-in in software (SDR)", lab="microresonator Kerr comb (the light atom as ruler and sensor; FSR of a 50 um sphere ~1 THz vs a 56 MHz linewidth: needs dual-comb/vernier or a mode-locked EO comb with f_rep <= Gamma/3 ~ 19 MHz to sample the doublet), commercial dual-comb (Coddington 2016 class)", tooth_spacing_rule="f_rep <= Gamma/3 so that at least 3 teeth sample a line; M f_rep must span the doublet plus margin"),
  bom=dict(home="AOM 80 MHz ($50-150) + DDS/RF source (AD9959 board or Red Pitaya, $150-500) + balanced photodetector ($150-400, e.g. 150 MHz class) + SDR/ADC ($100-300)", lab="Kerr/EO comb source, dual-comb spectrometer, high-Q microresonator (tier 3, $10k+)"),
  look_elsewhere=dict(teeth_threshold_z={str(M): float(stats.norm.isf(0.01/(2*M))) for M in (1, 10, 100, 1000)}, with_event_tags="multiply by the 160 SPLIT-CAPTURE tag cells for a per-tooth, per-tag test; pooled tests across teeth first"))
(OUT/"comb_split.json").write_text(json.dumps(R, indent=1, default=float)); print(fine["1 s"], fine["3600 s"], [(r["teeth"], r["T_s"], round(r["SNR_per_tooth"], 1), round(r["per_tooth_MDE_relative"], 4)) for r in rows if r["T_s"] == 100.0], bal)
