# Interactive midair holo - PRIVATE UNFILED NOTES (Dec 15, 2026)

## 1. the concept (the words, Dec 15, 2026)
- Retroreflectors for the base image. Mist/thin sheets rejected ("thin isn't a real holo").
- Laser , less noise).
- Trapping "like my capsules": stack traps to hold points in place to make a larger picture, and/or use the trapping , check and modify later.
- Combo of waves + trapping + laser + retro "done right would get close but needs more".
- Touch: finger disturbing the trap field, sensed as input. Goal: real holo, interactive like in movies.

## 2. Two things the literature changes (good to know early)
1. A retroreflector alone does not float an image. Aerial imaging by retro-reflection (AIRR) = light source + beam splitter + retroreflector; the image forms at the position symmetric to the source about the beam splitter (IEEE Access 2021). Magnification is 1, so it relocates a picture, it does not enlarge it. [PUBLISHED / DERIVED]
2. The key hidden idea: the "source" for AIRR does not have to be a flat screen. It can be a lit 3D scene (the capsule layer). Then AIRR copies that scene out of the dome to a place where hands can go without disturbing the sound field. (Idea A below.)

## 3. Results (full numbers in results.txt, made by model.py)
Tags: [PUBLISHED] [DERIVED] [MODELED] [ASSUMED] [NOMINAL]. Worst | normal | best.

| Gap | Worst | Normal | Best | Notes |
|---|---|---|---|---|
| Retro image viewing angle (azimuth) | 90 deg | 180 deg | 360 deg | 90 = AIRR FWHM "more than 90 deg" [PUBLISHED]; sector counts 1/2/4 [ASSUMED]; each sector needs its own source copy |
| Capsule + laser layer viewing | 360 deg | 360 deg | 360 deg | volumetric, no clipping [PUBLISHED, Smalley 2018] |
| Independently held capsules | 10 | 25 | 276 | 10 = Hirayama 2022 photo, 25 = Marzo 2019 [PUBLISHED]; 276 = 5654 transducers / 20.48 emitters per particle (512/25) at R = 0.30 m [MODELED, scaling is unproven] |
| Required refresh | 90 Hz | 30 Hz | 10 Hz | 90 = Emoto 2012; 10 = OTD "more than ten times a second" [PUBLISHED]; 30 [ASSUMED] |
| Voxels drawn per frame by scanning | 18.66 | 434.4 | 24,140 | N x v x T / 4.2875 mm; v = 0.72 m/s (Pixie Dust), 2.235 m/s (midpoint), 3.75 m/s (MATD) [MODELED]; at 30 Hz best = 8,047 |
| Shortfall vs 10,000-voxel target [ASSUMED] | 535.9x | 23.02x | 0.4143x (met at 10 Hz) | static-only: 1000x / 400x / 36.23x |
| Laser filler fraction | 50% | 10% | 1% | [ASSUMED] |
| Laser duty/pulse-rate reduction | 2x | 10x | 100x | [MODELED] vs laser-only (30,000 pulses/s for 1000 voxels at 30 Hz) |
| Laser avg power, filler only (50 uJ pulses) | 0.75 W | 0.15 W | 0.015 W | laser-only 1.5 W [DERIVED from System B 50 uJ]; with 0.2 mJ pulses: 3 W / 0.6 W / 0.06 W |
| Laser can be a 1 kHz unit? | no | no | yes | needs 15,000 / 3,000 / 300 pulses/s [DERIVED] |
| Plasma noise change | -3.01 dB | -10 dB | -20 dB | [ASSUMED scaling, power proportional to pulse rate]; published peak 77.2 dB SPL at 20 mm over 55.7 dB background |
| Retro image luminance | 80 cd/m2 | 156.2 cd/m2 | 200.7 cd/m2 | worst [PUBLISHED]; others scaled by efficiency 16.7% -> 32.6% -> 41.9% [DERIVED] |
| Capsule lighting needed | 500 lux | 333.3 lux | 166.7 lux | Lambertian model, 300 lux room, wall 47.75 cd/m2 [MODELED/ASSUMED]; only 15.71 / 23.56 / 47.12 lm of LED across the dome cross-section |
| Layer time skew -> offset at 0.5 m/s hand | 16.65 mm | 2.5 mm | 0.0125 mm | skew 33.3 ms / 5 ms [ASSUMED] / 25 us (one 40 kHz tick) [DERIVED] |
| Static registration error | 6 mm | 0.5 mm | 0.1 mm | 6 = LED pitch in AIRR demo, 0.5 = Pixie Dust resolution [PUBLISHED]; 0.1 [ASSUMED]; eye resolves 0.2909 mm at 1 m [NOMINAL] |
| Touch finger-to-light latency | 131.7 ms | 56.67 ms | 12.21 ms | sensor [ASSUMED] + 15 ms (LeviCursor [PUBLISHED]) or 0.1 ms [DERIVED] + display wait [DERIVED] |

