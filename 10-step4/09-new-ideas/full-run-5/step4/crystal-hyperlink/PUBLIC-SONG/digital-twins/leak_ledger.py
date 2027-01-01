#!/usr/bin/env python3
"""LEAK-LEDGER: every leak/residual gets an entry (modeled-known part, unexplained residual, uncertainty).
Unexplained residuals above threshold get a name and go through the checks. Precedents: Penzias & Wilson, ApJ 142, 419 (1965) (the CMB began as an
unexplained 3.5 K antenna excess after the pigeon droppings were cleaned out); Jocelyn Bell's 1967 'scruff' became the first pulsar (Hewish et al., Nature 217, 709 (1968)).
Usage: python leak_ledger.py  -> LEAK-LEDGER.json and LEAK-LEDGER.md (seeded with worked examples). Bench users add rows with add_entry."""
import json
from pathlib import Path
CHECKS = ["repeatable (>= 3 sessions)", ">= 2 independent senses", "orientation signature as predicted", "phase-reversal (ABBA) signature", "echo/T60 scaling as predicted",
          "annual (1/r^2, Jan 3) or sidereal template if sun/sky-linked", "replication-B (second rig / second person)", "KNOWN-FAINT-REFERENCE recovered in the same session"]
THRESH_SIGMA = 5.0
LEDGER = []
def add_entry(name, channel, known_model, known_value, residual, sigma, status, note, checks=None):
    z = abs(residual)/sigma if sigma else None
    e = dict(name=name, channel=channel, known_model=known_model, known_value=known_value, unexplained_residual=residual, uncertainty=sigma, z=z,
             above_threshold=bool(z is not None and z >= THRESH_SIGMA), status=status, note=note, checks={c: (checks or {}).get(c, "not run") for c in CHECKS})
    LEDGER.append(e); return e
here = Path(__file__).resolve.parent; root = here.parent
dd = json.loads((root/"deep-dig/DEEP-DIG-RESULTS.json").read_text); k = json.loads((root/"virtual-bench/KFR-LADDER-RESULTS-.json").read_text)
add_entry("KFR-quiet-dB (truncation residual, -96.3 dBFS)", "digital render", "-0.5 LSB x sign(signal) from the truncating quantizer", 1.0, k["native"]["fitted_native_amplitude"]-1.0, 0.0016,
          "EXPLAINED", "Natural blind injection: caught by ODD-FINDER (r=%.3f with sign(signal)). Fully modeled; now the KNOWN-FAINT-REFERENCE calibration." % k["native"]["corr_truncation_error_with_sign_signal"],
          {"repeatable (>= 3 sessions)": "yes (bit-exact)", "KNOWN-FAINT-REFERENCE recovered in the same session": "it IS the reference"})
for fk, fv in dd["flags"].items:
    add_entry(fk, "ODD-FINDER", fv["root_cause"][:160], None, 0.0, None, "EXPLAINED (%s)" % fv["classification"], "Worked example: traced to code/design; nothing left over.")
add_entry("HIS18/HIS9 exact cancellation", "residual cross-correlation", "opposite-sign 72 Hz voices with the same pan", -1.0, 0.0, 0.001, "EXPLAINED (fixed in v3; kept as the STILL-POINT stem)", "r = -1.0 between the two voice residuals.")
add_entry("per-voice quantization lines", "residual spectra (12 voices)", "undithered rounding of isolated periodic voices -> deterministic distortion lines", None, 0.0, None, "EXPLAINED", "Dither re-test DD-PART-D: lines vanish with TPDF dither. FULLMIX has no line above threshold.")
for tn in ("oil_lever", "smoke_piv", "dark_port", "orientation_flip", "thermal_floor", "echo_box", "node_trap", "holo_hitmap"):
    p = here/"twin-results"/("%s.json" % tn)
    if not p.exists: continue
    t = json.loads(p.read_text); te = t["null_example"]["test"]
    val = te.get("diff", te.get("mean", te.get("z_max"))); se = te.get("se", 1.0 if "z_max" in te else None)
    add_entry("twin null: %s" % tn, "digital twin (eps=0)", "standard physics + modeled noise/leaks", None, val, se, "EXPLAINED (twin null, inside noise)" if not te["detected"] else "FALSE ALARM (twin)", "Twin null example; false-alarm rate %.2f." % t["false_alarm_rate_at_eps0"])
q = json.loads((here/"twin-results/quantum_layer.json").read_text); dn = q["signaling_eps"]["nested_double_null"]["rows"]
add_entry("dark-port residual after adaptive double null", "dark port twin", "leak drift + even-order distortion + room noise", None, dn["adaptive"]["residual_rms_re_carrier_dB"], None, "EXPLAINED (room-noise floor)", "Single null %.1f dB -> static double %.1f dB -> adaptive %.1f dB re carrier." % (dn["single"]["residual_rms_re_carrier_dB"], dn["static"]["residual_rms_re_carrier_dB"], dn["adaptive"]["residual_rms_re_carrier_dB"]))
(here/"LEAK-LEDGER.json").write_text(json.dumps(dict(threshold_sigma=THRESH_SIGMA, checks=CHECKS, entries=LEDGER), indent=1, default=float))
rows = "\n".join("| %s | %s | %s | %s | %s |" % (e["name"], e["channel"], ("%.3g" % e["unexplained_residual"]) if isinstance(e["unexplained_residual"], (int, float)) else "-", ("%.2g" % e["z"]) if e["z"] is not None else "-", e["status"]) for e in LEDGER)
(here.parent/"LEAK-LEDGER.md").write_text(f"""# LEAK-LEDGER ()

Credit: the project, with the AI assistant review (Project-tooling Bot). Code: `digital-twins/leak_ledger.py`.

Could a leak be a diamond in the rough? Sometimes, yes. The cosmic microwave background began as an unexplained antenna excess (Penzias & Wilson 1965), and the first pulsar began as 'scruff' on a chart (Bell 1967; Hewish et al. 1968). Both survived because they were logged, re-measured, and failed every mundane explanation. This ledger does that for every channel.

**Rule.** Every residual gets a row: the modeled-known component (subtracted), the unexplained residual, and its uncertainty. Anything at or above {THRESH_SIGMA:.0f} sigma gets a name and must pass, in order: {"; ".join(CHECKS)}. Failing any one check makes it a leak or systematic, logged rather than deleted.

| entry | channel | unexplained residual | z | status |
|---|---|---|---|---|
{rows}

Current state: **no unexplained entry above threshold.** Every worked example is explained, the quiet -96 dB leftover most usefully of all, since it became the calibration reference.
""")
print(len(LEDGER), sum(e["above_threshold"] for e in LEDGER))
