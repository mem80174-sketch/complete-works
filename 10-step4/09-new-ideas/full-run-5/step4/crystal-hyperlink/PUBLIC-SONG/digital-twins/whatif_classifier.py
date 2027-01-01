#!/usr/bin/env python3
"""WHAT-IF classifier: given a LEAK-LEDGER residual's measured signatures, rank which HYPOTHETICAL templates (or 'leak'/'fluke') it best matches, with likelihood ratios.
Features: flips_with_drive (fraction of ABBA blocks with drive-locked sign), echo_exponent (fitted power of T60), orientation_flip (fraction of flips upright vs inverted),
annual_cos (perihelion-phased coefficient sign/size in sd units), n_senses (independent senses showing it). A twin/bench aid only; it cannot prove anything."""
import json, math
from pathlib import Path
T = {  # expected feature values (mean, sd) or probabilities
 "T1_note_locked_force_g":  dict(flip=0.95, echo=(0.0, 0.25), orient=0.95, annual=(0, 1), senses=(2.5, 1.0)),
 "T1_note_locked_force_ac": dict(flip=0.95, echo=(0.5, 0.25), orient=0.05, annual=(0, 1), senses=(2.5, 1.0)),
 "T2_non_reciprocal":       dict(flip=0.5, echo=(1.0, 0.25), orient=0.05, annual=(0, 1), senses=(3.0, 1.0)),
 "T3_still_point_damping":  dict(flip=0.05, echo=(1.0, 0.4), orient=0.05, annual=(0, 1), senses=(2.0, 1.0)),
 "T4_B_acoustic_coupling":  dict(flip=0.05, echo=(0.0, 0.25), orient=0.05, annual=(0, 1), senses=(1.0, 0.5)),
 "T6_song_locked_streaming":dict(flip=0.05, echo=(1.0, 0.25), orient=0.05, annual=(0, 1), senses=(2.0, 1.0)),
 "sun_linked_1_over_r2":    dict(flip=0.05, echo=(0.0, 0.5), orient=0.05, annual=(4, 1.5), senses=(2.0, 1.0)),
 "generic_dark_port":       dict(flip=0.95, echo=(0.5, 0.4), orient=0.05, annual=(0, 1), senses=(1.5, 1.0)),
 "leak":                    dict(flip=0.95, echo=(0.5, 0.25), orient=0.3, annual=(0, 1.5), senses=(1.2, 0.6)),
 "fluke":                   dict(flip=0.5, echo=(0.0, 1.0), orient=0.5, annual=(0, 1), senses=(1.0, 0.4)),
}
def loglik(tpl, obs):
    ll = 0.0
    for key, okey in (("flip", "flips_with_drive"), ("orient", "orientation_flip")):
        if obs.get(okey) is not None: p = min(max(tpl[key], 0.02), 0.98); x = obs[okey]; ll += x*math.log(p) + (1-x)*math.log(1-p)
    for key, okey in (("echo", "echo_exponent"), ("annual", "annual_cos_sd"), ("senses", "n_senses")):
        if obs.get(okey) is not None: m, s = tpl[key]; ll += -0.5*((obs[okey]-m)/s)**2 - math.log(s)
    return ll
def classify(obs):
    L = {k: loglik(v, obs) for k, v in T.items()}; ref = max(L["leak"], L["fluke"])
    rank = sorted(L, key=L.get, reverse=True)
    return dict(best=rank[0], ranking=[dict(template=k, log10_LR_vs_best_mundane=(L[k]-ref)/math.log(10)) for k in rank])
if __name__ == "__main__":
    examples = {"KFR-quiet-dB (explained)": dict(flips_with_drive=1.0, echo_exponent=None, orientation_flip=0.0, annual_cos_sd=None, n_senses=1),
                "typical speaker leak": dict(flips_with_drive=1.0, echo_exponent=0.5, orientation_flip=0.2, annual_cos_sd=0.3, n_senses=1),
                "synthetic T6-like residual": dict(flips_with_drive=0.0, echo_exponent=1.05, orientation_flip=0.0, annual_cos_sd=0.1, n_senses=3)}
    out = {k: classify(v) for k, v in examples.items()}
    Path("twin-results/WHATIF-CLASSIFIER-EXAMPLES.json").write_text(json.dumps(out, indent=1))
    for k, v in out.items(): print(k, "->", v["best"], [(r["template"], round(r["log10_LR_vs_best_mundane"], 2)) for r in v["ranking"][:3]])