## 4. The limiting gap
**The true-3D point budget: how many lit points the acoustic/laser layers can hold and redraw per flicker-free frame.** Published hard numbers are 10-25 independently held particles, 1 cm3 typical optical trap volume, scan-limited drawing (MATD could not scan raster or complex 3D content inside 0.1 s). Against an assumed 10,000-voxel "movie" picture, the shortfall is 535.9x (worst), 23.02x (normal), 0.4143x (best, only at a 10 Hz refresh that people can see flicker at).
Ranked next:
2. Registration/sync: the eye resolves 0.2909 mm at 1 m, the best published capsule position resolution is 0.5 mm (leftover: 0.2091 mm gap) and the retro layer's blur is millimetres. Layers will look doubled unless aligned in a closed loop.
3. Touch: a hand in the field makes particles fall (TipTrap abstract); display wait dominates latency (100 ms of 131.7 ms in the worst case).
4. Viewing angle mismatch: capsule layer is 360 deg, retro layer is about 90 deg per sector.
Laser, brightness: solvable on paper (laser filler can cut pulse rate 2x to 100x; room-light brightness needs only tens of lumens for the capsule layer). Laser eye safety is an open item, not a closed one.
Why the combo can work: the retro layer carries the dense, cheap picture (millions of pixels from a screen) and the capsules/laser carry only the real-depth points and touch. That split makes the point budget a smaller problem than it is for a pure volumetric display.

## 5. Ideas to close each gap (for project to choose and shape)
Point budget
- P1. Static lattice for the big shape (Pixie Dust style, node spacing half wavelength: 4.2875 mm at c = 343 m/s, 4.25 mm at c = 340 m/s), and scan only the few traps that change each frame.
- P2. Parallel tracer traps: each of the N traps only scans its own small cell, so total voxels = N x (speed x frame time / spacing).
- P3. Time-share: static lattice for the body, one fast tracer for sparkle/edges (the tracer gets 3.75 m/s, MATD).
- P4. Two frequencies (40 kHz for big capsules, 80 kHz for fine detail; MATD team notes 80 kHz would improve resolution with finer transducer pitch). Check absorption in air.
- P5. Capsule reservoir/feeder so lost capsules are replaced automatically (a dropped capsule is a lost voxel).
- P6. "Enlarge" route: the published OTD "fluid drawing volume" idea lets the image exceed the display; AIRR copies at 1x only. Enlarging optics would be a separate stage.
Viewing angle
- V1. Curved retro-reflector (published as tolerated: no significant luminance change to 80 deg tilt).
- V2. 2-4 beam-splitter sectors around the dome, retro layer as the front/back scene, capsule layer as the 360 deg core.
- V3. Viewer tracking to point the retro sector's source copy where people stand.
Registration and sync
- S1. One master clock (the 40 kHz acoustic tick, 25 us) triggers LED strobes, laser pulses and the screen frame; skew becomes tiny.
- S2. Fiducial capsules plus a camera in the dome; closed-loop calibration each start and continuously.
- S3. Register to one dome coordinate system, not to each layer.
Brightness and color
- B1. pAIRR (reflective polarizer + quarter-wave film + corner-cube sheet) for 41.9% efficiency.
- B2. Strobed RGB LEDs on the capsule layer, synced to position (MATD did this; more LEDs = brighter).
- B3. Self-coloured or fluorescent capsules (the term "glowing"), so colour does not rely on room light.
Touch
- T1 (project decides). Touch the AIRR copy of the scene, not the acoustic field itself: a hand at the relay image does not disturb the traps; sensors see the finger there and the real scene reacts. Removes the biggest touch problem. Cost: AIRR efficiency and its viewing cone.
- T2. TipTrap-style "opportunistic traps" under the fingertip (traps 2.1 mm below the tip), so the finger and capsules interact directly.
- T3. Mid-air haptic focus points on the finger (MATD: 250 Hz, 25% duty, above 150 dB SPL at the focus) so the tap is felt. Check hearing/ultrasound exposure limits.
- T4. Fast sensor (above 1 kHz) and show the touch response with the tracer or laser spark first, since those react faster than redrawing the whole frame.
Laser filler
- L1. Fire only where capsules cannot hold points (edges, between traps); blank the laser when a hand is near the voxel (published skin test: more than 2,000 shots at 1 W show heat effects).
- L2. Keep it sealed inside the dome with interlocks; plasma still endangers the retina (Ochiai 2016).
- L3. Use a pulse rate that matches the filler fraction (300 pulses/s per 1% filler on 1000 voxels at 30 Hz): a 1 kHz unit only works in the best case, 200 kHz units cover all three.
- L4. Never exceed 4 simultaneous voxels per pulse group (five or more not visible, published).
Spin/sweep (project said "maybe")
- Y1. A spinning/sweeping screen would carry the dense volume, with capsules for touch. Not researched numerically this round. Leftover to check and modify later.

