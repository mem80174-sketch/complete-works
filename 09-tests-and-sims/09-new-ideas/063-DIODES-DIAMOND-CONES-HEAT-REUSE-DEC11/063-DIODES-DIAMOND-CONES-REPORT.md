# 063 Optical Diodes in Canal Locks, Dual Diamond Cones, Outward Heat Reuse

Run: Fri Dec 11, 2026, evening PT (America/Los_Angeles). . Public-safe paper model only. Nothing was built, bench-tested, filed, sent or posted. No claim work and no claim text.

Every number below is a paper model with picked inputs and needs bench verification. Tags: [PUBLISHED] outside source, [DERIVED] closed-form physics, [MODELED] this sim, [ASSUMED] input picked here. Sim: sims/sim_063_diodes_diamond_heat.py. Data: results/sim_063_diodes_diamond_heat.json. Figures carry 6 significant digits, the same as the Wave-3 run.

the three ideas tested (Dec 11, 2026):
1. Canal locks that use diodes to catch or hold light: one-way light gates (Faraday optical isolators) plus photodiode catchers.
2. A funnel or two diamond cones feeding the narrow crystal resonance trap, and maybe a split path.
3. Route all heat outward and reuse it, tried on 063 and on other families.

## 0. Wave-3 baselines reproduced exactly

- Shared box, black paint, 2 bounces, open detector: 77.0774 [MODELED] dB.
- Mechanical-blade canal lock (60 dB, 1e-6 edge): 1 chamber 134.067, 2 chambers 181.482, 3 chambers 181.99 [MODELED] dB. Packets only.
- Kirchhoff wall glow at 300 K, 0.8 nm band: open detector 137.258 [DERIVED] dB, single-mode fiber 180.297 [DERIVED] dB.
- Crystal resonance trap (defect-mode absorber, 5 front pairs, k 0.00251189): 0.999917 [MODELED] at normal, 0.294568 at 5 degrees, 0.00270283 at 60 degrees [MODELED].
- Fluorescence heat share 0.986818 to 0.995749 [MODELED, Wave 3].

## 1. Idea 1 - one-way light gates (optical diodes) inside the canal lock

Inputs [ASSUMED, catalog-class, need datasheets]: polarization-independent Faraday isolators near 1550 nm, single stage 38 dB isolation with 0.5 dB insertion loss, dual stage 55 dB with 0.8 dB; bypass or edge leak 1e-6 per stage (same as the Wave-3 blades).

### 1.1 What a diode gate does better: a steady forward beam
A Faraday isolator is always open forward and always closed backward, so the lock no longer has to switch. Forward duty becomes 1 [DERIVED] instead of packets.

| Gate stack | Reverse paths only, dB [MODELED] | Gain over 77.0774 [MODELED] | Forward transmission [MODELED] | Forward duty |
|---|---|---|---|---|
| 1 single stage | 115.05 | 37.9727 | 0.891251 | 1 [DERIVED] |
| 2 single stage | 153.017 | 75.9399 | 0.794328 | 1 |
| 3 single stage | 181.476 | 104.398 | 0.707946 | 1 |
| 4 single stage | 181.99 | 104.912 | 0.630957 | 1 |
| 1 dual stage | 130.884 | 53.8067 | 0.831764 | 1 |
| 2 dual stage | 180.123 | 103.046 | 0.691831 | 1 |
| 3 dual stage | 181.99 | 104.913 | 0.57544 | 1 |

Throughput compare: 3 single-stage diodes pass 0.707946 [MODELED] of the beam all the time; 3 dual-stage pass 0.57544 [MODELED]. The Wave-3 switched locks give duty 0.48 (blade, 0.1 s cycle), 0.498 (MEMS, 1 ms) and 0.498 (Pockels, 10 us) [MODELED, Wave 3] and also need a store-and-forward relay per chamber. So on reverse paths, 3 single-stage diodes nearly match 2 blade chambers (181.476 vs 181.482 dB) while carrying a steady beam with no relay.

### 1.2 The honest catch: diodes do nothing to stray light already running forward
An isolator only blocks backward light. Stray light that already travels forward inside its acceptance (share f_co of the box stray [ASSUMED sweep]) passes like the signal. Results for 3 dual-stage diodes:

