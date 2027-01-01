# DISCOVERY-RANKING 

Credit: the project, with the AI assistant review (project-tooling). Twin/analysis scoring only. **No score is a probability of new physics**; they are relative weights built from stated, mostly judgement-based inputs (`p_prior`, `S`, `R`) and twin results (`D`). Partner-lab and Tier-4 rows are in the sealed PRIVATE-LAYER, not here.

Formula: `DC = p_prior x S x D x (1 - R)`; per-$ index `DC / (cost/1000 + 0.05)`; per-hour index `DC / (hours/100)`; combined `DC / sqrt(cost_k x hours/100)`.

Axis tags: **gravity**, **light** (strongest, project), **heat-cold** = amplifier / noise-control modifier (no extra score), **other** (spin, EM, statistics, public-data analyses). Ties (within 20 percent of the combined index) go to gravity, then light.

![ranking](DISCOVERY-RANKING.png)

| rank | module | axis | tier | cost | hours | S | D | R | p_prior | DC | DC per k$ | DC per 100 h | basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | SPARC RAR fits (public) | other | data | $0 | 30 | 0.10 | 1.00 | 0.50 | 0.0100 | 5.00e-04 | 1.00e-02 | 1.67e-03 | cored/NFW fit better than MOND in chi2 (D,i priors); known debate |
| 2 | EMERGENT-SPACE weak-lensing RAR (KiDS-1000, public) | other | data | $0 | 60 | 0.30 | 1.00 | 0.70 | 0.0050 | 4.50e-04 | 9.00e-03 | 7.50e-04 | EG vs MOND dBIC +10 (MOND favoured) with hot gas off, sign flips with hot gas: baryon-budget systematics dominate |
| 3 | WAVE-DM-RIDE soliton+NFW vs NFW/Burkert/MOND (SPARC) | other | data | $0 | 60 | 0.30 | 0.90 | 0.50 | 0.0030 | 4.05e-04 | 8.10e-03 | 6.75e-04 | simplified soliton prescription: dBIC +1.7e3 to +3.9e3 vs NFW (m22 grid), Burkert -9e2: not favoured; granule heating PENDING |
| 4 | LIGHT-DRIVEN-DE / REACTION / DOWNHILL / BALANCE-RIPPLE DE kernels (public DESI+SNe+CMB) | light | data | $0 | 60 | 0.60 | 1.00 | 0.50 | 0.0010 | 3.00e-04 | 6.00e-03 | 5.00e-04 | HYPOTHESIS: best dBIC +5.35 vs LCDM (SFR-rate), all kernels disfavoured; shifted/shuffled null global p 0.22 |
| 5 | SPARC outer slope / RAR vs environment (BIG-WAVE) | other | data | $0 | 50 | 0.30 | 0.88 | 0.60 | 0.0030 | 3.17e-04 | 6.34e-03 | 6.34e-04 | null: max-statistic global p 0.27 / 0.30; power ~88 percent at 0.05 dex per sigma |
| 6 | DARK-GEARS interacting DM-DE (energy + momentum transfer) + 4 hybrids | gravity | data | $0 | 60 | 0.30 | 1.00 | 0.60 | 0.0020 | 2.40e-04 | 4.80e-03 | 4.00e-04 | xi 95% [-0.02, 0.08] (approximation-driven); dark-scattering A at w=-0.9 upper ~0.5 (~10 b/GeV); no hybrid beats its parts |
| 7 | BOUNCE low-l cutoff (CAMB, approx low-l likelihood) | gravity | data | $0 | 40 | 0.60 | 1.00 | 0.70 | 0.0010 | 1.80e-04 | 3.60e-03 | 4.50e-04 | dchi2 10.47, p_global ~0.001 fixed-amp (0.01 free-amp); approximate likelihood + known low-l deficit |
| 8 | SLICHTER-SEARCH (public seismometer+pressure proxy) | gravity | data | $0 | 80 | 0.10 | 1.00 | 0.50 | 0.0050 | 2.50e-04 | 5.00e-03 | 3.13e-04 | null so far: splitting-law p=0.77; bound ~0.2-0.5 nm/s2 (proxy, not IGETS) |
| 9 | ORIENTATION-FLIP (tilt/g-tied separation) | gravity | home | $45 | 30 | 0.50 | 1.00 | 0.60 | 0.0010 | 2.00e-04 | 2.11e-03 | 6.67e-04 | MDE 0.017 stated, x2.6 inflated |
| 10 | TIDE-CAL + lunar-phase residual | gravity | home | $150 | 120 | 0.50 | 0.95 | 0.50 | 0.0020 | 4.75e-04 | 2.37e-03 | 3.96e-04 | known tide injected; residual = candidate; ocean-loading floor |
| 11 | CCC tree-rings ring search (Planck SMICA) | gravity | data | $0 | 40 | 0.60 | 0.70 | 0.40 | 0.0005 | 1.26e-04 | 2.52e-03 | 3.15e-04 | 0 rings at z<-3 (sims 0.43); p_global 0.987; twin recovers 0.7 at f=0.5 |
| 12 | CLACKER anti-phase DE/matter exchange | gravity | data | $0 | 30 | 0.50 | 1.00 | 0.60 | 0.0005 | 1.00e-04 | 2.00e-03 | 3.33e-04 | anti vs in-phase vs none, BIC; see clacker_cosmo.json |
| 13 | PUMP-ECHO peaked/broken primordial GW spectra vs NG15 | gravity | data | $0 | 20 | 0.10 | 1.00 | 0.60 | 0.0020 | 8.00e-05 | 1.60e-03 | 4.00e-04 | free-slope SMBHB power law preferred by BIC; Afzal et al. 2023 did the full analysis |
| 14 | oil laser lever (song-locked) | light | home | $60 | 40 | 0.50 | 1.00 | 0.60 | 0.0010 | 2.00e-04 | 1.82e-03 | 5.00e-04 | stated MDE 0.035, x2.56 |
| 15 | CELESTIAL-LINEUP quakes vs lunar/syzygy (public) | gravity | data | $0 | 40 | 0.30 | 1.00 | 0.70 | 0.0010 | 9.00e-05 | 1.80e-03 | 2.25e-04 | best local p=0.004 over 42 trials (global ~0.18): null |
| 16 | HILL-RESET cyclic/bounce scoring vs r, n_s (+ LiteBIRD forecast) | gravity | data | $0 | 10 | 0.30 | 0.10 | 0.30 | 0.0020 | 4.20e-05 | 8.40e-04 | 4.20e-04 | ekpyrotic/cyclic r negligible: LiteBIRD r > ~0.002 would rule out |
| 17 | dark port / still point | light | home | $125 | 60 | 0.50 | 1.00 | 0.60 | 0.0010 | 2.00e-04 | 1.14e-03 | 3.33e-04 | MDE 3.5e-4 |
| 18 | BAO w0-wa reproduction (public) | other | data | $0 | 40 | 0.02 | 1.00 | 0.50 | 0.0100 | 1.00e-04 | 2.00e-03 | 2.50e-04 | BAO+approx CMB 2.1 sigma vs DESI 3.1 sigma (full CMB): cannot improve on the collaboration |
| 19 | GW-PATCH NG15 anisotropy x 2MRS / CMB dipole | gravity | data | $0 | 10 | 0.05 | 1.00 | 0.50 | 0.0010 | 2.50e-05 | 5.00e-04 | 2.50e-04 | digitized maps; all p > 0.37; Sidak 0.94 |
| 20 | SORKIN triple-slit (Born rule) | light | home | $175 | 50 | 0.10 | 1.00 | 0.60 | 0.0030 | 1.20e-04 | 5.33e-04 | 2.40e-04 | home kappa floor ~6e-3 (detector nonlinearity) vs 3e-5 / 2e-3 published |
| 21 | COIL-LOOP odd/even (spin vs heat) | heat-cold | home | $140 | 40 | 0.50 | 1.00 | 0.60 | 0.0005 | 1.00e-04 | 5.26e-04 | 2.50e-04 | odd part = magnetic, even = Joule heat; modifier |
| 22 | HEAT-CONTROL thermal diode/cloak (modifier) | heat-cold | home | $195 | 60 | 0.50 | 1.00 | 0.50 | 0.0005 | 1.25e-04 | 5.10e-04 | 2.08e-04 | rectification MDE 1e-3 |
| 23 | thermoacoustic stack + Rijke (modifier) | heat-cold | home | $235 | 60 | 0.50 | 1.00 | 0.50 | 0.0005 | 1.25e-04 | 4.39e-04 | 2.08e-04 | MDE 0.06 mK stat; known physics |
| 24 | BAO-ISOTROPY forecast (public tables) | other | data | $0 | 40 | 0.05 | 0.50 | 0.60 | 0.0050 | 5.00e-05 | 1.00e-03 | 1.25e-04 | direction test PENDING per-cap measurements; dipole MDE 2.2 percent |
| 25 | JET-MAGNET alignments (catalogs PENDING) | other | data | $0 | 60 | 0.30 | 1.00 | 0.60 | 0.0005 | 6.00e-05 | 1.20e-03 | 1.00e-04 | twin power 1.0 at N=1000, f=0.3; real data pending |
| 26 | SPIN turntable + SPIN-MAG samples | gravity | home | $450 | 120 | 0.50 | 0.98 | 0.60 | 0.0010 | 1.96e-04 | 3.92e-04 | 1.63e-04 | spin matrix 98 percent at eps=8 sigma |
| 27 | NUCLEAR-HAND Th-229/Sr ratio drift (projection) | other | data | $0 | 20 | 0.02 | 1.00 | 0.50 | 0.0030 | 3.00e-05 | 6.00e-04 | 1.50e-04 | 1-yr repeat ~700x weaker than Filzinger 2023 |
| 28 | SPIN-TIMING galaxy spin axes vs web/BAO (public catalogs) | other | data | $0 | 60 | 0.10 | 0.50 | 0.70 | 0.0030 | 4.50e-05 | 9.00e-04 | 7.50e-05 | real spin catalogs PENDING; handedness claims DISPUTED (Longo 2011; Shamir) |
| 29 | GOLD-HISS cross-spectrum | light | home | $275 | 80 | 0.50 | 0.90 | 0.60 | 0.0005 | 9.00e-05 | 2.77e-04 | 1.13e-04 | cross estimate unbiased, 1.4x better than auto |
| 30 | SHADOW-SEARCH conditioned statistics + preferred frame | other | home | $25 | 60 | 0.50 | 1.00 | 0.70 | 0.0003 | 4.50e-05 | 6.00e-04 | 7.50e-05 | FRINGE; sidereal AM-aware fit needs >= 1 yr or a turntable |
| 31 | candle pair / Leidenfrost covered plate (modifier) | heat-cold | home | $100 | 40 | 0.50 | 0.90 | 0.70 | 0.0003 | 4.05e-05 | 2.70e-04 | 1.01e-04 | known acoustic/draught forcing dominates |
| 32 | MAG-WEB seed-vs-primordial budget | other | data | $0 | 30 | 0.50 | 0.10 | 0.50 | 0.0010 | 2.50e-05 | 5.00e-04 | 8.33e-05 | prediction/budget only: jets fill 5-20% vs >=60% needed |
| 33 | COSMIC-PUSH superposed epoch (GW/GRB/flares) | other | data | $50 | 120 | 0.50 | 0.90 | 0.70 | 0.0005 | 6.75e-05 | 6.75e-04 | 5.63e-05 | real-data stack PENDING; ~0.5 bin-sigma per event MDE at N=90 (twin) |
| 34 | SHADOW-GRAVITON bigravity oscillation vs sirens | gravity | data | $0 | 10 | 0.02 | 1.00 | 0.50 | 0.0010 | 1.00e-05 | 2.00e-04 | 1.00e-04 | mixing unconstrained by 2 summary sirens |
| 35 | COMB-SPLIT / TOOTH-GATE (generic boxcar) | light | lab | $1,200 | 250 | 0.30 | 0.90 | 0.60 | 0.0020 | 2.16e-04 | 1.73e-04 | 8.64e-05 | splitting MDE 3190 Hz (1 h) |
| 36 | LATTICE-CHECK (Auger cubic alignment; simulation-hypothesis test) | other | data | $0 | 30 | 0.10 | 1.00 | 0.40 | 0.0003 | 1.80e-05 | 3.60e-04 | 6.00e-05 | FRINGE: p 0.35, f UL ~0.2; twin power 0.98 at f=0.3 |
| 37 | MOON-SONG (Apollo 12 + deep-moonquake periodicity) | gravity | data | $0 | 40 | 0.30 | 0.50 | 0.70 | 0.0003 | 1.35e-05 | 2.70e-04 | 3.38e-05 | tidal peaks explained; line detector false-flags 3/8 |
| 38 | GRB 090510 band lags (foam reverse) | light | data | $0 | 30 | 0.02 | 1.00 | 0.70 | 0.0020 | 1.20e-05 | 2.40e-04 | 4.00e-05 | E_QG,1 > 3.0e17 GeV (0.025 E_P) vs published 1.2 E_P; lag intrinsic |
| 39 | DECAY-CONSTANCY (KCl, home) | other | home | $175 | 200 | 0.10 | 1.00 | 0.60 | 0.0020 | 8.00e-05 | 3.56e-04 | 4.00e-05 | stat MDE 2.3e-4 (annual); Pomme null; Jenkins-Fischbach disputed |
| 40 | QUANTUM-FISSION GRB energy-dependent timing/blur (public, photons PENDING) | other | data | $0 | 40 | 0.10 | 0.80 | 0.60 | 0.0005 | 1.60e-05 | 3.20e-04 | 4.00e-05 | bound E_QG,1 > 1.2 E_Planck (Fermi 2009) already; real photon lists PENDING |
| 41 | EdH-HELIX chiral torque | gravity | home | $500 | 150 | 0.50 | 0.95 | 0.70 | 0.0005 | 7.13e-05 | 1.30e-04 | 4.75e-05 | ABBA recovers 0.4 as 0.416 |
| 42 | FUEL-CYCLE BH energy ledger + rhythm check | gravity | data | $0 | 20 | 0.30 | 0.10 | 0.50 | 0.0005 | 7.50e-06 | 1.50e-04 | 3.75e-05 | 84-96% of accreted energy locked in BHs; rhythm vs BALANCE-RIPPLE p ~0.46 |
| 43 | LPI-ANNUAL home demo (dissimilar clocks) | gravity | home | $400 | 150 | 0.02 | 1.00 | 0.70 | 0.0100 | 6.00e-05 | 1.33e-04 | 4.00e-05 | home beta MDE ~115 (1 mK) vs published bounds many orders tighter |
| 44 | PRISM-GRID | light | home | $650 | 100 | 0.50 | 0.60 | 0.60 | 0.0005 | 6.00e-05 | 8.57e-05 | 6.00e-05 | 4-sigma blind salt MISSED; detection 75 percent at 5 sigma |
| 45 | LOCKSTEP (PLV + kick transfer) | other | home | $150 | 60 | 0.50 | 1.00 | 0.80 | 0.0003 | 3.00e-05 | 1.50e-04 | 5.00e-05 | FRINGE; transfer ratio separates coupling from common-source pickup |
| 46 | gyro-weight retest (earlier claims not replicated) | gravity | home | $400 | 100 | 0.50 | 0.90 | 0.70 | 0.0003 | 4.05e-05 | 9.00e-05 | 4.05e-05 | FRINGE: weight anomaly claims unreplicated |
| 47 | DRIVE-RESPONSE (sealed schedule, lag scan) | other | home | $150 | 80 | 0.50 | 1.00 | 0.80 | 0.0003 | 3.00e-05 | 1.50e-04 | 3.75e-05 | FRINGE; coupling MDE 0.011 noise sd per unit drive (white); 1/f x2.7; zero-lag cannot be separated from pickup at 1 kHz |
| 48 | ALP narrowband home fluxgate + GNOME cross-check | other | home | $750 | 150 | 0.02 | 1.00 | 0.60 | 0.0100 | 8.00e-05 | 1.00e-04 | 5.33e-05 | 100x worse than a GNOME sensor; 5-sigma global 1.3 pT (1 h) |
| 49 | LPI-ANNUAL / CLOCK-MOVE lab clocks | gravity | lab | $55,000 | 1500 | 0.30 | 0.90 | 0.50 | 0.0100 | 1.35e-03 | 2.45e-05 | 9.00e-05 | lab beta MDE 3e-7 with 1e-17 floor (projection) |
| 50 | PULSAR Pdot sky dipole (ATNF, Shklovskii + Galactic corrected) | other | data | $0 | 40 | 0.10 | 0.90 | 0.70 | 0.0003 | 8.10e-06 | 1.62e-04 | 2.03e-05 | FRINGE; non-GC millisecond dipole p 0.64, normal 0.15; with globular-cluster pulsars p 0.003 = systematic |
| 51 | MINI-HALOSCOPE (COIL-LOOP field + cavity), demo/upper limit | light | home | $950 | 80 | 0.02 | 1.00 | 0.60 | 0.0050 | 4.00e-05 | 4.00e-05 | 5.00e-05 | g 5-sigma ~1.4e-10 /GeV (1 week) ~ 4e4 x above the KSVZ line (memory relation); benchmark-class rig 0.14x: demo only |
| 52 | BAO-REWIND rewind/replay residual (public mocks; real BOSS PENDING) | other | data | $0 | 100 | 0.05 | 0.30 | 0.60 | 0.0020 | 1.20e-05 | 2.40e-04 | 1.20e-05 | injected +50 percent sphere NOT recovered (z 1.8 at the true centre); residual tails non-Gaussian; BOSS catalog+randoms staged, reconstruction PENDING |
| 53 | STEADY-STREAM (GRACE-FO LRI lines; real data PENDING) + LISA forecast | light | data | $0 | 50 | 0.50 | 0.10 | 0.60 | 0.0003 | 6.00e-06 | 1.20e-04 | 1.20e-05 | twin only; GRACE-FO L1B behind Earthdata login |
| 54 | MULTI-ECHO / WGM cavity (alpha-drift differential null) | light | lab | $550 | 200 | 0.02 | 1.00 | 0.60 | 0.0050 | 4.00e-05 | 6.67e-05 | 2.00e-05 | alpha-drift MDE 7e-8..7e-10 vs published ~1e-16-class |
| 55 | HIDDEN-COUNT + WHEEL-RATIO + GHOST-PASS + RECIPROCAL-VIEW (mirror sector counts/ratios) | other | data | $0 | 60 | 0.30 | 0.10 | 0.50 | 0.0005 | 7.50e-06 | 1.50e-04 | 1.25e-05 | prediction vs published Neff/BBN/cluster bounds; N=8/12 hidden bosons need T'/T < ~0.3-0.4 |
| 56 | BOUNCE-BACK-GRAVITY (LLR EP/Yukawa context + twin) | gravity | data | $0 | 30 | 0.02 | 1.00 | 0.50 | 0.0003 | 3.00e-06 | 6.00e-05 | 1.00e-05 | twin reproduces LLR EP order of magnitude after one calibration parameter |
| 57 | WAVE-RIDE GRB periodicity + GW timing | light | data | $0 | 20 | 0.02 | 1.00 | 0.60 | 0.0003 | 2.40e-06 | 4.80e-05 | 1.20e-05 | expected GR timing modulation ~1e-26 s: undetectable; periodicity scan is a systematics check |
| 58 | TWISTED-LIGHT A/B/C | light | home | $165 | 60 | 0.50 | 0.10 | 0.70 | 0.0005 | 7.50e-06 | 3.49e-05 | 1.25e-05 | prediction only (no estimator in the twin) |
| 59 | INFLATION-PUMP + RECYCLE + BOUNCE helicity tests | other | data | $0 | 30 | 0.10 | 0.05 | 0.50 | 0.0010 | 2.50e-06 | 5.00e-05 | 8.33e-06 | EB hint degenerate; blazar Q unconfirmed; no BIC discrimination |
| 60 | GOLDEN-RATIO numerology test (window-scan null) | other | data | $0 | 20 | 0.10 | 1.00 | 0.80 | 0.0001 | 2.00e-06 | 4.00e-05 | 1.00e-05 | NUMEROLOGY TEST; global p 0.455 null; resonance caveat |
| 61 | GOLD-LAYER / SPR | light | home | $375 | 80 | 0.50 | 0.10 | 0.70 | 0.0005 | 7.50e-06 | 1.76e-05 | 9.38e-06 | prediction only |
| 62 | ELECTRIC-KEY home E-reversal systematic check | other | home | $100 | 40 | 0.02 | 1.00 | 0.70 | 0.0005 | 3.00e-06 | 2.00e-05 | 7.50e-06 | MDE 5-sigma E-odd B 16 fT (1e5 s); free-electron EDM is 7 orders above the bound: systematics only |
| 63 | DENT-SEESAW near-field Newtonian line (lab, ETH-style) | gravity | lab | $17,500 | 400 | 0.30 | 0.90 | 0.50 | 0.0005 | 6.75e-05 | 3.85e-06 | 1.69e-05 | quadrupole GW strain 1e-43 to 1e-39 (15-20 orders below LIGO scale); only near-field Newtonian dynamic gravity is measurable |
| 64 | PULSAR-LINK (NANOGrav) | other | data | $0 | 60 | 0.02 | 0.50 | 0.60 | 0.0003 | 1.20e-06 | 2.40e-05 | 2.00e-06 | FRINGE; pair-correlation (Hellings-Downs) real-data test NOT done (needs raw TOAs + enterprise); free-spectrum fits of EPTA/IPTA/PPTA done separately |
| 65 | CLOCK-ENTANGLE / GIE lab (method only) | gravity | lab | $2,750,000 | 3000 | 0.30 | 0.50 | 0.50 | 0.0050 | 3.75e-04 | 1.36e-07 | 1.25e-05 | entangling phase 0.2-4 rad for chosen 1e-14 kg, 1 s; beyond demonstrated mesoscopic coherence |
| 66 | QUANTUM-FISSION bench cross-spectrum + burst co-modulation (FRINGE) | gravity | home | $900 | 150 | 0.02 | 1.00 | 0.80 | 0.0003 | 1.20e-06 | 1.26e-06 | 8.00e-07 | FRINGE; home floor ~1e17 x the Planck PSD, Holometer ~1e7 x better; shared pickup is the false-positive risk |
| 67 | LIMB-LOCK (limb beam; COSMIC-2 first look) | light | data | $0 | 40 | 0.02 | 0.10 | 0.90 | 0.0003 | 6.00e-08 | 1.20e-06 | 1.50e-07 | GR signal 2.8e-9 rad, GNSS-RO noise ~1e-5: not usable; twin idealised |
| 68 | DENT-SEESAW analog tank (dent as effective metric, quadrupole seesaw) | gravity | home | $275 | 60 | 0.00 | 0.80 | 0.50 | 0.0000 | 0.00e+00 | 0.00e+00 | 0.00e+00 | ANALOG, not quantum: educational; no emission without forcing; lab GW strain below any detector |
| 69 | GRAVITON-TRAP / SPLIT-TIMING bench twins (demo only) | gravity | home | $0 | 20 | 0.00 | 1.00 | 0.50 | 0.0000 | 0.00e+00 | 0.00e+00 | 0.00e+00 | DEMO ONLY: design/forecast, no hardware |
| 70 | CLOCK-ENTANGLE home fiber analog (polarisation tag, delay) | light | home | $200 | 40 | 0.00 | 1.00 | 0.40 | 0.0000 | 0.00e+00 | 0.00e+00 | 0.00e+00 | ANALOG, not quantum: classical optics gives the same visibility algebra |
| 71 | SANDAGE-LOEB redshift drift (method only) | other | data | $0 | 10 | 0.02 | 0.00 | 0.50 | 0.0000 | 0.00e+00 | 0.00e+00 | 0.00e+00 | method only; ESPRESSO limit ~2 orders above the LCDM drift |
| 72 | SAKHAROV-ANALOG oil tray | other | home | $140 | 60 | 0.00 | 1.00 | 0.30 | 0.0000 | 0.00e+00 | 0.00e+00 | 0.00e+00 | ANALOG only: educational/outreach, no new physics |
| 73 | WALKER-DRIVE template | other | home | $400 | 120 | 0.00 | 0.00 | 0.50 | 0.0000 | 0.00e+00 | 0.00e+00 | 0.00e+00 | ANALOG template generator, not an emergent sim |
| 74 | DTC / NMR time-crystal analog | other | home | $0 | 20 | 0.50 | 1.00 | 0.30 | 0.0000 | 0.00e+00 | 0.00e+00 | 0.00e+00 | ANALOG: scores 0 for new physics by construction |
| 75 | MIRROR-LIGHT LSW twin + MIRROR-STARS Gaia feasibility | other | data | $0 | 10 | 0.00 | 1.00 | 0.40 | 0.0000 | 0.00e+00 | 0.00e+00 | 0.00e+00 | LSW twin calibrated (floor + shape below 0.7 meV) to ALPS I Fig. 5; Gaia feasibility only; no hit |
| 76 | MINI-INFLATE ring-BEC twin (ANALOG) | other | home | $0 | 10 | 0.00 | 1.00 | 0.30 | 0.0000 | 0.00e+00 | 0.00e+00 | 0.00e+00 | ANALOG: scores 0 for new physics by construction |
| 77 | CLACKER Newton's cradle / FPUT analog | other | home | $0 | 10 | 0.50 | 1.00 | 0.20 | 0.0000 | 0.00e+00 | 0.00e+00 | 0.00e+00 | ANALOG: energy cycles, never grows; drive needed against damping |

