# 063 Wave-3 New Materials Run (stacked optical gate, stray-light trap)

Run: Fri Dec 11, 2026, evening PT (America/Los_Angeles). . Public-safe paper model only. Nothing was built, bench-tested, filed, sent or posted. No claim work and no claim text.

Every number below is a paper model with picked inputs and needs bench verification. Tags: [PUBLISHED] outside source, [DERIVED] closed-form physics, [MODELED] this sim, [ASSUMED] input picked here. Sim: sims/sim_063_new_materials.py. Data: results/sim_063_new_materials.json.

## 0. Baselines reproduced exactly

The sim rebuilds the Wave-2 stray-light grid line by line before adding anything new:
- Shared box, black paint, 2 bounces, open detector: 77.0774 [MODELED] dB (match).
- Best split-box CNT-black row: 181.99 [MODELED] dB, the ideal parts sum (match).
- Rows at or past the one-photon line 158.923 [DERIVED] dB: 31 of 180 [MODELED] (match).
- 1 mW at 1550 nm is 7.80288e15 [DERIVED] photons/s, so 158.923 dB is about 1 photon/s.

## 1. Build chain results (whole stack, all levers together)

| Tier | What it uses | Shared box dB | Gain over 77.0774 | Gap to 181.99 | What sets the limit |
|---|---|---|---|---|---|
| T1 off-the-shelf | black paint, 2 bounces, MgF2-coated parts, 1 mechanical-blade lock chamber, 2x2 channels, aligned seams, 300 K walls, open detector | 126.054 [MODELED] | 48.9762 [MODELED] | 55.9364 [MODELED] | ghost reflections between coated part faces |
| T2 intermediate | CNT-black, 3 bounces, graded-index parts, 2 MEMS lock chambers, 4x4 channels, golden-angle twisted seams, 300 K walls, open detector | 137.258 [MODELED] | 60.1808 [MODELED] | 44.7318 [MODELED] | 300 K wall glow (Kirchhoff floor) |
| T2b intermediate | T2 with a single-mode fiber receiver | 178.051 [MODELED] | 100.974 [MODELED] | 3.93897 [MODELED] | 300 K wall glow into one fiber mode, 180.297 [DERIVED] dB |
| T3 advanced | Christmascene-shape stepped CNT tree tiles, 4 bounces, graded-index parts, 3 mechanical lock chambers, 8x8 channels, twisted seams, 77 K walls, single-mode fiber | 181.99 [MODELED] | 104.913 [MODELED] | 0 [MODELED] | the parts sum itself; stray-only figure 329.901 [MODELED] dB is paper-only |

The split-box versions (1e-3 aperture) land within 0.1924 [MODELED] dB of the shared-box figures at every tier (T1 126.246 [MODELED] dB), because once the lock chambers are in, the limit moves to ghosts or wall glow, not the enclosure opening. T1 and T2 stay under the one-photon line; T2b and T3 pass it.

New grid: 1440 [MODELED] configs (Wave-2 coatings plus Christmascene CNT tree tiles, x lock chambers 0/1/2, x 1 or 16 channels); 944 [MODELED] reach the one-photon line (share 0.655556 [MODELED] vs Wave-2 0.172222 [MODELED], 31 of 180). This grid leaves out ghosts and wall glow, so it reads high next to the tier table.

## 2. Each new lever alone on the Wave-2 shared box (77.0774 dB)

| Lever | Gain dB [MODELED] | Note |
|---|---|---|
| Canal-lock room, 1 chamber, 60 dB [ASSUMED] mechanical blade with 1e-6 [ASSUMED] edge leak | 56.9896 | 134.067 dB total |
| Canal-lock room, 2 chambers, same gates | 104.405 | 181.482 dB total, 0.508 dB short of 181.99 |
| Canal-lock room, 3 chambers | 104.913 | returns to the 181.99 parts sum |
| Wedge reverse-prism trap, 10 degree apex, specular black glass n 1.5 [ASSUMED] | 104.913 | 18 [DERIVED] bounces, return 3.38109e-20 [MODELED] on axis; only for specular glints |
| Christmascene stepped tree tiles in CNT black | 64.3453 | tile return 3.03171e-05 [MODELED] vs flat CNT 0.00035 [PUBLISHED maker figure] |
| Defect-mode photonic-crystal absorber wall | 55.6013 | narrowband, normal incidence only (section 3.2) |
| Fluorescence trap wall (1550 to 2000 nm, graded entrance) | 51.7442 | the gain is from the graded entrance, not the dye (section 3.4) |
| Christmascene stepped tree tiles in black paint | 20.9878 | tile return 0.00446253 [MODELED] vs flat paint 0.05 [ASSUMED] |
| 8x8 parallel narrow channels, black paint | 19.964 | 97.0414 dB total |
| Graded-index entrance vs uncoated part faces (ghost term) | 16.6066 | vs uncoated ghosts, which pull the shared box to 60.4688 [MODELED] dB |

