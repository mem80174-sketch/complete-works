# Three-tier interconnect (dossier 034)

Job: move data with least energy and delay at each distance. Metric: fJ per bit and ps per hop.
Baseline: on-chip copper (0.2 pF/mm, 0.7 V, repeaters every 2 mm), short reach die-to-die PHY at 0.25 pJ/bit (UCIe, Nature Electronics 2024), long reach SerDes about 1.5 pJ/bit, and co-packaged optics at 6.25 pJ/bit (NVIDIA CPO port).
Checks: wire switching energy matches the hand value 49 fJ/mm; RC delay scales with length squared.

Versions:
- Copper with GEM gel cladding: mixed, small. A 0.5 um gel coat at 0.2 W/mK raises wire to sink thermal resistance 6 percent over oxide; at 2.0 it is equal. Break-even cladding conductivity 1.4 W/mK. Switching energy scales with permittivity: silicone gel about 2.7 to 3.3 against oxide 3.9 could save up to about 30 percent, but low-k dielectrics at 2.4 to 2.7 are already used, so break-even permittivity equals the low-k value. The gel permittivity is unmeasured.
- Laser prism crystal optical: depends on unmeasured conversion energy. With commercial CPO at 6.25 pJ, optics beat on-chip copper only beyond 116 mm. With the filing's assumed 400 fJ overhead, beyond 8 mm. Break-even overhead: 530 fJ at 10 mm, 1070 fJ at 20 mm, 2690 fJ at 50 mm.
- Wireless hop past: mixed. At 2 pJ per bit it uses more energy than copper below 37 mm. It is faster than copper beyond about 2 mm, and faster than a copper detour around an obstacle (1 mm hop, 5 mm obstacle: 23 ps against 283 ps), at 3 to 12 times the energy unless the detour is long.
- Full three-tier mix: with CPO optics it equals the strongest baseline below about 37 mm; from 50 mm wireless at 2 pJ beats copper and short reach PHY (2025 against 2650 fJ at 50 mm), if wireless reaches that far. With the assumed 400 fJ optics it beats the baseline from about 8 mm.
- Earlier distance based paths: same link choices, same results as the mix.

Compact payloads and Flashpoints apply to every link, so they do not change the ranking. Syldrun scheduling raises use toward limits only.
Limits: antenna area, crosstalk, waveguide loss and cost not modeled; wireless reach beyond a few cm is optimistic.
