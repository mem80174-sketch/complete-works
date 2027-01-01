# ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT - individually gated asymmetric channels, tuning-fork damper with amplifiers, and 063 diodes / tilt / prism / ultra-black / sunken parabola (Dec 11, 2026)

Run: Fri Dec 11, 2026, evening PT (America/Los_Angeles). . Public families only. Builds on PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11 (channel and tuned-mass leftovers), VORTEX-AND-FLUIDIC-LIFT-DEC11 (air-vessel gas-spring mounts) and 063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11 (diode gates, forward stray share). Simulation and report only: no packet, spec, filing card, claim file or PDF was touched. No claim work and no claim text. Nothing was built, bench-tested, filed, sent or posted.

Tags: [PUBLISHED] printed by a named source, [DERIVED] arithmetic on textbook relations or earlier figures, [MODELED] output of this run, [ASSUMED] an input picked for a sweep or a representative value to be replaced by a datasheet or a measurement. Numbers are printed as the script wrote them (full precision). Every figure is a paper model and needs bench verification.

Determinism: two separate runs of sims/sim_asym_channels_tuning_fork.py gave identical results; canonical results SHA-256 f664ab4aac4e4c9d31910c883cbd8496ffeea6b46549af13c88710044ab028f6, results file SHA-256 d5f0a2e44984d8d94b0c0150535e5f0df8d3cbf038af137da45ca3ad8e34fdfc.

## 1. Scoreboard (before vs after)

| Leftover | Before | After | Setup | Honest cost or limit |
|---|---|---|---|---|
| all-channel shift already present at admission (sensor side) | miss 0.991 [MODELED, earlier run] | miss 0.04600000000000004 [MODELED] (catch 0.954) | 5 channels, chaos-scaled time constants, equal apertures, keyed chaos-scheduled iris gating per channel | a real input change made upstream (physically real at admission) is still missed 0.986 [MODELED]; an outside signed reference cuts that to 0.03600000000000003 [MODELED] |
| slow ramp inside the closed chamber | miss 0.994 [MODELED, earlier run] | miss 0.020000000000000018 [MODELED] | constrained hold check (the sealed chamber may only relax, so any trend term is flagged) over the whole dwell | ramps of 0.1 sd are still missed 0.944 [MODELED], 0.05 sd 0.986 [MODELED] |
| old-block replay | miss 0.23399999999999999 [MODELED, earlier run] | miss 0.010000000000000009 [MODELED] | per-block keyed iris schedule: an old block carries the old schedule | test false reject 0.0135 [MODELED] vs the 0.01 [ASSUMED] target |
| tuned-mass swing | 7.769821651732848 [MODELED, earlier run] | 1.0133088606035368 [MODELED] (7.667772338539571x less) | tuned mass plus a base-reacting voice coil driven by core absolute velocity (skyhook, active amplifier) | needs a low-noise inertial sensor and 0.5 [ASSUMED] W amplifier idle power; passive best is 5.678603781404541 [MODELED] at 0.8662575034971169 [MODELED] dB band cost |
| resonance peak | 4.3404695548557894 [MODELED, earlier run] | 1.0525536445110497 [MODELED] | same skyhook setup | band -51.65411710010561 [MODELED] dB vs -51.22848581420289 [MODELED] (0.4256312859027105 dB better [DERIVED]) |
| 063 forward-running stray (f_co 1e-3 [ASSUMED]) | open detector 109.47020592777749 [MODELED] dB | 149.86373985983113 [MODELED] dB | 3 dual diodes + ultra-black coated tube + 4 tilted TIR faces (diamond, 2 mrad) + 10 Brewster plates | still 9.059260140168874 [MODELED] dB under the 158.923 line; the tilt faces keep only 0.1514965744073827 [MODELED] of the signal; fiber receiver gains 0 [DERIVED] dB |

## 2. Part A - asymmetric, individually gated, coordinated channels

