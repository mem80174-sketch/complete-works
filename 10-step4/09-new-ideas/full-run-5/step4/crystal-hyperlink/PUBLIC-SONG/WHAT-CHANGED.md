# WHAT-CHANGED 

Credit: the project, with the AI assistant review (project-tooling). Old renders and files are kept. New ones have new names.

## Structure
- **Two layers.** The SONG LAYER keeps every module as a voice (He, SRF/superconductors, Pb mist/lead water as sound only, moon focus, decay intensity, all three magnet types, smoke, oil, walkers, time mirror, still point, ghost pass, double helix, pulse percussion, bullet hit, volley). The SCIENCE LAYER keeps one pre-registered primary and at most 3 secondaries.
- **Magnets:** one configuration in the science layer (a rotating 5 mT coil pair); all three types in the song layer.

## Fixes (prereg addendum frozen before the fixed re-render was unblinded)
- HIS18/HIS9 exact cancellation (72 Hz, opposite sign, same pan): HIS9 moved up an octave in v3. Kept on purpose as the STILL-POINT and STILL-POINT-BREATH stems.
- The circular outside proxy (0.2 x delayed mid) is **VOID**, and every conclusion drawn from it is withdrawn. It is replaced by a Green's-function/image-source model with ISO 9613-1 absorption and independent ambient noise (v3: 0 flags). The old copy lives on as the GHOST-PASS stem and as the zero-interaction control.
- WAV quantizer: truncation replaced by round + TPDF dither, and `save_residuals` matches. The old truncating render is kept as the KNOWN-FAINT-REFERENCE.
- OF-1 and OF-5 are marked by design. The OF-4 sign error is corrected. OF-2 is explained as a miscalibrated statistic.
- The first droplet injection-recovery (wrong template, different seeds) and the unsupported mic-comparison sentence are withdrawn. Superseded by `DROPLET-DETECTOR-INJECTION-V2-.json`.

## Science-layer primary: how it moved
1. Original: droplet histogram inside-dent vs outside (H1).
2. ADD1: TRM refocus added as H5.
3. ADD2: still-point null depth (H6); ghost transparency control.
4. ADD3: combined oil + smoke detector; P = maps match the twin.
5. **ADD4 (current): P-DARK.** Residual at the still-point dark port in the oil, smoke and droplet channels vs non-antiphase, scrambled, silence and ghost controls, with the per-run KNOWN-FAINT calibration gate. Why: a null removes the carrier and its fluctuations, the leak budget is computable, every run proves its own sensitivity, and the precedents (LIGO dark fringe, Bracewell, Wheatstone) are strong. The original prereg file keeps its hash. Changes are made by hashed addenda only, so nothing earlier is silently rewritten.
- **Secondaries (3):** S1 KICK-VS-HISS (FDT), S2 orientation flip, S3 song-locked streaming (PIV).
- **Why KICK-VS-HISS is a secondary, not the primary:** it needs a ~6 um droplet and a USB microscope (half a tier above the core rig), its twin MDE is ~0.29 per 5-min-run design (3% only over 10 x 10 min runs), and it reads one sense. P-DARK reads three senses at tier 1.
- **Moved to exploratory:** droplet histograms (injection v2: detection needs a bias about 2x the song forcing), forward/inverse, TRM refocus, surface coherence, echo scaling, holo hit map, volley, node-trap spin, Millikan, inverted layer.
- **Multi-sense rule:** a candidate needs >= 2 independent senses (oil, smoke, droplet, mic). NOSE, TONGUE and SKIN are context senses that catch confounds.

## Decisions from the twins (honest)
- 41 kHz is worse than 40 kHz for 40.0 kHz transducers (about half the stiffness). Tune to the measured resonance, not to the number.
- The evolved array gains x1.0003 over the hand antiphase design, so the hand design stays. Vortex and double-helix traps are weaker, so DOUBLE-HELIX stays an extension.
- Volley (parallel kicks) loses to serial for radiation-force kicks; thermal mapping is already parallel.
- Echo box: more passes, but the null gets worse at 72 Hz (foam does almost nothing there). It belongs to the 40 kHz tier.
- Stochastic resonance helps threshold sensors only, not our linear finder.
- Dark over bright gain is 12 dB (KFR ladder) / 7.6 dB (open twin), capped by leak drift, not the -29.6 dB null.
- Yukawa, hidden fuel, signaling/nonlinear QM and entanglement are excluded or out of reach by many orders. They are kept as labeled what-ifs and controls.
- The inverted levitating layer needs viscous oil (100-1000 cSt). The 20 cSt walker oil has no stable window.

