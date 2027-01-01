# PUBLIC VIRTUAL-BENCH: design-and-forecast section (DRAFT, not posted) - 

**Statement.** The twins validate design and sensitivity, not new physics. the terms are on record; labels HYPOTHESIS / ANALOG / FRINGE as in the modules.

**Shared analysis.** Look-elsewhere total N = 15063 trials -> a global 5-sigma detection needs local z = 6.61 (p_local = 1.90e-11). Minimum detectable coupling (MDC) = local-5-sigma MDE x z/5 for linear estimators.

**Four-number scoring (the DERATING method: PAPER / WORST / NORMAL / BEST).** Only instrument and engineering parameters (noise, sensor specs, isolation, temperature, duty) may vary; physical constants and hypothesis couplings never vary. Only the LSW (MIRROR-LIGHT) twin has sourced configuration outcomes (ALPS I vacuum/argon, two polarisations: PAPER = best row, WORST = worst row, NORMAL = median row; BEST not scored); every other setup is NOT SCORED rather than invented. Counter available to every white-noise setup: x4 integration halves the MDC (LSW photon counting is the exception: chi scales as T^(-1/8)).

**CALIBRATE-FIRST.** A twin may forecast only after reproducing a published real result in its class; otherwise it is tagged UNCALIBRATED.

