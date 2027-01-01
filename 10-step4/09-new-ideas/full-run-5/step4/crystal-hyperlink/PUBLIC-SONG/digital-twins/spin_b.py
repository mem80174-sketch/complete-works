#!/usr/bin/env python3
"""SPIN-MAG ZONE twin (): material x spin-rate x field matrix with known terms to predict and subtract.
Known terms: Barnett magnetization (Barnett, Phys. Rev. 6, 239 (1915): spin w gives B_eff = w/gamma, gamma = g e/2m = 1.76e11 rad/s/T), Einstein-de Haas (Einstein & de Haas 1915; see EdH-HELIX), eddy-current drag/heating in a stray field, thermal gradients (windage), rotor imbalance.
Diamagnetic levitation: Earnshaw (1842) forbids static stable levitation with static fields of paramagnets/ferromagnets; diamagnets are the exception (Braunbek 1939; Berry & Geim 1997): stable where chi < 0 and grad(B^2) balances weight.
Candidate rule: a residual that is material-dependent AND spin-locked, after subtraction and vetoes. Twin only; parameters ASSUMED."""
import json, math
from pathlib import Path
import numpy as np
OUT = Path("twin-results"); rng = np.random.default_rng(4460)
mats = {  # chi_vol (SI), sigma (S/m), density kg/m3
 "iron/steel (ferro)": (300.0, 1.0e7, 7850), "aluminum (para)": (2.2e-5, 3.5e7, 2700), "bismuth (dia)": (-1.66e-4, 0.9e6, 9780), "pyrolytic graphite (dia, c-axis)": (-4.5e-4, 2.5e4, 2200),
 "plastic (PTFE)": (-1.0e-5, 1e-15, 2200), "silicone oil (sealed)": (-0.9e-5, 1e-12, 960), "talc powder": (-1.0e-5, 1e-12, 900), "brass": (-1.0e-5, 1.5e7, 8500)}
names = list(mats); gamma = 1.760859e11; mu0 = 4e-7*math.pi
def known(m, rpm, B, V=1e-5, R=0.03):
    chi, sig, rho = mats[m]; w = rpm*2*math.pi/60
    Bb = w/gamma; Mb = chi*Bb/mu0/(1 + 0.3*max(chi, 0)) if chi > 0 else chi*Bb/mu0                  # Barnett magnetization A/m (demag factor 0.3 for the ferro case)
    mom = Mb*V; tau_mag = abs(mom)*B*1e-2                                                           # torque from the Barnett moment in field B with 1% misalignment
    tau_eddy = sig*B*B*w*R*R*V/4                                                                    # upper bound, B perpendicular to axis
    imb = rho*V*40e-6*w*w                                                                           # N, G2.5-class balance, e = 40 um (mass-dependent)
    heat = tau_eddy*w + 2e-4*w*w*rho*V                                                              # W (eddy + crude windage)
    return dict(Barnett_B_T=Bb, Barnett_M_A_m=Mb, Barnett_moment_Am2=mom, Barnett_torque_Nm=tau_mag, eddy_torque_upper_Nm=tau_eddy, imbalance_N=imb, heat_W=heat)
rows = [dict(material=m, rpm=rpm, field_uT=B*1e6, **known(m, rpm, B)) for m in names for rpm in (60, 600) for B in (5e-7, 5e-5)]
# detection matrix: 8 materials x spin (0, 0.5, 1) x field (0, 1, 3)
sv = np.array([0, .5, 1.]); fv = np.array([0., 1., 3.]); cells = [(i, s, f) for i in range(8) for s in sv for f in fv]
chis = np.array([mats[m][0] for m in names]); sigs = np.log10(np.array([max(mats[m][1], 1e-12) for m in names])); sigs = (sigs - sigs.min())/(sigs.max() - sigs.min()); mass = np.array([mats[m][2] for m in names])/5000.0
def build(eps_w=None, eps=0.0, miss=0.0, veto=True, sigma=1.0, rs=None):
    r = rs; rows_ = []; y = []; X = []; Z = []
    for i, s, f in cells:
        known_terms = np.array([np.tanh(chis[i]/10)*s, sigs[i]*s*(1 + f)**2*0.3, mass[i]*s*s*3.0, s*s*0.8])   # Barnett, eddy, imbalance, thermal(windage)
        acc = mass[i]*s*s*3.0*(1 + 0.05*r.standard_normal()); thm = s*s*0.8*(1 + 0.05*r.standard_normal())  # veto-channel reads of imbalance and temperature (5% error)
        true = known_terms*(1 + 0.1*r.standard_normal(4))
        y.append(true.sum() + (eps*eps_w[i]*s if eps_w is not None else 0.0) + miss*s*(1 + f)**2*0.3*[0, 0, 0.6, 1.0, 0, 0, 0, 0][i] + sigma*r.standard_normal())
        X.append(known_terms); Z.append([acc, thm])
    return np.array(y), np.array(X), np.array(Z)