## Added
VIRTUAL-BENCH, DIGITAL TWINS (open code + BENCH-CHALLENGE), QUANTUM-LAYER (twin only), LEAK-LEDGER, WHAT-IFS + classifier, Lean checks, EVOLVE-SEARCH, NOISE-SONG, NODE-TRAP, DETECTOR-BUILD with the MULTI-SENSE ring, BUILD-ORDER, BREAKTHROUGH-SHORTLIST, PREPRINT-OUTLINE.

## late additions
- **LOCK-IN** 13 s ON/OFF (+ m-sequence): sigma ~ T^-1/2, while the unmodulated ON-vs-OFF block stalls under 1/f drift. This becomes the standard run format (prereg ADD6).
- **DUMMY-RIG** differential with a fitted gain: worth it when the room common mode exceeds the local noise. Crosstalk kappa must be measured.
- **MATERIAL-SWAP**: a model check across 3 fluids and 3 beads, plus a composition-term fit. Exploratory, not a secondary. Secondaries stay at 3.
- **SIDEREAL-vs-SOLAR**, **RIG-NETWORK**, **BLIND SALTING**, **REFEREE-REPORT**, `verify_.py`.

## final additions
- **VETO-CHANNELS**: aux channels remove environmental glitches (77% at 1 s, 95% signal kept); the fixed-gap REVEAL pair rule plus the veto raises the twin's Z about 1.9x. The rig's own noise is not vetoed. Prereg ADD7.
- **LUNAR, HEAT-LAYER, MULTI-ECHO, DECAY-CONSTANCY, REVEAL**: new twins with known-physics predictions; excess goes to the LEAK-LEDGER. Correction: the stillness at the antiphase point is a pressure null, not a velocity null (the in-phase pair gives the velocity null).
- **WATER-CHERENKOV, TWISTED-LIGHT, SENSOR-BAND, HYDRAULIC-MAGNIFIER**: added as tier-1/2 modules; Si photodiodes are blind above ~1100 nm (use InGaAs or thermopile); the hydraulic gain is limited by viscous RC and thermal expansion, not by area ratio.
- **Tier 4 (partner licensed lab), names only**: decay-constancy under the lock-in, neutron transmission, neutron interferometry (COW precedent, tilt-and-subtract, test-mass swap). Numbers are sealed. Home rig stays KCl-only.
- **Fixes**: the Poisson MDE in the decay-constancy twin was sqrt(2) too optimistic (now 2/sqrt(N)); the inverted-oil identical tables were a solver bug (viscosity and g unused), now fixed with a g-sweep and a gravity-probe framing; echo-box contrast now mean +- sd over 30 seeds; file modes set to 600/700.
- **Privacy audit**: public files were scanned for personal and project-private terms by category; hits were reworded or the file was excluded from publication (see PRIVACY-AUDIT-.md and replication-B/PUBLISH-EXCLUDE.txt). A separate private layer holds non-harmful concepts that strengthen the tests, with no private specifics in this folder.

## final additions
COSMIC-SONG (BAO, SPARC), BAO-ISOTROPY, CELESTIAL-LINEUP, ELECTRIC-KEY, SAKHAROV-ANALOG, BLIND-INJECTION, NOISE-AS-SIGNAL, PULSAR-LINK, DRIVE-RESPONSE, SHADOW-SEARCH, preferred-frame, WALKER-DRIVE, LOCKSTEP, COIL-LOOP, COSMIC-PUSH, TUG-OF-WAR, GLOBAL-NET, BLOB-MAP twins; DISCOVERY-RANKING, TOP-5, LOOK-ELSEWHERE, PREREG-FREEZE draft; generic scrub of a leaked term in 8 older public files (text only, sha256 sets still verify); citation corrections (Papatryfonos 2024; Hung title; 'Perrin 2017' not verified).

## late additions VI
DENT-SEESAW, BAO-REWIND (+song), SPIN-TIMING (Kepler/BIG-WAVE/pulsar/golden-ratio/Sandage-Loeb), WAVE-DM-RIDE (+mini-haloscope), EMERGENT-SPACE (KiDS-1000 lensing), CLOCK-ENTANGLE, QUANTUM-FISSION (FRINGE, not nuclear); DISCOVERY-RANKING and LOOK-ELSEWHERE (13,794 trials ex-ALP; BAO residual cells separate) regenerated; PREREG-FREEZE-DRAFT gained section 9 and two sealed twin-key hashes (still DRAFT, NOT posted); a generic scrub removed a mechanism name from several public files.
