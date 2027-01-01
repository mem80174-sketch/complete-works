import json, os, hashlib
from pathlib import Path
SL = Path("PUBLIC-SONG/science-layer"); TW = json.load(open("PUBLIC-SONG/digital-twins/twin-results/SUMMARY.json"))["mde"]
EV = json.load(open("PUBLIC-SONG/evolve/EVOLVE-SEARCH-RESULTS-.json")); K = json.load(open("PUBLIC-SONG/virtual-bench/KFR-LADDER-RESULTS-.json"))
prev = {f: (SL/f.replace(".md", ".sha256")).read_text.split[0] if (SL/f.replace(".md", ".sha256")).exists else None for f in ("SCIENCE-LAYER-PREREG.md", "SCIENCE-LAYER-PREREG-ADD1-TRM.md", "SCIENCE-LAYER-PREREG-ADD2-STILLPOINT-GHOST.md", "SCIENCE-LAYER-PREREG-ADD3-OIL-SMOKE-DETECTOR.md")}
g = lambda x: ("%.3g" % x) if x else "> grid"
s = f"""# SCIENCE-LAYER PREREG ADDENDUM 4: DARK-PORT primary ()

Credit: the project, with the AI assistant review (Project-tooling Bot). Frozen and hashed BEFORE any bench data exist. No bench data has been taken. Earlier hashes: {json.dumps(prev)}.

## A. Primary hypothesis (one)
**P-DARK:** at the still-point dark port, the residual in the oil (laser lever and Faraday), smoke (PIV) and droplet (position and PSD) channels equals the digital-twin prediction (known leaks + noise) within the stated error, for the song stimulus compared with the controls. TOST equivalence margins are the twin MDEs below. A **candidate** is a song-minus-control residual that exceeds global 5 sigma (look-elsewhere corrected over channels x bins) AND appears in >= 2 independent senses.

Controls (randomized blocks): non-antiphase (bright port), timing-scrambled song, silence, ghost pass-through (zero-interaction reference). Stimulus order: the EVOLVE-SEARCH template (`{EV["B_schedule"]["best"]["seq"]}`), randomized among equivalent top sequences with a logged seed.

## B. Per-run calibration (validity gate)
Every session injects the KNOWN-FAINT-REFERENCE pattern (sign of the drive, through ONE speaker so it is not cancelled) at a fixed level of 2x the twin's dark-port recovery limit (ladder limit {K["ports"]["dark"]["recovery_limit_dB_re_native"]} dB re native). A session that does not recover it within +/-30% is void. The digital pipeline must also recover the native truncated render (`v3/KNOWN-FAINT-REFERENCE-TRUNCATED-V3-.wav`) before every analysis.

## C. Secondary hypotheses (3 maximum)
- **S1 KICK-VS-HISS:** T_eff/T = 1 for the 6 um trapped droplet; song vs silence/scrambled difference within +/-{TW["thermal_floor"]:.2f} (twin MDE).
- **S2 ORIENTATION:** a g-coupled component flips sign upright vs inverted; twin MDE eps = {g(TW["orientation_flip"])}. An acoustic-frame component does not flip.
- **S3 SONG-LOCKED STREAMING (T6):** smoke PIV song vs timing-scrambled; twin MDE eps = {g(TW["smoke_piv"])}.
Moved to exploratory: droplet histograms (old S2), forward/inverse (H2), TRM refocus (H5), surface-mode coherence (H4), echo scaling, holo hit map, volley, node-trap spin, Millikan-in-node, inverted layer. Exploratory results cannot be claimed as discoveries.

## D. Signatures searched for (VIRTUAL-BENCH / twins)
| term (HYPOTHETICAL) | channel(s) | twin MDE | orientation | echo/T60 | phase reversal |
|---|---|---|---|---|---|
| T1 note-locked force | droplet, lever | see VB table | flips only if g-coupled | indep. or ~sqrt(T60) | flips with drive |
| T2 non-reciprocal | all | echo twin {g(TW["echo_box"])} | none | ~T60 | n/a (forward vs inverse) |
| T3 still-point damping | Faraday, lever | lever twin {g(TW["oil_lever"])} | none | shifts 1/T60 | none |
| T4 B-acoustic coupling | droplet spin | node twin {g(TW["node_trap"])} | none (flips with field sense) | indep. | none |
| T5 Yukawa | droplet | excluded by Eot-Wash/Irvine | follows attractor | indep. | none |
| T6 song-locked streaming | PIV, droplet | {g(TW["smoke_piv"])} | none (plume flips: systematic) | ~T60 | none |
| generic dark-port residual | mic | {g(TW["dark_port"])} re carrier | none | ~sqrt(T60) if leak | flips with drive |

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
"""
p = SL/"SCIENCE-LAYER-PREREG-ADD4-DARKPORT.md"
fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, s.encode); os.close(fd)
h = hashlib.sha256(s.encode).hexdigest; fd = os.open(str(SL/"SCIENCE-LAYER-PREREG-ADD4-DARKPORT.sha256"), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, (h+"  SCIENCE-LAYER-PREREG-ADD4-DARKPORT.md\n").encode); os.close(fd)
print(h)