| f_co | Open detector, stray only / with 300 K glow, dB [MODELED] | Single-mode fiber, stray only / with glow, dB [MODELED] |
|---|---|---|
| 0 | 181.99 / 137.258 | 181.99 / 178.051 |
| 1e-8 | 159.453 / 137.232 | 181.907 / 178.017 |
| 1e-6 | 139.477 / 135.217 | 177.323 / 175.55 |
| 1e-4 | 119.477 / 119.406 | 159.114 / 159.081 |
| 1e-3 | 109.477 / 109.47 | 149.135 / 149.131 |
| 1e-2 | 99.4774 / 99.4767 | 139.137 / 139.136 |

- To hold the 158.923 dB one-photon line with stray only, f_co must stay under 1.13617e-08 [DERIVED] with an open detector, or under 0.000105045 [DERIVED] with a single-mode fiber acting as a spatial filter (the fiber relaxes it by 9245.56 [DERIVED] times, the open-to-fiber receiver ratio).
- Hybrid fix: diodes plus 1 mechanical blade chamber, so forward-running stray also meets a closed gate (packets return for that one stage). Open detector, stray only [MODELED]: 1 dual diode + 1 blade 173.919 dB (f_co 1e-4) or 154.857 dB (f_co 1e-2); 3 dual diodes + 1 blade 175.394 / 156.455 dB.

### 1.3 Drift of the one-way gate with temperature and wavelength
Rotation error [ASSUMED 0.07 degree per K and 0.06 degree per nm for a garnet rotator]; reverse leak per core sin^2(error) plus the rated floor [DERIVED]. Dual stage modeled as two 27.5 dB cores in series [ASSUMED split]. Table values [MODELED].

| Offset | Rotation error deg | Single stage dB | Dual stage dB | Forward loss share |
|---|---|---|---|---|
| none | 0 | 37.9727 | 54.9976 | 0 |
| +10 K | 0.7 | 35.104 | 54.2977 | 0.000149255 |
| +25 K | 1.75 | 29.6174 | 51.3362 | 0.000932601 |
| +40 K | 2.8 | 25.9418 | 47.6075 | 0.0023863 |
| +20 nm | 1.2 | 32.2324 | 53.0833 | 0.000438585 |
| +40 nm | 2.4 | 27.1827 | 49.0387 | 0.00175357 |
| +25 K and +20 nm | 2.95 | 25.5159 | 47.0771 | 0.00264859 |
| +40 K and +40 nm | 5.2 | 20.7708 | 40.006 | 0.00821426 |

With 3 dual stages the reverse-only figure barely moves (181.99 to 181.858 [MODELED] dB at +40 K and +40 nm) because the parts sum caps it, but each dual stage loses 14.9916 [DERIVED] dB of margin there, so a cascade hides drift until stages drift together.

### 1.4 Photodiode catchers ("catch" in the lock)
Inputs [ASSUMED]: InGaAs photodiode NEP 2e-14 W per root Hz, 1 kHz bandwidth, 0.9 catch share at the isolator reject port, 6 sigma threshold.
- Noise 6.32456e-13 W [DERIVED]; smallest reverse injection flagged 4.21637e-12 W [DERIVED], 83.7506 [DERIVED] dB under the 1 mW signal; false alarm per window 9.86588e-10 [DERIVED].
- Detection chance vs injected reverse power [MODELED]: 1e-12 W 2.35874e-06, 3e-12 W 0.0417326, 1e-11 W 1.
- A catcher inside each chamber watches a closed blade's own leak live: 2e-09 W at 1 mW forward, SNR 3162.28 [DERIVED], so a failing gate shows up long before it matters.
- The catcher face itself returns 1e-05 [ASSUMED: 0.01 AR face times 1e-3 tilt coupling] of what it catches, back toward the output side, not toward the receiver.
- Light cannot be held in a chamber (Wave 3: drain time 2.3408e-10 s [DERIVED]); "catch" here means absorb and measure, not store.

## 2. Idea 2 - dual diamond cones feeding the crystal resonance trap and split paths

Diamond index 2.39 [ASSUMED, near the published 1550 nm index of about 2.38 to 2.39]; critical angle 24.7342 [DERIVED] degrees.

### 2.1 Snell's law does shrink the angle inside diamond
External 5, 10, 20, 30, 40, 60, 80, 89 degrees become 2.08986, 4.16656, 8.22754, 12.0758, 15.6017, 21.2448, 24.3339, 24.7302 [DERIVED] degrees inside.

### 2.2 But the trap layers care about u = n sin(theta), which Snell keeps fixed
Through flat layers u is conserved, so a flat diamond slab in front of the stack changes nothing about the angle seen inside the TiO2/SiO2 layers. The run rebuilt the trap on diamond (best match 7 front pairs, k 0.000891251, peak 0.999868 [MODELED]) and checked the same u:

