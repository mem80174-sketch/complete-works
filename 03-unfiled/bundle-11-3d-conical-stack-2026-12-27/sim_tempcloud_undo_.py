#!/usr/bin/env python3
""" first-order modeled update: ephemeral temp-cloud / shadow-sandbox ingress isolation ("Temps")
+ staged commit + atomic undo/rollback + key revocation, applied on top of the  Loop 6 state.
Private (mode 600). Modeled pointers, not measurements. No 100.000% claim; residuals stated."""
import os, json, time
os.umask(0o077)
t0 = time.time()
OUT = "/workspace/legal/bundle-11-3d-conical-stack-2026-12-27"
CASES = ["worst", "middle", "best"]

#  Loop 6 containment (capped by bypass floor): worst 99.75, middle 99.88, best 99.96
BEFORE_CONT = {"worst": 0.9975, "middle": 0.9988, "best": 0.9996}
# Split of the  residual (shares sum to 1.00). Assumption, stated explicitly.
SPLIT = {"stolen_key_write": 0.45, "readonly_exposure": 0.20, "irreversible_external": 0.15,
         "supply_chain_implant": 0.12, "side_channel_openings": 0.08}
WRITE_CLASSES = ["stolen_key_write", "irreversible_external", "supply_chain_implant", "side_channel_openings"]

# Fraction of each residual class that REMAINS after Temps + staged commit + atomic undo + revocation
REMAIN = {
  "worst":  {"stolen_key_write": 0.10, "readonly_exposure": 0.70, "irreversible_external": 0.40,
             "supply_chain_implant": 1.00, "side_channel_openings": 0.95, "temp_escape": 0.00040},
  "middle": {"stolen_key_write": 0.03, "readonly_exposure": 0.45, "irreversible_external": 0.20,
             "supply_chain_implant": 1.00, "side_channel_openings": 0.90, "temp_escape": 0.00012},
  "best":   {"stolen_key_write": 0.005, "readonly_exposure": 0.25, "irreversible_external": 0.08,
             "supply_chain_implant": 1.00, "side_channel_openings": 0.85, "temp_escape": 0.00003},
}
# stolen_key_write remaining = 1 - detection by behavioral/quorum/policy mismatch before commit
# readonly_exposure remaining = ungated share of Temp-mirrored data reads
# irreversible_external remaining = share not held behind commit delay
# supply_chain_implant remaining = 1.00 (hardware implant inside live core is not reached by ingress Temps)
# side_channel_openings remaining = mostly physical openings
# temp_escape = absolute probability a hostile action escapes a Temp into the live core

rows = []
for c in CASES:
    m0 = 1 - BEFORE_CONT[c]
    comp = {k: m0 * s for k, s in SPLIT.items()}
    r = REMAIN[c]
    after = {k: comp[k] * r[k] for k in SPLIT}
    write_before = sum(comp[k] for k in WRITE_CLASSES)
    write_after = sum(after[k] for k in WRITE_CLASSES) + r["temp_escape"]
    overall_before = m0
    overall_after = sum(after.values()) + r["temp_escape"]
    rows.append({
        "case": c,
        "residual_before_split": {k: float(f"{v:.3e}") for k, v in comp.items()},
        "residual_after_split": {k: float(f"{v:.3e}") for k, v in after.items()},
        "temp_escape_residual": r["temp_escape"],
        "write_corruption_containment_before_pct": round(100 * (1 - write_before), 6),
        "write_corruption_containment_after_pct": round(100 * (1 - write_after), 6),
        "write_residual_before": float(f"{write_before:.3e}"),
        "write_residual_after": float(f"{write_after:.3e}"),
        "overall_containment_before_pct": round(100 * (1 - overall_before), 6),
        "overall_containment_after_pct": round(100 * (1 - overall_after), 6),
        "overall_residual_before": float(f"{overall_before:.3e}"),
        "overall_residual_after": float(f"{overall_after:.3e}"),
    })

