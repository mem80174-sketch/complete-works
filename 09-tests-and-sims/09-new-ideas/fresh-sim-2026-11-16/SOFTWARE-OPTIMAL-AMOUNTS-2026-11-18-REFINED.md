# Software refinement report (REFINED), 18 Nov 2026, 

Private. the project. Software only: no race, no invention, no claims or drawing changes (claims v9, v10, v11 md5 unchanged: 66a68b41822707b683d1d50b45e4b952, 1db53e092f737cdc07fc9c4b201daad5, bf97ece11552815f8a1fc79c07d5f85e). Nothing filed, sent or paid. All figures are modeled stand-ins (A), run on a CPU; none is Nvidia hardware or the chip.

The words driving this pass (verbatim): ; "." (relayed by the parent, wording not supplied) closed the stubs below.

## 1. Plain verdict (how bad, good, or insanely good)
- **Good, not magic.** Same answers, bit for bit, in less time on the heavy cases; a real protection layer is now on the wire (it costs time); the observers' learning now persists and cuts vein hops about a fifth to a quarter after one or two earlier runs. The 4 extra learning runs are NOT done yet, as the owner sequenced them (after the race, checks and tests); the code is ready.
- **Honest costs:** the DMZ shield adds about 21 to 27% CPU on the S7 kit and about twice the bits on the wire for short words; letting every layer run all six checks is about 6 times the filter work of one check per layer (it makes a missed fault about a hundred million times rarer in the model, but the detectors are stand-ins). Both are switchable (`shield=Shield`, `chain_for_task(task, every_layer=False)`) if required the cheaper form; I did not choose for the owner.
- **Not converged to 0.1% yet:** the last speed pass still gained about 5% on the S7 worst case (1.693 to 1.605 s). What remains is mostly the standard-library random generator used by the timing model (about a quarter of the time, and its draw order must stay identical) and long-word checks. I stopped there rather than claim 0.1%.

## 2. Speed and power (CPU seconds are the power proxy; best of 3; base / before shield / final)
| What | Worst | Middle | Best |
|---|---|---|---|
| Whole kit S7 (CPU s) | 2.301 / 1.337 / 1.604 (-30.3%) | 0.634 / 0.545 / 0.648 (+2.1%) | 0.472 / 0.438 / 0.512 (+8.4%) |
| Codes suite (CPU s) | 2.025 / 0.670 / 0.681 (-66.4%) | 0.274 / 0.083 / 0.090 (-67.3%) | 0.080 / 0.030 / 0.034 (-57.9%) |
| Checks suite (CPU s) | 0.110 / 0.027 / 0.029 (-74.0%) | 0.005 / 0.003 / 0.003 (-44.9%) | 0.001 / 0.000 / 0.001 (-4.8%) |

"Before shield" is the refined build before the shield; the final column includes it. Peak memory about 46 MB, unchanged (47 MB at the start). Behaviour is identical: golden hashes of codes, rounding, routing, checks, relay, overflow and kit outcomes are IDENTICAL to the start of this pass with the shield switched off (and unchanged by the final speed edit).

## 3. Accuracy and hardening (silent wrong answers reduced)
- Damaged slot values (2, -1, 0.5) are refused; hostile prime-code input is refused instantly (it used to be able to hang); no silent float32 clamp on overflow; empty keys cannot open the sealed link; roman-code decode of damaged words is refused; mesh policy and key inputs validated.
- Fuzz: 99,000 calls on the earlier modules and 74,000 calls on the new ones (convert_format, instruction names, shield, unlock tokens, learned-state files, observer imports, coder view): 0 unexpected exceptions, 0 silently wrong answers (every converted value rebuilds exactly; every edited learned-state or token is refused).
- Tests: 136 at the start, **162 now**, all pass; worst, middle and best used where it applies (`TestT1129uClosures`, `TestPersistedLearning`, plus earlier refinement classes).

## 4. Stubs closed from the words 
**18 of 19 closed at the software level, 0 partly, 1 open (item 10: prices, market based).** Every closure, the verbatim words and my flagged reading are in `10-software-code/STUBS-AWAITING-project.md` and brief 8F. Flags: and the phrases "Tailored to each task" and "bouncing back incorrect or faulty things" came to me through the parent and are not in my own record; the tier share (n/10), the big-job cut (top third), the default use order and the shield sizes are labeled stand-ins (A). Hardware forms on silicon are not software and are not claimed.

Layer reading (every layer runs all six checks, in the per-task order), against one check per layer (stand-in detectors, 4,000 items per case):

| Case | Filter units per item, one check per layer | Every layer, all checks | Faults escaping, one check | Faults escaping, all checks |
|---|---|---|---|---|
| worst | 21.346 | 123.31 (5.78x) | 1.0% | 1e-10% |
| middle | 23.095 | 137.782 (5.97x) | 0.25% | 0.0% |
| best | 23.883 | 142.755 (5.98x) | 0.01% | 0.0% |

## 5. Persisted observer learning : ready, measured on throwaway stores

What carries over: the observer's and each sub-observer's counts, the brains' learned table, the job router's history, and a run counter, saved as a checksummed (optionally keyed) file, written atomically with one previous copy. A corrupt, edited, oversize or wrong-version file is refused and the run starts fresh. At the start of a run the brains' learned table pre-warms the short path (one sealed block), so the first lookups skip the long path.

| Case | Vein hops cold | After 1 earlier run | After 2 earlier runs | Long-path lookups cold to 1 to 2 | CPU s cold to 1 to 2 (gain) | Failed first attempts cold to 1 |
|---|---|---|---|---|---|---|
| worst | 12636 | 10242 (-18.9%) | 9526 (-24.6%) | 1711 to 1112 to 933 | 0.1315 to 0.1297 to 0.1284 (-1.4% / -2.4%) | 11 to 7 |
| middle | 4891 | 3889 (-20.5%) | 3556 (-27.3%) | 672 to 338 to 227 | 0.0570 to 0.0553 to 0.0519 (-3.0% / -8.9%) | 0 to 0 |
| best | 1296 | 1038 (-19.9%) | 992 (-23.5%) | 181 to 52 to 29 | 0.0168 to 0.0151 to 0.0149 (-10.1% / -11.3%) | 0 to 0 |

Carry-over cost (load + save) is 0.0006 to 0.006 s per run and the pre-warm is inside the timed run. Gains grow with each run and flatten. No lookup is lost or wrong. These are NOT the 4 learning runs requested for later; the real learned-state file does not exist yet. To run them: `python3 -m swstack.learning --store PATH --runs 4 --case worst` (then middle, best), followed by the checks and tests.

## 6. Licenses and sources
No new dependencies, no web searches, no new licenses: everything is standard library or written from scratch (MIT/BSD/Apache only policy kept; no GPL or copyleft). New standard-library modules in use: hashlib (blake2b), hmac, tempfile, re, collections, time. The shield and unlock token are stand-in crypto and need review before real use. See `SOURCES-AND-LICENSES.md`.

## 7. Sealed choices
0 (no design-changing idea of mine was added; the passphrase was not printed and `rb_sealed.py` was not rerun). The two cost trade-offs in section 1 are reported above, not decided.
