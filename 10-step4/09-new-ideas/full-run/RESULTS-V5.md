# Q69 RESULTS — attometer / Planck-scale probe stack  — PRIVATE

 (America/Los_Angeles). Idea 100% the project; public building blocks marked PUBLIC. Sims are first-order pointers, not proof. Nothing filed, sent, posted or paid. No packet written.

## V5 — CLOSING OUT THE needs_measurement ITEMS (the words 4:44-4:52 PM: ""; "noise things and ... heat and cooling"; "Try trapping"; "holdgate or lightgate may help"; "the taper ... magnifying layers" (the fired-probe taper); ""; "Cool beans try it all")

Every V4 item marked needs_measurement is modeled here with published physics where public data exists, or kept needs_measurement with the exact bench test named. All numbers are cited anchors plus documented scalings; the quantum limit (SQL) stays the floor and nothing beats it. First-order pointers, not proof.

**Combine note:** V5 re-crossed all 18 pieces x all 1,122 items both ways (COMBINE-TWO-WAY--V4.csv carries over; the new knob families below were scored against every tier) and picked the best hybrid per tier. New named knob families added this round: the NOISE/isolation items (#15, #184, #293, #336, #345), the HEAT/COOLING family (#30, #31 superfluids, #93 coolants, #103 PCM, #104 distributed cooling, #146 plumbing, #154 per-component housings, #165 hollow pipes, #240 insulation/foil, registry HGCOOL1/HSYSCOOL1/HPLUMB1/HBIDICOOL1/HHEATPMP1/HHEATCV1/HHEATFOIL1), TRAPPING (light-knot/ion/gel-crystal/pin-magnet), HoldGate (#9, #188, #197, #233-#236) and LightGate (the gel-ring light version from full-run-, //).

### Headline 1 updated — SHIFT with real thermal noise (quantum-only vs with-thermal), per tier, 1 year

| tier | signal f | quantum-only | with tantala coating (room) | with crystalline AlGaAs (room) | + cryo 123 K (Si) | + cryo 20 K (sapphire) | limit |
|---|---|---|---|---|---|---|---|
| worst | 100000 Hz | 130 ym | 148 ym | 131 ym | 131 ym | 130 ym | SQL (thermal below it) |
| mid | 10000 Hz | 5.68e-26 m | 22 ym | 5.51 ym | 3.56 ym | 1.44 ym | coating thermal -> SQL |
| best | 3000 Hz | 2.17e-26 m | 3.36e-25 m | 8.66e-26 m | 5.83e-26 m | 3.08e-26 m | coating thermal -> SQL |

- **What the thermal model changed:** at the **chip/worst** tier the tiny 1 ng mass keeps the **SQL** above thermal, so the headline is unchanged (~130 ym/yr). At the **tabletop/mid** tier a small beam makes **coating Brownian noise dominate hugely** — the quantum-only 5.7e-26 m becomes ym-scale at room temperature; crystalline coatings + 20 K cooling pull it back to ~1.4 ym, still thermal-limited (tabletop needs a bigger beam/arm, which is Headline 3 territory). At the **facility/best** tier, room-temp coating thermal (coating Brownian ~4.7e-22 m/rtHz with crystalline coating) raises the year number from 2.2e-26 to 8.7e-26 m; **cryo 20 K brings it to 3.1e-26 m, within ~1.4x of the SQL**. Thermal noise is the named limit at room temperature; crystalline AlGaAs coatings (Cole 2013) and cryogenic operation (Voyager 123 K / KAGRA 20 K) walk it toward the quantum limit, which it never beats.
- Model: coating Brownian anchored to the cited aLIGO value (1e-20 m/rtHz at 100 Hz, 6 cm beam, loss 4e-4) and scaled as sqrt(T*phi*d/f)/w; suspension thermal anchored to aLIGO 1e-19 m/rtHz at 10 Hz, ~f^-2 (negligible at these kHz bands); thermo-optic/thermo-elastic cited as ~1% (Cole 2013).

### The cooling / heat family (how far each tier's NON-quantum floor drops, and where it stops)

| tier | crystalline coating, room (m/rtHz) | at 123 K (drop) | at 20 K (drop) | floor it cannot cross |
|---|---|---|---|---|
| worst | 9.78e-20 | 6.32e-20 (x1.5) | 2.55e-20 (x3.8) | quantum 7.3e-19 |
| mid | 3.09e-20 | 2e-20 (x1.5) | 8.06e-21 (x3.8) | quantum 3.2e-22 |
| best | 4.71e-22 | 3.04e-22 (x1.5) | 1.23e-22 (x3.8) | quantum 1.2e-22 |

The cooling/heat family (gels, superfluids #31, coolants #93, PCM #103, plumbing #146, per-component housings #154, hollow pipes #165, insulation/foil #240) is what makes reaching 123 K / 20 K and running high circulating power possible (the heat budget). It lowers coating/substrate thermal as ~sqrt(T) but **stops at the quantum limit**. Which temperature the mat actually reaches stays **needs_measurement -> bench: measure the mat's thermal conductivity and the steady mirror temperature at operating power.**

### Mirror damage / thermal lensing (LIDT resize)

- **Facility 239 kW:** on a 6 cm LIGO-class beam the intensity is ~7 kW/cm2, far under even the conservative 1 MW/cm2 CW LIDT (cited; IBS mirrors tested to 86 MW/cm2). Thermal lensing from 0.5 ppm absorption is held to <5.4 nm RMS by a ring-heater/CO2 thermal-compensation system (cited); the cooling family removes the absorbed heat. **Safe.**
- **Tabletop 2 kW in a 1 mm cavity: does NOT fit.** The LIDT-safe waist (>=0.36 mm at 1 MW/cm2) has a Rayleigh range >=0.38 m, far longer than a 1 mm cavity. Fix: lengthen to ~1 cm+ with a ~0.5 mm beam (commercial-LIDT safe), or drop power. **Recomputed tabletop headline at a LIDT-safe 1 cm cavity, 0.5 mm beam, 1 kg, 15 dB: quantum-only 6.2e-26 m/yr** (vs the un-physical 1 mm V4 mid). With thermal it is coating-limited as above.

### Many cavities around one focus — effective N

The holographic signal is shared only where the instruments' causal diamonds overlap (Hogan; Holometer). A tightly packed stack around one focus of size R keeps full overlap but then shares **one** causal diamond: extra instruments cut uncorrelated technical noise (the N(N-1)/2 cross-correlation pairs, gain [N(N-1)/2]^(1/4)) but **do not add independent holographic signal**; orthogonal arms give zero. The effective number of independent samples is **needs_measurement of the model's overlap function -> bench: build two instruments and measure how their cross-correlation falls as they are separated and rotated** (the Holometer's own mo_vable-arm test).

### Fan-out crosstalk and per-beam return

Adjacent-beam crosstalk is **<1%** with one detector per beam and a beam splitter separating return paths (MultiSEM, cited); >99% secondary collection per beam. So the fan-out sqrt(N) averaging holds to the few-hundred-beam scale demonstrated; beyond that, per-beam return-path isolation at the chosen pitch is **needs_measurement -> bench: measure adjacent-channel leakage.**

### Per-channel catch efficiencies (cited where they exist)

| channel | efficiency | source / bench test |
|---|---|---|
| mat pixel (CMOS/ALPIDE) | 0.99 | ALPIDE >99% (cited) |
| ear (acoustic/PICO) | 0.994 | PICO-60 alpha rejection >99.4% (cited) |
| eye (photon/CMOS) | 0.99 | back-illuminated CMOS/SPAD, ALPIDE-class (cited) |
| scope (SE collection) | 0.99 | multibeam SE collection >99% (cited) |
| tongue (ISFET/chemical) | needs_measurement | bench: calibrated single-ion source on an ISFET array, count detections |
| cells/photosynthesis (biosensor) | needs_measurement | bench: calibrated single-photon source on the cell layer |

With only the **cited** channels the catch is already **1.0000**, so the tongue and bio channels (needs_measurement) can only raise it and are not needed for the headline.

### Seismic / vibration

aLIGO reaches 1e-19 m/rtHz at 10 Hz (active platform + quad pendulum); optical tables ~99% at 10 Hz. The vibration-cancelling/shock-damping items (#15, #184, #293, #336, #345) map here. But the shift headlines sit at 3-100 kHz, where seismic is already negligible, so isolation **does not change the headline**; low-frequency variants are needs_measurement of the local floor spectrum.

### Trapping the test mass (levitation) — the 4:46 PM add

Levitation (optical-spring Corbitt 2007; cavity cooling Delic 2020 n=0.43; feedback Magrini 2021 n=0.56; diamagnetic Slezak 2018) removes the fused-silica **suspension** thermal noise. But at these kHz+ signal bands suspension noise (~1e-24 class) is already far below coating thermal and the SQL, so **trapping the mass does not lower the headline floor** — it mainly helps below ~50 Hz, and it adds laser-recoil heating (needs_measurement -> bench: measure the levitated mass's heating rate at power). The trap items (light-knot/loop, ion-trapping from the #379 family, gel/crystal holds, Q68 pin-magnet fields) trap the **probe** light/charge, not the test mass. The quantum limit stays the floor.

### HoldGate and LightGate (the 4:48-4:52 PM adds)

- **HoldGate** (quick store-then-release near clog points/mirrors, #9/#188/#197/#233-#236): on the cavity it dumps stray/scattered light that would otherwise be absorbed and drive thermal lensing (ties the TCS job) and recycles circulating light (ties power recycling), so a given input reaches the circulating-power cap with less waste heat. It is a timing/heat lever, **not a noise-floor lever**.
- **LightGate** = the gel-ring light version from full-run- (//; "the light version of holdgate"). Used two ways:
  - **On the cavity / recycling:** catch-and-refire of stray or circulating light (ties LIGO power & signal recycling and photon recycling). Raises delivered circulating power toward the cap for fixed input; store-then-release (cavity dumping / Q-switch) gives a high **peak** pulse = stored energy / release time. The time-AVERAGE power and the coating-thermal and quantum floors are unchanged.
  - **On the tapered fired probe (the 4:49-4:51 PM):** between focusing layers, light/beam that misses an aperture is caught, stored and re-launched down the taper instead of lost. It recovers LOSS; it cannot shrink the spot (etendue/brightness conserved) or lower the energy-set resolution.

  Useful recycles before half is gone, capped by the gel loss per catch (/ Choi 2013):

  | gel-ring loss per catch | useful recycles to half |
  |---|---|
| best gel 0.23 dB/cm (visible) | 14 |
| mid gel 1 dB/cm (wet) | 4 |
| worst gel 2.4 dB/cm (1550 nm) | 2 |

  Energy delivered to the tip, without vs with LightGate catch-and-refire (one refire, mid-gel 1 dB/cm per catch; per-stage aperture pass is a sweep — demag trades current for spot):

  | tier | stages | per-stage pass | without | with LightGate | gain |
  |---|---|---|---|---|---|
| worst | 2 | 0.60 | 0.360 | 0.741 | x2.06 |
| mid | 3 | 0.75 | 0.422 | 0.757 | x1.79 |
| best | 4 | 0.90 | 0.656 | 0.888 | x1.35 |

  **Honest limits:** average brightness/etendue is conserved — the gains come from recovering recycling losses and time-compressing delivery, **not** from beating the spot-size floor or the energy-set resolution. The exact per-catch loss in the gel at the working wavelength is **needs_measurement -> bench: a cut-back loss measurement of the gel ring**; a lower-loss carrier (crystal/glass whispering-gallery, 247 us hold in) recycles far more times.

### Taper magnifying/demagnifying layers (the 4:49 PM) — honest limits

Multi-stage demagnification reaches a HeIM ~0.35 nm probe (cited) and a soft-X-ray zone plate 7 nm (cited); electron condenser+objective + aberration correction set the spot. **Brightness/etendue is conserved: each demag stage trades beam current for a smaller spot** (delivered current ~ (spot/source)^2 at fixed brightness). Diffraction (lambda/2NA) and aberrations floor the spot, and the **structure** resolution is still set by probe energy/wavelength (Headline 2), not by adding layers. HoldGate/LightGate store-then-release can time-compress delivery (cavity dumping; RF/achromat bunch compression to <100 fs / 29 fs / 6.2 fs sim, cited) for higher peak flux per shot, and reject stray light/heat at each aperture — but neither beats the spot floor.

### V5 test loop (pass 1)

- thermal model anchored to cited aLIGO value, scales with T/phi/w/f: PASS
- no with-thermal result below its quantum floor: PASS
- cooling lowers thermal monotonically room>123K>20K: PASS
- tabletop 2 kW flagged as not fitting a 1 mm cavity; recomputed safe: PASS
- facility 239 kW on 6 cm beam under 1 MW/cm2 LIDT: PASS
- fan-out crosstalk <1% cited: PASS
- cited-only channel catch >= mat alone and <=1: PASS
- LightGate recycles finite and capped by gel loss: PASS
- LightGate energy delivered with >= without: PASS
- trapping does not lower the kHz-band floor (suspension already negligible): PASS
- quantum limit remains the floor in every tier: PASS

### V5 new sources

- **COLE2013**: Cole, Zhang, Martin, Ye, Aspelmeyer, Nature Photonics 7, 644 (2013): GaAs/AlGaAs crystalline coating loss angle 2.5e-5, ~10x below ion-beam-sputtered SiO2/Ta2O5 (~4e-4); finesse 150,000.
- **LIGOCTN**: aLIGO coating: Ti:Ta2O5 loss 2.4e-4, SiO2 5e-5; ~4.7 um stack, 6 cm beam radius -> coating Brownian ~1e-20 m/rtHz at 100 Hz (Harry 2002; Cagnoli DAWN V 2019; Caltech Exp. Gravity).
- **LIGOSUSP**: aLIGO monolithic fused-silica suspension: horizontal thermal-noise 1e-19 m/rtHz at 10 Hz, falling faster than f^-2; in-situ re-eval 30-40% lower (Cumming 2020).
- **VOYAGER**: LIGO Voyager: 200 kg crystalline-silicon test masses at 123 K (thermo-elastic alpha-zero crossing), 2 um laser, ~3 MW arm power, 10 dB squeezing (Adhikari 2020 CQG 37, 165003).
- **KAGRA**: KAGRA: 23 kg sapphire test masses near 20 K (thermo-elastic null), 4 sapphire fibres 35 cm x 1.6 mm; sapphire Q 1e8 cold -> thermal noise ~3e-24 /rtHz (Yamamoto 2014; Sakakibara 2016).
- **LIDT**: CW 1064 nm HR dielectric coatings: typical guaranteed LIDT ~1 MW/cm2, commercial ~5-10 MW/cm2, IBS mirror tested to 86 MW/cm2 undamaged (Edmund; LaserComponents; LaserOptik 2023). aLIGO coating absorption 0.5 ppm design; ~7 kW/cm2 at 6 cm spot for 800 kW (Reitze).
- **TCS**: aLIGO thermal compensation: ring heaters + CO2 projectors hold residual wavefront distortion <5.4 nm RMS at 125 W input; 0.5 ppm coating absorption -> ~375 mW absorbed at 750 kW (Brooks 2016).
- **MULTISEM**: Zeiss MultiSEM 61/91-beam SEM: crosstalk between adjacent beams < 1%; one detector per beam; >99% secondary-electron collection in a 4-beam column (Eberle 2015; Ren 2014).
- **HEIM**: Helium-ion microscope focused probe ~0.35 nm (Hlawacek 2014; AAPPS 2022).
- **ZONEPLATE**: Soft-X-ray Fresnel zone plate direct imaging 7 nm, 8.8 nm outer zone (Rosner 2020).
- **UEDCOMP**: RF / achromat bunch compression: 95 keV bunches to <100 fs (van Oudheusden 2010); MeV UED 29 fs FWHM (Qi 2020); 6.2 fs rms simulated (2020).
- **LEVITATE**: Levitated-optomechanics ground-state cooling: Delic 2020 Science n=0.43; Magrini 2021 Nature n=0.56; Tebbenjohanns 2021 n=0.65; Corbitt 2007 1 g optical-spring mirror, Q 1.6e6, 6.9 mK; Slezak 2018 diamagnetic 3.1e-15 kg, 0.6-1.2 mK.
- **SEISMIC**: aLIGO seismic: test-mass requirement 1e-19 m/rtHz at 10 Hz; SEI platform 2e-13 m/rtHz, quad suspension filters the rest. Optical tables: active isolation ~99% at 10 Hz (floor-spectrum dependent).
- **OVERLAP**: Hogan holographic-noise model: two co-located interferometers share the signal only where their causal diamonds overlap; cross-correlation falls as separation grows and vanishes beyond ~arm length L; orthogonal arms give zero (Hogan 2012 PRD 85 064007; Holometer proposal 2009; Chou 2017 bent-arm).
- **PICO**: PICO-60 bubble chamber: acoustic discrimination of alphas >99.4%; single-bubble selection 98.7%; data-quality cuts 99.9% (Amole 2019).
- **ALPIDE**: ALPIDE CMOS pixel sensor (ALICE ITS2): >99% detection efficiency, <1e-5 fake-hit rate (Mager 2016).
- **GELLOSS**: The gel-ring LightGate (full-run-): PEG light-guiding hydrogel waveguide loss 0.23 dB/cm (450-550 nm), <1 dB/cm wet; up to 2.4 dB/cm at 1550 nm (Choi 2013). Gel loop hold 81.5 ps; switchable door needs >10 dB extinction to beat fill-leak (Tests 4, 5, 42).
- **TSATURYAN**: Soft-clamped SiN membrane: Q 2.1e8 at 777 kHz, 16 ng effective mass, room temp (Tsaturyan 2017) -> chip-tier low-loss mechanical resonator anchor.


## V4 — MAX-CEILING LOOPS (the words 4:30 PM: "")

Every knob was walked in repeated loops (one knob at a time, then two knobs together, because shot noise and the quantum limit trade off against each other) until a loop changed nothing. Each number below says what stopped it. Caps come from cited builds; unknowns stay needs_measurement. First-order sims, pointers not proof.

### What changed from V3 (corrections first)

1. **Light-power cap added.** V1-V3's best echo case fed 70 W into finesse ~2.3 million, which means ~50 MW circulating — far beyond anything built. V4 caps total circulating power at 2 kW (Holometer) for chip and tabletop tiers and 239 kW (LIGO O3, Buikema 2020) for the facility tier. All colors and fan-out beams share that one total.
2. **One convention for structure:** V4 uses hbar / momentum transfer (hbar c / 2pc at backscatter; hbar c / sqrt(s) for colliders). V3 mixed wavelength (h c / E) and hbar / q; e.g. "LHC ~0.1 am" in V3 becomes 14.5 zm here. Same physics, ~2 pi smaller number.
3. **Mirror mass and signal frequency now walked** (V3 held them fixed): heavier mirrors and a higher signal frequency lower the quantum limit; the loop balanced them against shot noise.
4. **Many-instrument cross-correlation added** for the Planck-model test: N instruments give N(N-1)/2 pairs; the optimal combination is all pairs (Cella 2006; Thrane & Romano 2013), so time to a given SNR falls ~1/pairs.

### Headline 1 — smallest SHIFT (displacement), loops run to where they stopped

| tier | build class | 1 s | 1 h | 1 yr | stopped improving because |
|---|---|---|---|---|---|
| worst | C: chip-scale, inside the mat (the Q68 chip loops) | 731 zm | 12.2 zm | 130 ym | SQL (radiation pressure / mirror mass) |
| mid | M: tabletop lab (the crystal-ring hold, <= 5 m arms, <= 1 kg) | 319 ym | 5.32 ym | 5.68e-26 m | shot noise (light power / bounces) |
| best | P: facility class (LIGO-class 40 kg mirrors, <= 239 kW circulating, <= 4 km) | 122 ym | 2.03 ym | 2.17e-26 m | SQL (radiation pressure / mirror mass) |

V3 for comparison: worst 73 am (1 s), mid 1.22 zm (1 h), best 1.3e-25 m (1 yr). V4 best at 1 yr is 2.17e-26 m (6.0x smaller than V3, from 40 kg mirrors + signal frequency walk, even after the power cap). Against an attometer: 4.6e+07x smaller. Against the Planck length: still 1.3e+09x bigger.

Settings where each tier stopped:
- worst: hold 351 ns, arm 1 mm, circulating 0.1 W total (all colors / beams share it), 1 color(s), 0 dB squeeze, eta 0.90, mirror 1e-09 kg, signal at 100000 Hz
- mid: hold 351 ns, arm 1 mm, circulating 2000 W total (all colors / beams share it), 1 color(s), 15 dB squeeze, eta 0.99, mirror 1 kg, signal at 10000 Hz
- best: hold 247 us, arm 100 mm, circulating 239000 W total (all colors / beams share it), 1 color(s), 15 dB squeeze, eta 0.90, mirror 40 kg, signal at 3000 Hz

Loop record:
- worst: loop 1: m 1e-12 -> 1e-09, f 1000.0 -> 30000.0, Tav 1 -> 31560000.0; loop 2: Pc 0.001 -> 0.01, f 30000.0 -> 100000.0; loop 3: Pc 0.01 -> 0.1; loop 4: none: stopped improving
- mid: loop 1: m 1e-09 -> 1e-06, Tav 1 -> 31560000.0; loop 2: tau 3.51e-07 -> 0.0002, m 1e-06 -> 0.001, f 1000.0 -> 300; loop 3: m 0.001 -> 0.1, f 300 -> 100; loop 4: tau 0.0002 -> 0.000247, Pc 0.001 -> 1, m 0.1 -> 1, f 100 -> 300; loop 5: joint Pc 1 -> 2000 and f 300 -> 3000.0; loop 6: joint sq 0 -> 15 and f 3000.0 -> 10000.0; loop 7: tau 0.000247 -> 3.51e-07, eta 0.9 -> 0.99; loop 8: none: stopped improving
- best: loop 1: Pc 1 -> 2000, Tav 1 -> 31560000.0; loop 2: joint Pc 2000 -> 239000.0 and m 1 -> 40; loop 3: joint sq 0 -> 15 and f 1000.0 -> 3000.0; loop 4: none: stopped improving

Why each knob stopped (best tier):
- tau: no further gain at this tier
- L: no further gain at this tier
- Pc: stopped at cited cap (Holometer 2 kW; LIGO O3 239 kW circulating)
- ncol: no gain: colors share the fixed total circulating power (same shot noise); and the floor is the SQL
- sq: at 15 dB record; beating the SQL needs back-action evasion / frequency-dependent squeezing (needs_measurement)
- eta: no further gain at this tier
- m: stopped at mass cap (the chip / tabletop masses (sweep); LIGO 40 kg)
- f: signal frequency balanced where shot noise (cavity band) meets the SQL
- Tav: capped at 1 year; real limit is drift / systematics (needs_measurement), Test 5

**Real-hardware check:** the model floor in the best tier (1.22e-22 m/rtHz) is ~131x below the aLIGO design noise (1.6e-20 m/rtHz), where mirror-coating thermal noise and other technical noise dominate. Using LIGO's real noise level as the floor instead, one year gives 2.85 ym. So the next real stopping point past the quantum limit is **thermal noise (needs_measurement for any build of the)**, then drift / systematics over long averaging (Test 5). In the mid tier, 2 kW circulating in a 1 mm cavity is an intensity / mirror-damage question (needs_measurement).

### Headline 2 — smallest STRUCTURE (imaging / resolution)

| tier | configuration | probe | smallest structure | stopped improving because |
|---|---|---|---|---|
| worst | C: self-contained in the mat (power in only), eV-class electrons from mat supply, shot straight back, cone apex one atom | 1 eV (sweep: on-chip supply class) | 97.6 pm | probe energy available inside the mat (eV-class) and the one-atom cone apex (~100 pm) |
| mid | M: lab laser-plasma accelerator (7.8 GeV in 20 cm, BELLA), cone bridge delivery, backscatter, fan-out + retrace in the mat | 7.8 GeV electrons | 12.6 am | highest lab-scale accelerator energy reached (7.8 GeV, BELLA 2019) |
| best | P: facility collider (LHC 13.6 TeV centre of mass), the mat as trigger + reconstruction | 13.6 TeV | 14.5 zm | highest built collider energy (LHC 13.6 TeV) |

- Lab microscope reference: electron ptychography < 20 pm (limit: thermal atom vibration, Chen 2021). 300 keV TEM backscatter scale 157 fm, but real images stop at ~20-50 pm (aberrations / atom vibration).
- Planck: Planck length needs ~1.2e19 GeV (hbar c / l_P); stopped by the black-hole limit (probe energy collapses the region it looks at).
- fan-out, retrace angles, microscope placement, hybrid channels and the mat brain do not change this number (they add coverage, SNR and reconstruction, not resolution).

### Headline 3 — Planck-model test time (holographic-noise model, already excluded by the Holometer; used as the yardstick)

| tier | configuration | best knobs | time to model level | time to 1% of model | stopped improving because |
|---|---|---|---|---|---|
| worst | C: the shrunken 0.1 m enclosing stack | 2000 W, 15 dB, 100 instruments (4950 pairs) | 1.82 d | 49.9 yr | signal grows with arm length squared (R=0.1 m); shot noise per instrument at 2000 W circulating, 15 dB; more instruments (pairs) only divide the time |
| mid | M: GQuEST-size 5 m arms, enclosing stack | 2000 W, 15 dB, 26 instruments (325 pairs) | 19.2 s | 2.22 d | signal grows with arm length squared (R=5 m); shot noise per instrument at 2000 W circulating, 15 dB; more instruments (pairs) only divide the time |
| best | P: Holometer-size 39 m arms, LIGO-class power | 239000 W, 15 dB, 26 instruments (325 pairs) | 2.82 us | 28.2 ms | signal grows with arm length squared (R=39.06 m); shot noise per instrument at 239000 W circulating, 15 dB; more instruments (pairs) only divide the time |

Calibration: the same formula gives 3.63 h for the real Holometer (2 x 39 m, 2 kW, no squeezing); it ran 145 h for a 5.1-sigma exclusion. Caveats: below about a second the time is set by setup and systematics, not by noise; whether N instruments packed around one focus all see the same correlated signal is model-dependent (needs_measurement); squeezing at MHz bands at 15 dB is a cited record level, not a demonstrated Planck-test level.

### Headline 4 — catch fraction / SNR (tongue-in-mat hybrid recorder)

| tier | channels kept by the loop | catch | mat alone | tongue alone | fused SNR | fan-out averaging |
|---|---|---|---|---|---|---|
| worst | mat_pixel + eye + ear + scope | 0.6355 | 0.50 | 0.00 | 1.06x | 7 beams 2.6x, 91 beams 9.5x, 262144 beams 512.0x |
| mid | mat_pixel + eye + ear + scope + tongue + bio | 0.9690 | 0.90 | 0.05 | 1.16x | 7 beams 2.6x, 91 beams 9.5x, 262144 beams 512.0x |
| best | mat_pixel + eye + ear + scope + tongue + bio | 0.9996 | 0.99 | 0.20 | 1.48x | 7 beams 2.6x, 91 beams 9.5x, 262144 beams 512.0x |

Stopped improving because: per-channel efficiencies (sweep values except the ALPIDE >99% pixel anchor; needs_measurement); fused SNR bounded by sqrt(channels) for independent noise; fan-out sqrt(N) bounded by beam repulsion / heating / detector count (needs_measurement). Channels whose added catch was < 0.0001 were dropped by the loop (nose in all tiers at these sweep values). Channel efficiencies other than the pixel anchor (ALPIDE > 99%) are sweeps, not measurements.

### Ranked winners (the pieces vs PUBLIC)

| rank | configuration | headline | V4 result | what stops it | pieces |
|---|---|---|---|---|---|
| 1 | ECHO PULL-UP SHIFT SENSOR | smallest shift | mid 5.68e-26 m, best 2.17e-26 m | SQL (radiation pressure / mirror mass) | the echo chamber / light-knot crystal-ring hold, prism multi-color, enclosing stack, pull-up, the mat as trigger + reconstruction, Syldrun lock + squeezed light, supermirrors, heavy test mass (PUBLIC) |
| 2 | CONE-BRIDGE FIRED-PROBE IMAGER | smallest structure | mid 12.6 am (lab 7.8 GeV), best 14.5 zm (LHC) | probe energy | the cone bridge, shoot-back offset tracer, fan-out (sensing only), retrace-and-plot, mat reconstruction + accelerators, multi-beam optics, ptychography (PUBLIC) |
| 3 | ENCLOSING CROSS-CORRELATED PLANCK-NOISE STACK | Planck-model test time | mid 19.2 s, best 2.82 us to reach the (already excluded) model level | arm length (signal ~R^2) and shot noise | the enclosing stack of cavities around the focus, mat as correlator brain + Holometer / GQuEST method, squeezing (PUBLIC) |
| 4 | TONGUE-IN-MAT HYBRID RECORDER | catch fraction / SNR | best catch 0.9996 vs mat alone 0.99; SNR 1.48x | per-channel efficiencies (needs_measurement) | the tongue in the mat, eye / nose / ear, cells / photosynthesis, microscope recorder, record-everything + CMOS pixels, particle flow, acoustic read-out (PUBLIC) |

The "winner" in the words 4:30 PM is strongest as W1 + W3 together: the same echo-chamber stack, the mat as the brain, used both as a displacement meter (W1) and, cross-correlated across the enclosing stack, as a Planck-noise test (W3). W2 is the only route to small STRUCTURE and is energy-limited. W4 adds catch and recording, not resolution.

### Full two-way combine (V4)

- 18 test pieces x 1122 items (all the items, filed or not) = 20196 rows, both directions (item -> piece, piece -> item): {'LOW': 3972, 'PAIRED': 7566, 'N/A': 8334, 'POINTER': 324}. File: COMBINE-TWO-WAY--V4.csv. Gains on PAIRED rows stay needs_measurement unless a test computes them.
- Pieces x pieces, both orders (18 x 17 = 306): {'chains': 147, 'different headline; no direct effect, kept': 109, 'same headline (shift)': 10, 'same headline (catch)': 36, 'same headline (structure)': 4}. File: COMBINE-PIECES--V4.csv.
- HSYLCTL1 (Syldrun, control only) standing knob in every tier. Learning passes (20 each):
- worst: drift 1.0 linewidth: in-lock 0.385 after 20 passes (gain 0.839)
- mid: 0.3: in-lock 0.897 after 20 passes (gain 1.000)
- best: 0.1: in-lock 1.000 after 20 passes (gain 1.000)

### V4 test loop (pass 1)

- all 18 tests present with worst/mid/best: PASS
- every tier loop ended with "stopped improving": PASS
- no shift result below its SQL: PASS
- circulating power within cited caps (<= 239 kW): PASS
- structure scales ordered worst > mid > best: PASS
- Holometer calibration check within 2x of 145 h / (5.1 sigma)^2 scaling: PASS
- catch fractions <= 1 and >= mat alone: PASS
- two-way combine size = 18 x items: PASS
- pieces x pieces two-way = 18 x 17: PASS
- Syldrun curves non-decreasing: PASS
- all sources exist: PASS

### Possibly new after the V4 generic-term scan (short scan, not a full search)

- **Enclosing stack of N cavities around one focus, cross-correlated across all N(N-1)/2 pairs, with the mat as the correlator:** the scan found pairs of co-located interferometers (Holometer; QUEST 2025, 1.83 m arms) and the theory of combining n detectors (Cella 2006; Thrane & Romano 2013), plus cavity arrays for stability (no Planck test). No single reference found with an enclosing many-cavity stack around one focus for this purpose.
- **Cone bridge + fan-out emitter array + in-mat reconstruction in one unit:** tapered-tip emitter arrays (US 5,363,021, < 20 nm tips, up to 250,000 emitters), multibeam SEMs and multi-GPU tomography reconstruction exist separately; the scan found none combining them with a power-in-only computing mat that also triggers and records.
- **Echo pull-up + hybrid senses + microscope recorder inside the self-contained mat** (carried from V1-V3; nothing new found against it in this scan).

## V3 headline (kept for comparison; the V4 section above supersedes these numbers)

- **Smallest SHIFT the best stack can measure** (a steady mirror / target movement, averaged): worst 73 am in 1 s (the Q68 gel/chip loops, 1 mW, 1 ng); mid 1.2 zm (= 0.0012 am) in 1 hour (supermirror-class echo, 1 g, 3 colors, 3.2 dB squeezing); best 1.3e-25 m (about 1/8 millionth of an attometer) after a year (the crystal-ring hold 247 us, 7 colors, 15 dB squeezing, 10 kg test mass). The best case is set by the quantum limit (radiation pressure / SQL), before drift and systematics, which are needs_measurement for any build (Test 5). Published anchors: aLIGO design 1.6e-20 m/rtHz; Holometer 2.1e-20 m/rtHz cross-correlated.
- **Compared with an attometer:** shifts far below 1 am are measurable (LIGO-class physics, PUBLIC). **Compared with the Planck length (1.6e-35 m):** the best shift is still ~1e10 times bigger.
- **Smallest STRUCTURE the stack can see** is set by probe energy, not by software, sensors or averaging: in-mat ~1 eV electrons see ~nm-scale; 20 GeV electrons (SLAC-class) ~5 am at backscatter; LHC ~0.1 am. Seeing the Planck length needs ~1e19 GeV-class energy and hits the black-hole limit.
- **Planck-scale models:** a tabletop stack can test SPECIFIC noise models (Holometer / QUEST / GQuEST route). At 5 m arms with 15 dB squeezing the formula gives ~1.7 h to reach the holographic-noise level (already excluded); a 0.1 m shrunken stack would need ~25 years. Dispersion tests are ~14 orders short of GRB 090510 (E_QG,1 > 1.2 to 7.6 Planck energies).

## Which of the pieces helped most

1. Echo chamber / light-knot hold (Q68): the bounce count is the pull-up stage : ~1.5 million bounces turn a 1 am move into ~1.5 pm of light path.
2. The computing mat as in-mat trigger + data-acquisition + reconstruction brain (-): matches what GPU / FPGA triggers do (LHCb Allen 40 Tbit/s, CMS L1 ~3.8 us).
3. Offset-angle tracer rounds + shooting back (-): this is the SLAC method; backscatter gives the most resolution per energy.
4. Prism color split / more lights : more total power (shot noise), not a lower quantum floor.
5. Hybrid eye / tongue / nose / ear, cells, microscope (-): more catch, SNR, timing, background rejection and recording; no resolution gain.
6. Retrace-and-plot : real imaging method (AFM / STM / CT); sharpness set by the tip / probe.
7. Staged-taper cone bridge : a real delivery + return-signal path (tapered fibre ~12 nm, plasmonic cone + TERS ~0.5 nm, single-atom tip ~100 pm); below one atom it hands off to a fired particle whose energy sets resolution.
8. Fan-out / multi-beam spread at the cone tip : wider coverage per shot and sqrt(N) averaging; no per-beam resolution gain; a fixed total current split N ways gives each beam 1/N.

## Displacement vs imaging (separate numbers)

| case | smallest SHIFT (displacement, averaged) | smallest STRUCTURE (imaging / resolution) |
|---|---|---|
| worst | ~73 am in 1 s (the Q68 gel/chip loops) | ~12 nm (tapered-fibre cone, Betzig 1992); ~1 nm (in-mat 1 eV electrons) |
| mid | ~1.2 zm in 1 h (supermirror echo, 3.2 dB) | ~0.5 nm (plasmonic cone TERS, Zhang 2013); ~20-50 pm (ptychography / AC-TEM) |
| best | ~1.3e-25 m in 1 yr (crystal-ring hold, 15 dB, 10 kg; quantum-limited) | ~5 am (20 GeV handed-off electrons at backscatter); ~0.1 am (LHC energy) |

Attometer: shifts beat it by ~7.7 million times at best; imaging reaches it only with ~0.2-1.2 TeV probes. Planck length (1.6e-35 m): best shift still ~1e10 x larger; best imaging (~1e-19 m) ~1e16 x larger.

## Verification of every live add (present in this V5)

| add (the time) | where in the results |
|---|---|
| power-in fluid-PC mat, self-contained trigger + detector + reconstruction (4:10 PM) | Tests 9, 10 |
| ALL the items filed or not + hybrid eye / tongue / nose / ear layer (4:15 PM) | ALL-ITEMS-APPLICABILITY--V5.csv; Test 11 |
| single-cell organisms + photosynthesis (4:15 PM) | Test 12 |
| tongue sensor in the mat + cells / photosynthesis + best probe, named config (4:17 PM) | Test 13 (TONGUE-IN-MAT HYBRID) |
| micro single-cell microscope recorder + record every channel (4:18 PM) | Test 14 |
| pull-up stage: LIGO / weak values / optomechanics / echo loops (4:19 PM) | Test 15 (optomechanics source added in V2) |
| retrace-and-plot multi-angle imaging (4:21 PM) | Test 16 |
| staged-taper cone bridge probe (4:24 PM) | Test 17 (V2) |
| fan-out / multi-beam spread, sensing only (4:26 PM) | Test 18 (V3) |
| max ceiling loops on Tests 1-18 (4:30 PM) | V4 section at the top of this file |

## What does not work, and why

- An attometer-sized capsule: nothing built is that small (atom ~2e5 am); the "dots" must be particles.
- Dots flipping their own charge: charge is conserved; charge exchange or pair creation does the same job (PUBLIC).
- Software calculating below the probe wave: the detail is not in the data.
- Shrinking the stack for Planck-noise tests: the predicted signal shrinks with size.
- A cue-ball third hit lowering the limit: rare (~0.3 /s at LHC peak) and the limit is set by total energy.
- The tongue sensor alone: ~0 single-event catch; useful only inside the mat as a channel.
- Fan-out for sharper pictures: each sub-beam's resolution is set by its own energy; splitting a fixed total current gives each beam 1/N and no throughput gain at equal dose.
- A solid cone sharpened to an attometer: a taper ends at one atom (~100 pm); nothing smaller exists to build it from, so it hands off to a fired particle.

## Improvement loop (started where the words start, walked up)

| iter | before | after | changes |
|---|---|---|---|
| 1 | 73.1 am | 73.1 am | tau 3.51e-07 -> 0.000247 (Q68 Si3N4 chip hold 351 ns -> crystal-ring 247 us (the Q68)) |
| 2 | 73.1 am | 73.1 am | L 0.001 -> 0.1 (arm / cavity length walked to 0.1 m (shrunken stack)) |
| 3 | 73.1 am | 73.1 am | ncol 1 -> 7 (prism color split -> 7 colors (the more lights)) |
| 4 | 73.1 am | 73.1 am | P 0.001 -> 10 (power walked to 10 W (tabletop laser class; sweep)) |
| 5 | 73.1 am | 73.1 am | sq 0 -> 15 (squeezing walked to 15 dB (Vahlbruch record)) |
| 6 | 73.1 am | 2.31 zm | m 1e-09 -> 1 (test mass walked to 1 kg) |
| 7 | 2.31 zm | 4.11e-25 m | T 1 -> 3.156e+07 (averaging walked to 1 year (Holometer-class duration)) |
| 8 | 4.11e-25 m | 4.11e-25 m | walls ON (per-color gel / solid walls from Q68 sizing (0 shared colors)) |
| 9 | 4.11e-25 m | 4.11e-25 m | mat_brain ON (the computing mat as in-mat trigger + DAQ + reconstruction) |
| 10 | 4.11e-25 m | 4.11e-25 m | Ncav -> 26 (enclosing stack of 26 cavities around the focus (Holometer-style cross-correlation groups)) |
| 11 | 4.11e-25 m | 1.3e-25 m | m walked to 10.0 |
| 12 | 1.3e-25 m | 1.3e-25 m | none (converged) |

Walls, the mat brain and the enclosing stack are ON in the best configuration but are not given a made-up gain factor: their benefits (crosstalk, veto, calibration, cross-correlation of noise-like signals) are needs_measurement. For a fixed total crystal mass the enclosing stack gives the same quantum floor as one big cavity (Test 2).

## Versions

| version | tier | measured shift / scale | notes |
|---|---|---|---|
| V0 start: Q68 gel loops, 1 color, no squeeze, 1 mm, 1 s | C | 73.1 am | the gel light-as-light hold |
| V1 improved: crystal-ring hold + prism multi-color + 15 dB squeeze + enclosing N cavities + the mat brain | P | 1.3e-25 m | SQL-limited ASD 731 ym/rtHz; year average before systematics 1.3e-25 m; with mid systematics floor 100 ym |
| V2 Holometer-class (39 m, 2 kW, no squeeze, cross-corr) | lab | 2.1e-20 m/rtHz (published); year-averaged needs_measurement | PUBLIC; already excluded the holographic-noise model at 4.6 sigma |
| V3 GQuEST / QUEST tabletop (~5 m photon-counting) | lab | needs_measurement (design stage) | PUBLIC; geontropic / Planck-noise models |
| V4 particle-probe branch (electrons + mat brain + tracker) | M/P | structure scale = hbar/q (1 eV -> ~nm; 20 GeV -> ~5 am; LHC -> ~0.1 am); vertex location ~5 um (pixel) to ~3 mm (TPC) | the mat does trigger + reconstruction; energy from acceleration |
| V5 charge-flip capsule + cue-ball third hit | lab | same as V4 (resolution = energy); three-body rate ~0.3 /s at LHC peak | charge flip = charge exchange / pair creation (PUBLIC); capsule is particles, not a built am object |

## Syldrun learning passes (HSYLCTL1, control only)

- worst: drift 1.0 linewidth: final in-lock 0.387 after 12 passes (gain 1.000)
- mid: 0.3 linewidth: final in-lock 0.901 after 12 passes (gain 1.000)
- best: 0.1 linewidth: final in-lock 1.000 after 12 passes (gain 1.000)

## Test loop

- every queue test 1-18 has a dedicated sim/test: PASS
- every test has worst/mid/best: PASS
- every per-test check passes: PASS
- improved V1 dx is finite and > 0: PASS
- V1 ASD is at least the SQL (no free beat of SQL): PASS
- every Q69 the knob maps to >=1 test: PASS
- every source cited exists: PASS
- every master row mapped (ALL rule): PASS
- Syldrun learning curve non-decreasing: PASS
- the mat is NOT labeled as superfluid helium: PASS
- improvement loop converged (last changes none): PASS

## Final verbatim pass

Done after the last test loop, through; Q69 window 31 messages checked (INCLUSION-MATRIX--V5.md). Combine: 428 master rows x 29 knobs, hub-fair scorer, top-10 concentration 0.151.

## Test 1 — Echo chamber (high-finesse cavity / light-knot ring) + prism color split + more lights

The words: echo chamber / afterimage; 

| case | result |
|---|---|
| worst | ASD 73.1 am/rtHz (shot 5.79 zm, SQL 73.1 am); F 3.3e+05, ~1.1e+05 bounces, band 2.27e+05 Hz; after 1 s: 73.1 am |
| mid | ASD 73.1 zm/rtHz (shot 33.8 ym, SQL 73.1 zm); F 1.9e+06, ~6e+05 bounces, band 398 Hz; after 1 h: 1.22 zm |
| best | ASD 2.31 zm/rtHz (shot 1.72 ym, SQL 2.31 zm); F 2.3e+06, ~7.4e+05 bounces, band 322 Hz; after 1 yr: 4.11e-25 m |

**Finding:** More hold = more bounces = lower shot noise, but the narrower band (fc) and radiation pressure (SQL) take over; the best stack is SQL-limited at 2.31 zm/rtHz (1 kg, 1 kHz) vs aLIGO design 16 zm/rtHz and Holometer 2.1e-18 (single) / 2.1e-20 m/rtHz (cross-correlated). Long averaging of a steady narrowband signal reaches 4.11e-25 m in a year (first-order, before Test 5 floors).

Notes: Prism color split = more total power through independent colors: same as more power for shot noise (1/sqrt(P)); it does not lower the SQL. Mid uses Rempe-class F 1.9e6 at 0.1 m (tau ~200 us, close to the Q68 crystal-ring 247 us).

Sources: Q68, REMPE1992, SQL, TSE2019, VAHL2016, LIGO, HOLO2016. Check: PASS.

## Test 2 — Enclosing geometry: shrunken all-in-one crystal cavities around the focus vs reverse; superfluid vs solid crystal

The words: 

| case | result |
|---|---|
| worst | N=1 big cavity, 1 kg: SQL 2.31 zm/rtHz |
| mid | N=26 shrunken cavities sharing 1 kg (each 11.8 zm/rtHz), combined 2.31 zm/rtHz |
| best | N=100 cavities, combined 2.31 zm/rtHz; plus cross-correlation between groups (Holometer method) and cooling 300 K -> 1.5 K cuts thermal amplitude to 0.0707 x |

**Finding:** For a fixed total crystal mass, shrinking and stacking N cavities around the point gives the SAME quantum floor as one big cavity (each is sqrt(N) worse, averaging N gives sqrt(N) back). What it adds: many independent views to cross-correlate (rejects uncorrelated noise, the Holometer trick), redundancy, and 3-D coverage. Inside-vs-outside (vice versa) gives the same floor; it changes which part moves, not the limit.

Notes: PUBLIC comparison only, not the mat: a superfluid-helium mirror surface has thermal ripple ~sqrt(kT/gamma) = 240 pm per mode at 1.5 K, far worse than a solid crystal mirror, so solid crystal is the enclosure; crystalline coatings cut Brownian noise up to ~10x (Cole 2013). The computing mat (/) is scored as the trigger / read-out / reconstruction unit in Tests 9-10, not as a mirror.

Sources: SQL, HOLO2016, COLE2013, HE4SURF. Check: PASS.

## Test 3 — Electron / particle tracer probes, offset-angle streaks, software back-tracing to the source

The words: "electrons... "; 

| case | result |
|---|---|
| worst | 1 eV electron: lambda 1.23 nm; best scale probed at backscatter hbar/2p ~ 97.6 pm |
| mid | 300 keV electron: lambda 1.97 pm; ptychography (software reconstruction) reaches < 20 pm, limited by atom vibration (Chen 2021) |
| best | 20 GeV (SLAC 1968): lambda 62 am, backscatter scale 4.93 am; LHC 13.6 TeV: lambda 91.2 zm (~0.1 am) |

**Finding:** The offset-angle tracer is how SLAC found quarks: the angle of the glance gives the momentum transfer q, and the structure scale is hbar/q. Shooting straight back (backscatter) gives the largest q, so the "shooting back" is the best angle. Software back-tracing locates the vertex (where it hit) to the tracker resolution (micrometers, Test 10); it cannot put in detail finer than the probe wave. 1 am needs 1.24 TeV (hc/E) or 197 GeV (hbar c/E).

Notes: Information limit: detail below the probe wavelength is not written into the scattered data, so no reconstruction recovers it. Electron ptychography (software) is the real "calculate down" champion and stops at ~20 pm because the atoms themselves jitter.

Sources: SLAC1969, LHC, CHEN2021, CODATA. Check: PASS.

## Test 4 — Charge-flipping dot capsule as a particle-bunch probe; same / opposite charge ricochet; two-beam and three-body (cue-ball) hits

The words: "fire a dense capsule... "; 

| case | result |
|---|---|
| worst | tabletop bunch: density needs_measurement; three-body rate needs_measurement (no tabletop three-beam data found) |
| mid | LHC design L 1e34: pair collisions 7.81e+08 /s; three-body (cue-ball) hits 0.16 /s (sim: P3 = n sigma l = 2e-10) |
| best | LHC 2018 peak 2.1e34: pair 1.64e+09 /s; three-body 0.335 /s; real three-hit analog: CMS triple J/psi from triple parton scattering inside one collision |

**Finding:** No built object is attometer-sized (an atom is ~2e5 am), so the "dots" have to be particles. A particle cannot flip its own charge (charge is conserved), but a dot can release charge: H- -> p charge exchange (95% laser stripping at SNS) or pair creation (e+ e-) gives opposite charges that bend opposite ways. That is real and public. The ricochet angle again maps to momentum transfer; a third hit does not lower the resolution floor, which is set by the total collision energy.

Notes: Three-body rate uses LHC design bunch numbers and the ATLAS 78.1 mb cross section (first-order, assumes independent hits).

Sources: LHC, ATLASXS, CMS3JPSI, CHARGEX, CODATA. Check: PASS.

## Test 5 — Repeat-and-darken (pencil): averaging gain and its limits

The words: 

| case | result |
|---|---|
| worst | systematics floor 1e-2 of one shot (sweep, sim value): gain stops at ~100x after ~10000 repeats |
| mid | floor 1e-4 (sweep): gain stops at ~1e4x after ~1e+08 repeats |
| best | floor 1e-6 (sweep): ~1e6x after ~1e+12 repeats; random (noise-like) signals average only as N^1/4 by cross-correlation: Holometer 2e8 spectra -> 119x predicted, 100x measured (2.1e-18 -> 2.1e-20) |

**Finding:** The pencil is signal averaging: noise drops as 1/sqrt(N) until drift, systematics or correlated noise set a floor; after that more passes add nothing. For noise-like targets (Planck-noise models) the gain is only N^1/4.

Notes: Floors are a sweep, not measured; real floors are needs_measurement for any build.

Sources: HOLO2016. Check: PASS.

## Test 6 — Weak-value amplification and localization as the real calculate-down tools

The words: ; "amplifier capsule that amplifies"; fade capsule dots

| case | result |
|---|---|
| worst | localization: 250 nm spot, 100 photons -> 25 nm center precision |
| mid | 1e4 photons -> 2.5 nm; MINFLUX ~1 nm measured; weak values ~1 Angstrom (Hosten-Kwiat 2008) |
| best | weak-value beam deflection: 20 fm travel / 560 frad measured (Dixon 2009); 1e6 photons -> 250 pm localization |

**Finding:** These LOCATE a known thing (a center, a tilt) far below the wavelength; they do not RESOLVE unknown structure below it. The on/off "fade capsule dots" match the 2014 Nobel super-resolution trick (switching emitters on and off so each is located alone), which is public.

Notes: Weak values trade most photons for a bigger shift; they do not beat the shot-noise limit per photon used.

Sources: HK2008, DIXON2009, MINFLUX. Check: PASS.

## Test 7 — Eye tech (#285) and tongue tech  as read-out / sensing channels

The words: "."; #285 eye-like sensing; tongue 

| case | result |
|---|---|
| worst | eye tech tapetum double pass, single-pass absorption 0.5 -> 0.75: shot-noise gain 1.22x; tongue: environment / contamination watch, no displacement gain |
| mid | absorption 0.7 -> 0.91: gain 1.14x; mantis-shrimp polarization channel feeds the weak-value post-selection (Test 6); compound array = many pixels for localization |
| best | absorption 0.9 -> 0.99: gain 1.05x; tongue-type chemical sensing flags mirror contamination / outgassing that raise the Test 5 floor (rate needs_measurement) |

**Finding:** Eye tech helps as better light collection, polarization and many-pixel read-out (small, real gains). Tongue tech helps as a watchdog for the conditions that create systematics. Neither adds resolution below the probe wavelength. A human eye is not a useful detector here (single photons seen only 51.6% of the time).

Notes: Read-out efficiency enters as 1/sqrt(eta).

Sources: TINSLEY2016, MINFLUX. Check: PASS.

## Test 8 — Planck-scale reach: energy vs black-hole limit; dispersion; holographic noise; tabletop test

The words: - Planck questions and the full stack

| case | result |
|---|---|
| worst | probe route: lambda = Planck length needs 7.7e+28 eV (7.7e+19 GeV), 5.6e+15 x the LHC; at that energy the probe region collapses (black-hole limit). Dispersion in the best echo (247 us hold): delay 2e-32 s for 1 eV color spread vs attosecond clocks (1e-18 s): short by ~5e+13 |
| mid | holographic-noise model, shrunken 0.1 m stack, 2 kW, 15 dB squeezing: signal 17.4 ym/rtHz, time to SNR 1: 24.7 yr (model already excluded by Holometer) |
| best | 5 m (GQuEST-size) 2 kW 15 dB: 1.73 h; calibration check: our formula gives 3.63 h for the Holometer (39 m, no squeezing) vs 145 h used for a 5.1 sigma exclusion (consistent) |

**Finding:** Seeing the Planck length with a probe needs ~1e19 GeV-class energy, about a million billion times the LHC, and the black-hole limit blocks it. Dispersion: GRB 090510 already rules out linear effects up to 1.2-7.6 x the Planck energy; a tabletop echo chamber is ~14 orders short. The one real tabletop route is noise-correlation (Holometer / QUEST / GQuEST): it can test SPECIFIC Planck-noise models. Shrinking the stack HURTS here because the predicted signal grows with arm length.

Notes: Holographic-noise PSD = lP R^2/(sqrt(pi) c) (Holometer eq. 1); band taken as 18% of the free spectral range, as in the Holometer analysis (700 kHz of 3.8 MHz).

Sources: CODATA, LHC, FERMI2009, VAS2013, HOLO2016, GQUEST. Check: PASS.

## Test 9 — The superfluid computing mat (HBM GPU + rack parts + rack + fluid/mat as one unit, power in only) as the in-mat trigger, data-acquisition and reconstruction brain

The words: "?"; "... both the trigger and measure... super fluid pc with syldrun"; "all it needs is power... "; / (fluid is the rack, super and tiny sizes)

| case | result |
|---|---|
| worst | hardware-trigger class (FPGA L1: 40 MHz in, ~3.8 us decision, CMS); probe it can release on its own supply: ~1 V class -> 1 eV electron, lambda 1.23 nm (atom scale, not attometer) |
| mid | GPU-trigger class (LHCb Allen: 40 Tbit/s, 30 MHz, tracks + vertices + displaced vertices on ~500 GPUs) done inside the mat: real-time vertex back-tracing, averaging (Test 5) and localization fits (Test 6); Syldrun (HSYLCTL1) as calibration / timing control only |
| best | in-mat accelerator to reach 1 am (1.24 TeV): ~1.46 km of chip-class gradient (850 MeV/m) or ~31.8 m of plasma gradient (39 GeV/m, BELLA); the mat can time and count it, the energy comes from acceleration length x gradient, not trigger size |

**Finding:** Yes, the mat can be the trigger, the measure and the brain in one unit; that is a strong fit (trigger timing, data flow and reconstruction are exactly what GPU/FPGA triggers do). Triggering "small" is possible in timing and in count (single releases), but the size it can SEE is set by the released particle's energy/wavelength: power-supply-class voltages give ~nm waves. Software in the mat cannot add detail that is not in the data.

Notes: The mat definition is kept as in the words (/  /  /). Its internals ("I forget how I did that part") and throughput are needs_measurement; no TB/s or utilization number is assigned (HSYLCTL1 rule). PUBLIC comparison parts, NOT the mat: superfluid-helium electron bubbles (~1.9 nm, ~1 eV barrier), He-4 vortex core ~0.1 nm, HeRALD 145 eV threshold.

Sources: CMSL1, ALLEN, DLA, BELLA, CODATA. Check: PASS.

## Test 10 — The mat as active target AND tracker (measuring happens inside it)

The words:; 

| case | result |
|---|---|
| worst | liquid TPC class: 3 mm pitch, 600 um drift, noise ~300-400 electrons (PUBLIC comparison) |
| mid | bubble chamber class: ~40 um (PUBLIC comparison); the mat's own fluid sensing: needs_measurement |
| best | if the mat's transistor layer is built as monolithic pixels: ~5 um position, >99% efficiency (ALPIDE precedent); HeRALD-type quantum-evaporation readout: 145 eV threshold (PUBLIC comparison) |

**Finding:** Honest split: the tracker locates WHERE things happen to micrometers; the structure scale SEEN is hbar/q, set by the probe momentum. With in-mat 1 eV electrons that is ~97.6 pm (atomic). A target that is also its own tracker is real and public (bubble chambers, LAr TPCs, HeRALD); the self-powered computing mat that is target + tracker + trigger + reconstruction in one unit is the combination.

Notes: Related filed row #154 (per-component housings in a shared conductive fluid, 64/205,090) is pointed to only; filed packets untouched; no coverage claim.

Sources: UBOONE, LEBC, ALPIDE, HERALD. Check: PASS.

## Test 11 — HYBRID SENSOR layer: the eye + tongue + nose + ear (+ touch / other sense tech) fused with the fluid-PC mat, as backup where the mat alone is not enough

The words: ; #285 eye; / #346 tongue; nose; #387 ears; #388 mouths; #389 all anatomy

| case | result |
|---|---|
| worst | mat alone SNR 1; four extra channels each at 0.1 of the mat (sweep): fused SNR 1.02x |
| mid | each extra channel 0.3 of the mat (sweep): fused SNR 1.17x; timing / veto from ear-type acoustic channel (PICO precedent) and nose / tongue contamination watch |
| best | each extra channel equal to the mat (sweep): fused SNR 2.24x (= sqrt(5)); particle-flow-style fusion (CMS) for reconstruction |

**Finding:** Independent channels add in quadrature: at most sqrt(number of equal channels), less if they share noise. Real precedents: CMS particle flow fuses all sub-detectors; PICO bubble chambers use acoustic "ears" to reject background; LAr TPCs and HeRALD fuse charge, light and heat. So the hybrid layer helps signal-to-noise, timing, background rejection and reconstruction, a real backup when the mat alone is short. It cannot beat the probe wavelength / energy limit (Test 3): every channel reads the same scattered data.

Notes: Channel SNR ratios are a sweep, not measured; real per-channel numbers for the eye / tongue / nose / ear tech are needs_measurement.

Sources: CMSPF, PICO2017, MULTICH, TINSLEY2016. Check: PASS.

## Test 12 — Single-cell organisms and photosynthesis machinery as living sensors / signal amplifiers in the stack (lab-tier biosafety only)

The words: 

| case | result |
|---|---|
| worst | whole-cell biosensors: analyte -> light reporter, minutes-to-hours response (WCB precedent); slow, chemical, nm/molecular scale; useful only as environment watch |
| mid | photosynthetic light harvesting: near-unity primary quantum yield (Blankenship) as a light collector; FMO coherence ~660 fs at 77 K (Engel 2007) but ~60 fs at physiological conditions in re-analysis (Duan 2017), debated; rod cells answer single photons (Baylor 1979) |
| best | NV-diamond sensors inside living cells: ~1.8 mK, sub-micrometre (Kucsko 2013); magnetotactic bacteria magnetosomes 35-120 nm; cryptochrome radical-pair magnetic sensing (Xu 2021): magnetic / thermal side channels |

**Finding:** Living sensors can help capture light efficiently, add magnetic / thermal / chemical side channels, and amplify single events (one photon -> a cell response). They work at the nanometre / molecular scale and at slow or noisy biological rates, so they cannot set attometer resolution; probe energy still does. Best fit: photosynthetic-style light harvesting as a collector idea and NV-in-cell style sensing as a side channel for systematics (Test 5 floor).

Notes: Lab-tier biosafety only. No organism engineering steps here. Gains inside the stack are needs_measurement.

Sources: WCB, PSYIELD, ENGEL2007, BAYLOR1979, KUCSKO2013, MAGNETO, CRY4. Check: PASS.

## Test 13 — Named config TONGUE-IN-MAT HYBRID: the all-in-one tongue sensor built INTO the fluid-PC mat + eye / nose / ear hybrid + single-cell / photosynthesis layer, paired with the best probe of this run

The words: ; / tongue; hybrid; single cell + photosynthesis

| case | result |
|---|---|
| worst | catch: mat alone 0.5, tongue alone 0, TONGUE-IN-MAT HYBRID 0.595; fused SNR 1.04x the mat alone (sweep values) |
| mid | catch: mat alone 0.9, tongue alone 0.05, TONGUE-IN-MAT HYBRID 0.9558; fused SNR 1.11x the mat alone (sweep values) |
| best | catch: mat alone 0.99, tongue alone 0.2, TONGUE-IN-MAT HYBRID 0.999; fused SNR 1.35x the mat alone (sweep values); paired probe: optical echo V1 (shift floor 1.3e-25 m, 10 kg, 1 yr, SQL-limited) or particle branch (structure scale hbar/q) |

**Finding:** the owner is right that the tongue alone would not work for this: chemical sensing is slow and integrates, so it catches ~0 single events on its own. Built into the mat, it becomes one more channel: the hybrid catches more events than the mat alone (independent channels, 1 - product of misses), adds a little SNR, gives the earliest timing from the fastest channel (pixel / ear-type acoustic), and feeds particle-flow-style reconstruction in the mat. Its unique job is the systematics watch (contamination, chemistry, temperature) that sets the Test 5 floor. Resolution stays probe-limited: none of these channels sees below the probe wavelength.

Notes: Per-channel catch fractions are a sweep, not measured, except the pixel anchor (ALPIDE >99%). Real numbers for the tongue / eye / nose / ear tech inside the mat are needs_measurement.

Sources: ALPIDE, CMSPF, PICO2017, MULTICH, WCB, PSYIELD. Check: PASS.

## Test 14 — Micro / single-cell-scale microscope at the focus point as a close-up recorder; record every channel (recording in any way wins)

The words: 

| case | result |
|---|---|
| worst | MINFLUX / STED / PALM (light): ~1 nm, 1e+09 x an attometer; information captured, mat channel only: 1000 bit/s; all channels: 1002.75 bit/s (sweep) |
| mid | aberration-corrected TEM: ~50 pm, 5e+07 x an attometer; information all channels 3.46149e+06 bit/s vs mat only 3.45943e+06 (sweep) |
| best | electron ptychography: < 20 pm, 2e+07 x an attometer; atom probe tomography rebuilds atom by atom (sub-nm); lensless on-chip and ~1.9 g miniscopes fit inside the stack; all channels 6.66209e+08 bit/s vs mat only 6.65821e+08 (sweep) |

**Finding:** A tiny microscope at the focus does bridge the DISTANCE: it records up close, time-stamps and localizes what happens there, and that is a real gain. It does not bridge the SCALE: the best microscopes see ~20-50 pm, about 2e7-5e7 times bigger than an attometer, so the probe energy still sets resolution. "Recording in any way wins" is adopted as a run rule: every channel (echo, pixel tracker, eye, ear, nose, tongue, cells, microscope, mat logs) is logged with timestamps, and total captured information grows with every added channel (sum of B log2(1+SNR)).

Notes: Channel bandwidth / SNR values are a sweep, not measured; real numbers needs_measurement. Capacity counts information captured, not resolution.

Sources: MINFLUX, STED, ERNI2009, CHEN2021, APT, LENSLESS, MINISCOPE. Check: PASS.

## Test 15 — Pull-up stage: map attometer shifts up to picometer-scale readable signals (echo cavity bounces + weak values + optical lever), chained to the microscope / recorder, mat and hybrid senses

The words: "?"

| case | result |
|---|---|
| worst | F 3.3e+05 (Q68 chip-class echo) x weak-value gain 1 -> 1 am mirror move read as 210 fm of signal path (pull-up 2.1e+05 x) |
| mid | F 1.9e+06 (Rempe-class supermirror) x weak-value gain 100 -> 1 am mirror move read as 121 pm of signal path (pull-up 1.21e+08 x) |
| best | F 2.3e+06 (the crystal-ring hold, 247 us) x weak-value gain 10000 -> 1 am mirror move read as 14.8 nm of signal path (pull-up 1.48e+10 x); quantum floor unchanged: SQL / shot noise from Test 1 (best stack 1.3e-25 m after a year) |

**Finding:** Yes for SHIFTS: the echo chamber / light-knot loop is exactly a pull-up stage. Every bounce adds the same tiny move again, so with ~1.5 million bounces a 1 am mirror move shows up as ~1.5 pm of extra light path, the picometer range requested for; weak values (Hosten-Kwiat, Dixon) add more apparent gain. This is how LIGO reads ~1e-19 m and below. Honest limits: the pull-up raises the signal but not above the noise floor (shot noise, radiation pressure / SQL, thermal noise), and it does NOT magnify SHAPE: an image of structure stays probe-wavelength limited.

Notes: Weak-value gain sweep 1 / 100 / 1e4 (Hosten-Kwiat order; trades photons for gain). Pull-up factor = 2F/pi x weak-value gain (first-order).

Sources: LIGO, REMPE1992, Q68, HK2008, DIXON2009, SQL, TSE2019, OPTOMECH. Check: PASS.

## Test 16 — Retrace-and-plot imaging: record many tiny shifts, retrace and plot them into an image / map, including multi-angle tomography, reconstructed in the fluid-PC mat

The words: "?"

| case | result |
|---|---|
| worst | beam-spot mirror map (spot ~1 mm class, Test 1 mirror): map sharpness ~1 mm; views to fill a 1 mm object: 4 (Crowther); many-angle averaging raises contrast ~sqrt(views) |
| mid | scanned-tip map, STM / AFM tip (atom apex, ~0.1 nm class): map sharpness ~100 pm; views to fill a 10 nm object: 315 (Crowther); many-angle averaging raises contrast ~sqrt(views) |
| best | particle-probe tomography, 20 GeV electrons (hbar/q ~5 am at backscatter, Test 3): map sharpness ~4.93 am; views to fill a 1.68 fm object: 1073 (Crowther); many-angle averaging raises contrast ~sqrt(views) |

**Finding:** Yes, this is how AFM, STM, CT and ptychography make pictures: many small readings retraced and plotted. But the picture is only as sharp as the thing doing the touching (tip or probe), not as fine as the shift sensitivity. A mirror shift averages over the whole beam spot, so a mirror map is spot-sized; an AFM / STM tip maps atoms and bonds (Gross 2009); attometer detail needs an interaction localized to attometers, which means high-energy particle probes (back to Test 3). The mat is a good reconstruction brain for this (tomography is a GPU-class job, Test 9).

Notes: Sharpness values come from the cited probes; Crowther view count is first-order.

Sources: GROSS2009, STM1982, CT, CHEN2021, SLAC1969. Check: PASS.

## Test 17 — Staged-taper cone bridge probe: a probe that gets smaller in stages (cone) so the tip is tiny while the larger body stays connected; signals (light, plasmons, electrons, phonons, any wave) run down and back up

The words: ".?"

| case | result |
|---|---|
| worst | tapered optical fibre (NSOM): ~12 nm resolution (Betzig 1992); light squeezed down the taper and back up |
| mid | plasmonic metal cone (Stockman 2004 nanofocusing) + tip-enhanced Raman: sub-nm, ~0.5 nm (Zhang 2013); single-atom STM / field-emission apex ~100 pm (one atom) |
| best | single-atom tip as the launch point (Fink 1986) handing off to a fired particle: tip electrons at 100 V / 1 kV / 10 kV have waves of 123 pm / 38.8 pm / 12.2 pm; to reach ~5 am the handed-off particle must be accelerated to ~20 GeV (Test 3); the bridge stays the delivery + return-signal path |

**Finding:** The cone bridge is real and public in several forms (tapered fibres, plasmonic cones, STM and field-emission tips), and it is a good delivery and return path: signals go down to the tip and the answer comes back up the same body. But a solid taper ends at one atom (~100 pm, about 1e8 attometers); it cannot be sharpened to an attometer because there is nothing smaller than an atom to build it from. Below the apex it must hand off to a fired particle or field, and that particle's energy sets the resolution. Chained: cone bridge (delivery / return) -> handed-off probe (resolution) -> echo pull-up (shift read-out) -> microscope / mat / hybrid senses (record + reconstruct).

Notes: Tip voltages are a sweep; electron waves computed from the relativistic de Broglie formula. Taper return-signal throughput for the build is needs_measurement.

Sources: FINK1986, BETZIG1992, STOCKMAN2004, ZHANG2013, STM1982, SLAC1969, CODATA. Check: PASS.

## Test 18 — Fan-out / multi-beam spread at the cone tip: one beam splitting into many parallel sub-beams / probe shots spread horizontally for wider coverage per shot (sensing and imaging only)

The words: (sensing reading only: ; the weapon framing in the message is set aside, not used)

| case | result |
|---|---|
| worst | sweep: 7 parallel sub-beams (hex cell), one cone tip: field x7 per shot; per-beam share of fixed total current 1/7; SAME-spot averaging gain sqrt(N) = 2.65 x; fixed-total-current throughput gain 1.0x (dose per pixel unchanged); throughput gain if total current can grow with N (each beam keeps its own current): 7x |
| mid | Zeiss MultiSEM 506 class: 91 beams (61 in Eberle 2015): field x91 per shot; per-beam share of fixed total current 1/91; SAME-spot averaging gain sqrt(N) = 9.54 x; fixed-total-current throughput gain 1.0x (dose per pixel unchanged); throughput gain if total current can grow with N (each beam keeps its own current): 91x |
| best | IMS MBMW-101 class: 262,144 programmable 20 nm beams: field x262144 per shot; per-beam share of fixed total current 1/262144; SAME-spot averaging gain sqrt(N) = 512 x; fixed-total-current throughput gain 1.0x (dose per pixel unchanged); throughput gain if total current can grow with N (each beam keeps its own current): 262144x; arrays of tips: Millipede 1,024 AFM tips, 30-40 nm features |

**Finding:** Fan-out helps coverage and speed: one shot covers N times the field, a hexagonal or line spread paints a bigger picture, and N beams on one spot average down noise by sqrt(N). It does not sharpen anything: each sub-beam's resolution is set by its own energy / wavelength (Test 3). Honest catches: splitting a FIXED total power or current gives each beam only 1/N (no throughput gain at equal dose per pixel); the gain is real only when the single-beam source is the limit (electron-electron repulsion, detector bandwidth, heating), which is why multi-beam microscopes gain ~N. Each sub-beam needs its own return path / detector (the cone bridge plus per-beam read-out in the mat). Precedents are PUBLIC: multi-beam SEM, multi-beam e-beam lithography, tip arrays, structured illumination.

Notes: Beam counts from the cited instruments; the 7-beam case is a sweep. Per-beam flux and gain are computed (dose = I t / A conserved). Real per-beam crosstalk for the stack is needs_measurement.

Sources: MSEM, MBMW, MILLIPEDE, BETZIG1992, CT. Check: PASS.

## Possibly new, short scan only — not a full search

- A self-contained, power-in-only computing mat that is target + tracker + trigger + reconstruction in one unit, with tongue / eye / nose / ear and cell channels inside it, paired with an echo-chamber pull-up and a microscope recorder at the focus. No single reference found combining these.
- The full chain in one unit: cone bridge (delivery / return) -> handed-off probe -> echo pull-up -> microscope + hybrid senses -> the mat reconstruction. No single reference found combining these.
- An enclosing stack of shrunken all-in-one crystal cavities with per-color light-knot rings around one focus point, cross-correlated. Holometer / GQuEST use two interferometers, not an enclosing stack.

## Prior-art facts (generic-term scan)

- Planck-noise interferometry: Fermilab Holometer (PRL 117, 111102, 2016); GQuEST / QUEST tabletop photon-counting interferometers (PRX 15, 011034, 2025).
- Cross-correlating detector arrays for displacement: US 9,835,481 (2017); microcavity-array displacement sensing CN 111829437 A (2020).
- GPU and FPGA triggers: LHCb Allen (2020); CMS / ATLAS L1.
- CMOS pixel trackers (ALPIDE); bubble chambers with acoustic read-out (PICO); LAr TPCs with charge + light; superfluid-He detectors (HeRALD).
- Weak values (2008, 2009); super-resolution switching (2014 Nobel); AFM bond imaging (2009); electron ptychography (2021).
- Charge-exchange injection (SNS, 2017); deep inelastic electron scattering (SLAC 1968-69).
- Multi-beam: Zeiss MultiSEM 506 (91 beams, 2015), 61-beam SEM (Eberle 2015), IMS MBMW-101 (262,144 beams), IBM Millipede (1,024 tips).
- Taper / cone probes: single-atom field-emission tips (Fink 1986), STM (1982), tapered-fibre NSOM (Betzig 1992), plasmonic nanofocusing on cones (Stockman 2004), TERS sub-nm (Zhang 2013); cavity optomechanics review (2014).
- Related filed row of the: #154 per-component housings in a shared conductive fluid (64/205,090; audit PARTIAL). Pointed to only; no filed packet edited; no coverage claim made.

## Sources

- **HOLO2016**: Chou et al. (Fermilab Holometer), PRL 117, 111102 (2016), arXiv:1512.01216: two co-located 39.06 m power-recycled Michelsons, 2 kW each, 2.1e-18 m/rtHz per instrument; cross-correlation of 2e8 spectra -> 2.1e-20 m/rtHz; holographic-noise model PSD = lP R^2/(sqrt(pi) c) = 4.64e-41 m^2/Hz excluded at 4.6 sigma (145 h, 700 kHz band).
- **LIGO**: Buikema et al., PRD 102, 062003 (2020) (O3 sensitivity; squeezing + higher power; quantum-noise limited above ~100 Hz); aLIGO design strain 4e-24 /rtHz at 100 Hz (arXiv:1908.11170) -> 1.6e-20 m/rtHz over 4 km arms.
- **TSE2019**: Tse et al., PRL 123, 231107 (2019): squeezed vacuum in Advanced LIGO O3, up to 3.2 dB shot-noise reduction.
- **VAHL2016**: Vahlbruch et al., PRL 117, 110801 (2016): 15 dB squeezed light (record).
- **REMPE1992**: Rempe, Thompson, Kimble, Lalezari, Opt. Lett. 17, 363 (1992): supermirror loss ~1.6 ppm per bounce (finesse ~1.9e6).
- **Q68**: Q68 run (full-run-, Dec 6 2026, sim + cited): light-as-light hold 351 ns in Si3N4 chip loops (Puckett 2021, Q 4.22e8) and 247 us in a CaF2 crystal ring (Savchenkov 2007, Q ~3e11); per-color walls 0 shared colors (sizing-).
- **SQL**: Standard quantum limit for a free test mass, S_x = sqrt(2 hbar /(m w^2)) (Braginsky & Khalili, Quantum Measurement, 1992; textbook).
- **COLE2013**: Cole et al., Nature Photonics 7, 644 (2013): crystalline (GaAs/AlGaAs) mirror coatings, up to ~10x lower Brownian thermal noise than amorphous coatings.
- **HE4SURF**: Donnelly & Barenghi, J. Phys. Chem. Ref. Data 27, 1217 (1998): liquid He-4 surface tension ~0.36 mN/m near 1 K; He-II below 2.17 K.
- **VORTEX**: Donnelly, Quantized Vortices in Helium II (Cambridge, 1991): He-4 vortex core radius ~0.1 nm (1 Angstrom); circulation quantum h/m4.
- **EBUBBLE**: Sommer, PRL 12, 271 (1964): ~1.0 eV barrier for electrons entering liquid He; electron bubble radius ~1.9 nm (Springett, Jortner & Cohen, J. Chem. Phys. 48, 2720 (1968)).
- **HERALD**: HeRALD v0.1, PRD 110, 072006 (2024): superfluid He-4 + TES calorimeter; quantum-evaporation gain 0.15; 145 eV 5-sigma nuclear-recoil threshold; ~1 meV to evaporate one atom, ~10 meV released on adsorption (tesseract.lbl.gov/home/herald).
- **SLAC1969**: Bloom et al., PRL 23, 930 (1969); Breidenbach et al., PRL 23, 935 (1969): SLAC-MIT deep inelastic electron-proton scattering with the 2-mile linac (up to ~20 GeV electrons), evidence for point-like constituents (quarks).
- **LHC**: LHC Design Report, CERN-2004-003: 1.15e11 protons/bunch, sigma* 16.7 um, sigma_z 7.55 cm, design L 1e34 cm^-2 s^-1; 2018 peak ~2.1e34; Run 3 collisions at 13.6 TeV (2022).
- **ATLASXS**: ATLAS, PRL 117, 182002 (2016): inelastic pp cross section 78.1 mb at 13 TeV.
- **CMS3JPSI**: CMS, Nature Physics 19, 338 (2023): observation of triple J/psi production in one pp collision, with double and triple parton scattering contributions.
- **CHEN2021**: Chen et al., Science 372, 826 (2021): multislice electron ptychography (software reconstruction), instrumental blur < 20 pm, limit set by thermal lattice vibrations; 59 pm Pr-Pr spacings resolved.
- **CODATA**: CODATA 2018: proton charge radius 0.8414 fm; Planck length 1.616e-35 m; Planck energy 1.22e19 GeV; hc = 1239.84 eV nm; electron lambda = 1.2264 nm / sqrt(E[eV]) nonrelativistic.
- **FERMI2009**: Abdo et al., Nature 462, 331 (2009): GRB 090510, 31 GeV photon, linear Lorentz-violation scale E_QG,1 > 1.2 E_Planck (conservative).
- **VAS2013**: Vasileiou et al., PRD 87, 122001 (2013): GRB 090510, E_QG,1 > 7.6 E_Planck (95% CL, subluminal linear).
- **GQUEST**: Vermeulen et al., PRX 15, 011034 (2025), arXiv:2404.07524: GQuEST tabletop (~5 m) photon-counting Michelsons with filter cavities to test geontropic space-time fluctuations; Cardiff QUEST tabletop interferometer pair.
- **HK2008**: Hosten & Kwiat, Science 319, 787 (2008): weak-value amplification, spin Hall effect of light, ~1 Angstrom sensitivity.
- **DIXON2009**: Dixon, Starling, Jordan, Howell, PRL 102, 173601 (2009): weak-value beam deflection 560 femtoradians, 20 fm piezo travel.
- **MINFLUX**: Balzarotti et al., Science 355, 606 (2017): MINFLUX single-molecule localization ~1 nm precision. Super-resolution microscopy Nobel 2014 (Betzig, Hell, Moerner; on/off switching of emitters, PALM/STORM/STED).
- **TINSLEY2016**: Tinsley et al., Nature Communications 7, 12172 (2016): humans report single photons above chance, probability 0.516.
- **CMSL1**: CMS Collaboration, JINST 12, P01020 (2017): Level-1 hardware (FPGA) trigger 40 MHz -> 100 kHz with ~3.8 us latency. ATLAS L1: ~2.5 us latency (EPJC 80, 47 (2020)).
- **ALLEN**: Aaij et al., Comput. Softw. Big Sci. 4, 7 (2020): Allen, LHCb GPU HLT1: 40 Tbit/s at 30 MHz on ~500 GPUs; tracking, primary-vertex and displaced-vertex finding; output ~1 MHz.
- **ALPIDE**: ALICE ITS2 ALPIDE monolithic active pixel sensor (CMOS), Mager, NIM A 824, 434 (2016): ~29x27 um pixels, ~5 um position resolution, >99% detection efficiency.
- **LEBC**: LEBC rapid-cycling hydrogen bubble chamber, NIM 188 (1981), doi 10.1016/0029-554x(81)90948-4: bubble diameters ~42 um, ~40 um resolution.
- **UBOONE**: MicroBooNE, JINST 12, P08003 (2017) and arXiv:1705.07800: LAr TPC, 3 mm wire pitch, ~0.6 mm drift sampling, ENC ~300-400 electrons.
- **CHARGEX**: Cousineau et al., PRL 118, 074801 (2017); PRAB 20, 120402 (2017): laser-assisted H- -> p charge-exchange (stripping) at SNS 1 GeV, ~95% efficiency; carbon-foil charge-exchange injection is standard accelerator practice.
- **BELLA**: Gonsalves et al., PRL 122, 084801 (2019): laser-plasma acceleration of electrons to 7.8 GeV in 20 cm.
- **DLA**: Cesar et al., Communications Physics 1, 46 (2018): dielectric laser accelerator (accelerator-on-a-chip) gradient ~850 MeV/m.
- **CMSPF**: CMS Collaboration, JINST 12, P10003 (2017): particle-flow reconstruction, fusing tracker, calorimeters and muon system into one event description (multi-detector fusion).
- **PICO2017**: PICO-60, PRL 118, 251301 (2017): bubble chamber with acoustic read-out (piezo "ears") that separates alpha background from nuclear recoils by sound.
- **MULTICH**: Multi-channel detectors: MicroBooNE wires + 32 PMTs (charge + light, arXiv:1705.07800); HeRALD scintillation + quantum-evaporation channels (PRD 110, 072006).
- **ENGEL2007**: Engel et al., Nature 446, 782 (2007): long-lived electronic coherence reported in the FMO light-harvesting complex at 77 K (~660 fs); re-analyses (e.g. Duan et al., PNAS 114, 8493 (2017)) found electronic coherence short-lived (~60 fs) at physiological conditions; debate ongoing.
- **PSYIELD**: Blankenship, Molecular Mechanisms of Photosynthesis (2nd ed., 2014): primary photochemistry quantum yield near unity (nearly every absorbed photon drives charge separation).
- **MAGNETO**: Bazylinski & Frankel, Nature Reviews Microbiology 2, 217 (2004): magnetotactic bacteria, chains of magnetite magnetosomes ~35-120 nm aligning cells to the geomagnetic field.
- **CRY4**: Xu et al., Nature 594, 535 (2021): night-migratory songbird cryptochrome 4 is magnetically sensitive via a radical-pair mechanism (in vitro).
- **WCB**: Whole-cell biosensors: engineered bacteria reporting analytes by light (e.g. Stocker et al., Environ. Sci. Technol. 37, 4743 (2003), arsenic bioreporter).
- **KUCSKO2013**: Kucsko et al., Nature 500, 54 (2013): NV-diamond nanothermometry inside living cells, ~1.8 mK sensitivity, sub-micrometre position.
- **BAYLOR1979**: Baylor, Lamb & Yau, J. Physiol. 288, 613 (1979): single rod photoreceptors respond to single photons.
- **ERNI2009**: Erni et al., PRL 102, 096101 (2009): aberration-corrected TEM (TEAM 0.5) information limit ~47-50 pm.
- **STED**: Hell & Wichmann, Opt. Lett. 19, 780 (1994) (STED); Betzig et al., Science 313, 1642 (2006) (PALM); 2014 Nobel Prize in Chemistry: super-resolved fluorescence microscopy.
- **APT**: Kelly & Miller, Rev. Sci. Instrum. 78, 031101 (2007): atom probe tomography, 3-D atom-by-atom reconstruction at sub-nm resolution.
- **LENSLESS**: Greenbaum et al., Nature Methods 9, 889 (2012): lensless on-chip imaging / holographic microscopy.
- **MINISCOPE**: Ghosh et al., Nature Methods 8, 871 (2011): miniaturized integrated fluorescence microscope (~1.9 g).
- **GROSS2009**: Gross, Mohn, Moll, Liljeroth, Meyer, Science 325, 1110 (2009): non-contact AFM (qPlus) with a CO-terminated tip resolves the chemical bonds of pentacene.
- **STM1982**: Binnig, Rohrer, Gerber, Weibel, PRL 49, 57 (1982): scanning tunnelling microscopy; image sharpness set by the tip apex atom.
- **CT**: Tomographic reconstruction: Radon (1917) transform; Hounsfield, Br. J. Radiol. 46, 1016 (1973) (X-ray CT); Crowther, DeRosier & Klug, Proc. R. Soc. A 317, 319 (1970): N >= pi D / d views to resolve d in an object of size D.
- **OPTOMECH**: Aspelmeyer, Kippenberg & Marquardt, Rev. Mod. Phys. 86, 1391 (2014): cavity optomechanics review (displacement read-out by light in cavities, quantum limits).
- **FINK1986**: Fink, IBM J. Res. Dev. 30, 460 (1986): single-atom tungsten tips as point sources of electrons and ions (field emission / field ion).
- **BETZIG1992**: Betzig & Trautman, Science 257, 189 (1992): tapered-fibre near-field scanning optical microscopy (NSOM), ~12 nm resolution (about lambda/43).
- **STOCKMAN2004**: Stockman, PRL 93, 137404 (2004): adiabatic nanofocusing of surface plasmons on tapered metal cones / wedges.
- **ZHANG2013**: Zhang et al., Nature 498, 82 (2013): tip-enhanced Raman (TERS) imaging of a single molecule with sub-nanometre resolution (~0.5 nm).
- **MSEM**: Eberle et al., J. Microscopy 259, 114 (2015): multibeam SEM, 61 electron beams in one column, ~1.22 GPixel/s, 1-3 keV landing energy, 4-10 nm pixels; Zeiss MultiSEM 506: 91 beams, >2 terapixel/hour (2015).
- **MBMW**: Klein & Platzgummer, IMS Nanofabrication, BACUS 2016: MBMW-101 multi-beam mask writer, 262,144 programmable 20 nm beams, up to 1 uA total beam current.
- **MILLIPEDE**: Vettiger et al., IBM J. Res. Dev. 44, 323 (2000); Lutwyche et al., Appl. Phys. Lett. 77, 3299 (2000): Millipede 32x32 (1,024) AFM cantilever-tip array, 30-40 nm bits.
- **CELLA2006**: Cella, Ungarelli, Vetrano et al., CQG 23, 2 (2006), arXiv gr-qc/0410051: optimal combination of n detectors is all 2-point correlators; SNR gain = [n(n-1)/2]^(1/4).
- **THRANE2013**: Thrane & Romano, PRD 88, 124032 (2013): M co-located identical detectors, effective noise PSD scales sqrt(2/(M(M-1))).
- **QUEST2025**: QUEST pair of 1.83 m table-top interferometers, cross-correlated strain 3e-20 /rtHz in 1e4 s (Phys. Rev., doi 10.1103/61j9-cjkk, 2025).
- **US5363021**: US 5,363,021: massively parallel array cathode, tapered Si emitter tips < 20 nm, up to 250,000 emitters, per-region beams.
- **MULTIGPU2011**: Zheng et al., distributed multi-GPU electron-tomography reconstruction (PMC3190582, 2011).
- **LIGOPWR**: Buikema et al., PRD 102, 062003 (2020), Table II: O3 arm circulating power 201 kW (Hanford) / 239 kW (Livingston); aLIGO test masses 40 kg fused silica (aLIGO design; Barsotti TAUP 2021).
