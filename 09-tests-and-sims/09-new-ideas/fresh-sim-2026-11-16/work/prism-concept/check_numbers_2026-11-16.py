# Prism optical stack -- gap checks, 16 Nov 2026. Engineering estimates; assumptions labelled.
# Canonical numbers come from /workspace/notes/prism_family.json (PDF is source of truth). PDF not edited.
import json, math
d = json.load(open('/workspace/notes/prism_family.json'))
print("== 1. TB/s re-check, all 24 models (bits x rate / 8000)")
bad = 0
for m in d['models']:
    t = round(m['bits'] * m['rate_gbps'] / 8000, 2)
    if abs(t - m['tbs']) > 0.011: bad += 1; print("  MISMATCH", m)
print(f"  {len(d['models'])} models checked, mismatches: {bad}")

print("\n== 2. Gating gap: what 'light only on a 0/1 change' can save vs what the model actually saves")
COMB, SOA = 0.35, 0.65        # model assumption (gating.py)
for p in (0.5, 0.25, 0.1):    # probability a given lane's bit changes from one bit period to the next
    ideal = SOA * (1 - p)     # ideal per-bit change-only gating of the SOA share
    for W in (1, 32):
        lit = 1 - (1 - p) ** W
        print(f"  p_change={p:.2f}, gate window {W:>2} bits: lit fraction {lit:.3f} -> laser saving {SOA*(1-lit):.1%}  (ideal per-bit {ideal:.1%})")
print("  => With a ~1 ns gate (32-bit windows) the change-only feature saves ~0 on busy lanes;")
print("     the 23-51 % savings in Table 23.15-A come from IDLE periods (whole-comb / lane-off gating),")
print("     which is what EcoLaser (ISLPED 2014) already does. Per-bit change-only gating needs a gate")
print("     faster than one bit:", [f"{1e3/r:.1f} ps @ {r} Gb/s" for r in (16,17,18)])

print("\n== 3. Top-latch receiver gap (PDF 23.10 item 2: -10 dBm photodiode-driven latch, unsourced)")
def need_dbm(C_fF, V, R, rate):
    t = 1 / (rate * 1e9)                 # one bit period
    I = C_fF * 1e-15 * V / t             # current to slew node by V in one bit
    P = I / R
    return I * 1e6, 10 * math.log10(P / 1e-3)
for label, C, V, R in (("Agarwal & Miller 2001 hybrid GaAs (40 fF, 2.5 V, 0.5 A/W)", 40, 2.5, 0.5),
                       ("assumed modern integrated Ge PD + latch (5 fF, 0.8 V, 0.9 A/W)", 5, 0.8, 0.9),
                       ("assumed differential/regenerative latch, 100 mV input (5 fF, 0.1 V, 0.9 A/W)", 5, 0.1, 0.9)):
    for rate in (16, 18):
        I, dbm = need_dbm(C, V, R, rate)
        print(f"  {label} @ {rate} Gb/s: {I:6.0f} uA -> {dbm:+5.1f} dBm per detector")
print("  => -10 dBm is plausible only if the detector + latch input node is ~5 fF or less (monolithic/hybrid-bonded PD),")
print("     or a clocked regenerative (sense-amp) latch is used (~10 dB extra margin). With 40 fF-class hybrid")
print("     detectors (Agarwal & Miller 2001) it fails by ~15 dB. Spec should state the node-capacitance assumption.")

print("\n== 4. Laser energy sanity: -10 dBm per detector x lanes")
for bits in (4096, 16384):
    P_rx = bits * 1e-4    # W optical at detectors if every lane lit
    print(f"  {bits} lanes x 0.1 mW = {P_rx:.2f} W optical at detectors; at 6.0 dB path loss -> {P_rx*10**0.6:.2f} W into stack;"
          f" at 10% wall-plug -> {P_rx*10**0.6/0.10:.0f} W electrical")
print("  PDF 23.10 item 3 gives ~150-228 W external laser per stack at 6.0 dB -- 3-10x above this bare estimate,")
print("  i.e. the PDF already carries extra comb/SOA/splitting overhead. Conservative, not an error.")