# loops continuing from  Loop 8 (mean composite 99.8768; probe/tamper unchanged, containment = overall)
PROBE = {"worst": 99.83842, "middle": 99.927792, "best": 99.976163}
TAMPER = {"worst": 99.728524, "middle": 99.873695, "best": 99.956888}
def comp(c, cont):
    return (PROBE[c] + TAMPER[c] + cont) / 3
loops = []
prev = None
stages = [
  ("Loop 8 ( end)", {c: rows[i]["overall_containment_before_pct"] for i, c in enumerate(CASES)}),
  ("Loop 9: + ephemeral Temp ingress isolation", None),
  ("Loop 10: + staged commit, atomic undo, key revocation", {c: rows[i]["overall_containment_after_pct"] for i, c in enumerate(CASES)}),
  ("Loop 11: refinement pass", {c: rows[i]["overall_containment_after_pct"] for i, c in enumerate(CASES)}),
]
# Loop 9 intermediate: Temps isolate ingress and discard hostile Temps, but without staged-commit undo
# half of the stolen-key write reduction and half of irreversible-external hold are credited to isolation alone
inter = {}
for i, c in enumerate(CASES):
    m0 = 1 - BEFORE_CONT[c]
    comp_ = {k: m0 * s for k, s in SPLIT.items()}
    r = REMAIN[c]
    half = lambda k: comp_[k] * (1 - (1 - r[k]) * 0.5)
    miss = (half("stolen_key_write") + comp_["readonly_exposure"] * (1 - (1 - r["readonly_exposure"]) * 0.5)
            + half("irreversible_external") + comp_["supply_chain_implant"] + comp_["side_channel_openings"]
            + r["temp_escape"])
    inter[c] = 100 * (1 - miss)
stages[1] = (stages[1][0], inter)
for name, cont in stages:
    vals = {c: comp(c, cont[c]) for c in CASES}
    mean = sum(vals.values()) / 3
    row = {"loop": name, "containment_pct": {c: round(cont[c], 6) for c in CASES},
           "composite_pct": {c: round(vals[c], 6) for c in CASES}, "mean_composite_pct": round(mean, 4)}
    if prev is not None:
        row["marginal_pts"] = round(mean - prev, 4)
        row["marginal_relative_pct"] = round(100 * (mean - prev) / prev, 4)
    prev = mean
    loops.append(row)

res = {"model": "first-order modeled, not measured;  Temps + staged commit + atomic undo + key revocation; residuals stated; no 100.000% claim",
       "assumptions": {"residual_split": SPLIT, "remaining_fraction_after": REMAIN,
                       "before_state": " Loop 6/8 containment"},
       "cases": rows, "loops": loops, "runtime_s": round(time.time() - t0, 3)}
json.dump(res, open(os.path.join(OUT, "BENCHMARK-TEMPCLOUD-UNDO--PRIVATE.json"), "w"), indent=1)
L = ["# PRIVATE  TEMP-CLOUD INGRESS + STAGED-COMMIT UNDO BENCHMARK (first-order modeled)", "",
     "Modeled, not measured. Before =  Loop 6/8 containment. No 100.000% claim.", ""]
for r in rows:
    L.append(f"## {r['case']}")
    L.append(f"- write/corruption containment: before {r['write_corruption_containment_before_pct']}% (residual {r['write_residual_before']}) -> after {r['write_corruption_containment_after_pct']}% (residual {r['write_residual_after']})")
    L.append(f"- overall containment: before {r['overall_containment_before_pct']}% (residual {r['overall_residual_before']}) -> after {r['overall_containment_after_pct']}% (residual {r['overall_residual_after']})")
    L.append(f"- residual before split: {r['residual_before_split']}")
    L.append(f"- residual after split: {r['residual_after_split']} + temp escape {r['temp_escape_residual']}")
    L.append("")
L.append("## Loops")
for l in loops:
    L.append(f"- {l['loop']}: mean composite {l['mean_composite_pct']}% | marginal {l.get('marginal_relative_pct', '-')}% | containment {l['containment_pct']}")
L.append(f"runtime_s {res['runtime_s']}")
open(os.path.join(OUT, "BENCHMARK-TEMPCLOUD-UNDO--PRIVATE.md"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
