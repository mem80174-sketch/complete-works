# LEAK-LEDGER 

Credit: the project, with the AI assistant review (project-tooling). Code: `digital-twins/leak_ledger.py`.

Could a leak be a diamond in the rough? Sometimes, yes. The cosmic microwave background began as an unexplained antenna excess (Penzias & Wilson 1965), and the first pulsar began as 'scruff' on a chart (Bell 1967; Hewish et al. 1968). Both survived because they were logged, re-measured, and failed every mundane explanation. This ledger does that for every channel.

**Rule.** Every residual gets a row: the modeled-known component (subtracted), the unexplained residual, and its uncertainty. Anything at or above 5 sigma gets a name and must pass, in order: repeatable (>= 3 sessions); >= 2 independent senses; orientation signature as predicted; phase-reversal (ABBA) signature; echo/T60 scaling as predicted; annual (1/r^2, Jan 3) or sidereal template if sun/sky-linked; replication-B (second rig / second person); KNOWN-FAINT-REFERENCE recovered in the same session. Failing any one check makes it a leak or systematic, logged rather than deleted.

| entry | channel | unexplained residual | z | status |
|---|---|---|---|---|
| KFR-quiet-dB (truncation residual, -96.3 dBFS) | digital render | 0.00028 | 0.17 | EXPLAINED |
| OF-1 | ODD-FINDER | 0 | - | EXPLAINED (artifact (by design)) |
| OF-2 | ODD-FINDER | 0 | - | EXPLAINED (artifact (miscalibrated statistic)) |
| OF-3 | ODD-FINDER | 0 | - | EXPLAINED (model-explained; old proxy VOID (circular)) |
| OF-4 | ODD-FINDER | 0 | - | EXPLAINED (artifact (sign error in a reported field)) |
| OF-5 | ODD-FINDER | 0 | - | EXPLAINED (by design (truncated stand-in ring-down)) |
| HIS18/HIS9 exact cancellation | residual cross-correlation | 0 | 0 | EXPLAINED (fixed in v3; kept as the STILL-POINT stem) |
| per-voice quantization lines | residual spectra (12 voices) | 0 | - | EXPLAINED |
| twin null: oil_lever | digital twin (eps=0) | -3.05e-07 | 0.065 | EXPLAINED (twin null, inside noise) |
| twin null: smoke_piv | digital twin (eps=0) | -0.00174 | 0.14 | EXPLAINED (twin null, inside noise) |
| twin null: dark_port | digital twin (eps=0) | -9.53e-05 | 1.1 | EXPLAINED (twin null, inside noise) |
| twin null: orientation_flip | digital twin (eps=0) | -0.000586 | 0.19 | EXPLAINED (twin null, inside noise) |
| twin null: thermal_floor | digital twin (eps=0) | 0.146 | 2.9 | FALSE ALARM (twin) |
| twin null: echo_box | digital twin (eps=0) | -0.00189 | 0.11 | EXPLAINED (twin null, inside noise) |
| twin null: node_trap | digital twin (eps=0) | 8.8e-08 | 0.77 | EXPLAINED (twin null, inside noise) |
| twin null: holo_hitmap | digital twin (eps=0) | - | - | EXPLAINED (twin null, inside noise) |
| dark-port residual after adaptive double null | dark port twin | -47.7 | - | EXPLAINED (room-noise floor) |

Current state: **no unexplained entry above threshold.** Every worked example is explained, the quiet -96 dB leftover most usefully of all, since it became the calibration reference.

## Check: sidereal vs solar vs anti-sidereal
Fit 24 h solar, 23h56m04s sidereal and 24h03m56s anti-sidereal harmonics together (`digital-twins/sidereal.py`). Sidereal time gains ~3 min 56 s per solar day, so the two harmonics separate by 90 deg after ~91 days and become orthogonal over a full year. In the twin (thermal solar nuisance 20x the injected sidereal eps = 0.05, with 30% seasonal modulation), the solar-sidereal regressor correlation is -0.998 at 7 days, -0.69 at 91 days and 0.0007 at 365 days. Detection of the injected sidereal term: 10% at 91 days, 70% at 183 days, 100% at 365 days. The seasonal modulation leaves a spurious sidereal floor (~0.15) that the anti-sidereal control measures (~0.15). A sidereal (sky-fixed) candidate must exceed the anti-sidereal control. The anti-sidereal amplitude estimates the spurious sidereal leak from the seasonally modulated solar term (Farley & Storey, Proc. Phys. Soc. A 67, 996 (1954)). Less than a few months of data cannot separate sidereal from solar.

