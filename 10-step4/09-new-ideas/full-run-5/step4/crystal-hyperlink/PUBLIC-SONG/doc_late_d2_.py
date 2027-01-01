#!/usr/bin/env python3
"""COMB-SPLIT + TOOTH-GATE sections; WHAT-IFS, DETECTOR-BUILD, BUILD-ORDER and LEAK-LEDGER entries for all modules added after doc_late_c."""
import json
from pathlib import Path
P = Path(__file__).parent
vb = """
## COMB-SPLIT (comb-referenced heterodyne of the carousel backscatter) `digital-twins/comb_split.py`
Dual-comb / comb-referenced heterodyne (Coddington, Newbury & Swann, Optica 2016; Hall/Hansch Nobel 2005): every tooth gives a parallel beat; a microresonator Kerr comb from the light atom itself is sensor and ruler (Del'Haye 2007; Kippenberg 2011; lab tier). Shot-noise limit: the TOTAL photon number sets the splitting precision, delta(2g) ~ Gamma/sqrt(N): 1 pW backscatter gives ~38 kHz in 1 s, ~640 Hz in 1 h, ~130 Hz in a day against a 56 MHz line; more teeth do not improve it (SNR per tooth falls as 1/sqrt(M): 14600 at M=1, 463 at M=1000 for 100 s) but give parallel line-shape sampling, immunity to laser-frequency jitter and a ruler; look-elsewhere across M teeth raises the per-tooth threshold from z = 2.6 to 4.4 (per-tooth MDE 2e-4 to 9.5e-3 of the signal at 100 s). Balanced detection: a 1 mW reference at RIN -140 dBc/Hz is 3.6x above shot noise unbalanced; 30 dB CMRR restores shot-noise-limited operation. Phase-conjugate reference arm: keeps the per-tooth beats coherent (exp(-sigma^2) restored to 0.96 for a 0.2 rad residual: 2.6x power SNR at 1 rad turbulence). Tooth spacing f_rep <= Gamma/3 (~19 MHz) to sample a 56 MHz line (a 1 THz Kerr FSR is far too coarse: use dual-comb/vernier or an EO comb). Home: single heterodyne, AOM + RF multi-tone reference comb analog ($400-1300 total); lab: Kerr/EO/dual-comb.

## TOOTH-GATE (per-tooth diodes, anti-diode lane, boxcar gate) `digital-twins/tooth_gate.py`
Forward optical diode per tooth: Faraday isolator at home (30-40 dB, 0.3-0.8 dB loss, $150-500), PT-symmetric coupled-WGM diode at lab tier (Peng et al., Nat. Phys. 2014; Chang et al., Nat. Photonics 2014). Reverse-only 'anti-diode' lane for the phase-conjugate beam; forward/reverse per-tooth reciprocity test (ratio = 1 for passive reciprocal media; per-tooth MDE 3.6% at 1e4 counts, 0.36% at 1e6 for one tooth; Faraday/magnet/spin reversal as the nonreciprocity control; isolator leakage subtracted with the magnet reversed). Boxcar (sample-and-hold) gate: a ~10 ms pass every 2 s lap: gating at ~2.8 sigma (1.2 x FWHM; FWHM-width gate within 1% of best) gains x34 (1 ms pass), x11 (10 ms), x3.4 (100 ms) SNR over integrating the lap; a gate 5x FWHM loses ~40%; reset between passes, droop < 1%, trigger jitter of 0.5 sigma loses 12%.
"""
(P/"virtual-bench/VIRTUAL-BENCH.md").open("a").write(vb)
wi = """
## Fingerprints added in the final session ()
- **Spin-locked, material-dependent residual** (SPIN, SPIN-MAG): present only in spinning cells, varies across the ferro/para/dia/plastic/oil/powder rows after Barnett, eddy, imbalance and thermal subtraction and the accelerometer/thermistor covariates; scales with B^2 if eddy-like, with spin rate (not rate^2) if Barnett-like. Kill: tracks imbalance (accelerometer), stray field, or windage heat. Bounds: Eot-Wash style spin/torsion limits; gyro-weight claim (Hayasaka & Takeuchi 1989) refuted (Faller 1990; Nitschke & Wilmarth 1990; Lorincz & Tajmar). Label: gyro-weight = FRINGE/REFUTED.
- **Spin-dependent monopole-dipole force** (spin-polarized samples): magnetized-minus-demagnetized difference after stray-field subtraction. Existing bound ~1e-28 (Terrano 2015); twin ~2e5 x weaker.
- **Handedness-locked residual** (EdH-HELIX chiral pair, quartz L/R in PRISM-GRID): follows the helix/crystal, not the position; survives the ABBA swap. Kill: position-locked bias, propeller thrust, CISS-like known effects.
- **T-odd asymmetry** (TIME-REVERSAL): forward/reversed impulse responses differ beyond flow, temperature (1.7e-3/K), nonlinearity, transducer swap.
- **Hop-statistics deviation** (HOP-STATS): fluctuation-theorem slope != 1 (3% at 1e5 events); first a calibration/temperature error. SR amplifies only threshold readout.
- **Edge-selected bias** (EDGE-AMPLIFIER): orientation preference surviving tilt trimming and not flipping with the tray; amplifier of any bias.
- **Refocus dependence on the audible cancel** (TRUE x CANCEL, split-band): predicted none (3e-5); any >1e-4 dependence is a candidate. **Pair-identity dependence** (the vs random/Fibonacci pairs) beyond the null-depth model.
- **Color-specific refocus or recombination deficit** (PRISM, reverse prism); **single-cell anomaly** (PRISM-GRID: one cell breaks while neighbours hold; blind-salted).
- **Excess SPR dip shift at a lock-in beat** (GOLD-LAYER) beyond thermo-optic and pressure terms; **excess film noise beyond FDT** (GOLD-HISS: Johnson, cross-spectrum); **non-cooling residual jiggle** (FEEDBACK-COOL: support/readout noise first).
- **Casimir-force modulation at a lock-in condition** (Tier 4, named only): beyond d-drift, patch-potential and vibration terms.
- **Bow-angle or glory-ring shift beyond n(T), size and oblateness** (RAINBOW), **bow-like structure from an opaque metal droplet** (Tier 4 control), **sign-odd (+l/-l) OAM scattering difference**, **phase-conjugate retrace deficit beyond captured fraction**.
- **Resonance, splitting, lap-time or sideband shift beyond the coupled-mode/thermo-optic/viscosity model** (CLOUD-LINK, LIGHT-ATOM-QUBIT, WGM carousel, WGM-INTERFERE); **excess Sagnac split** beyond 2 R Omega/(n lambda); **per-event/per-tooth split anomaly** after the 160-cell/M-tooth look-elsewhere correction (SPLIT-CAPTURE, COMB-SPLIT); **per-tooth non-reciprocity** after the Faraday/spin controls (TOOTH-GATE). Orbit-statistics deviations from the published pilot-wave models (walking droplets): ANALOG, not quantum.
"""
(P/"WHAT-IFS.md").open("a").write(wi)
db = """
## Late add-ons III (): spin, helix, gold, light-atom, comb (home tier unless stated)
| item | note | price |
|---|---|---|
| SPIN: record player / small enclosed shielded turntable (<= 300 rpm tray; 600 rpm only sealed), accelerometer, mu-metal shield | tier 1 | ~$150-400 |
| SPIN-MAG samples: iron/steel, Al, Bi, pyrolytic graphite, PTFE, oil, talc; NdFeB checkerboard for graphite levitation | tier 1 | ~$100-250 |
| gyro-weight retest: sealed battery gyro unit + 0.1 mg balance + 3-axis accelerometer/magnetometer + dummy unit | tier 1-2 | ~$200-600 |
| EdH-HELIX: 0.5 mm iron wire helix pair (L/R), 25 um W fiber, drive coil, laser lever (1 m), mu-metal can, compensation coils | tier 2 | ~$300-700 |
| TIME-REVERSAL: plywood/acrylic box, 4-8 speakers + mics, audio interface | tier 1-2 | ~$150-400 |
| STOCHASTIC-RESONANCE / HOP-STATS: two-well trap (TinyLev-class 40 kHz), noise transducer, 240 fps camera | tier 2 | ~$200-500 |
| EDGE-AMPLIFIER: leveled oil tray, tiltmeter (1e-5 rad), shaker, camera | tier 1 | ~$100-250 |
| DUAL-RETRACE / TRUE: turbid water cell, MHz transducer, DMD/SLM (lab) | tier 2-3 | ~$300-5000 |
| PRISM-GRID: prisms, calcite, L/R quartz, lights, spectrometer, polarizers | tier 1 | ~$400-900 |
| GOLD-LAYER: 0.2 mm gold-coated copper plate ($20-60); SPR: SF10 prism, 50 nm Au slide, 633 nm diode, rotation stage, thermistor | tier 1-2 | ~$250-500 |
| GOLD-HISS: 50 nm gold film strip, two 1 nV/rtHz amplifiers (AD797-class), ADC, shielded box | tier 1-2 | ~$150-400 |
| RAINBOW: 532 nm laser, levitated drop/mist cell, camera + lens, goniometer, liquids (water, saline, glycerol, silicone oil) | tier 1-2 | ~$250-700 |
| CLOUD-LINK: cloud chamber (isopropanol + dry ice; ventilated, no ignition) | tier 1 | ~$60-150 |
| WGM-INTERFERE: tapered fiber + microsphere/microtoroid setup (tier 2-3), heterodyne receiver | tier 2-3 | ~$1000-5000 |
| COMB-SPLIT home: AOM + RF multi-tone DDS + balanced detector + SDR | tier 2 | ~$400-1300 |
| TOOTH-GATE: Faraday isolator, boxcar/sample-and-hold board | tier 2 | ~$200-700 |
Tier 4 / lab only, named: Cf-252 tracks in a chamber, Casimir sphere-plate, neutron tests, microtoroid cavity QED + NV qubit, high-index and molten-metal rainbow cells, Kerr comb hardware.
"""
(P/"DETECTOR-BUILD.md").open("a").write(db)
bo = """
## Late additions III ()
- **TIER-1 (after the core and the first late add-ons):** TIME-REVERSAL box, SPIN (turntable) with the SPIN-MAG samples and the gyro-weight retest, EDGE-AMPLIFIER (leveled tray), PRISM-GRID subset (BK7/acrylic/gold + white LED + laser), GOLD-LAYER plate (A/B/C), cloud chamber, RAINBOW with mist and a levitated drop, GOLD-HISS film noise with two amplifiers.
- **TIER-2:** EdH-HELIX chiral pair with mu-metal and compensation, STOCHASTIC-RESONANCE/HOP-STATS (two-well trap), SPR on SF10, FEEDBACK-COOL, CROSS-CORR sensors at the still point, DUAL-RETRACE with TRUE tag, WGM-INTERFERE/SPLIT-CAPTURE with a single heterodyne, COMB-SPLIT home analog, TOOTH-GATE (isolator + gate).
- **TIER-3 (lab only):** Kerr/dual-comb COMB-SPLIT, PT-symmetric WGM diode, microtoroid cavity QED + NV qubit, EP-enhanced sensing, DMD/SLM phase conjugation.
- **TIER-4 (partner licensed lab, names only):** Cf-252 decay-constancy and tracks, neutron transmission/interferometry, Casimir sphere-plate, high-index liquid and molten-metal (Pb, Ga) rainbow cells; no source, flux, dose, handling or exposure numbers in public files.
"""
(P.parent/"BUILD-ORDER.md").open("a").write(bo)
L = P/"digital-twins/LEAK-LEDGER.json"; D = json.load(open(L)); ck = {k: "not run" for k in D["checks"]}
def add(name, ch, model, note, status="PENDING-BENCH"):
    D["entries"].append(dict(name=name, channel=ch, known_model=model, known_value=None, unexplained_residual=None, uncertainty=None, z=None, above_threshold=False, status=status, note=note, checks=dict(ck)))