| Air angle | u [DERIVED] | Inside diamond, deg [DERIVED] | Trap from air [MODELED] | Trap on diamond, same u [MODELED] |
|---|---|---|---|---|
| 2 | 0.0348995 | 0.83668 | 0.941678 | 0.665465 |
| 5 | 0.0871557 | 2.08986 | 0.294568 | 0.0486482 |
| 10 | 0.173648 | 4.16656 | 0.025804 | 0.00323376 |
| 60 | 0.866025 | 21.2448 | 0.00270283 | 0.00111386 |

The smaller internal angle does not help: at the same u the diamond-entry trap is narrower in angle (its extra front pairs sharpen the resonance). The angle penalty is set by u, not by the entry medium.

### 2.3 Only a shaped cone can lower u, and etendue sets the price
A cone changes the wall normal, so it can trade area for angle. Etendue conservation (n^2 A sin^2 theta, here A u^2) means lowering u from the 60 degree value 0.866025 to u_max grows the area by (0.866025 / u_max)^2 in 3-D [DERIVED]. Lambertian mean of the trap built on diamond:

| Collimated to | u_max [DERIVED] | 3-D area growth [DERIVED] | Mean absorption [MODELED] | Mean return [MODELED] | Return vs flat CNT 0.00035 [MODELED] |
|---|---|---|---|---|---|
| no cone, 60 deg | 0.866025 | 1 | 0.00350335 | 0.996497 | 2847.13x |
| 20 deg | 0.34202 | 6.41147 | 0.0228563 | 0.977144 | 2791.84x |
| 5 deg | 0.0871557 | 98.7346 | 0.304942 | 0.695058 | 1985.88x |
| 2 deg | 0.0348995 | 615.776 | 0.869745 | 0.130255 | 372.157x |
| 1 deg | 0.0174524 | 2462.35 | 0.989545 | 0.0104553 | 29.8723x |
| 0.5 deg | 0.00872654 | 9848.67 | 0.999201 | 0.0007993 | 2.28371x |

Even with ideal cones and a 9848.67x area growth, the trap returns 2.28371 times more diffuse stray light than flat CNT black (and 26.3647 [DERIVED] times more than the Wave-3 Christmascene CNT tree tile, 3.03171e-05). For diffuse box stray, the cones do not beat black.

### 2.4 Where the cones and trap do win: one known narrow beam
The reject beam from the diode gates (section 1) is collimated and in band. Trap on diamond absorbs it at [MODELED]: u 0 0.999868 (return 0.000132, 2.65152 [DERIVED] times lower than flat CNT), u 0.005 0.999647, u 0.01 0.99646, u 0.02 0.948384. So the strong pairing is diode reject port into a diamond-backed resonance trap, held within about 0.29 degree (u 0.005).

### 2.5 Straight-wall cones in a 2-D ray trace (TIR walls, air outside)
28800 rays per case [MODELED].
- Expanding horn, neck to wide, 60 to 5 degrees, width ratio 9.93653 [DERIVED]. Share leaving within u 0.0871557 [MODELED]: length/width 2: 0.1; 5: 0.233333; 10: 0.425; 20: 0.688194 (0.981458 within twice the target). A straight cone is not an ideal angle transformer; a compound-parabolic profile is needed to approach the bound.
- Funnel, wide to neck, 60 degree input: ideal 2-D neck 0.362354 [DERIVED] (3-D area 0.1313, the dielectric n^2 limit). Neck 0.45: all rays through; neck 0.3624: 0.921042 through, 0.0789583 lost out the sides; neck 0.3: 0.764028 through, 0.235972 lost [MODELED]. Past the etendue limit the light leaves through the walls; no reverse return was seen (0 back share).
- Light at the neck runs at up to u 2.19946 [MODELED], which can only continue inside diamond; it cannot exit to air there. A small isolator or split path at the neck must be index-matched to diamond.
- Dual cone (funnel to neck, then horn): neck 0.45 passes 1, with 0.383819 inside 5 degrees; neck 0.3624 passes 0.921042, with 0.353125 inside 5 degrees [MODELED].
- Split paths: after the neck, N paths each carry 1/N of the etendue, but the summed collimator area is unchanged. The 8x8 channel gain from Wave 3 (19.964 dB) is separate and geometric.

