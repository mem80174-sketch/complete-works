#!/usr/bin/env python3
"""PRIVATE (sealed) twin: CASIMIR Tier 4 (partner lab). Gold-coated sphere-plate (Lamoreaux, PRL 78, 5 (1997); Mohideen & Roy 1998; Decca et al.) with song/heat/cancel lock-in.
Known terms: Casimir (PFA) F = pi^3 hbar c R /(360 d^3); finite-conductivity correction (plasma model, delta0 = c/omega_p ~ 22 nm for gold); thermal correction negligible below ~1 um; roughness; electrostatic patch/contact potential F = pi eps0 R V^2/d; vibration modulation of d. Twin only."""
import json, math
hbar = 1.054571817e-34; c = 2.99792458e8; eps0 = 8.8541878128e-12; R = 100e-6; d0 = 22e-9; out = []
for d in (100e-9, 200e-9, 500e-9, 1e-6):
    F0 = math.pi**3*hbar*c*R/(360*d**3); corr = 1 - 4*d0/d*0.75 + 72*(d0/d)**2/5*0.0; Fc = F0*max(corr, 0.3)
    Fp = {f"V={v*1e3:.0f} mV": math.pi*eps0*R*v*v/d for v in (10e-3, 30e-3, 100e-3)}
    dFdd = 3*F0/d; vib = {"1 nm rms vibration": dFdd*1e-9, "0.1 nm rms": dFdd*1e-10}
    out.append(dict(d_nm=d*1e9, Casimir_PFA_N=F0, with_finite_conductivity_N=Fc, patch_force_N=Fp, force_gradient_N_m=dFdd, vibration_modulation_N=vib))
R_ = dict(label="PRIVATE/sealed: Tier 4 Casimir twin, known terms only", sphere_R_um=R*1e6, rows=out, temperature_effect="thermal Casimir correction is < 1e-3 relative below d ~ 1 um at 300 K; a heat on/off beat (few K) changes the force by << 1e-5 relative via the plasma/Drude terms (model-dependent; the Drude-vs-plasma controversy is itself a precision issue); heat also expands the cantilever (d changes: dominant known term).",
  lockin="song on/off: acoustic pressure vibrates d (table); cancel on/off: removes the song vibration; heat on/off: thermal drift of d (nm/K) dominates; any residual modulation of the calibrated force at a lock-in condition after d-drift and patch-potential (V sweep, nulling voltage) terms is the candidate.",
  limits="sensitivity of AFM/MEMS Casimir setups reaches ~1e-14 N/rtHz class; precision tests at the ~0.2-1% level (Decca 2007); any claimed modulation must exceed the d, V0 and temperature terms.")
open("casimir_tier4_results.json", "w").write(json.dumps(R_, indent=1)); print(out[1])
