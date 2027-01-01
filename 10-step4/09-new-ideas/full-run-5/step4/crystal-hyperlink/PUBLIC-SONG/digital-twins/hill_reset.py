#!/usr/bin/env python3
"""HILL-RESET (BOUNCE-CHECK extension, ). the project: 'like the Dangai tunnel in Bleach - constantly falling and reforming; the downhill entropy slope is renewed by our forces,
dark and hidden, plus the counter new-force family.' LABEL: HYPOTHESIS.
Reset mechanism = entropy DILUTION per cycle, never local reversal: Steinhardt & Turok 2002 (Science 296, 1436); Ijjas & Steinhardt 2019 (PLB 795, 666: H oscillates, a(t) grows by an exponential factor
per cycle, on-average de Sitter with effective H 'a factor of ten or so' times H0; entropy from earlier cycles diluted beyond the Hubble radius); Ijjas & Steinhardt 2022 (PLB 824, 136823); Penrose CCC
(conformal rescaling; black holes evaporate). Scored against BICEP/Keck 2018 (PRL 127, 151301: r_0.05 < 0.036, 95%; sigma(r) = 0.009) and Planck 2018 n_s; LiteBIRD (PTEP 2023, 042F01:
full-success delta r < 0.001 total, 68%, for r = 0; an upper limit ~0.002 rules out single-field models with super-Planckian field-variation scale)."""
import json, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results")
R = {"label": "HYPOTHESIS"}
# entropy-dilution bookkeeping: e-folds of a(t) per cycle needed so that the entropy density inside a Hubble volume returns to its starting value
S_rows = []
for lab, S_start, S_end, src in (("CMB photons -> SMBH-dominated (Egan & Lineweaver 2010 orders of magnitude, FROM MEMORY)", 1e89, 1e104, "Egan & Lineweaver 2010 ApJ 710, 1825 (values from memory)"),):
    N = np.log(S_end / S_start) / 3.0; S_rows.append(dict(case=lab, entropy_growth_factor=S_end / S_start, efolds_needed_per_cycle=float(N), source=src))
R["DILUTION_BOOKKEEPING"] = dict(rows=S_rows, formula="entropy density inside a fixed physical volume drops by e^(-3N) for N e-folds of a(t); need 3N >= ln(S_end/S_start)",
    Ijjas_Steinhardt="on-average de Sitter growth (H_eff ~ 10 H0 per the paper); cycle length 'every 100 billion years or so' is from a SECONDARY source (MDPI encyclopedia), so the implied e-fold count per cycle is NOT computed here",
    local_entropy="Total entropy keeps rising; no local entropy is ever reversed. The 'renewed downhill slope' is only the observable patch being re-diluted, not a reversal.")
# scoring
NS, SNS = 0.9649, 0.0042   # Planck 2018 VI TT,TE,EE+lowE+lensing (FROM MEMORY; widely quoted)
RLIM = 0.036; LB_UL = 0.002
V = [
 ("Steinhardt-Turok cyclic (ekpyrotic)", "negligible primordial r (ekpyrotic contraction; Steinhardt's own statement of the distinctive prediction)", 0.0, "near scale-invariant only via an entropic/conversion mechanism (model-dependent)", None),
 ("Ijjas-Steinhardt new cyclic (slow contraction + non-singular bounce)", "negligible primordial r", 0.0, "'nearly scale invariant' (abstract); tilt model-dependent", None),
 ("Penrose CCC", "no standard r prediction (not quantified in a form scorable here)", None, "not quantified", None),
 ("Matter-bounce magnetogenesis models (Sriramkumar 2015; Chowdhury 2016/2019)", "matter bounces are often reported to give too-large r (FROM MEMORY, unverified)", None, "exact matter bounce -> scale invariant (n_s = 1) unless tilted (FROM MEMORY)", 1.0),
 ("BOUNCE low-l cutoff (this run)", "inherits the underlying inflation model's r; cutoff affects only l < ~30", None, "inherits", None),
 ("DARK-GEARS / CLACKER / REACTION / BALANCE-RIPPLE (late-time)", "no early-universe tensor prediction", None, "no prediction", None),
 ("HYBRID HILL-RESET + DARK-GEARS", "cyclic dilution (r negligible) + late coupling", 0.0, "model-dependent (cyclic part)", None),
 ("HYBRID HILL-RESET + BOUNCE + INFLATION-PUMP + MAG-WEB", "bounce-type magnetogenesis inside a cyclic model; r negligible if ekpyrotic, unquantified otherwise", None, "model-dependent", None),
 ("HYBRID HILL-RESET + CLACKER (+ FUEL-CYCLE)", "late-time energy shuttling has no tensor signature", None, "no prediction", None),
]
rows = []
for name, rtxt, rval, nstxt, nsval in V:
    r_status = ("passes BK18 (r < 0.036)" if rval is not None and rval < RLIM else "not scorable")
    ns_status = ("FAILS: n_s = 1 is %.1f sigma from Planck" % ((1 - NS) / SNS) if nsval == 1.0 else "consistent only if tuned / not scorable")
    lb = ("LiteBIRD r detection above ~0.002 would RULE OUT this variant; a null keeps it" if rval == 0.0 else "LiteBIRD can test only if the model gives a definite r" if rval is None else "")
    rows.append(dict(variant=name, r_prediction=rtxt, r_status=r_status, ns_prediction=nstxt, ns_status=ns_status, LiteBIRD=lb))
R["SCORING"] = dict(rows=rows, data=dict(BK18_r_95=RLIM, BK18_sigma_r=0.009, Planck_ns=[NS, SNS, "from memory"], LiteBIRD_delta_r_68=0.001, LiteBIRD_UL_quoted=LB_UL))
# LiteBIRD forecast table: Gaussian approximation sigma(r) = 0.001 around r_true (published target; real posteriors are non-Gaussian near 0)
fc = []
for rt in (0.0, 0.001, 0.002, 0.003, 0.005, 0.01, 0.036):
    fc.append(dict(r_true=rt, BK18_significance=rt / 0.009, LiteBIRD_significance=rt / 0.001, LiteBIRD_reading=("upper limit ~0.002 (95%)" if rt == 0 else "%.0f sigma" % (rt / 0.001))))
R["LITEBIRD_FORECAST"] = dict(rows=fc, note="Gaussian sigma(r) = delta r = 0.001 (target total uncertainty); BK18 sigma(r) = 0.009 from its simulations")
# twin: simulated r measurements, does the frozen rule (r_hat > 3 sigma) separate a cyclic (r = 0) from an r = 0.004 inflation-like injection?
rng = np.random.default_rng(446400); tw = []
for rt in (0.0, 0.002, 0.004):
    rh = rt + rng.normal(0, 0.001, 2000); tw.append(dict(r_true=rt, frac_detect_3sigma=float(np.mean(rh > 0.003))))
R["TWIN_LiteBIRD_rule"] = tw
R["look_elsewhere"] = dict(trials=len(V), note="each variant/hybrid scored against r and n_s (summary checks, no new fit)")
json.dump(R, open(os.path.join(TR, "hill_reset.json"), "w"), indent=1, default=float); print(json.dumps(rows[:4], indent=0)[:1500]); print(tw)
