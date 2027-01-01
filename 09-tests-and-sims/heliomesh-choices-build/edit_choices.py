import os
os.umask(0o077)
from pathlib import Path
p = Path('/workspace/legal/heliomesh-us-provisional-2026-12-20/01-MYSTERIUM-HELIOMESH-001-SPECIFICATION.md')
md = p.read_text(encoding='utf-8')

def rep(old, new, count=1):
    global md
    n = md.count(old)
    assert n == count, (n, old[:80])
    md = md.replace(old, new)

anchor = "and the architecture options of HelioMesh Prime store-and-forward (2110), V2 pass-through (2112), and phased start-small-then-grand growth (2114), with earlier versions kept as selectable options."
i = md.index(anchor) + len(anchor)
fig22 = ("\n\n- **FIG. 22** is a six-panel diagram of the selected optional add-on embodiments (HM-C2 to HM-C7) showing, in panel (a), the dual-wavelength atmospheric compensation pair (2200) with the low-power probe wavelength source (2202), the co-propagating 1550 nm power beam (2204), the probe return receiver and cloud optical depth processor (2206), and the alternate ground hub and microwave fallback switch (2208); in panel (b), the metamaterial reconfigurable-surface ground concentrator (2220) with electronically steerable passive metamaterial phase-shifting tiles (2222) around the dual-use microwave rectenna array (802) and the sidelobe spill recapture path (2224); in panel (c), the lunar permanently shadowed crater rim passive relay tower (2240) with the elevated passive optical relay mirror (2242), the redirected beam path (2244), and the permanently shadowed crater floor receiver (2246); in panel (d), the automated ground perimeter millimeter-wave wildlife and airspace defocus curtain (2260) with the upward-looking millimeter-wave radar (2262), the thermal curtain sensor array (2264), and the sub-millisecond phase-defocus controller (2266); in panel (e), the counter-rotating magnetic-bearing flywheel orbital buffer (2280) with the counter-rotating flywheel rotor pair (2282), magnetic bearings (2284), and the Syldrun hand-off buffer interface (2286); and, in panel (f), the cross-constellation cryptographic power-docking billing ledger (2300) with signed watt-hour telemetry receipts (2302) and the third-party orbital power delivery docking interface (2304), each add-on selectable through the tier and option selector (2100) at Tier C, Tier M, or Tier P.")
md = md[:i] + fig22 + md[i:]

rep("All operating tiers (Tier C using commercial components, Tier M using intermediate portfolio upgrades, and Tier P using advanced full-scale configurations) and all transmission/storage options are preserved as selectable modes via mode selector 912.",
    "All operating tiers (Tier C, commercial, using commercial components; Tier M, middle / military, using intermediate portfolio upgrades; and Tier P, prime / top-end best, using advanced full-scale configurations) and all transmission/storage options are preserved as selectable modes via mode selector 912. Tiers C, M, and P are kept on equal footing, with no single lead tier locked in; a lead tier is to be selected later. Each tier holds multiple options within it wherever options exist.")

rep("Tier C (commercial, floor) builds the part from ordinary parts at today's market level. Tier M (middle) upgrades the Tier C parts with the filed materials, cooling, and control. Tier P (best) uses the best filed parts",
    "Tier C (commercial) builds the part from ordinary parts at today's market level. Tier M (middle / military) upgrades the Tier C parts with the filed materials, cooling, and control, or uses military-grade parts where selected. Tier P (prime / top-end best) uses the best filed parts")

rep("No single option is locked as the only choice; each option listed below remains available.",
    "No single option is locked as the only choice; each option listed below remains available. Tiers C (commercial), M (middle / military), and P (prime / top-end best) are kept on equal footing in this disclosure: no single lead tier is locked in, and the lead tier is to be selected later. Each of the three tiers holds multiple options within it wherever options exist.")

rep("may be built at Tier C (2102), Tier M (2104), or Tier P (2106), and may be used alone",
    "may be built at Tier C (2102), Tier M (2104), or Tier P (2106), which are kept on equal footing with no lead tier locked in, and may be used alone")

part = open('/workspace/heliomesh-choices-build/part_xiic.md', encoding='utf-8').read()
k = md.index('## PART XIII: COMPLETE BI-DIRECTIONALLY MATCHED BILL OF PARTS')
md = md[:k] + part + md[k:]

rep("| 2102 | Tier C (commercial, floor) option group | FIG. 21 |", "| 2102 | Tier C (commercial) option group | FIG. 21 |")
rep("| 2104 | Tier M (middle) option group | FIG. 21 |", "| 2104 | Tier M (middle / military) option group | FIG. 21 |")
rep("| 2106 | Tier P (best) option group | FIG. 21 |", "| 2106 | Tier P (prime / top-end best) option group | FIG. 21 |")
rows = "| 2114 | Phased start-small-then-grand growth option | FIG. 21 |\n"
new_rows = rows + """| 2200 | Dual-wavelength atmospheric compensation pair (HM-C2) | FIG. 22 |
| 2202 | Low-power probe wavelength source (1064 nm or 1310 nm) | FIG. 22 |
| 2204 | Co-propagating 1550 nm power beam | FIG. 22 |
| 2206 | Probe return receiver and cloud optical depth processor | FIG. 22 |
| 2208 | Alternate ground hub and microwave fallback switch | FIG. 22 |
| 2220 | Metamaterial reconfigurable-surface ground concentrator (HM-C3) | FIG. 22 |
| 2222 | Electronically steerable passive metamaterial phase-shifting tile | FIG. 22 |
| 2224 | Sidelobe spill recapture path | FIG. 22 |
| 2240 | Lunar permanently shadowed crater rim passive relay tower (HM-C4) | FIG. 22 |
| 2242 | Elevated passive optical relay mirror | FIG. 22 |
| 2244 | Redirected beam path into permanently shadowed crater | FIG. 22 |
| 2246 | Permanently shadowed crater floor receiver | FIG. 22 |
| 2260 | Automated ground perimeter millimeter-wave wildlife and airspace defocus curtain (HM-C5) | FIG. 22 |
| 2262 | Upward-looking millimeter-wave radar | FIG. 22 |
| 2264 | Thermal curtain sensor array | FIG. 22 |
| 2266 | Sub-millisecond phase-defocus controller | FIG. 22 |
| 2280 | Counter-rotating magnetic-bearing flywheel orbital buffer (HM-C6) | FIG. 22 |
| 2282 | Counter-rotating flywheel rotor pair | FIG. 22 |
| 2284 | Magnetic bearing | FIG. 22 |
| 2286 | Syldrun hand-off buffer interface | FIG. 22 |
| 2300 | Cross-constellation cryptographic power-docking billing ledger (HM-C7) | FIG. 22 |
| 2302 | Signed watt-hour telemetry receipt | FIG. 22 |
| 2304 | Third-party orbital power delivery docking interface | FIG. 22 |
"""
rep(rows, new_rows)

asm = open('/workspace/heliomesh-choices-build/asm_1414.md', encoding='utf-8').read()
k = md.index('## ABSTRACT')
md = md[:k] + asm + md[k:]

p.write_text(md, encoding='utf-8')
print('done', len(md))
