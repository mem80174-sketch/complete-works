# Sim coverage 

| Sim | Status |
|---|---|
| SP1 one road section: usable volume m3 / payload t (worst, mid, best) | first-order, run |
| SP2 energy carried if a section is a fuel section (MWh thermal, diesel; batteries 0.12–0.20 kWh/kg shown) | first-order, run |
| SP3 multi-section superstructure (F4 sections), N = 1..24 | first-order, run |
| SP4 joined hex ring of 6: tip-margin ratio vs one section (base half-width ratio) | first-order, run |
| SP6 sealed #28 shared leg kit, 6-section fleet payload t (all hybrid vs 5 plain + 1 walker-kit section) | first-order, run |
| SP7 sealed #29 hex-corner tanks: volume back per hex section m3 (corner fill 30/50/70%) | first-order, run |
| SP5 hybrid vs legs-only per road section (mid) | first-order, run |
| LEARN observer accuracy per pass (label noise 20%/5%/0%) | first-order, run |
| RECAPTURE rule (recaptured <= leftover available; no over-unity) | first-order, run |
| C1 #264 one super cable vs 4 cables at equal copper (W) | PASS |
| C2 #286 H-tree superlink: path-length skew (equal-length by construction) | PASS |
| C2b #286 reach to a leaf, 6 levels, branch break odds 10%/5%/1% (no alternate -> 1 alternate -> 2 alternates) | PASS |
| C3 #24 magnetic shield factor (mu-metal class shell, D 0.1 m, t 0.5/1/2 mm, mu 10k/30k/60k) | PASS |
| C3b field at 5 cm from 1000 A (mT) | PASS |
| C3c superconducting shield (#24 SC option) | PASS |
| C4 SC chamber vs copper 500 mm2 per metre: copper loss W/m at 250/1000/3000 A | PASS |
| C4b SC cryo wall-plug W/m (leak x plant) | PASS |
| C5 doped silicon as a power mover (rho ~1e-5 ohm m best case) loss vs copper | PASS |
| C6 aluminium for equal resistance: area x, mass x | PASS |
| C7 #240 heat-keeping wrap on a high-current power cable: rise K / extra loss % (R_th 0.5/1.5/3 K m/W) | partial (caution) |
| C8 #278 through-material wave link efficiency (k 0.05/0.1/0.3, Q 100/200/500) | PASS |
| C9 "any size": loss per metre per ampere^2 scales as 1/area; H-tree equal-length holds at chip, board, rack, building scale | PASS |
| C10 #262 inflate/snake cable bend limits | PASS |
| C11 #271 suction/ionized zones vs high voltage | PASS |
| C12 #165 hollow-core light path latency gain vs solid glass | PASS |
| C13 #265 superunit fill in a 40 ft HC (from  sweep) | PASS |
| C14 #211 connector retention / #207 multi-port / #199 fibre+wire / #243 no-cable links / #284 data+power | PASS |
| #21 flyback recapture W saved per TV-class coil (70.8 W circulating; recovery 60/80/90%) | first-order |
| #22 getter life years (capacity 1/10/100 Pa L; leak 1e-8/1e-8/1e-9 Pa L/s) | needs_sim for the pocket leak |
| #23 holed-mask drift um over 20 K / 500 mm (steel 12e-6, Invar 1.2e-6, Super-Invar 0.3e-6) | needs_sim |
| #24 degauss reset residual field after N decaying cycles (decay 0.7/0.8/0.9 per cycle, 20 cycles) | first-order |
| #25 vacuum-channel parts: radiation tolerance | needs_sim |

Rows with heuristic pair scores only: all 315 (combine). Rows with a dedicated sim this run: #24, #165, #240, #262, #264, #265, #271, #278, #286, #305 (+ #1, #148, #153, #259/#260 as inputs), picks #5, #21–#25. needs_sim rows remaining: 134 of 161.
