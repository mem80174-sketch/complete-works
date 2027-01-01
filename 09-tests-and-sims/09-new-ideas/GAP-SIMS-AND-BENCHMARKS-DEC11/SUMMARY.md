# SUMMARY - gap sims and benchmarks, run of Fri Dec 11, 2026 (PT)

Run: Fri Dec 11, 2026, PT (America/Los_Angeles). Public physics and published figures only. No claim work and no claim text. Nothing was built, bench-tested, filed, sent or posted. Existing packets and master files were read only.
Tags: [PUBLISHED] = figure printed by a source named below; [DERIVED] = arithmetic on published relations; [MODELED] = output of the sim in this folder; [ASSUMED] = input chosen for a sweep. No measured or published value is rounded; computed values are printed to 5 significant digits (full values are in results/).
Scope: items from PRE-CLAIMS-GAP-AUDIT-DEC11/GAP-AUDIT.md. Rows 325 and 326 stay held; nothing was done on them. No claim work or claim text. Nothing was built, filed, sent or posted. Public physics and published figures only.

## Files

| File | What it holds |
|---|---|
| BARGE-TUNNEL-REPORT.md | barge-road tunnel sections and docking bays: collapse, buoyancy, flush, drag, tethers, seals, flight limit, C0 to C4, informal prior-art check |
| HYPERID-REPORT.md | all-in-one fluid or gel with vortex and radio-frequency drive: limits and the status of the open points |
| GEM-CIVIL-REPORT.md | civil gel energy carrier: break-even, containment, thermal, self-support |
| VISION-385-REPORT.md | #385 vision: bandwidth, latency, compute, detection, tokens, prior art, benchmark |
| ROW450-CRYSTAL-REPORT.md | Row 450 air-gap prism unit with gate, plus crystal hyperlink and monitor |
| WORLDBEST-6-MISSING.md | benchmarks for 040, 048, 049, 050, 052, 054 and 039 beyond the shared drying line |
| sims/ and results/ | six scripts and their JSON outputs (rerunnable with python3, numpy, scipy) |
| CHECKSUMS.txt, LEAK-CHECK.txt | integrity and leak scan |

## Findings and hard limits per item (all numbers tagged in the reports)

**Barge-road tunnel sections.**
- A dry bore is buoyant: a 100 m section with a 9 m bore floats with net uplift +7,509.6 t at 50 m design depth down to +6,638 t at 300 m with cells flushed, and +4,976.5 t down to +4,081.4 t with cells flooded [MODELED]; flooding the cells adds no weight. Reaching neutral buoyancy needs about 5,771.7 to 7,037.4 t (heavy concrete, 3500 kg/m3 [ASSUMED]) or 7,123.9 to 8,686.2 t (concrete, 2400 kg/m3 [ASSUMED]) of fixed ballast per 100 m section across 50 to 300 m, or hold-down tethers.
- Flat hex skins need 7.2 to 22.1 times the thickness of a circular tube; the efficient hull is a ring-stiffened circle with hex cells outside it as trim cells.
- Ring-stiffened S355 thickness for a 9 m bore: 16.482, 24.896, 43.099, 62.094 mm at 50, 100, 200, 300 m (557.72 to 1579.9 t of steel per 100 m) [MODELED].
- Flushing the bore at 100 m depth costs 9.1353 GJ (2.5376 MWh) per 100 m section, against 0.1827 GJ at the surface; 5,000 m3/h empties it in 1.27 h at 1.99 MW [MODELED].
- A 9 m docking seal carries 63.947 MN at 100 m (0.4263 of the published 150,000 kN Gina-type limit), 127.89 MN at 200 m (0.8526), 191.84 MN at 300 m (1.2789, over); 150,000 kN is reached at 234.57 m [DERIVED].
- 18 of 36 slope cases slide without an anchor (20 degrees at friction 0.3; 30 degrees at 0.3 and 0.5; 45 degrees at 0.3, 0.5, 0.7).
- Station keeping at 1.0 m/s cross current needs about 2.37 to 4.19 MW shaft power per 100 m section; 18.9 to 33.5 MW at 2.0 m/s.
- Flight limit at 200 m rating, 2.4 m bore: 8.619 m on a 20,000 kg sling, 35.302 m in a 77,519 kg payload.
- Prior art screening: fixed immersed tubes and tethered floating tubes exist, none of the latter built; no source found for self-moving, flown-in dry sections docking in bays.

**Hyperid (fluid or gel all-in-one).**
- No new substance was made or measured. Radio drive of water at 2.45 GHz is heating: 3438.2 K/s at 100,000 V/m, power depth 0.016431 m; non-polar FC-72 is nearly transparent (49.072 m).
- Vortices decay in 17.233 s to 3877.5 s (water, radius 0.01 to 0.15 m); a 0.143 Pa gel flows only at 100 rad/s in the test geometry; 1 Pa and above do not flow at 100 rad/s.
- Fluid logic at 803 Hz is 1.1732e10 times slower in rate terms than one HBM3E stack in bit/s; matching one stack by radio takes about 945.18 channels of 1 GHz at 30 dB. A hybrid with chips is the honest role.
- Open points: 7 stay open as before, one is held in private notes; the power part remains undefined.

**GEM (civil).**
- The carrier is overhead: at payload fraction 0.2 and shell 0.05 of body, the payload must hold 357 Wh/kg to equal a 68 Wh/kg SuperBattery and 2362.5 Wh/kg to equal a 450 Wh/kg cell [DERIVED].
- Plain water gel stores 66.667 Wh/kg over 60 K; a gel stands only about 2 cm unaided at yield stress 1 to 100 Pa; epoxy shell mass reaches 0.6 of gel mass at 10 MPa.

**#385 vision.**
- Change-driven selection is public prior art (token pruning, streaming video models, event cameras).
- At duty 0.05, 1 selected fps, false-alarm 0.001 per check: 3,340.8 tokens/min, 0.09667 of fixed 1 fps at 576 tokens per frame; at 0.01 the false alarms push it to 12,672 tokens/min (0.36667).
- A 15 percent event threshold misses low-contrast objects; a 1 fps sampler misses 0.95 of 0.05 s events; global gain steps need compensation; latency per selected frame is 28.464 ms, set by the model.
- Calibration caveat: tile gate realized false-alarm 0.001575 at nominal 0.001.

**Row 450 and crystal.**
- A static prism or gel cannot isolate (reciprocity); passive hold is 1.3595 ns for a 0.05 m BK7 cube; a gate holds light for tau (351.73 ns Si3N4, 250.05 us CaF2, 2.0281 ns for a 0.1 dB/cm gel loop) and always leaks (30 dB leaves 7.9036e12 photons/s per mW stored; 120 dB leaves 7903.6).
- Gel on a prism face removes 45 degree total internal reflection (critical angle 41.245 degrees in air, 61.264 to 74.271 degrees in gels).
- Crystal bridge bandwidth is large (6415.0 Tbit/s at 9 um pitch); heat is the limit (76.923 K rise for 100 W on a panel back); power by light needs 4039.3 W optical for 20 units of 100 W.

**World-best (6 missing).** All six plus the 039 remainder have a published bar and the modeled figure side by side. Comparisons: 040 different niche; 048 different niche; 049 below the published record flux; 050 not compared (no PUE modeled); 052 below the goal and different niche; 054 mixed (touch matches, hearing strips below at the top, nose modeled above a rating floor); 039 different niche, heat share matches thermodynamics.

## What this run could not do
- Several published bars are listing level, not opened; the reports mark each one.
- No claim text was written; no value here is a measured result.
