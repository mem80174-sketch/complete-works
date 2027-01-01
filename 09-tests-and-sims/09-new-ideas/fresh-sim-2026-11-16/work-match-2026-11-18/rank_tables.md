**Need 300 instructions.** Combinations tried per case: 60,640. Combinations that can key all 300 in all three cases: 60,288. Combinations that also reach 90% / 99% / 99.9% success in worst / middle / best: 44.

| Rank | Carriers | Routing | Modifiers | Success % (worst / mid / best) | Lookup error | Light margin dB | Latency ns |
|---|---|---|---|---|---|---|---|
| 1 | no carrier (tag steered by switches only) | veins8-steer | HoldGate+TwinPath | 99.1 / 99.96 / 100.00 | 3e-03 / 3e-06 / 3e-09 | -5.2 / +2.6 / +9.7 | 1.22 / 0.066 / 0.00333 |
| 2 | no carrier (tag steered by switches only) | veins4-steer | HoldGate+TwinPath | 97.5 / 99.94 / 100.00 | 2e-02 / 5e-06 / 5e-09 | -7.6 / +1.4 / +9.2 | 2.03 / 0.11 / 0.00555 |
| 3 | 1s/0s fwd | veins8-steer | spares+HoldGate+TwinPath | 95.4 / 98.98 / 99.98 | 2e-03 / 2e-06 / 2e-09 | -4.0 / +3.2 / +10.0 | 0.877 / 0.0616 / 0.00666 |
| 4 | sound fwd | veins8-steer | spares+HoldGate+TwinPath | 95.3 / 98.98 / 100.00 | 3e-03 / 2e-06 / 1e-09 | -4.0 / +3.2 / +10.2 | 4.06e+04 / 2.2e+03 / 111 |
| 5 | 1s/0s fwd | veins4-steer | spares+HoldGate+TwinPath | 95.1 / 98.96 / 99.98 | 3e-03 / 3e-06 / 3e-09 | -5.2 / +2.6 / +9.7 | 1.28 / 0.0836 / 0.00777 |
| best with colour | colour fwd | veins8-steer | spares+HoldGate+TwinPath | 90.1 / 99.94 / 100.00 | 6e-02 / 1e-06 / 2e-09 | -8.8 / -1.0 / +7.0 | 8.93 / 0.462 / 0.0222 |
| best, no routing | colour fwd + sound fwd + 1s/0s fwd | none | spares+HoldGate+TwinPath | 87.7 / 98.31 / 99.98 | 9e-03 / 2e-09 / 2e-09 | -5.9 / +1.3 / +8.4 | 4.06e+04 / 2.2e+03 / 111 |
| best with helix | helix fwd | veins8-steer | spares+HoldGate+TwinPath | 94.2 / 98.80 / 100.00 | 1e-02 / 2e-03 / 6e-07 | -5.6 / +1.6 / +8.9 | 1.14 / 0.396 / 0.285 |
| best with magnet | sound fwd + 1s/0s fwd + magnet rev | none | spares+HoldGate+TwinPath | 42.7 / 98.19 / 99.98 | 5e-01 / 1e-03 / 0e+00 | -1.5 / +4.5 / +10.5 | 4.06e+06 / 2.2e+05 / 1.11e+03 |
| best with a reverse carrier | 1s/0s rev | none | spares+HoldGate+TwinPath | 81.0 / 98.31 / 99.98 | 2e-08 / 0e+00 / 0e+00 | -1.5 / +4.5 / +10.5 | 0.146 / 0.0396 / 0.00999 |
| best with roots | colour fwd + sound fwd + 1s/0s fwd | roots2-steer | spares+HoldGate+TwinPath | 87.6 / 98.31 / 99.98 | 9e-03 / 2e-09 / 2e-09 | -5.9 / +1.3 / +8.4 | 4.06e+04 / 2.2e+03 / 111 |

**Need 2,000 instructions.** Combinations tried per case: 60,640. Combinations that can key all 2,000 in all three cases: 60,008. Combinations that also reach 90% / 99% / 99.9% success in worst / middle / best: 68.

