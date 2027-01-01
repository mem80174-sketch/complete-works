# BUILD-ORDER 

Credit: the project, with the AI assistant review (project-tooling). Captain's staging. The reason for the order: **clean baselines first.** Each stage proves its own floor (with the twin and the KNOWN-FAINT calibration) before the next stage adds complexity, so any later oddity can be traced.

## TIER-1: home rig, under $300 (`PUBLIC-SONG/DETECTOR-BUILD.md`)
1. **Oil laser lever.** The simplest, most sensitive channel. Establishes vibration and draft floors (twin `oil_lever`).
2. **Smoke PIV.** A second, independent sense. Learn the plume drift before anything else (twin `smoke_piv`).
3. **Still point / dark port.** Trim the antiphase null and measure the leak budget (twin `dark_port`).
4. **KNOWN-FAINT-REFERENCE.** The gate that proves each session's sensitivity. Nothing counts without it.
5. **Orientation flip.** Separates g-tied effects from tilt leaks and convection (twin `orientation_flip`).
6. **Thermal floor.** PSD/FDT readout of a trapped droplet, the honest bottom (twin `thermal_floor`).

## TIER-2: after TIER-1 floors are published
Node trap (40 kHz, TinyLev class), echo box (T60 scaling), hologram hit map, then kick-vs-hiss with sound bullet / volley.

## TIER-3: lab only (describe; institution safety rules)
Penning trap, squeezed light, optical holographic interferometry on an isolated table, and positron-annihilation Bell tests (licensed sources).

## Always
Prereg hashed before data (`PUBLIC-SONG/science-layer/`). Every residual goes in the LEAK-LEDGER. A twin validates sensitivity and the pipeline; it cannot prove new physics.

## Late additions by tier 
- **TIER-1 (add after the six core stages):** 7. VETO-CHANNELS (aux sensors on the same logger: clean the glitch list first). 8. LUNAR shutter control + tide template (log tides from day one). 9. HEAT-LAYER with a calibrated 1 mW spot (thermopile + pyrometer + lycopodium floaters + insulation, white-bottom tray). 10. DECAY-CONSTANCY (KCl salt substitute + Geiger counter + dummy counter; 34 s lock-in on heat and song). 11. Chladni plate to map the mechanical null. 12. Foam box + aluminum block.
- **TIER-2:** REVEAL pair rule across sensors with CosmicWatch; MULTI-ECHO optical Fabry-Perot co-tuned to the microwave cavity; HG-C1030 laser triangulation; Raspberry Shake veto channel; thermal still point (two antiphase LEDs) on the thermal-camera array; optical donut beam.
- **TIER-3 (lab only, describe):** high-finesse supermirror cavities, cryogenic microwave cavity (haloscope/LSW analogs), commercial LDV, superconducting gravimeter (tide calibration).

## Late additions II 
- **TIER-1:** SENSOR-BAND (InGaAs or thermopile for IR bins; UV-A hobby power only), WATER-CHERENKOV with SiPM array + CosmicWatch coincidence (REVEAL), HYDRAULIC-MAGNIFIER (degassed, thermally stabilized), TWISTED-LIGHT A/B/C with a printed plate or spiral phase plate.
- **TIER-2:** PMT tank (~1 kV, enclosed), q-plate, laser-lever at hydraulic gain.
- **TIER-3 (lab only):** electron-vortex-style analogs (describe), ring-imaging Cherenkov.
- **TIER-4 (partner licensed lab, tests named only):** Cf-252 decay-constancy under the song lock-in; NEUTRON-TRANSMISSION through a sealed oil tray with song on/off; NEUTRON-INTERFEROMETRY (COW 1975 precedent) with tilt-and-subtract, orientation flip, test-mass swap A/B, an atom-interferometer partner as an alternative (Hamilton 2015). Run only by an NRC-licensed facility under its own safety case. No source, flux, dose, shielding or handling numbers appear in public files. The home rig stays KCl-only.

