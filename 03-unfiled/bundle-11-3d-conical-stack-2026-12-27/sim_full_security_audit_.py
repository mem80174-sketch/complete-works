#!/usr/bin/env python3
""" full security-stack audit benchmark (PRIVATE, mode 600).
First-order modeled pointers, not measurements. Re-credits the FULL existing security stack
(filed + unfiled non-secret + sealed/private, sealed credited privately only) against the six residual
gaps listed in . No 100.000% claim."""
import os, json, time
os.umask(0o077)
t0 = time.time
OUT = "/workspace/legal/bundle-11-3d-conical-stack-2026-12-27"
CASES = ["worst", "middle", "best"]

#  AFTER residuals (from BENCHMARK-TEMPCLOUD-UNDO--PRIVATE.json), absolute probabilities
T9038_AFTER = {
 "worst":  {"stolen_key_write": 0.0001125, "readonly_exposure": 0.00035, "irreversible_external": 0.00015,
             "supply_chain_implant": 0.0003, "side_channel_openings": 0.00019, "temp_escape": 0.0004},
 "middle": {"stolen_key_write": 1.62e-05, "readonly_exposure": 0.000108, "irreversible_external": 3.6e-05,
             "supply_chain_implant": 0.000144, "side_channel_openings": 8.64e-05, "temp_escape": 0.00012},
 "best":   {"stolen_key_write": 9e-07, "readonly_exposure": 2e-05, "irreversible_external": 4.8e-06,
             "supply_chain_implant": 4.8e-05, "side_channel_openings": 2.72e-05, "temp_escape": 3e-05},
}
T9038_OVERALL = {"worst": 99.84975, "middle": 99.94894, "best": 99.98691}
T9038_WRITE = {"worst": 99.88475, "middle": 99.95974, "best": 99.98891}
WRITE_CLASSES = ["stolen_key_write", "irreversible_external", "supply_chain_implant", "side_channel_openings", "temp_escape"]

# Remaining fraction of each  residual after crediting the earlier mechanisms.
# FILED_ONLY credits only mechanisms already in filed provisionals (safe to cite openly).
# FULL additionally credits sealed/private layers (private credit only; not for Bundle 10).
FILED_ONLY = {
 "worst":  {"stolen_key_write": 0.30, "readonly_exposure": 0.45, "irreversible_external": 0.30,
             "supply_chain_implant": 0.55, "side_channel_openings": 0.70, "temp_escape": 0.35},
 "middle": {"stolen_key_write": 0.18, "readonly_exposure": 0.30, "irreversible_external": 0.18,
             "supply_chain_implant": 0.40, "side_channel_openings": 0.55, "temp_escape": 0.22},
 "best":   {"stolen_key_write": 0.08, "readonly_exposure": 0.18, "irreversible_external": 0.08,
             "supply_chain_implant": 0.25, "side_channel_openings": 0.40, "temp_escape": 0.12},
}
FULL = {
 "worst":  {"stolen_key_write": 0.15, "readonly_exposure": 0.25, "irreversible_external": 0.15,
             "supply_chain_implant": 0.25, "side_channel_openings": 0.40, "temp_escape": 0.15},
 "middle": {"stolen_key_write": 0.08, "readonly_exposure": 0.15, "irreversible_external": 0.08,
             "supply_chain_implant": 0.15, "side_channel_openings": 0.28, "temp_escape": 0.08},
 "best":   {"stolen_key_write": 0.03, "readonly_exposure": 0.08, "irreversible_external": 0.03,
             "supply_chain_implant": 0.08, "side_channel_openings": 0.18, "temp_escape": 0.04},
}
# Physics / information-theoretic floors that no stack removes (absolute probability, added per class).
# stolen key: authorized-person-own-action limit (PPA-15 5.41) share; readonly: data that must be shown to do the job;
# irreversible: external effects already released beyond owner control; supply: key/C2 sleepers + shared sub-tier suppliers;
# side channel: passive remote emission through required openings; escape: shared-substrate implementation faults.
FLOOR = {
 "worst":  {"stolen_key_write": 2.0e-05, "readonly_exposure": 3.0e-05, "irreversible_external": 1.0e-05,
             "supply_chain_implant": 3.0e-05, "side_channel_openings": 4.0e-05, "temp_escape": 1.0e-05},
 "middle": {"stolen_key_write": 4.0e-06, "readonly_exposure": 6.0e-06, "irreversible_external": 2.0e-06,
             "supply_chain_implant": 6.0e-06, "side_channel_openings": 1.0e-05, "temp_escape": 2.0e-06},
 "best":   {"stolen_key_write": 5.0e-07, "readonly_exposure": 8.0e-07, "irreversible_external": 2.0e-07,
             "supply_chain_implant": 1.0e-06, "side_channel_openings": 2.0e-06, "temp_escape": 3.0e-07},
}