| Rank | Carriers | Routing | Modifiers | Success % (worst / mid / best) | Lookup error | Light margin dB | Latency ns |
|---|---|---|---|---|---|---|---|
| 1 | no carrier (tag steered by switches only) | veins8-steer | HoldGate+TwinPath | 98.6 / 99.95 / 100.00 | 6e-03 / 4e-06 / 4e-09 | -6.4 / +2.0 / +9.5 | 1.62 / 0.088 / 0.00444 |
| 2 | 1s/0s fwd | veins8-steer | spares+HoldGate+TwinPath | 95.1 / 98.96 / 99.96 | 3e-03 / 3e-06 / 3e-09 | -5.2 / +2.6 / +9.7 | 1.28 / 0.0836 / 0.00777 |
| 3 | sound fwd | veins8-steer | spares+HoldGate+TwinPath | 95.0 / 98.98 / 100.00 | 4e-03 / 2e-06 / 2e-09 | -5.2 / +3.2 / +10.0 | 4.06e+04 / 2.2e+03 / 111 |
| 4 | sound fwd | veins4-steer | spares+HoldGate+TwinPath | 94.6 / 99.02 / 100.00 | 7e-03 / 3e-06 / 2e-09 | -6.4 / +2.6 / +10.0 | 4.06e+04 / 2.2e+03 / 111 |
| 5 | 1s/0s fwd | veins4-steer | spares+HoldGate+TwinPath | 94.5 / 98.95 / 99.98 | 8e-03 / 4e-06 / 4e-09 | -6.4 / +2.0 / +9.5 | 1.69 / 0.106 / 0.00888 |
| best with colour | colour fwd + 1s/0s fwd | veins8-steer | spares+HoldGate+TwinPath | 89.0 / 99.92 / 100.00 | 3e-02 / 1e-06 / 2e-09 | -7.6 / -1.0 / +7.8 | 8.53 / 0.462 / 0.0222 |
| best, no routing | colour fwd + sound fwd + 1s/0s fwd | none | spares+HoldGate+TwinPath | 87.4 / 97.03 / 99.96 | 1e-02 / 2e-09 / 2e-09 | -6.3 / +1.2 / +8.4 | 4.06e+04 / 2.2e+03 / 111 |
| best with helix | helix fwd | veins8-steer | spares+HoldGate+TwinPath | 93.6 / 98.80 / 100.00 | 2e-02 / 2e-03 / 6e-07 | -6.8 / +1.6 / +8.7 | 1.54 / 0.396 / 0.286 |
| best with magnet | sound fwd + 1s/0s fwd + magnet rev | none | spares+HoldGate+TwinPath | 29.6 / 97.98 / 99.98 | 6e-01 / 2e-03 / 0e+00 | -1.5 / +4.5 / +10.5 | 4.06e+06 / 2.2e+05 / 1.11e+03 |
| best with a reverse carrier | 1s/0s rev | none | spares+HoldGate+TwinPath | 81.0 / 98.31 / 99.98 | 3e-08 / 0e+00 / 0e+00 | -1.5 / +4.5 / +10.5 | 0.179 / 0.0484 / 0.0122 |
| best with roots | colour fwd + sound fwd + 1s/0s fwd | roots2-steer | spares+HoldGate+TwinPath | 87.3 / 97.03 / 99.96 | 1e-02 / 2e-09 / 2e-09 | -6.3 / +1.2 / +8.4 | 4.06e+04 / 2.2e+03 / 111 |

**Need 20,000 instructions.** Combinations tried per case: 60,640. Combinations that can key all 20,000 in all three cases: 59,232. Combinations that also reach 90% / 99% / 99.9% success in worst / middle / best: 28.

| Rank | Carriers | Routing | Modifiers | Success % (worst / mid / best) | Lookup error | Light margin dB | Latency ns |
|---|---|---|---|---|---|---|---|
| 1 | no carrier (tag steered by switches only) | veins8-steer | HoldGate+TwinPath | 97.5 / 99.94 / 100.00 | 2e-02 / 5e-06 / 5e-09 | -7.6 / +1.4 / +9.2 | 2.03 / 0.11 / 0.00555 |
| 2 | sound fwd | veins8-steer | spares+HoldGate+TwinPath | 94.6 / 99.61 / 100.00 | 7e-03 / 4e-06 / 3e-09 | -6.4 / +2.0 / +9.7 | 4.06e+04 / 2.2e+03 / 111 |
| 3 | 1s/0s fwd | veins8-steer | spares+HoldGate+TwinPath | 94.5 / 98.95 / 99.94 | 8e-03 / 4e-06 / 4e-09 | -6.4 / +2.0 / +9.5 | 1.69 / 0.106 / 0.00888 |
| 4 | flashes fwd | veins8-steer | spares+HoldGate+TwinPath | 93.4 / 99.63 / 100.00 | 2e-02 / 2e-03 / 6e-07 | -6.4 / +2.6 / +9.7 | 2.27 / 0.77 / 0.572 |
| 5 | helix fwd | veins8-steer | spares+HoldGate+TwinPath | 91.9 / 99.43 / 100.00 | 3e-02 / 2e-03 / 6e-07 | -8.0 / +0.4 / +8.4 | 1.95 / 0.44 / 0.287 |
| best with colour | colour fwd + flashes fwd + 1s/0s fwd | veins8-steer | spares+HoldGate+TwinPath | 84.1 / 99.13 / 100.00 | 5e-02 / 2e-03 / 6e-07 | -7.6 / +0.8 / +8.3 | 8.53 / 0.44 / 0.0799 |
| best, no routing | 1s/0s rev | none | spares+HoldGate+TwinPath | 81.0 / 98.31 / 99.98 | 3e-08 / 0e+00 / 0e+00 | -1.5 / +4.5 / +10.5 | 0.244 / 0.066 / 0.0167 |
| best with helix | helix fwd | veins8-steer | spares+HoldGate+TwinPath | 91.9 / 99.43 / 100.00 | 3e-02 / 2e-03 / 6e-07 | -8.0 / +0.4 / +8.4 | 1.95 / 0.44 / 0.287 |
| best with magnet | sound rev + 1s/0s rev + magnet rev | none | spares+HoldGate+TwinPath | 16.7 / 98.10 / 99.98 | 8e-01 / 2e-03 / 0e+00 | -1.5 / +4.5 / +10.5 | 4.06e+06 / 2.2e+05 / 1.11e+03 |
| best with a reverse carrier | 1s/0s rev | none | spares+HoldGate+TwinPath | 81.0 / 98.31 / 99.98 | 3e-08 / 0e+00 / 0e+00 | -1.5 / +4.5 / +10.5 | 0.244 / 0.066 / 0.0167 |
| best with roots | 1s/0s rev | roots2-steer | spares+HoldGate+TwinPath | 81.0 / 98.31 / 99.98 | 4e-08 / 0e+00 / 0e+00 | -1.5 / +4.5 / +10.5 | 0.244 / 0.066 / 0.0167 |