add("spin-locked material-dependent residual", "SPIN-MAG", "Barnett, eddy, imbalance, thermal templates + accelerometer/thermistor", "Candidate only if material-dependent AND spin-locked with static cells clean; mis-modeled anisotropic eddy term can mimic it (flag prob 0.3-18%).")
add("gyro weight change per rotor material", "SPIN gyro retest", "sealed system, precession/vibration artifacts", "Hayasaka-Takeuchi claim FRINGE/REFUTED; MDE 4e-7 in 1 h; both spin senses, dummy, vetoes.")
add("spin-dependent force (magnetized minus demagnetized)", "SPIN spin-polarized", "stray-field magnetics; Moody-Wilczek", "Home MDE ~2e5 x above the 1e-28 bound.")
add("handedness-locked torque/response (chiral helix pair, L/R quartz)", "EdH-HELIX, PRISM-GRID", "EdH torque, Barnett, propeller thrust; quartz rotation +-", "Survives ABBA swap only if real; magnetic in-phase leak 0.1-8500 x EdH depending on shielding.")
add("forward/reversed impulse-response asymmetry", "TIME-REVERSAL", "flow, temperature drift (1.7e-3/K), nonlinearity", "Floor 0.069 at 2% noise; 1e-3 splitting visible.")
add("fluctuation-theorem slope deviation", "HOP-STATS", "slope 1; Kramers rate", "3.2% MDE at 1e5 hops; calibration first.")
add("pattern orientation bias near the Faraday edge", "EDGE-AMPLIFIER", "tilt 1e-4, anisotropy 1e-3, draft 1e-3, Coriolis 3e-7", "Detects b ~ 0.1 mu only in the twin; amplifier of any bias.")
add("optical refocus dependence on the audible cancel", "TRUE x CANCEL split-band", "phase-modulation loss 3e-5", "Predicted none.")
add("pair-identity dependence of refocus (the vs random/Fibonacci)", "TRUE x CANCEL pair sweep", "null depth per folded pair", "Blind-salted; only the model-residual counts.")
add("color-specific refocus / recombination deficit", "PRISM, reverse prism", "Sellmeier, (532/lambda)^2, exp(-s^2/w^2)", "Beyond-geometry deficit only.")
add("PRISM-GRID single-cell anomaly", "PRISM-GRID", "per-cell predictions", "4 sigma salts missed; 6 sigma detected 95%.")
add("SPR dip shift at lock-in beat", "GOLD-LAYER SPR", "thermo-optic 3.5e-7 RIU/mK, pressure 1e-9 RIU at 100 dB", "MDE 4.8e-7 RIU in 1000 s.")
add("film noise excess beyond FDT", "GOLD-HISS", "Johnson 0.31 nV/rtHz, Hooge, FDT", "Cross-spectrum MDE 0.045 at 1000 s vs 0.41 single-amp.")
add("non-cooling residual jiggle", "FEEDBACK-COOL", "1/(1+g) cooling + readout noise", "Support/readout noise first.")
add("Casimir force modulation", "CASIMIR Tier 4", "named only", "Partner lab only.", "PENDING-PARTNER")
add("bow angle / glory ring shift beyond n(T), size, oblateness", "RAINBOW", "Descartes, Airy/Mie, dn/dT", "Angle precision 0.01 mrad = 4e-6 RIU; glory 1/x scaling not yet confirmed.")
add("bow-like structure from opaque molten-metal droplet (Tier 4 control)", "RAINBOW Tier 4", "no refraction bows expected", "Named only.", "PENDING-PARTNER")
add("sign-odd OAM scattering difference; phase-conjugate retrace deficit", "RAINBOW OAM / PC", "identical +-l; fidelity ~ captured fraction", "Beyond captured fraction x reflectivity x loss.")
add("resonance/splitting/lap-time shift beyond coupled-mode model", "CLOUD-LINK, LIGHT-ATOM-QUBIT, WGM carousel", "Mie MDR, thermo-optic, viscosity", "Analog, not quantum.")
add("excess Sagnac split; per-event split anomaly", "WGM-INTERFERE, SPLIT-CAPTURE", "2 R Omega/(n lambda); 160-cell look-elsewhere", "Heterodyne amplifies; a prism does not.")
add("per-tooth split / non-reciprocity anomaly", "COMB-SPLIT, TOOTH-GATE", "shot limit Gamma/sqrt(N); ratio = 1", "Look-elsewhere across teeth.")
add("orbit statistics vs pilot-wave models", "walking droplets", "published models", "Analog, not quantum.")
json.dump(D, open(L, "w"), indent=1, default=float)
(P/"LEAK-LEDGER.md").open("a").write("\n## Late entries II ()\n" + "\n".join(f"- **{e['name']}** ({e['channel']}): {e['status']}. {e['note']}" for e in D["entries"][31:]) + "\n")
print(len(D["entries"]))
