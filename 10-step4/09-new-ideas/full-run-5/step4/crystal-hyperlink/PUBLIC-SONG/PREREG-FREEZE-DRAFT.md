# PREREG-FREEZE (OSF-style) for the TOP-5 home tests, 

**STATUS: DRAFT, NOT posted.** Nothing has been registered anywhere. Twins cannot prove physics; every sensitivity number below is a twin or an assumption. Credit: the project, with the AI assistant review (project-tooling).

## 0. What is frozen before the first bench data are analysed
Hypotheses, estimators, thresholds, blind-salting procedure, stop rules, vetoes, the look-elsewhere count, and the hashes of the sealed keys (section 6). Changes after the freeze are logged as deviations, never overwritten.

## 1. Hypotheses (TOP-5 home tests, from DISCOVERY-RANKING)
1. **ORIENTATION-FLIP (tilt/g-tied separation)** (gravity). H0: the song-locked channel equals the calibrated known-faint model plus the measured noise; H1: a residual of the stated, signed form survives all vetoes. Twin basis: MDE 0.017 stated, x2.6 inflated.
2. **TIDE-CAL + lunar-phase residual** (gravity). H0: the song-locked channel equals the calibrated known-faint model plus the measured noise; H1: a residual of the stated, signed form survives all vetoes. Twin basis: known tide injected; residual = candidate; ocean-loading floor.
3. **oil laser lever (song-locked)** (light). H0: the song-locked channel equals the calibrated known-faint model plus the measured noise; H1: a residual of the stated, signed form survives all vetoes. Twin basis: stated MDE 0.035, x2.56.
4. **dark port / still point** (light). H0: the song-locked channel equals the calibrated known-faint model plus the measured noise; H1: a residual of the stated, signed form survives all vetoes. Twin basis: MDE 3.5e-4.
5. **SORKIN triple-slit (Born rule)** (light). H0: the song-locked channel equals the calibrated known-faint model plus the measured noise; H1: a residual of the stated, signed form survives all vetoes. Twin basis: home kappa floor ~6e-3 (detector nonlinearity) vs 3e-5 / 2e-3 published.

Ties are resolved gravity first, then light; heat-cold items are modifiers (noise control), not hypotheses.

## 2. Analysis plan (per test)
- Raw streams archived in full before any processing (immutable copy, hash recorded daily).
- Estimator = the one used in the twin (pipeline_check), with the AM-aware sidereal fit where a sidereal term is tested, and the KNOWN-FAINT reference injected and recovered in the same session before any science run.
- Effective MDE = stated MDE x the measured 1/f inflation (2.5-3x in the twin); no claim below it.
- Local significance is converted to global with the trials count in LOOK-ELSEWHERE: **15063 trials; discovery = 5 sigma global, local z 6.6; evidence = 3 sigma global, local z 5.2**; ALP family separate (360000 bins).
- Controls: ABBA phase reversal, orientation flip, silent-song A/B, dummy load, KCl-only / non-toxic samples at home.

## 3. Blind salting and BLIND-INJECTION
- Fake signals (amplitude, lag, channel and on/off) are drawn by RNG into the bench and twin streams by a person other than the analyst (or by a sealed script); the **answer key is sealed in the private layer** and **only its SHA-256 is published here** (section 6). Efficiency and false-alarm rates are measured on the salted data BEFORE unblinding (twin rehearsal: 0 false alarms in 356 background trials; efficiency 45 to 100 percent between 0.5x and 1x effective MDE, mid-range steep).
- Unblind only after the frozen detection list is hashed (section 6) and the stop rule is met.

## 4. Stop rules and vetoes
- Stop at the pre-set N sessions (>= 3) or the pre-set date, whichever is later; no optional stopping on a good-looking p-value. Sidereal/annual tests require >= 1 year or a turntable at a non-solar rate.
- Vetoes (mains, door/vibration, temperature step, laser mode hop, logger glitch, ...) **FLAG only; flagged data are never deleted**. Both the flagged-set and the unflagged-set results are reported. (Twin: deleting vetoed stretches reduced common-mode SNR 72 to 9.8, while the flag-and-analyse analysis recovered it, SNR 29.)

