# STRINGENT CHECK — keys, locks and clocks pass — 18 Nov 2026

[Chat quote omitted]

| ID | Check | Result | Detail |
|---|---|---|---|
| E01 | Claims v9, v10, v11 unchanged (md5 against the saved list) | PASS | 3 files, changed: [] |
| E02 | The idea log edit is a pure append (backup is an exact prefix, 0 lines removed) | PASS | 131443 -> 133179 bytes |
| E02 | The decisions round edit is a pure append (backup is an exact prefix, 0 lines removed) | PASS | 81576 -> 82615 bytes |
| E02 | The corrections log edit is a pure append (backup is an exact prefix, 0 lines removed) | PASS | 52707 -> 55038 bytes |
| E03 | CONCEPT edit removed 0 lines (section 35 only added) | PASS | removed 0, added 14 |
| E04 | The message is in the idea log and the decisions file word for word | PASS | idea log True, decisions True |
| E05 | Every new doc starts with a Simple version box; the addenda carry their own box | PASS | without: []; updated docs lacking marker: [] |
| E06 | The backup passphrase value appears in no new file (value not printed) | PASS | files containing it: 0; secret present to test: True |
| E07 | Every clock time with AM or PM in the new docs is labelled PT | PASS | [] |
| E08 | Every result file is newer than the content or result it depends on | PASS | older than source: [] |
| E09 | Mapping and lock/clock counts as stated (10 / 12 / 17 / 11+) | PASS | 10/12/17/11 |
| E10 | Each mapping names the component and ties to the words (or earlier 17 Nov words in the doc's tag section) | PASS | untagged: [] |
| E11 | No claim sentence (70+ chars) of claims v11 appears in any new or updated doc | PASS | 404 sentences tested, copied: [] |
| E12 | All eight new charts exist | PASS | [] |
| E13 | No doc says an optional-found choice is adopted | PASS | [] |
| E14 | Military stays generic and nuclear stays separate (no weapon or reactor terms in the new docs or the added Pass 3 sections, outside Part B) | PASS | [] |
| E15 | Part A of the final report has no weapon or reactor terms either | PASS | ok |
| E16 | No drawings, claims or market work done in this pass (no new files under drawings/ or claims/ or market docs today) | PASS | checked mtimes after the pass began |
| E17 | Older check suites rerun and still pass | PASS | combo 25 PASS 0 FAIL; space physics 35 PASS 0 FAIL; space stringent 27 PASS 0 FAIL; redo checks 44 PASS |
| E18 | New math, physics and test checks (checks_keys.py) all pass | PASS | 43 of 43 |
| E19 | Pump-efficiency side run at 1.0 reproduces the base media stack exactly (side runs did not overwrite base results) | PASS | base media_stack equals eta 1.0 run |
| E20 | Base media and package results were not changed by this pass (mtimes older than the pass start) | PASS | base results untouched |
| E21 | Honest limits stated in the docs (45 ns, 1.9e8, bearing life, vacuum, dust, existing art, A values) | PASS | all present |
| E22 | Quantum honesty stated: HoldGate and TwinPath stay classical | PASS | present in both |

## Fixes

| Fix | What was wrong | Change |
|---|---|---|
| F9 | Heat-wheel capacity factor invalid below Cr* = 1 (negative effectiveness at low rpm; check K14 failed) | Linear fall to zero below 1 (A); best-rpm results unchanged |
| F10 | Aperture time span not a whole number of turns | Three whole turns of the slower rotor; second variant added |
| F11 | Aperture summary included never-closing rows (false 12-billion-bit window) | Only 0 < duty < 0.9 |
| F12 | Heat chain compared only with a held-still set | Copper bar baseline added |
| F13 | Pump-sensitivity anchor moved with the cap | Anchor held at the base cap; rerun |
| F14 | Four principles had no mapped component | KM15 to KM17 added |

## Disclosures

- Content (c_keys.py) was extended once after the first sim (KM15 to KM17 and the quantum note); mappings do not enter any sim, and the sim was rerun afterward anyway.
- Rerunning the older check scripts rewrites their own status files with identical pass counts.
- The pump-efficiency side runs live in `work-keys-2026-11-18/sens_eta_*`; base results were not overwritten (check E19, E20).
- Times in this file are in Pacific Time.
