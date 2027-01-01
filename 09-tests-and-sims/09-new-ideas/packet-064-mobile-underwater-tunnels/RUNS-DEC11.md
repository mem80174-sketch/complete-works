# RUNS, JX-PPA-064 (mobile underwater tunnels and docking bays), Dec 11, 2026

The numbers in this packet come from the Dec 11, 2026 gap run, GAP-SIMS-AND-BENCHMARKS-DEC11 (BARGE-TUNNEL-REPORT.md, sims/barge_tunnel_sim.py, results/barge_tunnel_results.json), read only. Labels: PUBLISHED = printed by a named source; DERIVED = arithmetic on published relations; MODELED = output of the sim; ASSUMED = input chosen. No value is rounded; computed values are printed to 5 significant digits as in the source report.

| Check | Result | Label |
|---|---|---|
| Dry 9 m bore, 100 m section, cells blown, 50 m depth | uplift 7509.6 t | MODELED |
| Fixed heavy-concrete ballast to neutral buoyancy, 300 m to 50 m depth | 5771.7 to 7037.4 t per 100 m | MODELED |
| Flat hex wall against circular shell | 7.2334 times (S355, 300 m) to 22.094 times (HY-80, 50 m) | DERIVED |
| 9 m Gina-type seal reaches the published 150,000 kN | at 234.57 m depth | DERIVED |
| Pump the 100 m bore out at 100 m depth (0.70 efficiency, ASSUMED) | 9.1353 GJ | MODELED |
| One 100 m section in a 1.0 m/s cross current, thruster shaft power | 2.3686 to 4.1872 MW | MODELED |
| Flight-portable 2.4 m bore, 200 m rating | 8.619 m (20,000 kg sling); 35.302 m (77,519 kg cargo) | MODELED |

Benchmark per-metre masses added in this build (DERIVED from published element figures): Fehmarnbelt 73,500 t / 217 m = 338.71 t/m; Oresund 55,000 t / 176 m = 312.5 t/m; Marmaray 18,000 t / 135 m = 133.33 t/m; HZMB 411.11 to 422.22 t/m. Seal test pressure 9 bar = 89.537 m of seawater (DERIVED, gauge pressure assumed).

Not modeled (leftovers to watch, exact gaps kept): hull stress at docking ends and bulkhead design; single-seal line-load limit against the 6.785 MN/m at 300 m for a 9 m bore (only the 150,000 kN total was found); ballast placement in the bore floor and the road deck mass; wave and ship-impact loads, vortex-induced vibration of tethers, fatigue; blown-cell wall thickness at nonzero differential pressure; seabed bearing failure and scour; seabed mound geometry. Near-miss kept: BWR 1.10 at 300 m needs 5675.8 t of concrete per 100 m, 0.94816 of the cell ring volume.