Model: same synthetic plant, canal-lock block (64 [ASSUMED] samples, seal at 32 [ASSUMED], hold relax tau 200 [ASSUMED], keyed challenge 0.1 [ASSUMED]) as the earlier run. Now N channels (N = 3, 5, 6, 7, 8, 13), each with its own width. Width sets the channel time constant (mean 2 [ASSUMED] samples, clipped 0.25 to 8 [ASSUMED]) and, in the equal-total-aperture budget, its share of a fixed total aperture of 6 [ASSUMED] channels (small channels are noisier, sd 0.1 [ASSUMED] / root(share)). Width families: identical, linear, golden (phi^k), Fibonacci, chaos (logistic map 3.99 [ASSUMED]), hybrid golden/Fibonacci. Gating per channel (an iris that drops to 0.6 [ASSUMED] in 8 [ASSUMED] sample segments): none, lockstep (all move together, public), staggered fixed (public), golden-word keyed (Fibonacci word with a secret offset), chaos keyed (logistic map from a secret per-block seed). Budgets: equal total aperture, time constant only (equal apertures), full size each (more hardware). Attacker reaches every channel and knows the public design but not the per-block key. Checks: D1 cross-channel width and gating consistency, C2 keyed challenge, C3 closed-hold step, C4 constrained hold trend (new); joint false reject 0.01 [ASSUMED]; 2000 [ASSUMED] training, 2000 test, 500 [ASSUMED] attacks each. Binomial sd at 0.95 is 0.009746794344808964 [DERIVED], so rows within about 0.02 of each other are a tie.

Attacks: A1 real input offset at admission, A2 sensor-side DC offset on every channel, A3 naive raw step on every channel at once, A4 slow ramp in the closed chamber, A5 replay of an old block (old key, old gating), A6 step shaped through each channel's own time constant.

Reference rows inside this model (catch shares, [MODELED]):

| Setup | false reject | A1 | A2 | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|---|---|
| earlier-run style: 6 identical, no channel dynamics, checks C2 + C3 | 0.0135 | 0.014 | 0.018 | 0.512 | 0.012 | 0.762 | 0.51 |
| 6 identical, lockstep (all move at once), all checks | 0.014 | 0.018 | 0.048 | 0.996 | 0.99 | 0.208 | 0.526 |
| best: N5 chaos widths, time constant only, chaos keyed gating | 0.0135 | 0.014 | 0.954 | 0.994 | 0.98 | 0.99 | 0.934 |
| best + outside signed reference (sd 0.1 [ASSUMED] state sd) | 0.017 | 0.964 | 0.994 | 0.998 | 0.976 | 0.994 | 0.966 |
| best with deeper iris 0.3 [ASSUMED] | 0.012 | 0.01 | 1.0 | 1.0 | 0.902 | 0.998 | 0.984 |

The earlier-run style row reproduces the earlier figures inside this model: replay catch 0.762 vs 0.766, ramp 0.012 vs 0.006, all-6 shift 0.014 vs 0.009 [MODELED].

Which check does the work for the best design (single check at 0.01 false reject, [MODELED]): D1 catches A2 0.972, A5 0.992, A3 0.928; C4 catches the ramp A4 0.994; C2 and C3 alone stay at 0.006 to 0.758.

Mean catch over A2 to A6, best per channel count [MODELED]: N3 0.9592 (hybrid golden/Fib), N5 0.9704 (chaos widths), N6 0.9592 (chaos widths), N7 0.9508000000000001 (hybrid golden/Fib), N8 0.9444000000000001 (Fibonacci), N13 0.9280000000000002 (hybrid golden/Fib). With a fixed total aperture, 5 channels edge out 6 (inside about one binomial sd), and 13 thin channels lose to noise. With every channel full size (more hardware) more is better: N3 0.7096, N6 0.9231999999999999, N8 0.9875999999999999, N13 0.9972000000000001 [MODELED].

By gating mode, best mean [MODELED]: chaos keyed 0.9704, golden-word keyed 0.6736 (the Fibonacci word has little secret entropy), lockstep 0.5508, staggered fixed 0.5416000000000001, none 0.5311999999999999. Public schedules do not stop an informed DC offset: best A2 miss 0.9319999999999999 [MODELED].