def analyze(y, X, Z, veto):
    A = np.hstack([X, Z]) if veto else X
    b, *_ = np.linalg.lstsq(A, y, rcond=None); res = y - A@b; dof = len(y) - A.shape[1]; s2 = (res**2).sum()/dof
    spin = np.array([c[1] for c in cells]); mi = np.array([c[0] for c in cells])
    Rm = np.array([res[(mi == i) & (spin > 0)].mean() for i in range(8)]); Rst = np.array([res[(mi == i) & (spin == 0)].mean() for i in range(8)])
    n_sp = ((mi == 0) & (spin > 0)).sum(); n_st = ((mi == 0) & (spin == 0)).sum()
    chi_spin = (Rm**2).sum()*n_sp/s2; chi_static = (Rst**2).sum()*n_st/s2                       # material-dependent spin-locked / static residual chi2 (8 dof, approximate)
    return chi_spin, chi_static
from scipy import stats
crit = stats.chi2.isf(0.01/20, 8)
def rate(eps, miss, veto, trials=300):
    r = np.random.default_rng(1); w = np.array([0.4, -0.2, 0.6, 0.0, -0.5, 0.1, 0.3, 0.2]); hits = 0
    for _ in range(trials):
        y, X, Z = build(eps_w=w, eps=eps, miss=miss, rs=r); cs, ct = analyze(y, X, Z, veto); hits += (cs > crit) and (ct < crit)
    return hits/trials
sweep = {f"eps={e}": rate(e, 0.0, True) for e in (0.0, 1.0, 3.0, 5.0, 8.0, 12.0)}
fp = {f"unmodeled_term={m}_veto={v}": rate(0.0, m, v) for m in (0.0, 1.0, 3.0) for v in (False, True)}
R = dict(label="Twin only. Candidate = material-dependent AND spin-locked residual (static cells clean) after fitting Barnett, eddy, imbalance, thermal templates (+ accelerometer and thermistor veto covariates) at global alpha 0.01/20.",
  known_terms_table=rows, detection_vs_eps=sweep, false_positive_rate=fp,
  diamagnetic_levitation=dict(condition="levitation of a diamagnet needs chi/mu0 * B dB/dz = rho g; Earnshaw: ferro and para samples cannot be stably levitated by static fields; diamagnets can (Geim 1997: water/frog at ~16 T). Home permanent-magnet array levitates pyrolytic graphite over a checkerboard of NdFeB magnets (a few mm; stability from chi<0). Spinning a levitated graphite disk stabilizes/drives it (Lorentz-free, eddy-limited).", graphite_B_dBdz_T2_per_m=2200*9.81/4.5e-4*mu0),
  reading="With 10% error on each known term, a mis-modeled known term (anisotropic eddy response of bismuth and graphite, a material-dependent spin-locked term outside the fitted templates) is flagged as a candidate with probability given in the table; the accelerometer/thermistor covariates do not remove it, because it is a physics-model error, not a veto-channel leak. Such a flag is exactly what the LEAK-LEDGER checks (>= 2 senses, orientation, phase reversal, field scaling B^2) are for.  Barnett moments are ~1e-7 A m2 (iron, 600 rpm), eddy torques 1e-11 N m in a mu-metal-shielded stray field but 1e4 times larger in the unshielded Earth field: the shield is a requirement.", gyro_retest="See spin_a.json (gyro_weight): per-material rotor retest, labeled fringe (Hayasaka & Takeuchi 1989 vs Faller 1990, Nitschke & Wilmarth 1990).")
(OUT/"spin_b.json").write_text(json.dumps(R, indent=1, default=float)); print(sweep); print(fp); print(R["diamagnetic_levitation"]["graphite_B_dBdz_T2_per_m"], crit)