### 2.6 Diamond surfaces and diamond heat
- Bare air-to-diamond return 0.168124 at normal, 0.169645 at 30 degrees, 0.208223 at 60 degrees [DERIVED]; that is 480.355 [DERIVED] times flat CNT, so a bare cone face is a bright stray source. A quarter-wave coat (n = root 2.39) gives 5.22649e-33 at normal, 0.00223983 at 30, 0.0557244 at 60 degrees [DERIVED]; wide angles still need a graded coat.
- Heat spreading, 0.1 mm sheet, 1 mm spot to 10 mm [DERIVED]: at 1 W absorbed, CVD diamond (2000 W/m-K [PUBLISHED class]) rises 2.38393 K, pyrolytic graphite in plane 3.17857 K, copper 11.9795 K, glass 3405.61 K (meaning glass cannot carry it). At 10 W: diamond 23.8393 K, graphite 31.7857 K, copper 119.795 K.

## 3. Idea 3 - outward heat routing and reuse

### 3.1 On 063: route heat out to keep the walls dark, not to harvest it
- Box stray in the Wave-2 shared box is 1.96e-11 W [DERIVED] at 1 mW signal; there is almost no heat to reuse from it.
- An absorber in view adds glow: 0.446435 [DERIVED] dB of open-detector floor lost per K at 300 K. Rise 0.1 / 1 / 5 / 10 / 30 K gives open floors 137.214 / 136.812 / 135.056 / 132.924 / 125.042 dB and fiber floors 180.252 / 179.85 / 178.094 / 175.962 / 168.081 dB [DERIVED] (worst case: the absorber fills the receiver's view).
- Diode reject or trap dump with fluorescence heat share 0.995749 [MODELED, Wave 3]:

| Dump | Heat W [DERIVED] | Rise on glass K [DERIVED] | Rise on diamond K [DERIVED] | Open floor glass / diamond dB [DERIVED] | Thermoelectric harvest on diamond, W [DERIVED] |
|---|---|---|---|---|---|
| 1 mW | 0.000995749 | 3.39113 | 0.00237379 | 135.756 / 137.257 | 1.35182e-09 |
| 0.1 W | 0.0995749 | 339.113 | 0.237379 | 65.958 / 137.152 | 1.3512e-05 |
| 1 W | 0.995749 | 3391.13 | 2.37379 | 13.4368 / 136.203 | 0.00134559 |

Outward routing through diamond keeps the floor within 1.055 [DERIVED] dB of 137.258 even at a 1 W dump. Harvest is tiny because the routing works by keeping the temperature difference small. The two goals pull against each other here.

### 3.2 Across families

| Family | Lever | Result |
|---|---|---|
| 048 gel computing / 050 Dataplex (10 kW block, 60 C coolant out, 25 C air [ASSUMED]) | waste-heat reuse | Carnot share 0.105058 [DERIVED]; organic Rankine at 0.4 of Carnot 420.231 W [MODELED]; thermoelectric ZT 1 188.451 W [DERIVED]; adsorption cooling at COP 0.5 5000 W of cold [ASSUMED] |
| 050 with a 15 C ground sink [ASSUMED] | outward to earth | Carnot 0.135074 [DERIVED]; Rankine 540.297 W [MODELED] |
| 048 + 042 salt-liquid drying | heat regenerates the desiccant | 0.916364 kg water per kWh of heat, 9.16364 kg/h from 10 kW [MODELED; latent plus binding 2.75 MJ/kg and thermal COP 0.7 ASSUMED] |
| 048 spot cooling | diamond entry plus Christmas-tree taper | taper peak 7.01791 K vs 10.9242 K even spread [MODELED, Wave-2 leftovers run]; diamond spreads 5.02513 [DERIVED] times better than copper at equal thickness |
| 039 duct recovery (10 kW) | counterflow vs crossflow | 8000 W vs 5000 W [ASSUMED effectiveness 0.8 / 0.5], 3000 W [DERIVED] more |
| 041 battery-supercap (5 W block [ASSUMED]) | outward graphite fins | rise 20 K plain, 7.5 K fins, 6 K diamond entry plus graphite [DERIVED on ASSUMED 4 / 1.5 / 1.2 K/W]; aging slows 2.37841 [MODELED, doubling per 10 K rule ASSUMED] times with fins |
| 044 gel-on-Si3N4 light gate (1 mW, 5 um spot) | diamond under the gate | rise glass 35.7143 K, silicon 0.337838 K, diamond 0.025 K [DERIVED]; drift 0.678125 / 0.0064147 / 0.000474687 nm, or 67.8125 / 0.64147 / 0.0474687 linewidths at an ASSUMED 0.01 nm line |
| 055 see-through relay | add a one-way gate | relay 0.984033 [MODELED, Wave-2 leftovers] drops to 0.87702 [MODELED] with one single-stage isolator; a bare diamond window passes 0.692017 [DERIVED] for two faces, so it needs AR coats |
| 062 cone-tip liquid lens | diamond cone tip as solid immersion | max NA 2.39 [DERIVED], spot shrinks 2 times at NA 2; only in contact: evanescent decay 110.323 nm (NA 1.5), 71.2133 nm (NA 2), 59.5516 nm (NA 2.3) [DERIVED] |
| 064 underwater tunnels (10 C sea [ASSUMED]) | seawater as the outward sink | Carnot 0.150083 [DERIVED]; Rankine 600.33 W per 10 kW [MODELED]; diodes guard link lasers from water backscatter |

## 4. Build chain on 063 with diode gates (f_co 1e-3 [ASSUMED], 2 bounces, glow included)

| Tier | What it uses | dB [MODELED] | vs Wave-3 tier |
|---|---|---|---|
| T1 today, steady beam | black paint, 2 single-stage isolators, open detector, 300 K | 108.072 | 17.982 [DERIVED] dB under Wave-3 T1 126.054 (packets) |
| T1b today, steady beam | black paint, 3 dual-stage isolators, single-mode fiber, 300 K | 149.131 | 28.92 [DERIVED] dB under Wave-3 T2b 178.051 |
| T2 steady beam | CNT black, 3 dual-stage, fiber, 300 K | 177.888 | 0.163 [DERIVED] dB under Wave-3 T2b |
| steady beam | T2 with 250 K walls | 181.586 | 0.404 [DERIVED] dB under 181.99 |
| T3 hybrid | Christmascene CNT tree tiles, 3 dual-stage plus 1 blade (packets for that stage), fiber, 77 K | 181.99 | equal to Wave-3 T3 |

At every tier the diode reject ports can feed diamond-backed resonance traps with photodiode catchers (sections 1.4 and 2.4).

## 5. Real-world limits and leftovers to watch (exact gaps)

1. Forward-running stray: diodes do nothing for it. At f_co 1e-3 the open-detector stack sits at 109.477 dB, 49.446 [DERIVED] dB under the 158.923 line; the line needs f_co under 1.13617e-08 (open) or 0.000105045 (fiber). f_co itself is unmeasured and needs a ray trace.
2. Steady beam costs transmission: 3 dual stages keep 0.57544 of the beam (2.4 dB), 3 single stages 0.707946 (1.5 dB).
3. Rotator drift: single stage falls from 37.9727 to 20.7708 dB at +40 K and +40 nm (17.2019 [DERIVED] dB lost); coefficients are assumed and need a datasheet.
4. Photodiode catchers miss reverse injections under 4.21637e-12 W (at 1e-12 W the catch chance is 2.35874e-06).
5. Diamond cones cannot beat CNT black for diffuse stray: best ideal case returns 0.0007993 at a 9848.67x area growth (2.28371x flat CNT, 26.3647x the Christmascene CNT tile).
6. Straight cones collimate poorly: only 0.688194 of rays inside 5 degrees at length/width 20; a compound-parabolic profile and a 3-D trace with skew rays are open items (skew rays will do worse than this 2-D trace).
7. Funnel past the n^2 limit sheds light out the walls: 0.0789583 at the ideal 2-D neck, 0.235972 at neck 0.3.
8. Bare diamond faces return 0.168124 at normal (480.355x flat CNT); a quarter-wave coat still returns 0.0557244 at 60 degrees.
9. Heat harvest at 063 is negligible: 1.35182e-09 W at a 1 mW dump, 0.00134559 W at 1 W. The value of outward routing is the glow floor (0.446435 dB per K).
10. Low-grade heat reuse at 048/050 is small: 420.231 W of power from 10 kW at 60 C; the larger lever is drying regeneration (9.16364 kg/h) or adsorption cooling, both on assumed coefficients.
11. 062 solid immersion works only within about 71.2133 nm of contact at NA 2.
12. Every figure past about 160 dB is under one photon per second and cannot be measured directly.

## 6. Files
- 063-DIODES-DIAMOND-CONES-REPORT.md (this report)
- sims/sim_063_diodes_diamond_heat.py
- results/sim_063_diodes_diamond_heat.json (two separate runs, identical SHA-256)
- CHECKSUMS.txt