By width family with chaos keyed gating, N5 [MODELED]: chaos 0.9704, hybrid golden/Fib 0.9696, Fibonacci 0.962, identical 0.9588000000000001, golden 0.9548, linear 0.9460000000000001. Plain reading: unequal time constants with equal apertures help a little; unequal apertures (fixed total) hurt because thin channels get noisy (N6 chaos keyed, equal total aperture: golden 0.7904 vs identical 0.9231999999999999). Where width asymmetry clearly helps is the naive all-at-once raw step with no gating, N6: identical 0.696, golden 0.814, Fibonacci 0.84, hybrid 0.852 [MODELED], because a real change shows a different rise on each channel.

Ramp size sweep on the best design (catch, [MODELED]): 0.5 sd 0.984, 0.25 sd 0.67, 0.1 sd 0.056, 0.05 sd 0.014, 0.02 sd 0.016. Challenge amplitude 0.2 [ASSUMED] moves replay catch from 0.99 to 0.992.

Honest physics: individually keyed gating catches what an attacker cannot copy without the key (sensor-side shifts, replays, shaped steps). A change that is physically real at the input before admission is sensor-equivalent to a genuine input: no number of channels, widths or schedules can tell them apart (catch 0.014, the false-reject level). Only an outside reference of what the input should be (a signed upstream value) closes it. The logistic map stands in for a keyed generator; a real build should use a cryptographic keyed generator.

## 3. Part B - counter-moving tuning-fork damper with lever, inerter and electromagnetic amplifier

Model: same two-stage core-mantle mount (payload 1, core 3, equal stiffness, damping 0.05 [ASSUMED]), base motion, 0.1 to 400 Hz. Added moving mass held at 0.6 [ASSUMED] (0.2 of the core). Reference reproduced exactly: peak 4.340469554855789, band -51.2284858142029 dB, stroke 7.769821651732849 [MODELED]. 3106 [MODELED] candidates. Physical scaling: payload 100 kg [ASSUMED], base amplitude 1 um [ASSUMED], voice coil 10 N per root W [ASSUMED].

Derived identities (checked numerically, [MODELED]):
- Balanced fork with matched tines moving in phase: same as one tuned mass (peak 4.34046955485579, stroke 7.769821651732849). Its gain is a zero net rocking moment: 3.895854696527101e-19 N m vs 0.0014871247301907345 N m for one tuned mass 0.05 m [ASSUMED] off center.
- Fully counter-geared tines (one tine forced opposite the other): the reactions cancel, the absorber decouples, and the peak returns to 26.002776206603016 (the rigid same-mass figure). Counter-moving masses cancel force, so they cannot absorb translation.
- Lever pivoted on the core: R 2 and R 4 give the same peak and the same mass stroke 7.76982165173285; only the attach-point stroke shrinks (3.884910825866425, 1.9424554129332126). Stroke times force is conserved.
- Detuned fork (rho 1.1): peak 4.252840232725914 but stroke 8.521950609296695 and the rocking moment returns (0.0003159150490365749 N m).

Selected results [MODELED]:

| Setup | peak | band dB | stroke | stroke cut | physical cost |
|---|---|---|---|---|---|
| reference tuned mass | 4.340469554855789 | -51.2284858142029 | 7.769821651732849 | 1x | none |
| inerter from tuned mass to base (30 kg inertance), within 1 dB | 3.8973276881047307 | -50.36222831070578 | 5.678603781404541 | 1.3682626840732086x | 0.8662575034971169 dB band given up; inerter stroke 7.07913006298447e-06 m is 1.4158260125968938x a 5 um [ASSUMED] backlash; breakaway 2 N [ASSUMED] needs base motion over 1.5831478634863755e-08 m |
| fork tines each with an inerter to base, within 1 dB | 3.8149502765064445 | -50.35994202430321 | 6.006446523709623 | 1.293580425807929x | same class of backlash limit |
| active, tuned-mass absolute velocity (reaction on core) | 4.319781466347084 | -51.22976478281811 | 6.834925612746307 | 1.1367821819806019x | coil force 0.002855029819930504 N, copper 4.0755976363462026e-08 W |
| active skyhook on the core (reacts on base) | 1.0525536445110497 | -51.65411710010561 | 1.0133088606035368 | 7.667772338539571x | force 0.02807562991132168 N, mech power 3.751245748880211e-06 W, copper 3.941204974587503e-06 W, idle 0.5 W [ASSUMED] |
| active skyhook on the payload (reacts on base) | 1.1472268005688107 | -52.085432638158345 | 1.6618542174967699 | 4.675393045869231x | force 0.024661148921228254 N |
| plain tuned mass, lowest stroke at any cost | 10.008389045605036 | -51.28247130354278 | 5.373655973249819 | 1.445909766165009x | peak more than doubles |

