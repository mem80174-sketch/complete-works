import json, os
from pathlib import Path
V = Path("PUBLIC-SONG/virtual-bench"); J = lambda f: json.load(open(V/f))
A, B, K, D = J("VB-A-TERMS-RESULTS-.json"), J("VB-B-DARK-PORT-RESULTS-.json"), J("KFR-LADDER-RESULTS-.json"), J("VB-D-THERMAL-FDT-RESULTS-.json")
TW = {n: json.load(open("PUBLIC-SONG/digital-twins/twin-results/%s.json" % n)) for n in ("oil_lever", "smoke_piv", "dark_port", "orientation_flip", "thermal_floor", "echo_box", "node_trap", "holo_hitmap")}
g = lambda x: "-" if x is None else ("%.2g" % x)
rows = []
for k in ("T1_note_locked_force", "T2_non_reciprocal", "T3_still_point_damping", "T4_B_acoustic_coupling", "T6_timing_locked_streaming"):
    ch = A[k]["channels"]; rows.append("| %s | %s | %s | %s | %s | %s |" % (k, g(ch.get("lever", {}).get("mde_eps_80pct_power")), g(ch.get("faraday", {}).get("mde_eps_80pct_power")), g(ch.get("piv", {}).get("mde_eps_80pct_power")), g(ch.get("droplet", {}).get("mde_eps_80pct_power")), A[k]["existing_limits"][:160]))
y = A["T5_yukawa"]
lb = "\n".join("| %s | %.1f dB | %s |" % (n, b["total_null_dB"], b["dominant"]) for n, b in B["leak_budget"].items)
s = f"""# VIRTUAL-BENCH / DIGITAL TWINS ()

Credit: the project, with the AI assistant review (Project-tooling Bot).

**This is a sensitivity and signature study, not proof.** The simulation cannot show that any of these terms exist. It shows where the real bench should look and how small an effect it could catch. Every extra term below is labeled HYPOTHETICAL and has a coupling dial eps; eps = 0 is standard physics.

The runnable open-code version is in `../digital-twins/` (one twin per rig, `python twins.py --twin all`).

## 1. Baseline twin (standard physics only)
The oil tray uses a laser lever, a Faraday threshold and droplets. The smoke uses PIV. The node trap holds a droplet. Noise models are taken from DETECTOR-B1/B2: 0.1 px centroid on a 2 m lever, PIV 1.25 mm/s per pair, droplet Brownian plus 2 um air jitter, run-to-run repeatability of 1-3%. All are labeled ASSUMED where they are not measured. 10 runs per arm, alpha 0.0125 per channel, power 0.8.

## 2. HYPOTHETICAL terms: minimum detectable eps per channel (analytic + Monte Carlo injection-recovery)
| term | laser lever | Faraday | smoke PIV | droplet | existing limits |
|---|---|---|---|---|---|
{chr(10).join(rows)}
| T5_yukawa (alpha) | - | - | - | best |alpha| ~ {y["min_mde_alpha"]:.0f} | **Excluded**: {"; ".join(y["existing_limits"][:3])} |

Sensitivity curves: `VB-SENSITIVITY-*.png`. The T5 Yukawa curve sits many orders above Eot-Wash and Irvine limits, so it is kept only as a teaching example of how a fifth-force search is parameterized.

## 3. DARK-PORT: the still point as a null detector (now the primary)
Precedents: {B["precedents"][0][:120]}...; Bracewell 1978 nulling; the Wheatstone bridge null. The exact null identity |1-(1+d)e^(i phi)|^2 = d^2 + 2(1+d)(1-cos phi) is formally checked in Lean (`../lean/`).

| setting | null depth | dominant leak |
|---|---|---|
{lb}

{B["principle"]}

Floors: air thermal pressure noise is {B["thermal_floor_air"]["per_frequency"]["1000"]["dB_SPL_per_rtHz"]:.1f} dB SPL/rtHz at 1 kHz and {B["thermal_floor_air"]["per_frequency"]["72"]["dB_SPL_per_rtHz"]:.1f} at 72 Hz (Mellen 1952; the Sivian & White 1933 piston value is 3 dB higher). That is about {B["thermal_floor_air"]["band_20Hz_20kHz_dB_SPL"]:.1f} dB SPL over 20 Hz-20 kHz. Droplet Brownian floor (1 mm, 40 kHz node): {B["droplet_brownian_floor"]["x_rms_m"]:.1e} m rms. {B["laser_lever_floor"]["verdict"]} **The true floor is thermal, not absolute nothing**, and in practice the mic and the room set the floor first.

Dark vs bright, honestly: the gain applies only to fingerprints that are not proportional to local pressure. A term riding on pressure is nulled along with the carrier. Velocity- and gradient-coupled terms survive, because a pressure node is a velocity antinode.

## 4. KNOWN-FAINT-REFERENCE ladder (6 dB steps)
Recovery limits in dB re the native truncation residual (-96.3 dBFS): digital {K["ports"]["digital"]["recovery_limit_dB_re_native"]}, acoustic bright port {K["ports"]["bright"]["recovery_limit_dB_re_native"]}, acoustic dark port {K["ports"]["dark"]["recovery_limit_dB_re_native"]}. **Dark over bright = {K["dark_over_bright_gain_dB"]} dB**, against a null of -29.6 dB. {K["honest_note"]} The open twin (`dark_port`) independently gives {TW["dark_port"]["dark_over_bright_gain_dB"]:.1f} dB on a coarse grid. PNG: `KFR-LADDER-BRIGHT-VS-DARK-.png`. Each bench run injects the calibration pattern at a fixed level below the null and must recover it (prereg ADD4).
"""
fd = os.open(str(V/"VIRTUAL-BENCH.md"), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, s.encode); os.close(fd); print(len(s))