def run(remain):
    out = {}
    for c in CASES:
        res = {}
        for k, v in T9038_AFTER[c].items:
            res[k] = v * remain[c][k] + FLOOR[c][k]
        overall = sum(res.values)
        write = sum(res[k] for k in WRITE_CLASSES)
        out[c] = {"residual_by_class": {k: float(f"{v:.4e}") for k, v in res.items},
                  "overall_residual": float(f"{overall:.4e}"),
                  "overall_containment_pct": round(100 * (1 - overall), 6),
                  "write_residual": float(f"{write:.4e}"),
                  "write_corruption_containment_pct": round(100 * (1 - write), 6)}
    return out

filed = run(FILED_ONLY)
full = run(FULL)
res = {
 "model": "first-order modeled, not measured;  full-stack re-credit of the six  residual gaps; no 100.000% claim",
 "baseline": {"_overall_containment_pct": T9038_OVERALL, "_write_containment_pct": T9038_WRITE,
               "_after_residuals": T9038_AFTER},
 "assumptions": {
   "remaining_fraction_filed_mechanisms_only": FILED_ONLY,
   "remaining_fraction_full_stack_incl_sealed_private": FULL,
   "physics_information_floor_absolute": FLOOR,
   "note": "Remaining fractions and floors are ASSUMED first-order engineering judgments grounded in the cited mechanisms; they are not measured. Floors keep every case below 100%."},
 "filed_mechanisms_only": filed,
 "full_stack_including_sealed_private": full,
 "runtime_s": round(time.time - t0, 3),
}
jp = os.path.join(OUT, "BENCHMARK-FULL-SECURITY-AUDIT-PRIVATE.json")
json.dump(res, open(jp, "w"), indent=1)
L = ["# PRIVATE  FULL SECURITY-STACK AUDIT BENCHMARK (first-order modeled)", "",
     "Modeled, not measured. Baseline =  after temp-cloud + staged-commit undo. No 100.000% claim.", "",
     "| case |  overall | filed-mechanisms-only overall | full stack incl. sealed overall |  write | filed-only write | full-stack write |",
     "|---|---|---|---|---|---|---|"]
for c in CASES:
    L.append(f"| {c} | {T9038_OVERALL[c]}% | {filed[c]['overall_containment_pct']}% | {full[c]['overall_containment_pct']}% | {T9038_WRITE[c]}% | {filed[c]['write_corruption_containment_pct']}% | {full[c]['write_corruption_containment_pct']}% |")
L.append("")
for label, d in (("Filed mechanisms only", filed), ("Full stack including sealed/private", full)):
    L.append(f"## {label}: residual by class (absolute probability)")
    for c in CASES:
        L.append(f"- {c}: {d[c]['residual_by_class']} | overall residual {d[c]['overall_residual']}")
    L.append("")
L.append("## Assumptions")
L.append(f"- remaining fraction, filed only: {FILED_ONLY}")
L.append(f"- remaining fraction, full stack: {FULL}")
L.append(f"- physics/information floor (absolute): {FLOOR}")
L.append("- Remaining fractions and floors are ASSUMED first-order judgments, not measurements. Sealed/private credit is private only and is not for Bundle 10.")
mp = os.path.join(OUT, "BENCHMARK-FULL-SECURITY-AUDIT-PRIVATE.md")
open(mp, "w").write("\n".join(L) + "\n")
os.chmod(jp, 0o600); os.chmod(mp, 0o600)
print("\n".join(L))