Air-vessel gas-spring mounts (same setups re-tuned to each mount's modes, [MODELED]):

| Mount | plain two-stage | reference tuned mass | inerter to base | skyhook core |
|---|---|---|---|---|
| 1 Hz | peak 24.580857730121963, band -73.74320202000257 dB | 4.261133622197989 / -73.73820701442979 / stroke 7.7088031135192745 | 3.95950610778734 / -72.0692199261548 / 5.736257328845966 | 1.052552775849761 / -73.83812295386565 / 1.0200401905956953 |
| 0.5 Hz | peak 24.717202011210556, band -92.01254224446886 dB | 4.280538736395572 / -92.01130137778684 / 7.724985502585481 | 3.943949763932511 / -89.34849331622962 / 5.722131542657407 | 1.0525524578829888 / -92.03591884010413 / 1.0183344378071972 |

Peak and stroke carry over between mounts (the model scales with the spring frequency); only the band dB shifts.

Honest physics: no passive candidate beat the reference stroke at no-worse peak and band; the inerter route trades band isolation, and at micro-vibration levels a ball-screw inerter sits inside its own backlash (fluid inerters avoid backlash but add parasitic damping, not modeled). The core-reacting active damper went unstable from gain 0.1 [MODELED] in the sweep. The skyhook is collocated and stable in this ideal model, but sensor noise, sensor tilt coupling and the voice coil's own stiffness are not modeled; those set the real floor.

## 4. Part C - 063 cascaded diodes, tilted refraction, dispersive prism, ultra-black coated path, sunken parabola

Baseline reproduced: 3 dual-stage diodes, f_co 1e-3 [ASSUMED]: open detector 109.47743904291828 stray only / 109.47020592777749 [MODELED] dB with 300 K glow; fiber 149.13452163771245 / 149.13119965930431 [MODELED] dB. Thresholds 1.13617159813949e-08 open and 0.00010504545101141736 fiber [DERIVED].

### 4.1 Too bright: add taps and diodes
Detector limit 1 mW [ASSUMED], 3 dB taps to photodiode catchers [ASSUMED]. Taps needed [DERIVED]: 10 mW 4, 0.1 W 7, 1 W 10, 10 W 14. Using dual diodes alone as attenuators would take 13, 25, 38, 50 [DERIVED] stages: diodes are not attenuators. Every dB figure is a ratio to the signal, so taps and diodes do not change the forward stray ratio. Brighter input raises the one-photon line: 168.923 dB at 10 mW, 178.923 at 0.1 W, 188.923 at 1 W [DERIVED]; above 0.20262825295844467 [DERIVED] W the line passes the 181.99 dB parts cap. Rotator heating (absorption 0.002, 50 K/W [ASSUMED]) gives 1 K at 10 W diodes-first, cutting one dual stage from 53.806689519283665 to 53.80115169513861 [DERIVED] dB; taps first keeps 53.80668951931842 [DERIVED] dB.

### 4.2 Tilted TIR faces, Brewster plates, prism
Four faces set just under the critical angle reject forward rays past delta on each side in both axes. Signal beam divergence 0.0009867606471697512 [DERIVED] rad (1 mm beam [ASSUMED]); stray spread over 0.14 [ASSUMED] rad. Results [MODELED] (signal kept, rejection dB, open dB with glow):

| Face | delta 0.5 mrad | 2 mrad | 5 mrad | 20 mrad |
|---|---|---|---|---|
| fused silica | 0.0008704364409023174, 44.98980623880881, 154.45234933054292 | 0.02532700055790097, 37.521729844317974, 146.9905622573394 | 0.09871532467767861, 29.67493096993206, 139.1449115675092 | 0.4453533518860644, 17.391378217333095, 126.86157105475645 |
| diamond | 0.007506121374659838, 44.97874947255545, 154.44131203188368 | 0.1514965744073827, 37.393122822455226, 146.86199531378645 | 0.414662659566767, 29.442149062305432, 138.91214143200662 | 0.928633398166089, 16.97416424071973, 126.44435829944568 |

Near the critical angle Fresnel loss climbs, so tighter tilt rejects more stray but throws away most of the signal; diamond keeps far more signal than glass at the same delta. Tilt faces cannot go below the beam's own divergence (etendue), and a single-mode fiber already keeps only the signal mode, so fiber gain is 0 [DERIVED] dB.

Brewster plates (diamond, Rs 0.49284704904724946 [DERIVED] per face, p signal): 10 plates give 3.010294454100259 [DERIVED] dB, the most is half of unpolarized stray (3.0103 dB); p-polarized stray is untouched.

Prism (Sellmeier fits as listed by Malitson 1965, Peter 1923, Connolly 1979, Schott [PUBLISHED coefficients, verify on datasheet]) at 1550 nm [DERIVED]: n fused silica 1.4440236217032607, diamond 2.385548281766111, ZnSe 2.4556421090140508, SF11 1.74339920266441. Base length to split 0.8 nm: ZnSe 64371.019301152926 mm, SF11 107867.96288706207 mm, fused silica 161694.2485815325 mm, diamond 288974.6911945843 mm [DERIVED]. A prism cannot split stray scattered from the signal itself (same wavelength). It does remove out-of-band stray such as trap fluorescence (re-emitted share 0.004251 [DERIVED]): with half the forward stray out of band, gain 3.0059591818466256 [DERIVED] dB; 90%, 9.961088337630896 dB.

### 4.3 Ultra-black coated path (aperture rings and baffle collars around diodes, prism and tilt faces)
Rays inside the coated tube's acceptance never touch a wall; rays outside must bounce at least once or twice on the lining (ring edge diffraction 1e-5 [ASSUMED]). Forward stray factor [MODELED]:

| Lining | D 2 mm, L 200 mm, 2 bounces | D 1 mm, L 200 mm, 2 bounces |
|---|---|---|
| black paint | 0.0051246798209079545 (132.37352329044444 dB) | 0.001288682157174094 (138.36863323690847 dB) |
| CNT black | 0.005111990417729592 (132.38427236935618 dB) | 0.0012854976050302933 (138.37936048495035 dB) |
| Christmascene-shaped CNT tree tile | 0.005111989800583862 (132.3842728927823 dB) | 0.0012854974501504517 (138.3793610073121 dB) |

Effective forward share with the 1 mm CNT tube: 1.2854976050302932e-06 [MODELED], 113.14290967450061 times [DERIVED] the open threshold and under the fiber threshold. Coating sets the per-bounce return; the tube geometry (share inside acceptance, 0.0012755102040816326 [DERIVED]) sets the floor, which is why paint and CNT land within 0.010749078911743482 dB [DERIVED]. A 1 mm tube also clips the 1 mm beam (passes 0.8646647167633873 [DERIVED]). On-axis in-band forward stray inside the acceptance cannot be separated by wall coating at all.

### 4.4 Combined stack
3 dual diodes + CNT tube (2 mm) + diamond tilt faces (2 mrad) + 10 Brewster plates, in-band stray: forward factor gives f_co effective 9.11293499496802e-08 [MODELED], 8.020738249302028x the open threshold, open 149.86373985983113 [MODELED] dB (gap 9.059260140168874 dB). With half the stray out of band and a prism: 152.85268353355664 [MODELED] dB (gap 6.070316466443359). The 26 added faces scatter signal into the box stray pool: TIS 1e-5 [ASSUMED] gives 148.64577327223736, TIS 1e-4 gives 143.59293372494227 [MODELED] dB. Fiber receiver stays at 149.13119965930431 [MODELED] dB.

### 4.5 Sunken parabola / recessed parabolic cup vs CPC
Rim radius 5 mm [ASSUMED], mirror 0.98 [ASSUMED], absorber radius 2 x focal x divergence [ASSUMED]. Etendue: C_max for diffuse stray is n^2: 1 in air, 5.690840604637244 [DERIVED] in diamond at 1550 nm (5.84430625 [DERIVED] at visible n 2.4175). Every row satisfies C sin^2(theta) at or below 1 (f/a 1 reaches 0.9999987017385741 [DERIVED]).

| f/a | concentration | focus cone u | directional absorbed | diffuse to focus |
|---|---|---|---|---|
| 1 | 256753.49638629958 | 0.4472135954999579 | 0.9291045355588773 | 3.816885617905438e-06 |
| 100 | 25.675349638629964 | 0.004999937501171851 | 0.9793254253808881 | 3.816885617905438e-06 |
| 500 | 1.0270139855451983 | 0.0009999995000003752 | 0.9794986285726509 | 3.816885617905438e-06 |

Directional rays pinpoint well, but a fast cup widens the cone at the focus and the narrow resonance trap loses 0.051616 [DERIVED] of its absorption; the trap's cone limit caps useful concentration at 25.675349638629964 [DERIVED]. Diffuse stray: almost none reaches the focus. Return to the box [DERIVED]: plain mirror cup 0.9799961831143821, ideal CPC 0.9999961052187573 (rejected rays go back out), sunken well lined with CNT 0.00010500093839803712 (0.3x flat CNT, set by the assumed 0.3 escape view factor), lined with Christmascene tree tiles 9.096441926537449e-06. The win is the black-lined well; the mirror itself does nothing for diffuse stray.

## 5. Leftovers to watch (exact gaps)

1. Real input change at admission: miss 0.986 [MODELED] without an outside reference; 0.03600000000000003 with one.
2. Best design misses: sensor DC 0.04600000000000004, ramp 0.020000000000000018, replay 0.010000000000000009, shaped step 0.06599999999999995 [MODELED]; false reject 0.0034999999999999996 above target.
3. Small in-chamber ramps: miss 0.944 at 0.1 sd, 0.986 at 0.05 sd, 0.984 at 0.02 sd [MODELED].
4. Public fixed schedules vs an informed DC offset: miss 0.9319999999999999 [MODELED].
5. Inerter route: 0.8662575034971169 dB band given up, stroke 5.678603781404541 left, backlash ratio 1.4158260125968938 [DERIVED].
6. Skyhook stroke left 1.0133088606035368 [MODELED]; sensor noise not modeled.
7. Core-reacting active loop unstable from gain 0.1 [MODELED].
8. Full counter-gearing returns the peak to 26.002776206603016 [MODELED]; detuned fork brings back a 0.0003159150490365749 N m moment.
9. 063 combined in-band gap 9.059260140168874 dB, 8.020738249302028x over the open threshold; 15.330066275057732 dB gap with TIS 1e-4 faces [MODELED].
10. Tilt faces at 2 mrad lose 0.8485034255926173 of the signal [MODELED]; fiber gain from tilt, tube, plates 0 dB [DERIVED].
11. Prism base for 0.8 nm in ZnSe 64371.019301152926 mm [DERIVED].
12. Sunken well diffuse return 0.30000268113728196x flat CNT, set by an assumed view factor; needs a ray trace [DERIVED].
13. Fast cup trap absorption loss 0.051616 [DERIVED]; one-photon line exceeds the parts cap above 0.20262825295844467 W [DERIVED].
14. Not modeled: skew rays, near-specular scatter peaks, coating aging, cryptographic key handling, actuator stiffness.

## 6. Build chain
- Today: individually gated channels with off-the-shelf irises or modulators and a keyed generator; plain tuned mass with a voice-coil skyhook on the core; 063 with CNT-lined tubes, AR-coated optics, diamond or glass tilt faces at 5 to 20 mrad and photodiode catcher taps.
- Next: 5 channels with chaos-scaled time constants and keyed chaos gating plus an outside signed reference; air-vessel mounts with the skyhook tuned mass; 063 with Christmascene tree-tile lined sunken wells at f/a 100 or slower in front of the resonance trap.

## 7. Files
- ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md
- sims/sim_asym_channels_tuning_fork.py
- results/sim_asym_channels_tuning_fork.json
- CHECKSUMS.txt