| Setup | Kind | Calibration | MDC (global 5 sigma, PAPER) | WORST / NORMAL / BEST | Note |
|---|---|---|---|---|---|
| NG15 spectral pipeline (PUMP-ECHO real-data leg) | real-data | CALIBRATED (inside published 90%: True) | PENDING | NOT SCORED | NANOGrav 15-yr GWB paper (Agazie et al. 2023 ApJL 951 L8): free-gamma A = 6.4 +4.2/-2.7 e-15, gamma = 3.2 +-0.6; fixed 13/3 A = 2.4 +0.7/-0.6 e-15 (90%); no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| NG15 anisotropy pipeline (GW-PATCH real-data leg) | real-data | QUALITATIVE | PENDING | NOT SCORED | Agazie et al. 2023 ApJL 956 L3 Fig. radiometer map (hot region near RA ~5 h, Dec ~-20 deg read off the published figure); no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| MIRROR-LIGHT light-shining-through-wall (LSW) twin | bench | CALIBRATED (floor ratio 0.998 to the vector-digitised ALPS I Fig. 5 floor 2.911e-7; curve shape within [0.975,1.046] over 0.105-0.66 meV, not reproduced above ~0.7 meV) | chi95 2.9e-07 (ALPS-I class, 95% not 5 sigma) | 5.1e-07 / 3.6e-07 / not scored | ALPS I (Ehret et al. 2010 PLB 689 149) Table-1 probability limits 1.14e-25 to 10.8e-25 (95%) -> chi floor 2.9e-7; ALPS II (arXiv:2512.14110) eps < 2.0e-7 not reproduced (cavity twin UNCALIBRATED); no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| MINI-INFLATE ring BEC (ANALOG) | bench | CALIBRATED-SCALING | PENDING | NOT SCORED | Eckel et al. 2018 PRX 8 021021: R_i 11.3(4) um, R_f 46.4(1.4) um, v_p ~1.3 c, w_i/w_f ~ a^(9/7); no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| CLACKER cradle/FPUT chain (ANALOG) | bench | QUALITATIVE | PENDING | NOT SCORED | Fermi, Pasta, Ulam 1955 (LA-1940) recurrence; Zabusky & Kruskal 1965 PRL 15 240; no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| DENT-SEESAW sideband (ANALOG + lab line) | bench | UNCALIBRATED | 0.0148 | NOT SCORED | Brack et al. 2023 Commun. Phys. (ETH dynamic gravitational coupling between resonators) |
| CLOCK-ENTANGLE polarisation-tag analog | bench | UNCALIBRATED | 14.5 | NOT SCORED | Margalit et al. 2015 Science (clock-interferometer visibility; verified earlier in run); nonlinear observable: linear z-scaling is approximate |
| QUANTUM-FISSION / FOAM two-channel cross-spectrum | bench | UNCALIBRATED | 0.117 | NOT SCORED | Fermilab Holometer null (Chou et al. 2016 PRL 117 111102; 2017) - published spectral floor not yet reproduced |
| DRIVE-RESPONSE lock-in | bench | UNCALIBRATED | 0.0148 | NOT SCORED | none named in class yet (any published lock-in null with the same noise model) |
| noise-variance lock-in | bench | UNCALIBRATED | 0.00547 | NOT SCORED | - |
| SPLIT-TIMING remote-shift test (GRAVITON-TRAP) | bench | UNCALIBRATED | 0.935 | NOT SCORED | no hardware result in class (no-signalling is untested in this form); Donadi et al. 2021 / Helou et al. 2017 bound collapse noise, not remote splits |
| GRAVITON-TRAP route 1 (stimulated absorption) | bench | FORMULA-CHECK | PENDING | NOT SCORED | Tobar et al. 2024 Nat. Commun. 15 7229 worked example (1800 kg Al, h=5e-22 -> ~1 Hz); no hardware exists; no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| GRAVITON-TRAP route 2 (gravity-mediated entanglement) | bench | UNCALIBRATED | PENDING | NOT SCORED | no hardware result exists (Bose et al. 2017 proposal); no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| GRAVITON-TRAP route 3 (short-range force) | bench | UNCALIBRATED | PENDING | NOT SCORED | Eot-Wash short-range limit (Lee et al. 2020 PRL 124 101101, FM) - not reproduced; no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| mini-haloscope (WAVE-DM-RIDE) | bench | UNCALIBRATED | PENDING | NOT SCORED | ADMX limits (Du et al. 2018 PRL 120 151301, FM) - not reproduced; no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| NUCLEAR-HAND NMR / DTC twin | bench | UNCALIBRATED | PENDING | NOT SCORED | Rovny, Blum & Barrett 2018 PRL 120 180603 / Pal et al. 2018 (FM) - qualitative period-2 only; no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| COIL-LOOP / WALKER-DRIVE | bench | UNCALIBRATED | PENDING | NOT SCORED | walking-droplet literature (Couder/Fort; FM); no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| LOCKSTEP | bench | UNCALIBRATED | PENDING | NOT SCORED | -; no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| JITTER-GRID | bench | UNCALIBRATED | PENDING | NOT SCORED | -; no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| FOAM-REVERSE | bench | UNCALIBRATED | PENDING | NOT SCORED | Holometer (as above); no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| SHADOW-GRAVITON siren forecast | forecast | UNCALIBRATED | PENDING | NOT SCORED | GWTC-3 siren pipeline (Abbott et al. 2023 ApJ 949 76) - not reproduced; no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| LIMB-LOCK limb-beam twin (GR deflection/Shapiro + LRI noise) | forecast | CALIBRATED-SCALING | chi95 6.8e-06 (ALPS-I class, 95% not 5 sigma) | 0.00055 / 6.8e-05 / 2e-06 | Cassini gamma-1 = (2.1 +- 2.3)e-5 (Bertotti, Iess & Tortora 2003): sigma_gamma = (1+gamma) sigma_y / y_peak = 2.0e-5 from the published noise and peak (secondary slide figures); LRI estimator recovers 1 nm/rtHz; no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| BOUNCE-BACK-GRAVITY LLR equivalence-principle twin | forecast | CALIBRATED-SCALING | chi95 2.5e-13 (ALPS-I class, 95% not 5 sigma) | 5e-13 / 8.4e-14 / 1.7e-14 | Hofmann & Muller 2018: Delta(mg/mi)_EM = (-3 +- 5)e-14 (20,856 normal points); Hannover 2020: (-2.1 +- 2.4)e-14; no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |
| STEADY-STREAM LRI narrow-line twin (+ LISA forecast) | forecast | CALIBRATED-SCALING | chi95 2.4e-11 (ALPS-I class, 95% not 5 sigma) | 1.9e-09 / 2.4e-10 / 7.2e-12 | GRACE-FO LRI noise ~1 nm/rtHz above 100 mHz (Abich et al. 2019): Welch estimator recovers 1.0 nm/rtHz from injected white noise; no linear-estimator sigma in the twin output: MDC extractor PENDING (see twin JSON for injection-recovery tables) |