## Foundations (required for every build, not ranked as discoveries)

- **NOISE-AS-SIGNAL ledger (raw archive, PSD/Allan, variance lock-in, flag-never-delete)** (all, home, ~$0-0, ~40 h): MDE 0.41 percent variance modulation (60 d, ideal); deletion removes common-mode correlation, flagging keeps it
- **BLIND-INJECTION (sealed key, hashed)** (all, home, ~$0-0, ~30 h): rehearsal: 0 false alarms / 356 background trials, efficiency 100 percent at >= 1x effective MDE
- **KNOWN-FAINT reference + TIDE-CAL calibration injection** (gravity, home, ~$100-200, ~60 h): gate for every session
- **Sagnac gyro Earth-rate demo** (light, home, ~$100-300, ~40 h): 6600 sigma Earth-rate demo (calibration)

## Honest reading
- Almost every score is tiny because the priors are small and many modules are far weaker than published bounds (S 0.02-0.1: ALP, alpha drift, LPI home, Sorkin home, BAO reproduction, SLICHTER proxy).
- Rows with S = 0.5 are exploratory: no published bound exists, so a clean null is a new (if weak) bound, but the chance that it is more than a systematic is small.
- Data-only modules (no hardware) rank high per $ and per hour simply because they cost nothing; several are nulls already (SLICHTER proxy, CELESTIAL-LINEUP, BAO-ISOTROPY pending).
- ANALOG rows (SAKHAROV-ANALOG, WALKER-DRIVE) score 0 for new physics by construction.
- FRINGE rows (DRIVE-RESPONSE, LOCKSTEP, SHADOW-SEARCH, PULSAR-LINK, COSMIC-PUSH pre-arrival window, gyro-weight) carry the lowest priors.
- Inputs R and p_prior are judgement; D and many S come from the twin JSONs (cited in the csv `source` column). The ranking changes if you change them; see `discovery_ranking.csv`.
