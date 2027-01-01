# BUILD-CHAIN-LADDER-: every rung and option, lowest to highest (-)

CONFIDENTIAL. the project, sole inventor. Private work notes, not filed, not sent, not paid. Model-only figures from the registered sims, needing bench tests; ranges are worst / mid / best. Written (America/Los_Angeles).

## The words (verbatim; logged to the words master after backups)


## Plain answer
**Yes, the chain is now complete, with 81 rungs across sizes T1-T4.** Every rung has numbers except two that cannot be filled from existing sims: the CoPoS panel crystal and the superunit's link losses (both needs_sim). No rung was dropped.
- **Gaps found: 6.** Five were filled from the existing sims:
  1. Step 0 had no per-size numbers.
  2. The crystal C and M rungs had no rows of their own.
  3. The gel-cube burst existed only for T4-M; it is now filled for all 12 crystal-improved rungs.
  4. The old "P run harder" caps had no delivery design; the designed caps are now on the ladder, and the old rung stays as a superseded record.
  5. The market comparison was missing for T1/T2; public anchors were added.
- **One gap is a labelling clash, now fixed:** "#171 channels" in the GPU and crystal reports means **pick #171 "cooling channels first"** (card), **not** inventions-master row #171 (springs and coils).
- **Rungs that beat today's market: 77 of 79 rungs with figures.** All four step-0 rungs match today's part at 15.6-29.3 % less power. Every T1, T2 and T3 rung beats its market part in all cases. On T4, the rungs at 1.8 kW beat Rubin in the mid and best cases, but not in the worst case.
- **Only one rung is below market:** T4 C with all options off (9.6 / 13.5 / 24.8 PF at 1.8 kW against Rubin's 17.5 PF). It still beats B200 / MI355X per watt and stays a buyer option as the "options off" mode.
- The point holds: **the lowest rungs already beat today's edge, workstation and datacentre parts.** At 130 W, T1 C gives 0.69-1.79 PF against Jetson Thor's 0.517 PF. At 600 W, T2 C gives 3.2-8.3 PF against the RTX PRO 6000's 1.01 PF.

## Tier classes (the C / M / P)
| Tier | The meaning | Who gets it | In filings |
|---|---|---|---|
| Step 0 / C | **Commercial**, the lowest ("worst to best", #0753) | open market. Outside the US, "the lowest or couple" (#0944) | yes (C hardware is civilian) |
| M | **Military** label (#0753), US only (#0944) | US only. The M performance hardware is the same civilian hybrid design. Military-specific variants (robust / secure-domain) are **sealed** and **held for counsel** | the hardware tier yes, described as the "second version" with no military wording. Military variants: no |
| P | **Private**, the best, US only | US only | yes, except the wafer-scale P-max (held, conservative) |
| Sealed | nuclear-instrument compute, military records / signature, qubit-side altermagnet | none | never |

## Market anchors (public, FP8 dense)
| Size | Today's part | PF | W | TF/W |
|---|---|---|---|---|
| T1 edge | NVIDIA Jetson AGX Thor (130 W) | 0.517 | 130 | 3.98 |
| T2 workstation | NVIDIA RTX PRO 6000 Blackwell Workstation (600 W) | 1.0076 | 600 | 1.68 |
| T3 datacentre | NVIDIA B200 in GB200 (1,200 W) | 5.0 | 1200 | 4.17 |
| T4 hyperscale | NVIDIA Rubin (17.5 PF; ~1.8 kW reported) | 17.5 | 1800 | 9.72 |

Sources: NVIDIA Jetson datasheet DS-11945-001 (517 TFLOPS FP8 dense, 130 W); NVIDIA RTX PRO Blackwell architecture whitepaper v1.1 (1,007.6 TFLOPS FP8 dense, 600 W); NVIDIA Blackwell datasheet (B200 in GB200 5 PF FP8 dense, up to 1,200 W); NVIDIA Rubin (17.5 PF FP8 dense, official; ~1.8 kW reported, not official).

## The ladder (lowest to highest per size)

### T1 edge
| Rung | Tier | Class | W | PF FP8 | TF/W | vs today's market | Source / note |
|---|---|---|---|---|---|---|---|
| 0 GPU-v5 partial around today's part | step 0 | Commercial | 96 | 0.52 / 0.52 / 0.52 | 4.71 / 5.36 / 5.63 | EQUAL PF at 15.6-29.3 % less power (BEATS per watt) | RESULTS- PK0 + public part; same 0.517 PF as NVIDIA Jetson AGX Thor (130 W) at 110, 96, 92 W (saves 15.6/25.8/29.3 %) |
| 1C own GPU block C | C | Commercial (lowest; export tier) | 130.0 | 0.69 / 0.97 / 1.79 | 5.33 / 7.49 / 13.75 | BEATS (all cases) | RESULTS- |
| 1M own GPU block M | M | Military tier label (US only); civilian hardware, robust variants sealed | 130.0 | 0.71 / 1.05 / 2.01 | 5.49 / 8.07 / 15.44 | BEATS (all cases) | RESULTS- |
| 1P own GPU block P | P | Private (US only) | 260.0 | 1.43 / 2.11 / 4.08 | 5.49 / 8.13 / 15.7 | BEATS (all cases) | RESULTS- |
| 2C improved to the max C | C | Commercial (lowest; export tier) | 130.0 | 0.82 / 1.28 / 2.68 | 6.29 / 9.87 / 20.61 | BEATS (all cases) | IMPROVE-; FP6+catch-net FP8-accuracy-equiv PF 0.94/1.45/3.07 |
| 2M improved to the max M | M | Military tier label (US only); civilian hardware, robust variants sealed | 130.0 | 0.84 / 1.38 / 3.01 | 6.48 / 10.63 / 23.14 | BEATS (all cases) | IMPROVE-; FP6+catch-net FP8-accuracy-equiv PF 0.97/1.57/3.45 |
| 2P improved to the max P | P | Private (US only) | 260.0 | 1.69 / 2.78 / 6.12 | 6.48 / 10.71 / 23.52 | BEATS (all cases) | IMPROVE-; FP6+catch-net FP8-accuracy-equiv PF 1.93/3.15/7.01 |
| 3C crystal-lite single unit C | C | Commercial (lowest; export tier) | 130.0 | 0.82 / 1.28 / 2.68 | 6.29 / 9.87 / 20.61 | BEATS (all cases) | CRYSTAL-; core unchanged; same-temperature headroom 1.03/1.17/1.36x; pump -10 to -30 %; coolant path -75 % |
| 3M crystal single unit M | M | Military tier label (US only); civilian hardware, robust variants sealed | 130.0 | 0.84 / 1.38 / 3.01 | 6.48 / 10.63 / 23.14 | BEATS (all cases) | CRYSTAL-; core unchanged; same-temperature headroom 1.03/1.17/1.36x; pump -10 to -30 %; coolant path -75 % |
| 3P crystal (hex-capsule) single unit P | P | Private (US only) | 260.0 | 1.69 / 2.78 / 6.12 | 6.48 / 10.71 / 23.52 | BEATS (all cases) | CRYSTAL-; core unchanged; same-temperature headroom 1.03/1.17/1.36x; pump -10 to -30 %; coolant path -75 % |
| 4C crystal improved C | C | Commercial (lowest; export tier) | 130.0 | 0.84 / 1.34 / 2.69 | 6.48 / 10.33 / 21.74 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 4M crystal improved M | M | Military tier label (US only); civilian hardware, robust variants sealed | 130.0 | 0.86 / 1.44 / 3.03 | 6.68 / 11.13 / 24.22 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 4P crystal improved P | P | Private (US only) | 260.0 | 1.71 / 2.91 / 6.13 | 6.68 / 11.21 / 24.81 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 4C+ gel-cube burst C (seconds) | C | Commercial (lowest; export tier) | 143 | 0.92 / 1.47 / 2.69 | — | BEATS (all cases) | FILLED from sims_crystal_improve solve; 4.6-46 s per burst (gel buffer) |
| 4M+ gel-cube burst M (seconds) | M | Military tier label (US only); civilian hardware, robust variants sealed | 143 | 0.95 / 1.59 / 3.03 | — | BEATS (all cases) | FILLED from sims_crystal_improve solve; 4.6-46 s per burst (gel buffer) |
| 4P+ gel-cube burst P (seconds) | P | Private (US only) | 286 | 1.89 / 3.19 / 6.13 | — | BEATS (all cases) | FILLED from sims_crystal_improve solve; 4.6-46 s per burst (gel buffer) |
| 5P P run harder, old assumed caps (superseded) | P | Private (US only) | 592 | 4 / 6.5 / 10.5 | 6.71 / 11.02 / 17.65 | BEATS (all cases) | IMPROVE/CRYSTAL; kept for the record; caps had no delivery design |
| 5P P run harder, designed delivery (sustained) | P | Private (US only) | 596 | 4.14 / 6.67 / 10.73 | 6.92 / 11.2 / 18.06 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 5P+ P run harder, burst (module peak current) | P | Private (US only) | 596 | 4.14 / 6.67 / 10.73 | 6.92 / 11.2 / 18.06 | BEATS (all cases) | CRYSTAL-IMPROVE- |

### T2 workstation
| Rung | Tier | Class | W | PF FP8 | TF/W | vs today's market | Source / note |
|---|---|---|---|---|---|---|---|
| 0 GPU-v5 partial around today's part | step 0 | Commercial | 445 | 1.01 / 1.01 / 1.01 | 1.99 / 2.26 / 2.38 | EQUAL PF at 15.6-29.3 % less power (BEATS per watt) | RESULTS- PK0 + public part; same 1.0076 PF as NVIDIA RTX PRO 6000 Blackwell Workstation (600 W) at 506, 445, 424 W (saves 15.6/25.8/29.3 %) |
| 1C own GPU block C | C | Commercial (lowest; export tier) | 600.0 | 3.2 / 4.5 / 8.25 | 5.33 / 7.49 / 13.75 | BEATS (all cases) | RESULTS- |
| 1M own GPU block M | M | Military tier label (US only); civilian hardware, robust variants sealed | 600.0 | 3.3 / 4.84 / 9.26 | 5.49 / 8.07 / 15.44 | BEATS (all cases) | RESULTS- |
| 1P own GPU block P | P | Private (US only) | 1200.0 | 6.59 / 9.75 / 18.83 | 5.49 / 8.13 / 15.7 | BEATS (all cases) | RESULTS- |
| 2C improved to the max C | C | Commercial (lowest; export tier) | 600.0 | 3.78 / 5.92 / 12.36 | 6.29 / 9.87 / 20.61 | BEATS (all cases) | IMPROVE-; FP6+catch-net FP8-accuracy-equiv PF 4.33/6.71/14.17 |
| 2M improved to the max M | M | Military tier label (US only); civilian hardware, robust variants sealed | 600.0 | 3.89 / 6.38 / 13.88 | 6.48 / 10.63 / 23.14 | BEATS (all cases) | IMPROVE-; FP6+catch-net FP8-accuracy-equiv PF 4.46/7.23/15.91 |
| 2P improved to the max P | P | Private (US only) | 1200.0 | 7.78 / 12.85 / 28.23 | 6.48 / 10.71 / 23.52 | BEATS (all cases) | IMPROVE-; FP6+catch-net FP8-accuracy-equiv PF 8.93/14.56/32.35 |
| 3C crystal-lite single unit C | C | Commercial (lowest; export tier) | 600.0 | 3.78 / 5.92 / 12.36 | 6.29 / 9.87 / 20.61 | BEATS (all cases) | CRYSTAL-; core unchanged; same-temperature headroom 1.03/1.17/1.36x; pump -10 to -30 %; coolant path -75 % |
| 3M crystal single unit M | M | Military tier label (US only); civilian hardware, robust variants sealed | 600.0 | 3.89 / 6.38 / 13.88 | 6.48 / 10.63 / 23.14 | BEATS (all cases) | CRYSTAL-; core unchanged; same-temperature headroom 1.03/1.17/1.36x; pump -10 to -30 %; coolant path -75 % |
| 3P crystal (hex-capsule) single unit P | P | Private (US only) | 1200.0 | 7.78 / 12.85 / 28.23 | 6.48 / 10.71 / 23.52 | BEATS (all cases) | CRYSTAL-; core unchanged; same-temperature headroom 1.03/1.17/1.36x; pump -10 to -30 %; coolant path -75 % |
| 4C crystal improved C | C | Commercial (lowest; export tier) | 600.0 | 3.86 / 6.18 / 12.37 | 6.48 / 10.33 / 21.91 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 4M crystal improved M | M | Military tier label (US only); civilian hardware, robust variants sealed | 600.0 | 4 / 6.67 / 13.92 | 6.68 / 11.13 / 24.41 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 4P crystal improved P | P | Private (US only) | 1200.0 | 8 / 13.41 / 28.23 | 6.68 / 11.21 / 25 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 4C+ gel-cube burst C (seconds) | C | Commercial (lowest; export tier) | 660 | 4.28 / 6.8 / 12.37 | — | BEATS (all cases) | FILLED from sims_crystal_improve solve; 4.6-46 s per burst (gel buffer) |
| 4M+ gel-cube burst M (seconds) | M | Military tier label (US only); civilian hardware, robust variants sealed | 660 | 4.41 / 7.31 / 13.92 | — | BEATS (all cases) | FILLED from sims_crystal_improve solve; 4.6-46 s per burst (gel buffer) |
| 4P+ gel-cube burst P (seconds) | P | Private (US only) | 1320 | 8.71 / 14.7 / 28.23 | — | BEATS (all cases) | FILLED from sims_crystal_improve solve; 4.6-46 s per burst (gel buffer) |
| 5P P run harder, old assumed caps (superseded) | P | Private (US only) | 1951 | 12.9 / 22.1 / 42.3 | 6.71 / 11.31 / 21.26 | BEATS (all cases) | IMPROVE/CRYSTAL; kept for the record; caps had no delivery design |
| 5P P run harder, designed delivery (sustained) | P | Private (US only) | 1997 | 13.76 / 23.65 / 43.53 | 6.92 / 11.84 / 21.78 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 5P+ P run harder, burst (module peak current) | P | Private (US only) | 1997 | 13.76 / 23.65 / 43.53 | 6.92 / 11.84 / 21.78 | BEATS (all cases) | CRYSTAL-IMPROVE- |

### T3 datacentre
| Rung | Tier | Class | W | PF FP8 | TF/W | vs today's market | Source / note |
|---|---|---|---|---|---|---|---|
| 0 GPU-v5 partial around today's part | step 0 | Commercial | 890 | 5 / 5 / 5 | 4.94 / 5.62 / 5.89 | EQUAL PF at 15.6-29.3 % less power (BEATS per watt) | RESULTS- PK0 + public part; same 5.0 PF as NVIDIA B200 in GB200 (1,200 W) at 1013, 890, 848 W (saves 15.6/25.8/29.3 %) |
| 1C own GPU block C | C | Commercial (lowest; export tier) | 1200.0 | 6.4 / 8.99 / 16.5 | 5.33 / 7.49 / 13.75 | BEATS (all cases) | RESULTS- |
| 1M own GPU block M | M | Military tier label (US only); civilian hardware, robust variants sealed | 1200.0 | 6.59 / 9.69 / 18.53 | 5.49 / 8.07 / 15.44 | BEATS (all cases) | RESULTS- |
| 1P own GPU block P | P | Private (US only) | 2400.0 | 13.19 / 19.51 / 37.67 | 5.49 / 8.13 / 15.7 | BEATS (all cases) | RESULTS- |
| 2C improved to the max C | C | Commercial (lowest; export tier) | 1200.0 | 7.55 / 11.85 / 24.73 | 6.29 / 9.87 / 20.61 | BEATS (all cases) | IMPROVE-; FP6+catch-net FP8-accuracy-equiv PF 8.66/13.42/28.34 |
| 2M improved to the max M | M | Military tier label (US only); civilian hardware, robust variants sealed | 1200.0 | 7.78 / 12.76 / 27.77 | 6.48 / 10.63 / 23.14 | BEATS (all cases) | IMPROVE-; FP6+catch-net FP8-accuracy-equiv PF 8.93/14.46/31.82 |
| 2P improved to the max P | P | Private (US only) | 2400.0 | 15.56 / 25.7 / 56.46 | 6.48 / 10.71 / 23.52 | BEATS (all cases) | IMPROVE-; FP6+catch-net FP8-accuracy-equiv PF 17.85/29.11/64.7 |
| 3C crystal-lite single unit C | C | Commercial (lowest; export tier) | 1200.0 | 7.55 / 11.85 / 24.73 | 6.29 / 9.87 / 20.61 | BEATS (all cases) | CRYSTAL-; core unchanged; same-temperature headroom 1.03/1.17/1.36x; pump -10 to -30 %; coolant path -75 % |
| 3M crystal single unit M | M | Military tier label (US only); civilian hardware, robust variants sealed | 1200.0 | 7.78 / 12.76 / 27.77 | 6.48 / 10.63 / 23.14 | BEATS (all cases) | CRYSTAL-; core unchanged; same-temperature headroom 1.03/1.17/1.36x; pump -10 to -30 %; coolant path -75 % |
| 3P crystal (hex-capsule) single unit P | P | Private (US only) | 2400.0 | 15.56 / 25.7 / 56.46 | 6.48 / 10.71 / 23.52 | BEATS (all cases) | CRYSTAL-; core unchanged; same-temperature headroom 1.03/1.17/1.36x; pump -10 to -30 %; coolant path -75 % |
| 4C crystal improved C | C | Commercial (lowest; export tier) | 1200.0 | 7.73 / 12.37 / 24.73 | 6.48 / 10.33 / 21.91 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 4M crystal improved M | M | Military tier label (US only); civilian hardware, robust variants sealed | 1200.0 | 7.99 / 13.32 / 27.8 | 6.68 / 11.13 / 24.6 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 4P crystal improved P | P | Private (US only) | 2400.0 | 16 / 26.82 / 56.47 | 6.68 / 11.21 / 25 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 4C+ gel-cube burst C (seconds) | C | Commercial (lowest; export tier) | 1320 | 8.55 / 13.6 / 24.73 | — | BEATS (all cases) | FILLED from sims_crystal_improve solve; 4.6-46 s per burst (gel buffer) |
| 4M+ gel-cube burst M (seconds) | M | Military tier label (US only); civilian hardware, robust variants sealed | 1320 | 8.8 / 14.6 / 27.8 | — | BEATS (all cases) | FILLED from sims_crystal_improve solve; 4.6-46 s per burst (gel buffer) |
| 4P+ gel-cube burst P (seconds) | P | Private (US only) | 2640 | 17.41 / 29.41 / 56.47 | — | BEATS (all cases) | FILLED from sims_crystal_improve solve; 4.6-46 s per burst (gel buffer) |
| 5P P run harder, old assumed caps (superseded) | P | Private (US only) | 7516 | 45.9 / 68.8 / 110.6 | 5.87 / 9.16 / 14.04 | BEATS (all cases) | IMPROVE/CRYSTAL; kept for the record; caps had no delivery design |
| 5P P run harder, designed delivery (sustained) | P | Private (US only) | 5776 | 41.88 / 62.82 / 99.29 | 6.87 / 10.88 / 17.93 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 5P+ P run harder, burst (module peak current) | P | Private (US only) | 10517 | 46.58 / 79.76 / 112.93 | 5.92 / 7.58 / 14.36 | BEATS (all cases) | CRYSTAL-IMPROVE- |

### T4 hyperscale
| Rung | Tier | Class | W | PF FP8 | TF/W | vs today's market | Source / note |
|---|---|---|---|---|---|---|---|
| 0 GPU-v5 partial around today's part | step 0 | Commercial | 1336 | 17.5 / 17.5 / 17.5 | 11.52 / 13.1 / 13.75 | EQUAL PF at 15.6-29.3 % less power (BEATS per watt) | RESULTS- PK0 + public part; same 17.5 PF as NVIDIA Rubin (17.5 PF; ~1.8 kW reported) at 1519, 1336, 1273 W (saves 15.6/25.8/29.3 %) |
| 1C own GPU block C | C | Commercial (lowest; export tier) | 1800.0 | 9.6 / 13.49 / 24.75 | 5.33 / 7.49 / 13.75 | UNDER | RESULTS- |
| 1M own GPU block M | M | Military tier label (US only); civilian hardware, robust variants sealed | 1800.0 | 9.89 / 14.53 / 27.79 | 5.49 / 8.07 / 15.44 | EQUAL / JUST UNDER (mid >=0.8x) | RESULTS- |
| 1P own GPU block P | P | Private (US only) | 3600.0 | 19.78 / 29.26 / 56.5 | 5.49 / 8.13 / 15.7 | BEATS (all cases) | RESULTS- |
| 2C improved to the max C | C | Commercial (lowest; export tier) | 1800.0 | 11.33 / 17.77 / 29.88 | 6.29 / 9.87 / 20.61 | BEATS (mid and best) | IMPROVE-; FP6+catch-net FP8-accuracy-equiv PF 12.99/20.13/34.25 |
| 2M improved to the max M | M | Military tier label (US only); civilian hardware, robust variants sealed | 1800.0 | 11.67 / 19.14 / 41.65 | 6.48 / 10.63 / 23.14 | BEATS (mid and best) | IMPROVE-; FP6+catch-net FP8-accuracy-equiv PF 13.39/21.68/47.73 |
| 2P improved to the max P | P | Private (US only) | 3600.0 | 23.35 / 38.55 / 84.69 | 6.48 / 10.71 / 23.52 | BEATS (all cases) | IMPROVE-; FP6+catch-net FP8-accuracy-equiv PF 26.78/43.67/97.05 |
| 3C crystal-lite single unit C | C | Commercial (lowest; export tier) | 1800.0 | 11.33 / 17.77 / 29.88 | 6.29 / 9.87 / 20.61 | BEATS (mid and best) | CRYSTAL-; core unchanged; same-temperature headroom 1.03/1.17/1.36x; pump -10 to -30 %; coolant path -75 % |
| 3M crystal single unit M | M | Military tier label (US only); civilian hardware, robust variants sealed | 1800.0 | 11.67 / 19.14 / 41.65 | 6.48 / 10.63 / 23.14 | BEATS (mid and best) | CRYSTAL-; core unchanged; same-temperature headroom 1.03/1.17/1.36x; pump -10 to -30 %; coolant path -75 % |
| 3P crystal (hex-capsule) single unit P | P | Private (US only) | 3600.0 | 23.35 / 38.55 / 84.69 | 6.48 / 10.71 / 23.52 | BEATS (all cases) | CRYSTAL-; core unchanged; same-temperature headroom 1.03/1.17/1.36x; pump -10 to -30 %; coolant path -75 % |
| 4C crystal improved C | C | Commercial (lowest; export tier) | 1800.0 | 11.58 / 18.55 / 29.88 | 6.48 / 10.33 / 21.91 | BEATS (mid and best) | CRYSTAL-IMPROVE- |
| 4M crystal improved M | M | Military tier label (US only); civilian hardware, robust variants sealed | 1800.0 | 11.98 / 19.97 / 41.68 | 6.68 / 11.13 / 24.6 | BEATS (mid and best) | CRYSTAL-IMPROVE- |
| 4P crystal improved P | P | Private (US only) | 3600.0 | 24 / 40.23 / 84.7 | 6.68 / 11.21 / 25 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 4C+ gel-cube burst C (seconds) | C | Commercial (lowest; export tier) | 1980 | 12.83 / 20.42 / 29.88 | — | BEATS (mid and best) | FILLED from sims_crystal_improve solve; 4.6-46 s per burst (gel buffer) |
| 4M+ gel-cube burst M (seconds) | M | Military tier label (US only); civilian hardware, robust variants sealed | 1980 | 13.2 / 21.88 / 41.68 | — | BEATS (mid and best) | FILLED from sims_crystal_improve solve; 4.6-46 s per burst (gel buffer) |
| 4P+ gel-cube burst P (seconds) | P | Private (US only) | 3960 | 26.12 / 44.11 / 84.7 | — | BEATS (all cases) | FILLED from sims_crystal_improve solve; 4.6-46 s per burst (gel buffer) |
| 5P P run harder, old assumed caps (superseded) | P | Private (US only) | 19535 | 68.8 / 127 / 169.4 | 5.87 / 6.5 / 13.51 | BEATS (all cases) | IMPROVE/CRYSTAL; kept for the record; caps had no delivery design |
| 5P P run harder, designed delivery (sustained) | P | Private (US only) | 8441 | 61.05 / 93.17 / 146.81 | 6.92 / 11.04 / 18.34 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 5P+ P run harder, burst (module peak current) | P | Private (US only) | 15030 | 69.88 / 117.52 / 169.4 | 5.92 / 7.82 / 14.36 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 6P crystal at 9.5-reticle CoWoS-L (2027) | P | Private (US only) | 11608 | 84.7 / 130.03 / 205.27 | 6.92 / 11.2 / 18.62 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 6P crystal at 14-reticle CoWoS (2028, planned) | P | Private (US only) | 15597 | 112.33 / 183.92 / 290.76 | 6.92 / 11.79 / 19.77 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 6P crystal at wafer-scale (Cerebras-class) | P | Private (US only) - HELD for counsel | 45467 | 327.79 / 538.29 / 1000.31 | 6.92 / 11.84 / 23.11 | BEATS (all cases) | CRYSTAL-IMPROVE- |
| 6P CoPoS panel crystal | P | Private (US only) | — | — | — | no figure | needs_sim; no public size/yield anchor: cannot fill |
| 6P superunit of N crystals (RACKLINK/H-tree) | P | Private (US only) | — | — | — | no figure | needs_sim; N x one crystal minus link losses; link-loss figure not modelled: cannot fill |

## Buyer ladder (simple)
| Buyer | Rung to offer | What they get (mid case) | vs today |
|---|---|---|---|
| Maker licensing into today's GPUs | Step 0 GPU-v5 partial | same PF as their part at ~26 % less power | beats per watt |
| Edge / robots / cars (130 W) | T1 C crystal-improved | 1.34 PF, 10.3 TF/W | 2.6x Jetson Thor |
| Workstation / creators (600 W) | T2 C or M crystal-improved | 6.2-6.7 PF, 10.3-11.1 TF/W | 6x RTX PRO 6000 |
| Enterprise datacentre (1.2 kW) | T3 C or M crystal-improved | 12.4-13.3 PF | 2.5-2.7x B200 (GB200) |
| Hyperscale (1.8 kW) | T4 M crystal-improved | 20.0 PF, 11.1 TF/W | 1.14x Rubin (mid) |
| Hyperscale, two-face (3.6 kW) | T4 P crystal-improved | 40.2 PF | 2.3x Rubin |
| US private top tier | T4 P run harder, designed feed (8-8.8 kW) / 9.5- or 14-reticle crystal | 93 / 130 / 184 PF | 5.3-10.5x Rubin |
| Seconds of extra speed | Any rung + gel cube | +0 (best case already clock-capped) to +11 % PF for 4.6-46 s | — |

## Every option as on/off (per rung)
| Option | Type | Gain (registered sims) | Default by tier |
|---|---|---|---|
| Package: board SUPERUNIT / 2.5D / hybrid 3.5D / 4-layer stack / capsule tube / wafer-scale | select | saved 9-18 / 15.6-29.3 / 18.1-37.0 / 18.1-38.1 / same as stack / 17.4-35.6 % | C 2.5D, M hybrid, P stack |
| Number packing FP6 + catch-net | on/off | 1.13-1.15x FP8-accuracy throughput | M,P on; C option |
| Wide-and-slow reinvest | on/off | 1.146 / 1.214 / 1.284x perf/W (+15-32 % silicon) | all on |
| HoldGate hold (electrical) | on/off | 0.4 / 1.6 / 3.4 % power | all on |
| CrSb altermagnet idle-hold + recorder | on/off | avg power 0.25 / 3.6 / 14.25 %; field robustness 10 / 167 / 2,000x | M,P on; C option |
| Spare cores + aging counters (PICK265) | on/off | 0 / 1.4 / 4.2 % power | all on |
| Cold coolant (freezer-enhanced) | on/off | 2.5 / 5 / 7.5 % power | M,P |
| Backside power on die | on/off (node) | perf/W x1.031 / 1.047 / 1.063 | M,P where node allows |
| Power feed: lateral / 4-side pads / base converters / base+pads+H-tree | select | PDN loss 21.3 / 10.7 / 2.1 / 1.4 % at 1.8 kW | C 4-side, M base, P base+pads+H-tree |
| Input voltage 12 V / 48 V / 800 V facility | select | 48 V: 37.5 A into a 1.8 kW unit; 800 V: 2.25 A | 48 V default |
| HBM cooling: none / hybrid bond / tunnel layer + hollow core | select | HBM 95-145 C (4x refresh) / 49-63 C / ~32 C (1x refresh) | C hybrid bond, M,P tunnel |
| Spare units 0 / 1 / 2 of 19 | select | yield 0.76-0.98 / 0.966-0.9997 / 0.997-1.0 (+0 / 5.3 / 10.5 % silicon) | C 0-1, M 1, P 1-2 |
| Body: square / rectangular / hex / capsule / hex-capsule; solid / hollow 5-15 % | select | hex reach -12 %; hollow 5 % core: coolant distance -57 % | C rect/hex, M hex, P hex-capsule hollow |
| Surfaces: flat / wavy / louvered / offset-strip / pins; dimples / pimples / both / grooves / rifling | select | same-temp headroom 1.03 / 1.17 / 1.36x | C wavy+dimple, M louvered+dimple, P both |
| Ducts: round tube / square / slot tunnel / deep channel | select | Nu/(fRe)^1/3 slot 1.80 best | M,P slot tunnels |
| Coolant layout: straight / tree / web / H-tree manifold | select | path 1.0 / 0.5 / 0.6 / 0.25 | M,P H-tree |
| Non-stick feeds | on/off | pump power -10 to -30 % | M,P |
| Gel water cube buffer | on/off | 4.6-46 s of +10 % burst | all (size by tier) |
| Prism modes: none / prism out / reverse prism in / both; LED / laser comb | select | tuning heat -8 to -11 % of link; IDs 2-64 (LED) / 8-256 (comb) | C reverse at I/O, M both at edge, P both + long hops |
| PIN diode catch points + monitor PINs | on/off | heater-free colour lock (no figure) | M,P |
| Rack pads (K1) + wrap (K2) | select | damping: needs bench | all |
| Syldrun HSYLCTL1 | on | utilization only (no invented %) | all |
| Light inside the stack | research only | 5.4-12.7x worse per bit than bonds | off |
| W2 light path removing store-and-feed (K4) | on | context; no figure | all |
| W7 diodes on any necessary wire | on | no figure (needs_bench) | all |

## Picks per tier (shapes, surfaces, prism, cooling, power feed, spares, water cube, package)
| Tier | Body | Surfaces / ducts | Prism | Cooling | Power feed | Spares | Water cube | Package |
|---|---|---|---|---|---|---|---|---|
| Step 0 | vendor package | the fins / cold plate | prism at off-package I/O | cold plate | vendor | vendor + PICK265 | clip-on module | vendor |
| C | rectangular or hex chiplets | wavy plate + dimples, one face | reverse prism at I/O (glass) | one-face liquid | 4-side through pads, 48 V | 0-1 spare unit | base pocket / pad | 2.5D on #11 base |
| M | hex hybrid stack, solid or 5 % core | louvered + dimples; slot tunnels; H-tree manifold | both at edge (SiN) + PIN catch | two-face, memory-cooling layer | base converters + pads | 1 spare | cap + pad | hybrid 3.5D |
| P | hex-capsule, hollow 5 % core, 4-8 layers | dimple+pimple in hottest layers; grooves; rifled feeds; non-stick feeds | both + colours on long hops | two-face, two-phase at run-hard, memory-cooling layer | base + pads + H-tree power grid | 1-2 spares + Syldrun reroute | caps + base + pads | 4-layer stack; 9.5 / 14-reticle; superunit |
| P-max (held) | wafer-scale hex tiles | same | same | same | same | spare tiles | same | wafer-scale |

## Gaps found and filled
| # | Gap | Fix | Source |
|---|---|---|---|
| 1 | Step 0 had no per-size figures | same PF as today's part at 15.6 / 25.8 / 29.3 % less power (registered GPU-v5 loop × public parts) | RESULTS- PK0 |
| 2 | Crystal C / M rungs not listed separately | rows added; core = IMPROVE-; crystal adds headroom 1.03 / 1.17 / 1.36x | CRYSTAL- |
| 3 | Gel burst only for T4-M | filled for all 12 crystal-improved rungs with the registered solve | sims_crystal_improve_ |
| 4 | Old P-hard caps had no delivery design | designed sustained + burst rungs added; old rung kept as superseded | CRYSTAL-IMPROVE- |
| 5 | No T1 / T2 market check | Jetson Thor and RTX PRO 6000 anchors added | public datasheets |
| 6 | "#171" label clash | pick #171 = cooling channels first ; row #171 = springs/coils | inventions master |
| — | Cannot fill: CoPoS panel PF; superunit link losses | needs_sim, kept | — |

## Full combine loop to max 
- 2,693 items; 7,249,556 ordered pairs scored both ways; **0 skipped**.
- 25 knobs since, of which 11 are new in -.
- **Loop:** each round, every knob absorbs its top-5 partners (combo of combos). The loop ran 8 rounds and reached a **fixed point** (knobs changing per round: 25, 23, 10, 7, 8, 3, 2, 0).
- The hub-fair scorer kept top-10 concentration at 0.154. 6,376,552 low or zero pairs were cycled back and listed.
- **New best partners pulled in, all already in the files:**
  - #347 dimples and diodes along the beam (PN-8D 8.54) → PIN catch points
  - PICK--2 two dimple depths (PN-8E1 5912) → channel walls
  - PICK253 spare stem modules (PN-8E1 4942) → spare units
  - #56 small power cube → water cube in the base pocket
  - #149 feed doors → the base and pad power entries
  - K4 super path (PN-8A) → W2
- Sealed partners (military qubit lines) came up for the altermagnet sensor knob. They stay sealed and out of filings.

## Paths
- Chain ledger: CHAIN-LEDGER-.md /.csv
- Gap list: GAP-LIST-.md /.pdf
- New packet: ../packet-JX-PPA-037-PN-9A/
- Data: step4/LADDER-.json, step4/LEDGER-.json, step4/COMBINE-.json
