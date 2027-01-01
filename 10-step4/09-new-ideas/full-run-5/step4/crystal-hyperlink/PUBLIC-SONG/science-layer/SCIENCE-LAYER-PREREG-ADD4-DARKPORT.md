# SCIENCE-LAYER PREREG ADDENDUM 4: DARK-PORT primary 

Credit: the project, with the AI assistant review (project-tooling). Frozen and hashed BEFORE any bench data exist. No bench data has been taken. Earlier hashes: {"SCIENCE-LAYER-PREREG.md": "91983ab428d2a04ae9590162167cf8a8bb1c3e917e0319074c43854585f8f289", "SCIENCE-LAYER-PREREG-ADD1-TRM.md": "0587d992dadec1cefe854779319470c6f3a14a847652326f18ba3bfb8af96d27", "SCIENCE-LAYER-PREREG-ADD2-STILLPOINT-GHOST.md": "ee213b2a4c176b7a3c51f4ba768ebecd278c8bd4e538dc1b8d61d76ef1a65212", "SCIENCE-LAYER-PREREG-ADD3-OIL-SMOKE-DETECTOR.md": "157f9e00806be2efe7152d17fd5b9bf60dc4bcacf8766d08bc248265dfde8c89"}.

## A. Primary hypothesis (one)
**P-DARK:** at the still-point dark port, the residual in the oil (laser lever and Faraday), smoke (PIV) and droplet (position and PSD) channels equals the digital-twin prediction (known leaks + noise) within the stated error, for the song stimulus compared with the controls. TOST equivalence margins are the twin MDEs below. A **candidate** is a song-minus-control residual that exceeds global 5 sigma (look-elsewhere corrected over channels x bins) AND appears in >= 2 independent senses.

Controls (randomized blocks): non-antiphase (bright port), timing-scrambled song, silence, ghost pass-through (zero-interaction reference). Stimulus order: the EVOLVE-SEARCH template (`ZKCSNTCSNTKZ`), randomized among equivalent top sequences with a logged seed.

## B. Per-run calibration (validity gate)
Every session injects the KNOWN-FAINT-REFERENCE pattern (sign of the drive, through ONE speaker so it is not cancelled) at a fixed level of 2x the twin's dark-port recovery limit (ladder limit -12.0 dB re native). A session that does not recover it within +/-30% is void. The digital pipeline must also recover the native truncated render (`v3/KNOWN-FAINT-REFERENCE-TRUNCATED-V3-.wav`) before every analysis.

## C. Secondary hypotheses (3 maximum)
- **S1 KICK-VS-HISS:** T_eff/T = 1 for the 6 um trapped droplet; song vs silence/scrambled difference within +/-0.29 (twin MDE).
- **S2 ORIENTATION:** a g-coupled component flips sign upright vs inverted; twin MDE eps = 0.0173. An acoustic-frame component does not flip.
- **S3 SONG-LOCKED STREAMING (T6):** smoke PIV song vs timing-scrambled; twin MDE eps = 0.0533.
Moved to exploratory: droplet histograms (old S2), forward/inverse (H2), TRM refocus (H5), surface-mode coherence (H4), echo scaling, holo hit map, volley, node-trap spin, Millikan-in-node, inverted layer. Exploratory results cannot be claimed as discoveries.

## D. Signatures searched for (VIRTUAL-BENCH / twins)
| term (HYPOTHETICAL) | channel(s) | twin MDE | orientation | echo/T60 | phase reversal |
|---|---|---|---|---|---|
| T1 note-locked force | droplet, lever | see VB table | flips only if g-coupled | indep. or ~sqrt(T60) | flips with drive |
| T2 non-reciprocal | all | echo twin 0.1 | none | ~T60 | n/a (forward vs inverse) |
| T3 still-point damping | Faraday, lever | lever twin 0.0353 | none | shifts 1/T60 | none |
| T4 B-acoustic coupling | droplet spin | node twin 7.5e-07 | none (flips with field sense) | indep. | none |
| T5 Yukawa | droplet | excluded by Eot-Wash/Irvine | follows attractor | indep. | none |
| T6 song-locked streaming | PIV, droplet | 0.0533 | none (plume flips: systematic) | ~T60 | none |
| generic dark-port residual | mic | 0.000353 re carrier | none | ~sqrt(T60) if leak | flips with drive |

## E. Decision rules
1. Multi-sense: a candidate must appear in >= 2 independent senses (oil, smoke, droplet, mic; plus NOSE, TONGUE and SKIN as context senses, which cannot count as the second sense alone).
2. Scaling: it must follow its predicted orientation, T60 and phase-reversal signature from table D. Leaks scale as sqrt(T60) and flukes do not scale.
3. Double null + ABBA: it must flip with the drive phase AND survive the adaptive stage-2 null. Linear leaks also flip, so the flip alone is not evidence.
4. Sun or sky claims must follow the 1/r^2 annual template (maximum near Jan 3), with a sign check, temperature/humidity regressors and, ideally, a Southern-hemisphere replica.
5. No-signaling: any apparent entanglement-mediated signal is classified as a leak or systematic.
6. LEAK-LEDGER: every residual is logged with known part, unexplained part and uncertainty; nothing is deleted.
7. Replication-B (a second rig or second person) is required before any public claim.

## F. What would kill it
A clean null with the calibration recovered: the result is then reported as upper limits at the twin-predicted floors. That is the expected outcome.