## Real-data legs run on actual datasets

- **DARK-GEARS / LDDE / CLACKER-cosmo**: DESI DR2 BAO + Pantheon+ (STAT+SYS) + compressed Planck CMB + S8 (DES Y6, KiDS-Legacy, HSC Y3) + BOSS/eBOSS fsigma8
- **PUMP-ECHO**: NANOGrav 15-yr HD and CURN free spectra (ceffyl KDE, Zenodo 8060824)
- **GW-PATCH**: NANOGrav 15-yr radiometer maps (digitized) x 2MRS (Huchra et al. 2012)
- **SHADOW-GRAVITON**: GW170817 bright siren H0 and GWTC-3 dark-siren H0 (published summaries)
- **MIRROR-STARS**: Gaia DR3 gaia_source within 100 pc (live ADQL faint-blue box, 57 quality-cut candidates) cross-matched with eROSITA-DE DR1 eRASS1 and ROSAT 2RXS via HEASARC TAP: 0 matches in both
- **LATTICE-CHECK**: Pierre Auger Observatory open data: 109 highest-energy SD events (E 46-166 EeV), analytic exposure
- **MOON-SONG**: Apollo 12 PSE short-period MHZ/MH1 1969-11-20 (LM impact) + lunar event catalog 1969-77 (IRIS/PDS mirrors)
- **PTA-SPECTRA**: EPTA DR2 hd_fs/hd_pl chains (Zenodo 8091568, CC-BY 4.0; 4 data sets), IPTA DR2 free_spec_CP chain (Zenodo 5787557), PPTA DR3 CURN free-spectrum chain (public GitHub); power-law fits via independent-bin KDE: EPTA CALIBRATED, IPTA consistent, PPTA UNCALIBRATED
- **LIMB-LOCK**: COSMIC-2 CDAAC atmPrf bending angles, day 2026/300, 112 profiles (first 40 MB of tarball)
- **HIDDEN-COUNT**: Published Neff/BBN numbers: Planck 2018, ACT DR6, PDG 2025 BBN (no new data)
- **WAVE-RIDE**: Fermi GBM NaI photons of GRB 090510
- **WAVE-DM-RIDE / EMERGENT-SPACE / SPIN-TIMING**: SPARC rotation curves, KiDS-1000 lensing RAR, ATNF pulsars (earlier passes)

## Trust anchor

Combination: (1) NG15 spectral pipeline reproduces the published NANOGrav 15-yr amplitude and slope inside their 90% intervals (CALIBRATED); (2) MIRROR-LIGHT LSW twin reproduces the ALPS I hidden-photon floor within a factor 1.7 (CALIBRATED, approximate); (3) MINI-INFLATE ring-BEC twin uses and reproduces Eckel et al. 2018 geometry/timing numbers (CALIBRATED-SCALING); plus LLR / Cassini / GRACE-FO LRI scaling checks (CALIBRATED-SCALING, one free parameter or published-noise inputs).

## Blind Big-Dog injections

Sealed keys live outside the public tree; only their SHA-256 hashes are public (twin-results/*.sha256). Recovery tables: RULED-OUT-.md.

## Lean

SongProofs/Hybrids.lean and SongProofs/VBench.lean check bookkeeping invariants only (trial counts, Sidak monotonicity, recovery rate <= 1, MDC ordering under noise ordering), not physics.