## 3. Detail by mechanism

### 3.1 Photonic-crystal (Bragg) stopband
TiO2/SiO2 quarter-wave stack, n 2.35 / 1.45 [ASSUMED], on glass n 1.5 [ASSUMED], centered at 1550 nm.
- Stopband share formula: 0.30445 [DERIVED] of the center wavelength.
- Normal-incidence pass-through leak: 4 pairs 12.6371 dB, 8 pairs 29.2948 dB, 12 pairs 46.0683 dB, 16 pairs 62.8443 dB [MODELED].
- Oblique shift, 12 pairs, R 99 percent band (1 nm grid): normal 1353 to 1815 nm; 40 degrees p 1289 to 1634 nm (center 1461.5 nm); 60 degrees p 1243 to 1460 nm, so 1550 nm falls outside the band [MODELED].
- At 60 degrees the 12-pair p leak at 1550 nm is 0.013464 [MODELED] dB, so p light at that angle passes almost freely; 16 pairs give only 3.39061 [MODELED] dB there.
- Limit: the stack is reciprocal, so it blocks both directions equally in band and adds no one-way suppression. It is useful for out-of-band stray light and as a trap wall.

### 3.2 Defect-mode resonant absorber (crystal resonance trap)
5 [MODELED] front pairs, half-wave absorbing defect with k 0.00251189 [MODELED], 16 back pairs.
- Peak absorption at normal incidence 0.999917 [MODELED] (return 8.29662e-05 [MODELED], 4.21859 [DERIVED] times lower than flat CNT black's 0.00035).
- Full width at half maximum 3.005 [MODELED] nm.
- Angle: absorption 0.941678 at 2 degrees, 0.294568 at 5 degrees, 0.025804 at 10 degrees, 0.00182678 at 20 degrees [MODELED]. Useful only for collimated stray light in one narrow band.

### 3.3 Graded-index (moth-eye style) entrance
- Bare glass return 0.04 [DERIVED]; MgF2 single layer 0.0141105 [DERIVED].
- Quintic profile, thickness 1 wavelength: 0.000129344 at normal, 0.000345905 at 30 degrees, 0.00962977 at 60 degrees [MODELED]. Thickness 2 wavelengths: 6.75869e-07 at normal, 0.00110699 at 60 degrees [MODELED].
- Linear profile, 1 wavelength: 0.000806392 at normal [MODELED].
- Ghost term (new, Wave 2 left it out): 28 [ASSUMED] part-face pairs, alignment share 1e-3 [ASSUMED]. Uncoated ghosts alone 60.5647 dB, MgF2 69.615 dB, quintic graded 110.371 dB [MODELED].

### 3.4 Fluorescence / Stokes down-conversion trap
Dye layer OD 3 [ASSUMED], receiver bandpass rejects the shifted band by 1e-6 [ASSUMED], 12-pair Bragg top mirror tuned to the shifted band.
- One-face escape cone of a n 1.5 slab: 0.127322 [DERIVED].
- 532 to 610 nm, quantum yield 0.95 [ASSUMED]: converted escape 0.120819 without the top mirror, 0.0130526 with it (mean mirror return 0.891966 [MODELED]); heat share 0.986818 [MODELED].
- 1550 to 2000 nm, quantum yield 0.3 [ASSUMED]: converted escape 0.0381535 without mirror, 0.00412188 with it; heat share 0.995749 [MODELED].
- Return seen by the receiver 0.000129348 [MODELED], almost all of it from the entrance surface.
- Limit: the dye does not cut heat (over 98 percent still ends as heat) and does not by itself lower in-band return. It only moves light to a band the receiver can reject. Efficient emitters past 1550 nm are scarce (the 0.3 yield is a placeholder).

### 3.5 Christmascene (stepped hexagonal tree)
Published facts used [PUBLISHED, MPI of Microstructure Physics news Dec 10, 2026 and INL news Dec 11, 2026]: a single molecule of 39 carbon atoms, about 1.3 nm base to tip (INL; MPI says about one nanometer), an open-shell nanographene with unpaired electrons, made on a metal surface under ultra-high vacuum, imaged ring by ring with AFM and probed with STM. INL states it is not a technological device. No optical cross-section or absorption band for it was found, so all optical inputs here are [ASSUMED].
- Macro tile (shape-inspired): 4 stepped tiers, apex angles 120, 60, 60, 30 degrees [ASSUMED], 0.9 [ASSUMED] of light passed tier to tier. Diffuse groove return per tier is rho sin(a/2) / (1 - rho (1 - sin(a/2))) [DERIVED, crossed-string view factor].
  - CNT tiles: 3.03171e-05 [MODELED] vs flat 0.00035 [PUBLISHED], 11.5447 times lower.
  - Black paint tiles: 0.00446253 [MODELED] vs flat 0.05 [ASSUMED].
  - Specular black glass tiles: 0.00415345 [MODELED].
  - Single grooves for reference (CNT): 120 degrees 0.000303123, 60 degrees 0.000175031, 30 degrees 9.06102e-05, 10 degrees 3.05143e-05 [DERIVED].
- Molecular layer: cross-section 1e-20 m2 and footprint 1e-18 m2 [ASSUMED] give 0.00995017 [MODELED] absorption per layer vs graphene 0.023 [PUBLISHED, Nair et al. 2008]. Reaching the CNT level takes 795.758 [MODELED] such layers vs 341.987 [MODELED] graphene layers. On these inputs the molecule is weaker per layer than plain graphene unless a measured resonance says otherwise. It is made today only on metal surfaces in vacuum, so it is a Tier 3 future item.

### 3.6 Twisted hex-carbon vanes and seams
Six slots per vane [ASSUMED]; open line-of-sight share after N vanes:
- 6 degree slots (0.1 open): aligned stays 0.1; golden angle (137.508 [DERIVED] degrees), Fibonacci 13/21 and a plain 30 degree step all fall to 0 [MODELED] at 2 vanes.
- 20 degree slots (0.333333 open): at 2 vanes golden angle 0.0415373, Fibonacci 13/21 0.047619, 30 degree step 0 [MODELED]; all reach 0 at 3 vanes.
- So with six-fold slots, a plain 30 degree step blocks the straight path at least as well as the golden angle. The golden angle helps most when the slot count or symmetry is not fixed.
- Seams (share s per wall layer [ASSUMED], 3 layers, gap channel 0.1 rho^2 [ASSUMED]): s 1e-4 aligned 1e-4; twisted 6.25e-12 (black paint) or 1.50062e-20 (CNT) [MODELED].
- Heat spreading, 1 mW in a 1 mm spot on a 0.1 mm sheet: stainless 0.297991 K, aluminum 0.0201175 K, copper 0.0118899 K, pyrolytic graphite sheet (k 1500 [ASSUMED]) 0.00317857 K [DERIVED]. At 1 mW no sheet makes a hot spot that matters for glow; it matters only at much higher stray power.

### 3.7 Canal-lock room (staged gate chambers, the idea)
Rule: never two gates open at once, so every reverse path crosses K closed gates. Closed-gate leak = gate extinction plus edge leak.
- Mechanical blade 60 dB [ASSUMED], edge 1e-6 [ASSUMED]: K1 134.067, K2 181.482, K3 181.99 dB [MODELED]. With edge 1e-8: K1 137.034, K2 181.855 [MODELED].
- MEMS 40 dB [ASSUMED]: K1 117.034, K2 156.977, K3 181.853 dB [MODELED].
- Pockels cell 30 dB [ASSUMED]: K1 107.073, K2 137.069, K3 166.927 dB [MODELED].
- Counting the closed gate on the beam path too: mechanical K2 191.057 and K3 248.047 dB [MODELED]. Those are paper figures past the one-photon line and cannot be measured directly.
- Chamber drain: a 0.1 m cube [ASSUMED] with black-paint walls empties with time constant 2.3408e-10 [DERIVED] s: 18.5532 dB per 1 ns of dwell, 18553.2 dB per 1 us. Leftover light between stages is not a limit once dwell is past a few ns.
- Throughput: output gate duty with switching time 10 ns / 1 us / 1 ms [ASSUMED] for Pockels / MEMS / blade: Pockels 0.498 at a 10 us cycle; MEMS 0.3 at 10 us, 0.498 at 1 ms; blade 0 at 1 ms, 0.48 at a 0.1 s cycle [MODELED].
- Limit: light cannot be parked in a chamber (it drains in under a nanosecond), so forward data needs a store-and-forward relay or a fiber delay line in each chamber. The lock passes packets, not a steady beam.

### 3.8 Extra parallel channels (the idea)
10 mm aperture, 35.71 mm length [ASSUMED] (line-of-sight share 0.0188717 [DERIVED], near the Wave-2 NA 0.14 figure 0.0196), 0.2 mm walls [ASSUMED], diffuse-wall radiosity, 120 rings.
- 2x2: stray x0.274659, gain 5.61206 dB, shared box 82.6895 dB; fill 0.9216 [MODELED / DERIVED].
- 4x4: stray x0.0580652, gain 12.3608 dB, shared box 89.4383 dB; fill 0.8464.
- 8x8: stray x0.0100834, gain 19.964 dB, shared box 97.0414 dB; fill 0.7056 (1.51441 [DERIVED] dB loss if one wide beam must share the grid).
- CNT walls give almost the same ratios (8x8 gain 19.879 dB), because the gain is geometric: line of sight per channel falls with (width / length)^2.
- Own monitor per channel: for an injection into one channel, shot-noise-limited sensitivity improves by the square root of channel count, 8 [DERIVED] for 64 channels.
- Limit: best when each channel carries its own beam; specular glints and wall edges facing the beam are not modeled.

## 4. Real-world limits and leftovers to watch (exact gaps)

1. Kirchhoff wall glow, 300 K walls, 0.8 nm band at 1550 nm: open detector floor 137.258 [DERIVED] dB, which is 21.665 dB under the 158.923 line and 44.732 dB under 181.99; single-mode fiber floor 180.297 dB, 1.693 dB under 181.99. 250 K walls: open 164.134 dB. 77 K walls: open 526.428 dB. No filter (900 to 1700 nm, open detector): 107.929 dB at 300 K.
2. Down-converted light at 2000 nm (10 nm band) glows more: 300 K open floor 101.589 dB, fiber 142.414 dB. At 10 um (1 um band) the 300 K floor is 33.1882 dB open, 60.0331 dB fiber; even 77 K walls give only 93.5455 / 120.39 dB. Long-wave bands need cold walls, not better black.
3. Bragg stack angle shift: at 60 degrees the band moves to 1243 to 1460 nm (p) and 1550 nm leaks almost freely (0.013464 dB for 12 pairs). Defect-mode absorber falls from 0.999917 to 0.294568 at 5 degrees.
4. Spectral coverage trade: the resonant absorber is 3.005 nm wide; CNT black and the graded entrance are broadband. A narrowband trap beats CNT only in its band and only at near-normal incidence.
5. Ghosts between part faces: MgF2 ghosts cap T1 at 126.054 dB (55.9364 dB short of 181.99). Ghost alignment share 1e-3 is a guess and needs a ray trace.
6. Shared vs split boxes: once lock chambers are in, the split box adds at most 0.1924 dB. Seams of 1e-4 left aligned add 1e-4 to a 1e-3 split aperture (10 percent more stray).
7. Graded entrance at 60 degrees: 0.00962977 return at 1 wavelength thick, 74.4508 [DERIVED] times its normal value. Real moth-eye surfaces also scatter, which this smooth-profile model does not show.
8. Fluorescence trap: heat share 0.995749 (NIR) and 0.986818 (visible); the Bragg top mirror still lets 0.00412188 / 0.0130526 escape.
9. Christmascene: no measured optical cross-section or band; per-layer absorption 0.00995017 on assumed inputs vs graphene 0.023. Macro tree tile gains rely on a 0.9 tier-to-tier share that needs a ray trace.
10. Canal lock: mechanical blades reach 0 duty at a 1 ms cycle; forward data needs a relay or delay line per chamber; gate edge leak sets the per-gate floor (2e-6 at 1e-6 edge).
11. Parallel channels: 8x8 costs 1.51441 dB fill for a single shared beam.
12. Every figure past about 160 dB is under one photon per second and cannot be measured directly; the stray-only 329.901 dB at T3 is paper-only.

## 5. Files
- 063-NEW-MATERIALS-REPORT.md (this report)
- sims/sim_063_new_materials.py
- results/sim_063_new_materials.json (two separate runs, identical SHA-256)
- CHECKSUMS.txt