## Late additions III 
- **TIER-1 (after the core and the first late add-ons):** TIME-REVERSAL box, SPIN (turntable) with the SPIN-MAG samples and the gyro-weight retest, EDGE-AMPLIFIER (leveled tray), PRISM-GRID subset (BK7/acrylic/gold + white LED + laser), GOLD-LAYER plate (A/B/C), cloud chamber, RAINBOW with mist and a levitated drop, GOLD-HISS film noise with two amplifiers.
- **TIER-2:** EdH-HELIX chiral pair with mu-metal and compensation, STOCHASTIC-RESONANCE/HOP-STATS (two-well trap), SPR on SF10, FEEDBACK-COOL, CROSS-CORR sensors at the still point, DUAL-RETRACE with TRUE tag, WGM-INTERFERE/SPLIT-CAPTURE with a single heterodyne, COMB-SPLIT home analog, TOOTH-GATE (isolator + gate).
- **TIER-3 (lab only):** Kerr/dual-comb COMB-SPLIT, PT-symmetric WGM diode, microtoroid cavity QED + NV qubit, EP-enhanced sensing, DMD/SLM phase conjugation.
- **TIER-4 (partner licensed lab, names only):** Cf-252 decay-constancy and tracks, neutron transmission/interferometry, Casimir sphere-plate, high-index liquid and molten-metal (Pb, Ga) rainbow cells; no source, flux, dose, handling or exposure numbers in public files.

## Late additions IV 
- **TIER-1:** sidereal control = turntable demodulation (reuse SPIN), thermal diode (thermistor pair), thermal cloak (thermal camera), thermoacoustic stack with sign-flip, candle pair (supervised, away from oil), Leidenfrost with water on a covered plate.
- **TIER-2:** fluxgate in mu-metal + GNOME-window cross-check, Rijke tube, ratchet plate, droplet WGM vs Rb reference as a differential null.
- **TIER-3 / lab:** laser Doppler cooling, anti-Stokes optical refrigeration, larger flames and oil combustion (hood), oil Leidenfrost (hood), optical-magnetometer network station.
- **TIER-4 (partner lab, names only):** nuclear spin temperature (Purcell-Pound), CSL-sensitivity cantilever class (Vinante), atom-clock/cavity comparisons (Kennedy).

## Late additions V : TOP-5 first build
- **Foundations first**: raw archive + noise ledger, BLIND-INJECTION with sealed hashed key, KNOWN-FAINT + TIDE-CAL, Sagnac demo.
- **TOP-5 home tests** (see TOP-5-HOME-TESTS.md): ORIENTATION-FLIP, TIDE-CAL residual, oil laser lever, dark port, Sorkin triple-slit; gravity and light first; heat-cold = modifiers.
- **TIER-1/2**: DRIVE-RESPONSE, LOCKSTEP, COIL-LOOP, E-reversal systematics; **data-only**: SLICHTER, CELESTIAL, BAO, SPARC, COSMIC-PUSH (real data pending).

## Late additions VI 
- Home analogs (after the TOP-5): CLOCK-ENTANGLE polarisation-tag interferometer, DENT-SEESAW tank (analog), QUANTUM-FISSION two-channel cross-spectrum (needs two fully independent chains and a shielded third channel).
- Data-only: BAO-REWIND (needs real BOSS reconstruction), SPIN-TIMING catalogs, WAVE-DM-RIDE/EMERGENT-SPACE refinements, GRB photon lists.

## Late additions H 
- Data-only first: PUMP-ECHO and GW-PATCH on NANOGrav 15-yr (trust anchor pipeline), SHADOW-GRAVITON siren updates as catalogs grow.
- Benches stay VIRTUAL (PUBLIC VIRTUAL-BENCH); CALIBRATE-FIRST before any forecast. GRAVITON-TRAP routes are partner-lab scale, not home builds.
- MIRROR-LIGHT stays data/literature + virtual LSW twin; MIRROR-STARS next step is a Gaia x X-ray cross-match (data only).
