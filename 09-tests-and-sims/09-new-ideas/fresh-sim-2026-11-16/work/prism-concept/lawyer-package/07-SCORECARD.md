# 07 — Scorecard (lawyer package, 16 Nov 2026)
Follows the check order: prior art → science/sims → claims/drawings → scorecard. ✅ pass · ⚠️ pass with condition · ❌ fail / open

| Area | Result | Evidence |
|---|---|---|
| Novelty of core combination (0/1 unequal paths + frequent→short + holding latch/deskew) | ✅ not found in refs read | 02 map; professional search still needed |
| Optical inter-die data alone; colour per layer alone; coolant gap alone | ❌ anticipated (Samsung US9449653B2, IBM US9748218B1) | Dependents only |
| Gating tied to latch state | ⚠️ likely novel in combination; gating alone is old (EcoLaser, Broadcom) | 02 |
| Link budget, all 18 models | ✅ 6.3–10.1 dB headroom vs 17 dBm/lane | A |
| Crosstalk | ✅ AWG-class (p95 2.48 dB); ❌ first-order rings | B |
| Skew within one UI → latch deskew works | ✅ 19.4 ps p99.9 = 0.35 UI at 18 Gb/s | C |
| Receiverless latch | ⚠️ only if ≤5 fF at −10 dBm; otherwise TIA | D |
| On-top hotspot 14.6 W/mm² | ❌ at 13 mm²K/W; ✅ at 3 mm²K/W graded die | E |
| TFLN mechanical | ⚠️ thick die + room-temperature bond only | F |
| Cu–Cu EM | ✅ ~23 yr at ≤1e5 A/cm², 85 °C (Ea assumed) | G |
| Power delivery through cooling layer | ✅ 5–14 % footprint | G |
| Thermal cycling | ❌ open (no Cu–Cu exponent; needs coupons) | G |
| Yield, 16-high | ⚠️ 73–97 % depending on die/bond yield; spares help | H |
| Light through coolant | ✅ sealed pillar 0 dB; ⚠️ water at 1550 nm 0.7 dB | I |
| Gating timing | ⚠️ gate ≥1 window early; SOA transients not modelled | J |
| §112 enablement / written description / best mode | ⚠️ add definitions + range table + latch spec | 01 §1 |
| Claims draft (20 claims: 3 independent + 17 dependent) | ✅ draft for counsel | 03 |
| Drawings FIG. 1–7 (PNG + PDF) with numerals | ✅ schematic; draftsperson to redraw | DRAWINGS-KEY |
| Manufacturing path | ⚠️ feasible with partners; laser count and 16-high bonding gate Gen-2 | 06 |
| Name "PRISM" | ⚠️ trademark clash (arXiv 2603.21576) | 02 |
| Filing | ❌ not filed (needs the OK) | — |