## 5. NOISE-AS-SIGNAL
Noise is kept and analysed as a science channel: all raw streams archived; per-channel PSD, Allan deviation, drift and noise variance are logged every session; the cross-channel common-noise search (Hellings-Downs-style template where sensors are separated; zero-lag common-mode otherwise) is part of the registered analysis (Penzias & Wilson 1965 and Holometer as precedents; NANOGrav 2023 for the template). Lock-in on noise variance is a registered test with its own look-elsewhere count.

## 6. COSMIC-PUSH and sealed random schedules
- COSMIC-PUSH: event times (GW from GWOSC catalogs, Fermi GBM GRBs, GOES flares) are public; the post-arrival (lag scan 0 to +1 h) and PRE-arrival (FRINGE, -1 h to 0) windows, the channel list, and the scrambled-time null (>= 1000 scrambles) are frozen. Real-data stacks are PENDING; flares are positive controls, not exotic tests. Dailey et al., Nat. Astron. 5, 150 (2021) is the post-arrival framework.
- Drive A schedules (DRIVE-RESPONSE, LOCKSTEP, WALKER-DRIVE analog) are random, sealed in the private layer before the run, and only hashed here:

| sealed object | SHA-256 |
|---|---|
| blind-injection twin key (canonical JSON, sort_keys) | `0e567c257887875b86900a2982511915f5aa537d42339221bbf1850ac1013765` |
| drive-response twin schedule key (file bytes) | `41c0318c76bf1995be025e51ad5343bd3d507591ae247700dd896757dc928260` |
| walker twin schedule key (file bytes) | `c9d98af736da6e47f3cd24a2778342d4f26ae6cf4078fa1d14e93f510c1d6f4d` |
| QUANTUM-FISSION twin key (canonical JSON, sort_keys) | `08ab16887d7e3a50fdf810d2b4d965f0238362733f71010b447b1692467b86ec` |
| CLOCK-ENTANGLE twin tag key (canonical JSON, sort_keys) | `599a10438605b38052a36f05109a84b1fcfab59f4bb6e194b2ba9042caf03e79` |
| frozen detections (twin rehearsal) | `11a3bc3b0da02a03173af7f25a58b53788f775501f47dad5845207b702d12fc1` |

(Twin-rehearsal keys. Bench keys are generated and hashed at the real freeze.)

## 7. Labels
FRINGE modules (DRIVE-RESPONSE hidden coupling, LOCKSTEP, SHADOW-SEARCH, PULSAR-LINK, COSMIC-PUSH precursor window, gyro-weight) are registered as exploratory, not as expected effects. SAKHAROV-ANALOG and WALKER-DRIVE are "analog, not quantum". No-signaling theorem is stated, and a zero-lag response is far more likely pickup (10 ns light time at 1 kHz is not resolvable).