## 6. Build chain (today's parts up to the advanced version) - suggestions
Stage 0 - Bench proof, off the shelf: a screen + reflective polarizer beam splitter + corner-cube retroreflector sheet + quarter-wave film = pAIRR (41.9% published, no custom parts). Sensor-only touch with a camera.
Stage 1 - Add acoustic layer: one 16 x 16 pair of 40 kHz arrays (24 cm apart like MATD), one scanning bead, RGB LED strobe, 0.1 s simple vector shapes, haptic focus on the finger. Hardware source: Hirayama's open code (Creative Commons Attribution-NonCommercial-ShareAlike, so only for bench study).
Stage 2 - Static lattice of 10-25 held capsules plus the scanning tracer; closed-loop camera registration; master clock.
Stage 3 - Dome: curved retroreflector, 2-4 AIRR sectors, TipTrap-style fingertip traps or touching the relayed image (T1).
Stage 4 - Laser filler: sealed femtosecond/pulsed unit in an interlocked enclosure, filler only (about 1% to 10% of points), blanking near hands; a tamper-protected safety controller.
Stage 5 - the most advanced version: scaled arrays (hundreds of independent traps), finer frequency option, self-coloured capsules, capsule reservoir, optional spin/sweep, all layers on one clock. Note: this stage is not demonstrated in the literature; the 276 trap figure is only a scaled estimate.

## 7. Tamper protection (required on important equipment)
Potting plus a tamper detector that erases a stored key goes on:
- The main controller (the FPGA/computer holding trap tables, calibration and content keys).
- The laser safety controller (if the box is opened, the key is erased and the laser stays off; this also keeps interlocks from being bypassed).
- The sensor/touch hub (hand and finger data stay private) and the calibration store.
- The capsule/particle feeder controller and any licence or content key.
The acoustic arrays and the retro plates themselves are low-secret, so only housing seals there.

## 8. Leftovers to watch (near-misses kept, not tossed)
- Half wavelength 4.2875 mm (c = 343 m/s) vs Pixie Dust spacing 4.25 mm: exact match at c = 340 m/s (4.2500 mm). Gap at 343 m/s: 0.0375 mm. Recheck with temperature.
- Registration: best published position resolution 0.5 mm vs 0.2909 mm eye limit at 1 m: gap 0.2091 mm.
- Flicker: MATD scan time 0.1 s vs 11.11 ms for 90 Hz: a factor of 9.
- Volume: OTD 1 cm3 vs its stated 100 cm3 goal: factor 100. Model dome half volume 2094 cm3 (R = 0.10 m), 7069 cm3 (0.15), 56,549 cm3 (0.30).
- Marzo: 25 particles from 512 emitters; Hirayama 2022 photo: 10 traps (256 emitters used in speed tests); different arrays, so my 20.48 emitters per particle is only a Marzo-based scale factor.
- Ochiai "33 dots/s for 30 fps" reads like dots per frame (33.3). Left as printed.
- Bead size: MATD IDW proceeding says "1-mm-radius"; Fushimi says about 1.5 mm diameter. Check original Nature methods before using either.
- Laser plasma visible voxels: 4 at once published. Pulse sound includes ultrasound that might kick capsules (untested idea).
- Array pitch 10 mm is 2.332x coarser than the half wavelength Nyquist spacing; Marzo says maximum force needs Nyquist sampling. 80 kHz would shift this.
- Capsules or particles that glow on their own: not researched this round.

## 9. Open items before any filing decision
- Laser eye/skin safety for femtosecond infrared pulses: needs ANSI Z136.1 / IEC 60825-1 calculation (my source was a web summary of CW limits).
- Read the original Nature methods for MATD and Smalley (only abstract/proceedings and secondary text were available) before quoting image sizes.
- Anything filed needs the full build chain, tamper claims, MYSTERIUM docket label, and the own approval of claim text. No claim text drafted here.

Files: model.py, results.txt, results.json, SOURCES.md, NOTES.md (all in 03-unfiled/workspace-unfiled-ideas/interactive-holo)

## the additions 
- Mini projectors, x amount placed around the dome, to help lift/light the image along with trapping lasers and sound waves. optional note: use them to light each trapped capsule as a pixel from several sides (projection mapping on capsules) - fixes brightness/color.
- Retro plates made like movie reel film (flexible, curved, can line the dome).
- Prism and reverse-prism tech in the right shapes, possibly better than a plain dome; or a dome/sphere built as a prism/reverse-prism shell that is both housing and optics (steer views to viewers, glasses-free depth).
- Use the fading/stray light energy for motion sensing, color change, black and white, and adjusting to light/dark room surroundings (sensing signal, not power).
- Status: not yet modeled. Offered worst/normal/best check on projector-lit capsules and prism shell.
- project : add the eye, ear or nose tech to help, at least for timing. Optional mapping (the choice which leads): eye tech = viewer/hand tracking and layer registration; ear tech = listen to acoustic trap field for drift / capsule drop warning; nose tech = sense air drafts/dust inside dome; any could be the shared timing reference.


project,: sent https://x.com/LogicNLab/status/2133138538543874368 and said "Led shoots out. Maybe this helps holo". The clip is a circuit-fundamentals animation (resistor, capacitor, diode, inductor, transistor, LED). In the LED panel, light rays leave the LED outward. This is ordinary LED emission, already in these notes as capsule lighting and RGB LED strobes. Not added as a new holo feature. Packet shaping still waits on the further ideas.