## Check: blind salting
Twin dry run (prereg ADD5, key hash committed first): recovery 89% per-rig, false-positive rate 1.6%; missed injections were near threshold (orientation_flip eps=0.01, holo_hitmap eps=0.11, dark_port eps=0.00018, dark_port eps=0.00023). A family-mode bug (the hologram's max-pixel p was treated as a calibrated p) was found after the first unseal. It is fixed, and the first pass is kept (`salt-*-FIRST-PASS.json`).

## Late entries 
- **inverted-oil tables identical (vbh1)** (virtual-bench inverted layer): EXPLAINED. Root cause: the first solver ignored viscosity in the damping term and used the same g; the exact-step solver (vbh2/vbh3) gives different tables and a Kapitza-like g scaling. Kept as a lesson: assert tables differ when parameters differ.
- **echo-box TR contrast non-monotonic** (virtual-bench echo box): EXPLAINED. Single-seed contrast is heavy-tailed; reported as mean +- sd over >= 20 seeds with a robust (median) contrast.
- **still-point = pressure null, not velocity null** (HEAT-LAYER twin): EXPLAINED. Use the in-phase pair for a velocity null (flows) and antiphase for a pressure null (droplet trapping).
- **moonlight shutter artifact template** (LUNAR): PENDING-BENCH. Anything tracking the shutter is thermal/light.
- **heat-spot excess motion** (HEAT-LAYER): PENDING-BENCH. Excess over the sum of known terms only.
- **excess sidebands at mode overlap** (MULTI-ECHO): PENDING-BENCH. Detune a mode: a real coupling disappears.
- **decay-rate fractional change** (DECAY-CONSTANCY): PENDING-BENCH. Dummy counter, radon, temperature controls.
- **accidental/echo pairs** (REVEAL + VETO): PENDING-BENCH. Fixed-gap pair rule plus aux veto; test veto channels for signal safety.
- **environmental glitch list** (VETO-CHANNELS): PENDING-BENCH. Log aux channels on every run (LIGO-style).
- **muon-tagged rig events** (WATER-CHERENKOV x CosmicWatch): PENDING-BENCH. Events that track the muon tag are cosmic; remove or study separately.
- **OAM sign-odd response (+l vs -l)** (TWISTED-LIGHT): PENDING-BENCH. Check plate swap, flip, handedness, polarization.
- **hydraulic gain-dependent drift** (HYDRAULIC-MAGNIFIER): PENDING-BENCH. Degas; log reservoir temperature.
- **Si photodiode blind above 1100 nm** (SENSOR-BAND): EXPLAINED. A zero response at 1450 nm is the band edge, not a null result; use InGaAs or thermopile.
- **Tier 4 licensed-lab tests** (partner lab): PENDING-PARTNER. Residuals from any partner-lab run enter this ledger with the same checks.

## Late entries II 
- **spin-locked material-dependent residual** (SPIN-MAG): PENDING-BENCH. Candidate only if material-dependent AND spin-locked with static cells clean; mis-modeled anisotropic eddy term can mimic it (flag prob 0.3-18%).
- **gyro weight change per rotor material** (SPIN gyro retest): PENDING-BENCH. Hayasaka-Takeuchi claim FRINGE/REFUTED; MDE 3.6e-7 (relative) in 1 h; both spin senses, dummy, vetoes.
- **spin-dependent force (magnetized minus demagnetized)** (SPIN spin-polarized): PENDING-BENCH. Home MDE ~2e5 x above the 1e-28 bound.
- **handedness-locked torque/response (chiral helix pair, L/R quartz)** (EdH-HELIX, PRISM-GRID): PENDING-BENCH. Survives ABBA swap only if real; magnetic in-phase leak 0.1-8500 x EdH depending on shielding.
- **forward/reversed impulse-response asymmetry** (TIME-REVERSAL): PENDING-BENCH. Floor 0.069 at 2% noise; 1e-3 splitting visible.
- **fluctuation-theorem slope deviation** (HOP-STATS): PENDING-BENCH. 3.2% MDE at 1e5 hops; calibration first.
- **pattern orientation bias near the Faraday edge** (EDGE-AMPLIFIER): PENDING-BENCH. Detects b ~ 0.1 mu only in the twin; amplifier of any bias.
- **optical refocus dependence on the audible cancel** (TRUE x CANCEL split-band): PENDING-BENCH. Predicted none.
- **pair-identity dependence of refocus (the vs random/Fibonacci)** (TRUE x CANCEL pair sweep): PENDING-BENCH. Blind-salted; only the model-residual counts.
- **color-specific refocus / recombination deficit** (PRISM, reverse prism): PENDING-BENCH. Beyond-geometry deficit only.
- **PRISM-GRID single-cell anomaly** (PRISM-GRID): PENDING-BENCH. 4 sigma salts missed; 6 sigma detected 95%.
- **SPR dip shift at lock-in beat** (GOLD-LAYER SPR): PENDING-BENCH. MDE 4.8e-7 RIU in 1000 s.
- **film noise excess beyond FDT** (GOLD-HISS): PENDING-BENCH. Cross-spectrum MDE 0.045 at 1000 s vs 0.41 single-amp.
- **non-cooling residual jiggle** (FEEDBACK-COOL): PENDING-BENCH. Support/readout noise first.
- **Casimir force modulation** (CASIMIR Tier 4): PENDING-PARTNER. Partner lab only.
- **bow angle / glory ring shift beyond n(T), size, oblateness** (RAINBOW): PENDING-BENCH. Angle precision 0.01 mrad = 4e-6 RIU; glory 1/x scaling not yet confirmed.
- **bow-like structure from opaque molten-metal droplet (Tier 4 control)** (RAINBOW Tier 4): PENDING-PARTNER. Named only.
- **sign-odd OAM scattering difference; phase-conjugate retrace deficit** (RAINBOW OAM / PC): PENDING-BENCH. Beyond captured fraction x reflectivity x loss.
- **resonance/splitting/lap-time shift beyond coupled-mode model** (CLOUD-LINK, LIGHT-ATOM-QUBIT, WGM carousel): PENDING-BENCH. Analog, not quantum.
- **excess Sagnac split; per-event split anomaly** (WGM-INTERFERE, SPLIT-CAPTURE): PENDING-BENCH. Heterodyne amplifies; a prism does not.
- **per-tooth split / non-reciprocity anomaly** (COMB-SPLIT, TOOTH-GATE): PENDING-BENCH. Look-elsewhere across teeth.
- **orbit statistics vs pilot-wave models** (walking droplets): PENDING-BENCH. Analog, not quantum.

## Late entries III 
- **sidereal amplitude after AM-aware fit; annual term** (every channel): PENDING-BENCH. Naive fit gives a FALSE 15-sigma sidereal term from a 30% envelope; separate only after >=1 year or with a turntable at a non-solar rate; annual = flag only.
- **home pseudo-magnetic-field excess vs GNOME public stations** (ALP spin coupling): PENDING-BENCH. Home 100x worse than GNOME-class; cross-check role only; no coupling limit.
- **frequency-ratio modulation droplet cavity vs Rb** (alpha drift): PENDING-BENCH. MDE 7e-8 to 7e-10; differential null only.
- **song-locked excess heating of drop/carousel particle** (CSL): PENDING-BENCH. CSL prediction 7-16+ orders below floor; any residual is a leak first.
- **candle-pair synchronization shift under song/spin/light** (flames): PENDING-BENCH. Needs sham, no-song and draught-shield controls; coupling parameters assumed.
- **thermal rectification / cloak leakage change under song** (thermal diode/cloak): PENDING-BENCH. Home MDE 1e-3 rectification; cloak steady conduction only.
- **song-locked thermoacoustic temperature difference** (thermoacoustics): PENDING-BENCH. Sign must flip with stack-orientation swap; MDE 0.06 mK statistical.
- **song-locked Leidenfrost lifetime/ratchet speed** (Leidenfrost): PENDING-BENCH. A/B silent vs song randomized; water only at home; oil lab tier.
- **spin-temperature relaxation with rotation** (nuclear spin temperature (lab)): PENDING-PARTNER. Bench Barnett polarization 4e-12; partner-lab test only.

## Late entries IV 
- **Slichter triplet lines beyond surrogate null** (SLICHTER-SEARCH (public proxy)): PUBLIC-DATA-NULL. Null on proxy (p 0.77); not an IGETS result.
- **quake syzygy excess vs tidal stress** (CELESTIAL-LINEUP): PUBLIC-DATA-NULL. Best local p 0.0042 over 42 trials, global ~0.18.
- **BAO w0-wa preference** (COSMIC-SONG): PUBLIC-DATA-CONTEXT. Approx compressed CMB gives 2.1 sigma vs DESI 3.1 sigma: approximation, not replication.
- **RAR halo vs MOND chi2** (SPARC): PUBLIC-DATA-CONTEXT. Halo fits beat MOND here; known debate.
- **BAO scale dipole / redshift evolution** (BAO-ISOTROPY): PENDING-DATA. Forecast only; per-cap measurements pending.
- **E-odd magnetic field in spin channels** (ELECTRIC-KEY): PENDING-BENCH. 1 fT E-odd B = 3e-23 e cm for a free electron.
- **oil/Faraday tray ripple spacing under E-field/heat quench** (SAKHAROV-ANALOG): PENDING-BENCH. ANALOG, not quantum.
- **noise-variance modulation locked to schedule** (NOISE-AS-SIGNAL): PENDING-BENCH. MDE 0.41 percent; flag-not-delete.
- **excess cross-channel correlation beyond HD / zero-lag common mode** (PULSAR-LINK): PENDING-DATA. FRINGE; real NANOGrav test PENDING.
- **response of B at lag after sealed drive of A** (DRIVE-RESPONSE hidden coupling): PENDING-BENCH. FRINGE; zero-lag not separable from pickup at 1 kHz.
- **conditioned statistics under drive / Sorkin parameter** (SHADOW-SEARCH): PENDING-BENCH. FRINGE; home floor ~6e-3.
- **sidereal vs solar vs annual modulation of a drive response** (preferred-frame): PENDING-BENCH. FRINGE; AM-aware fit needed.
- **phase-lock beyond twin/noise model, transfer ratio** (LOCKSTEP): PENDING-BENCH. FRINGE; PLV alone insufficient.
- **walker B trajectory vs lag after nudging A** (WALKER-DRIVE): PENDING-BENCH. ANALOG, not quantum; template generator.
- **odd-in-current vs even-in-current response** (COIL-LOOP): PENDING-BENCH. Matched-power heater control required.
- **GW/GRB/flare superposed-epoch stack, post-arrival and PRE-arrival** (COSMIC-PUSH): PENDING-DATA. FRINGE precursor window; real stack PENDING; flares are positive controls.
- **tidal redshift Sun/Moon ratio 2.18, phases** (TUG-OF-WAR): PENDING-PARTNER. Clock at 1e-17 floor needed: lab/partner only.
- **cross-network coincidence beyond independence** (GLOBAL-NET): PENDING-DATA. Floor ~5e-7 per year for 4 networks, not independent.

## Late entries V 
- **sideband/ring pattern at 2x drive of a seesawing dent** (DENT-SEESAW (analog)): PENDING-BENCH. ANALOG, not quantum.
- **near-field Newtonian line at drive harmonics near a sensor** (DENT-SEESAW lab): PENDING-PARTNER. Lab GW strain 1e-43 to 1e-39 not detectable.
- **replay residual hot spot** (BAO-REWIND): PENDING-DATA. Injected anomaly not recovered in the twin; real BOSS reconstruction PENDING.
- **outer-slope/RAR residual vs external field or tide** (SPIN-TIMING / BIG-WAVE): PUBLIC-DATA-NULL. Null: global p 0.27/0.30.
- **pulsar Pdot sky dipole** (SPIN-TIMING pulsar): PUBLIC-DATA-CONTEXT. FRINGE; dipole appears only with GC pulsars: systematic.
- **golden-ratio coincidence** (SPIN-TIMING golden-ratio): PUBLIC-DATA-NULL. NUMEROLOGY TEST; global p 0.455.
- **soliton core in SPARC rotation curves** (WAVE-DM-RIDE): PUBLIC-DATA-CONTEXT. Simplified prescription not favoured.
- **axion-photon line in a cavity at the haloscope frequency** (MINI-HALOSCOPE): PENDING-BENCH. Home g floor ~4e4 x KSVZ: demo only.
- **lensing RAR vs EG/MOND** (EMERGENT-SPACE): PUBLIC-DATA-CONTEXT. Models not distinguished; hot gas flips the order.
- **visibility loss vs tag distinguishability** (CLOCK-ENTANGLE (analog)): PENDING-BENCH. ANALOG, not quantum.
- **entangling phase of two mesoscopic masses** (CLOCK-ENTANGLE GIE (lab)): PENDING-PARTNER. Method only.
- **shared cross-spectrum / shared variance bursts between independent channels** (QUANTUM-FISSION (FRINGE)): PENDING-BENCH. FRINGE; independent chains + shielded third channel + one-arm injection required.
- **energy-dependent random blur of GRB photons** (QUANTUM-FISSION GRB): PENDING-DATA. Photon lists PENDING; Fermi bound already tight for linear shifts.