## 9. Late modules (registered as exploratory unless noted; all DRAFT, NOT posted)
- **DENT-SEESAW** (analog tank: ANALOG, not quantum; lab tier near-field Newtonian lines at drive harmonics): estimators and line lists frozen in the twin; claim limit = known Newtonian dynamic gravity; lab gravitational-wave strain (1e-43 to 1e-39 in the twin) is not claimed detectable.
- **BAO-REWIND** (public mocks; real BOSS reconstruction PENDING): the empirical ensemble maximum of the residual map (NOT a Gaussian threshold) sets significance; the twin showed an injected anomaly is not recovered by the replay residual, so a real hot spot would be reported as a residual of first-order Lagrangian dynamics, not an anomaly claim.
- **SPIN-TIMING / BIG-WAVE / PULSAR / GOLDEN-RATIO / SANDAGE-LOEB / KEPLER-SPARC**: max-statistic permutation global p over the stated families; globular-cluster pulsars flagged and analysed as a separate sensitivity set; golden-ratio is a NUMEROLOGY TEST with a window-scan null; handedness claims DISPUTED; Sandage-Loeb is method only.
- **WAVE-DM-RIDE** (SPARC soliton+NFW vs NFW/Burkert/MOND with global m22 grid) and **EMERGENT-SPACE** (KiDS-1000 lensing RAR; EG vs MOND/NFW with covariance chi2/BIC): model comparison only; baryon-budget systematics named (hot gas flips the EG-vs-MOND sign); no physics claim. Mini-haloscope is a DEMO / upper-limit label.
- **CLOCK-ENTANGLE** (home fiber/polarisation analog, ANALOG; lab GIE design note, method only): visibility-vs-tag-angle estimator frozen; hidden tag angle sealed (hash above); the no-signalling twin is the stated interpretation limit.
- **QUANTUM-FISSION** (the term, FRINGE, NOT nuclear): bench cross-spectrum of two independent co-located channels (stationary common PSD) plus squared-envelope variance co-modulation (NOISE-AS-SIGNAL) for shared bursts; stack at COSMIC-PUSH event times; public GRB energy-dependent timing/blur check (photon lists PENDING). Sealed schedule key hashed above. Third shielded channel and one-arm injection (LOCKSTEP transfer ratio) are required before any shared signal is believed; vetoes flag, never delete.
- **Late cosmology/magnetism pass (DRAFT, all HYPOTHESIS; the terms credited)**: LIGHT-DRIVEN-DE, REACTION, DOWNHILL, BALANCE-RIPPLE (BIC vs LCDM/w0wa on DESI DR2 BAO + Pantheon+ + compressed CMB; shifted/shuffled-history nulls), CCC tree-rings (max-statistic over centres x radii vs Gaussian skies), BOUNCE low-l cutoff (fixed-amplitude primary), JITTER grid (bent-arm handedness, three-channel shield estimator), FOAM-REVERSE (GRB 090510 band lags), NUCLEAR-HAND (Th-229 projection + kappa phase-match), MAG-WEB, JET-MAGNET (random-rotation null; catalogs PENDING), INFLATION-PUMP with RECYCLE and BOUNCE variants (summary-statistic helicity tests; no BIC discrimination possible with current data), WAVE-RIDE (Z^2 periodicity scan with envelope-preserving Poisson null; expected GR effect stated as undetectable). Frozen rule: no module may report anything but its max-statistic global p.
- **Late pass II (DRAFT, HYPOTHESIS unless marked)**: DARK-GEARS (Q = xi H rho_DE energy transfer; Simpson-form dark-scattering drag) fitted jointly to DESI DR2 BAO + Pantheon+ + compressed CMB + S8 (DES Y6, KiDS-Legacy, HSC Y3) + BOSS/eBOSS fsigma8 with BIC vs LCDM, w0wa, REACTION, DOWNHILL, BALANCE-RIPPLE; hybrids REACTION/DOWNHILL/BALANCE-RIPPLE + drag and energy+momentum; CLACKER anti-phase vs in-phase vs none; FUEL-CYCLE BH ledger and rhythm null; HILL-RESET scoring vs BK18 r and Planck n_s with a LiteBIRD forecast; INFLATION-PUMP RECYCLE/BOUNCE variants; WAVE-RIDE periodicity. Every hybrid is counted as a trial. Blind injections (sealed keys in PRIVATE-LAYER/twin-salt-keys, hashes public) are planted inside hybrid pipelines (H1-H8) and unsealed only after analysis; frozen detection rules are written in hybrids_blind.py and clacker.py before salting. Lean (SongProofs/Hybrids.lean) checks bookkeeping invariants only.
- **Late pass III (DRAFT)**: PUMP-ECHO (HYPOTHESIS; peaked/broken/blue-tilt spectra vs NANOGrav 15-yr free spectrum with BK18 r and Neff bounds; LISA forecast), GW-PATCH (HYPOTHESIS; NG15 anisotropy maps x 2MRS/CMB dipole, random-rotation nulls), SHADOW-GRAVITON (HYPOTHESIS; bigravity oscillation envelope vs sirens), GRAVITON-TRAP + SPLIT-TIMING (HYPOTHESIS; demo twins; blind split schedule; standard QM predicts no remote effect), MINI-INFLATE (ANALOG; ring-BEC twin calibrated to Eckel 2018). Blind keys H9-H14 sealed before analysis. PUBLIC VIRTUAL-BENCH: CALIBRATE-FIRST gate (uncalibrated twins tagged UNCALIBRATED, no forecasts claimed); four-number scoring varies instrument/engineering parameters only.",
 "- **Late pass IV (DRAFT)**: MIRROR-LIGHT (HYPOTHESIS; hidden/mirror photon via kinetic mixing; LSW twin calibrated (floor and shape below 0.7 meV) to the digitised ALPS I Fig. 5 curve, ALPS II quoted; standard dark matter does not couple to photons) + MIRROR-STARS (HYPOTHESIS; Gaia DR3 100 pc faint-blue feasibility box, X-ray cross-match pending). Blind key H15 sealed before analysis. Double-wheel coupled-reservoir hybrid mapped to existing DARK-GEARS/CLACKER fits.
 "- **Late pass V (DRAFT; HYPOTHESIS; the terms credited)**: HIDDEN-COUNT + WHEEL-RATIO + GHOST-PASS + RECIPROCAL-VIEW (Delta Neff vs T'/T for N = 8 / 12 hidden gauge bosons against Planck 2018, ACT DR6, PDG 2025 BBN; truncated and untruncated limits both reported; mirror-baryon ratios; cluster/LZ checks), LATTICE-CHECK (Auger 109 highest-energy events; cubic-alignment statistic, 95% UL by injection), BOUNCE-BACK-GRAVITY (LLR EP twin, one calibration parameter), STEADY-STREAM (LRI-noise twin; real GRACE-FO data NOT reached), MOON-SONG (Apollo 12 impact coda; tidal-period check; line detector not trusted), LIMB-LOCK (GR/J2/Shapiro/refraction calculation; COSMIC-2 first look; Cassini and LRI scaling), MIRROR-STARS X-ray cross-match, DENT-SEESAW hybrid, SHADOW-GRAVITON self-acceleration. Decision rules frozen in the module scripts before the blind calls; failed rules (DENT-SEESAW H16 threshold, MOON-SONG H20) are reported, with the extra trial counted. Details: LATE-MODULES-I-.md. PREREG stays DRAFT.",
- **PTA spectral fits (DRAFT; real data)**: EPTA DR2, IPTA DR2 and PPTA DR3 free spectra fitted with the NG15 method; EPTA calibrated, IPTA consistent, PPTA UNCALIBRATED; nine trials counted.
- Look-elsewhere: all late modules are in the count above (BAO-REWIND residual cells are a separate Gaussian-invalid family: see LOOK-ELSEWHERE.md).

## 8. Known gaps (not hidden)
Real-data legs pending: PTA pair correlations (Hellings-Downs; raw TOAs and enterprise needed; the EPTA/IPTA/PPTA free-spectrum power-law fits are DONE: EPTA and IPTA reproduce the published values, PPTA is UNCALIBRATED, see LATE-MODULES-I-.md), GW/GRB/flare stacks, BAO NGC/SGC split, BOSS reconstruction, spin-axis catalogs, GRB photon lists, KiDS-style baryon-budget checks, granule heating. SLICHTER uses a seismometer proxy, not IGETS. Many modules are far weaker than published bounds (see DISCOVERY-RANKING S column). Inputs p_prior, R in the ranking are judgement.
