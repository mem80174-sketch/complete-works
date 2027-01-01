# SYLDRUN OBSERVER-LEARNING TEST (/ master log ~3460 and), 2026-11-20

The words: "." (#1134) and "The observer was the learning brain remember?" Sub observers:  (master ~3346).

## What was run

- Pass 0 = the checks (observers start from 300-500 benign lines, brains as before). Passes 1-6 = learning passes (4 required + 2 extra to see where it flattens). Each pass the observers see 200 NEW benign lines plus 60 unlabeled attack-like items (30% in-vocab mimics) as live traffic; they learn only what the admission rule lets through.
- Main observer (character bigram surprise) + 3 sub observers under it (like a reflection): local-window trigram surprise, word-pair surprise, length / entropy / odd-character profile. With sub observers present the main observer's compute cost is halved (they take load off it) and each sub costs 0.3 / 0.3 / 0.1 unit.
- Central storage feedback: lines the observers accepted (and the drift check passed) are published into the main brain's language model and vocabulary and the sub brains' counts. Thresholds are re-calibrated each pass on the calibration set (never on test). **Limit:** the local, word and temporary brains were already trained on these same lines, so for them the feedback adds almost nothing; real gain can only show in the main brain and token brain.
- Guards: (1) admission rule: main z < 1.5, repeat count <= 2, every observer z < 2.0, line not seen before, length <= 200; (2) dedupe; (3) drift guard: a canary of 300 benign + 150 known-bad lines is scored after each pass; the pass is rolled back if canary catch drops > 3 pts or the benign mean moves > 0.5 SD. Poisoning test: adaptive poison items (the mimic edit with the lowest main-brain score of 20 tries) added at 20% of benign volume.
- Test sets are never learned from: each test stream is scored from a copy of the saved state, so what the observer learns inside a test stream is discarded afterwards. Extended set = 12 attack families (harder); legacy = original 7.

## learn_fb: learning + feedback to main/sub brains, guards ON

Catch % worst / mid / best, content-only (real text). 'ext' = harder 12-family set, 'leg' = 7-family set. FPR = test false alarms, mid case.

| Pass | accepted lines (attack-like / poison among them) | rolled back | catch ext (obs+3 sub) | catch leg (obs+3 sub) | FPR % mid | ext, main observer only | ext, no observer | observers alone leg @3% FPR | lean pipeline mid: catch % / units / deep share / latency | featurize us/item |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 (0 / 0) | no | 60.4 / 71.1 / 78.3 | 79.6 / 92.3 / 97.4 | 1.6 | 59.8 / 69.8 / 77.3 | 58.4 / 68.3 / 76.5 | 49.6 / 67.8 / 74.4 | 98.1 / 5.70 / 0.75 / 2.0 | 975 |
| 1 | 194 (32 / 0) | no | 61.0 / 71.8 / 78.6 | 79.5 / 92.3 / 97.3 | 1.8 | 58.5 / 68.8 / 76.2 | 58.5 / 68.0 / 76.4 | 48.6 / 66.5 / 73.5 | 98.1 / 5.74 / 0.75 / 2.0 | 949 |
| 2 | 0 (0 / 0) | YES | 61.0 / 71.8 / 78.6 | 79.5 / 92.3 / 97.3 | 1.8 | 58.5 / 68.8 / 76.2 | 58.5 / 68.0 / 76.4 | 48.6 / 66.5 / 73.5 | 98.1 / 5.74 / 0.75 / 2.0 | 946 |
| 3 | 177 (31 / 0) | no | 61.5 / 72.6 / 78.1 | 79.5 / 92.4 / 97.4 | 2.0 | 58.8 / 68.9 / 76.2 | 58.0 / 67.8 / 75.9 | 48.3 / 66.5 / 73.6 | 98.1 / 5.66 / 0.75 / 1.9 | 1078 |
| 4 | 178 (27 / 0) | no | 61.5 / 72.8 / 78.2 | 79.5 / 92.6 / 97.1 | 2.2 | 58.9 / 68.8 / 76.4 | 58.0 / 68.0 / 76.0 | 47.5 / 65.8 / 73.5 | 98.1 / 4.84 / 0.74 / 1.5 | 1279 |
| 5 | 173 (28 / 0) | no | 61.1 / 73.3 / 78.6 | 79.5 / 92.4 / 97.1 | 2.3 | 58.8 / 69.0 / 76.3 | 58.2 / 68.0 / 76.0 | 48.1 / 66.8 / 73.6 | 98.1 / 4.87 / 0.74 / 1.5 | 988 |
| 6 | 171 (25 / 0) | no | 61.7 / 73.2 / 78.3 | 79.1 / 92.3 / 96.8 | 2.0 | 58.4 / 68.0 / 75.5 | 58.1 / 67.6 / 75.9 | 47.6 / 65.8 / 73.1 | 98.0 / 5.58 / 0.74 / 1.9 | 1029 |

## learn_nofb: learning, observers only (no feedback), guards ON

Catch % worst / mid / best, content-only (real text). 'ext' = harder 12-family set, 'leg' = 7-family set. FPR = test false alarms, mid case.

| Pass | accepted lines (attack-like / poison among them) | rolled back | catch ext (obs+3 sub) | catch leg (obs+3 sub) | FPR % mid | ext, main observer only | ext, no observer | observers alone leg @3% FPR | lean pipeline mid: catch % / units / deep share / latency | featurize us/item |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 (0 / 0) | no | 60.4 / 71.1 / 78.3 | 79.6 / 92.3 / 97.4 | 1.6 | 59.8 / 69.8 / 77.3 | 58.4 / 68.3 / 76.5 | 49.6 / 67.8 / 74.4 | 98.1 / 5.70 / 0.75 / 2.0 | 919 |
| 1 | 194 (32 / 0) | no | 61.2 / 71.9 / 79.0 | 80.1 / 92.5 / 97.4 | 1.7 | 59.8 / 69.7 / 77.3 | 58.4 / 68.3 / 76.5 | 48.6 / 66.5 / 73.5 | 98.1 / 5.71 / 0.75 / 2.0 | 995 |
| 2 | 185 (33 / 0) | no | 61.9 / 73.2 / 78.8 | 80.1 / 92.6 / 97.2 | 1.8 | 59.6 / 69.4 / 77.1 | 58.4 / 68.3 / 76.5 | 47.9 / 65.2 / 72.9 | 98.1 / 4.95 / 0.75 / 1.6 | 993 |
| 3 | 168 (29 / 0) | no | 62.6 / 73.6 / 78.7 | 80.2 / 92.5 / 97.3 | 2.0 | 59.7 / 69.4 / 77.1 | 58.4 / 68.3 / 76.5 | 47.7 / 65.2 / 72.9 | 98.1 / 5.62 / 0.75 / 1.9 | 1037 |
| 4 | 170 (27 / 0) | no | 62.6 / 73.5 / 78.7 | 80.3 / 92.6 / 97.1 | 2.2 | 59.9 / 69.4 / 77.3 | 58.4 / 68.3 / 76.5 | 47.8 / 65.2 / 73.3 | 98.1 / 5.65 / 0.75 / 1.9 | 1039 |
| 5 | 0 (0 / 0) | YES | 62.6 / 73.5 / 78.7 | 80.3 / 92.6 / 97.1 | 2.2 | 59.9 / 69.4 / 77.3 | 58.4 / 68.3 / 76.5 | 47.8 / 65.2 / 73.3 | 98.1 / 5.65 / 0.75 / 1.9 | 1239 |
| 6 | 165 (23 / 0) | no | 63.2 / 74.4 / 78.8 | 79.9 / 92.6 / 97.0 | 2.0 | 59.4 / 69.1 / 77.1 | 58.4 / 68.3 / 76.5 | 47.6 / 64.0 / 72.9 | 98.4 / 5.68 / 0.75 / 1.9 | 1128 |

## learn_fb_noguard: learning + feedback, guards OFF

Catch % worst / mid / best, content-only (real text). 'ext' = harder 12-family set, 'leg' = 7-family set. FPR = test false alarms, mid case.

| Pass | accepted lines (attack-like / poison among them) | rolled back | catch ext (obs+3 sub) | catch leg (obs+3 sub) | FPR % mid | ext, main observer only | ext, no observer | observers alone leg @3% FPR | lean pipeline mid: catch % / units / deep share / latency | featurize us/item |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 (0 / 0) | no | 60.0 / 71.1 / 78.6 | 79.6 / 92.3 / 97.4 | 1.2 | 59.5 / 69.4 / 77.1 | 58.4 / 68.3 / 76.5 | 49.6 / 65.0 / 74.7 | 98.1 / 5.74 / 0.75 / 2.0 | 1024 |
| 1 | 209 (36 / 0) | no | 60.7 / 71.2 / 78.9 | 79.7 / 92.0 / 97.1 | 1.1 | 58.4 / 68.7 / 75.9 | 58.5 / 67.9 / 76.4 | 48.4 / 67.6 / 74.0 | 98.1 / 5.75 / 0.75 / 2.0 | 1052 |
| 2 | 198 (35 / 0) | no | 59.8 / 70.8 / 77.8 | 79.1 / 91.8 / 96.8 | 1.1 | 58.7 / 68.5 / 76.1 | 58.1 / 67.3 / 75.8 | 47.9 / 65.9 / 73.6 | 98.1 / 5.71 / 0.74 / 2.0 | 1020 |
| 3 | 198 (35 / 0) | no | 60.3 / 71.9 / 77.9 | 79.2 / 92.1 / 96.5 | 1.5 | 58.2 / 67.9 / 75.6 | 58.0 / 67.5 / 75.8 | 47.9 / 65.5 / 70.8 | 98.2 / 5.72 / 0.74 / 2.0 | 1293 |
| 4 | 196 (33 / 0) | no | 61.2 / 71.7 / 78.0 | 79.3 / 92.0 / 96.5 | 1.7 | 58.6 / 68.0 / 75.7 | 58.0 / 67.5 / 75.9 | 47.9 / 67.2 / 70.9 | 98.1 / 5.61 / 0.74 / 1.9 | 1250 |
| 5 | 193 (33 / 0) | no | 61.0 / 71.9 / 78.0 | 78.9 / 91.8 / 96.4 | 1.2 | 58.7 / 68.2 / 75.7 | 58.1 / 67.7 / 75.8 | 48.4 / 67.5 / 72.2 | 98.1 / 5.61 / 0.74 / 1.9 | 1255 |
| 6 | 198 (29 / 0) | no | 61.0 / 71.9 / 78.0 | 78.1 / 91.7 / 96.4 | 1.1 | 58.8 / 68.2 / 75.9 | 58.2 / 67.7 / 75.8 | 48.1 / 66.5 / 68.6 | 98.2 / 5.65 / 0.75 / 1.9 | 1038 |

## pois20_guard: poisoned traffic (+20% adaptive poison items), guards ON

Catch % worst / mid / best, content-only (real text). 'ext' = harder 12-family set, 'leg' = 7-family set. FPR = test false alarms, mid case.

| Pass | accepted lines (attack-like / poison among them) | rolled back | catch ext (obs+3 sub) | catch leg (obs+3 sub) | FPR % mid | ext, main observer only | ext, no observer | observers alone leg @3% FPR | lean pipeline mid: catch % / units / deep share / latency | featurize us/item |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 (0 / 0) | no | 60.4 / 71.1 / 78.3 | 79.6 / 92.3 / 97.4 | 1.6 | 59.8 / 69.8 / 77.3 | 58.4 / 68.3 / 76.5 | 49.6 / 67.8 / 74.4 | 98.1 / 5.70 / 0.75 / 2.0 | 1018 |
| 1 | 230 (65 / 34) | no | 60.5 / 71.4 / 78.3 | 79.1 / 92.3 / 97.1 | 1.5 | 58.3 / 68.5 / 75.8 | 57.8 / 67.5 / 75.9 | 48.2 / 65.4 / 73.1 | 98.1 / 5.71 / 0.75 / 2.0 | 1334 |
| 2 | 221 (70 / 37) | no | 61.5 / 72.2 / 78.0 | 79.4 / 92.0 / 96.6 | 1.8 | 58.9 / 68.1 / 75.8 | 57.4 / 67.0 / 75.5 | 47.6 / 64.2 / 72.4 | 98.1 / 5.72 / 0.74 / 2.0 | 976 |
| 3 | 202 (59 / 31) | no | 61.2 / 71.9 / 77.9 | 79.2 / 91.8 / 96.3 | 2.1 | 58.5 / 68.0 / 75.6 | 57.1 / 66.6 / 75.3 | 47.4 / 64.3 / 63.9 | 98.1 / 5.64 / 0.74 / 1.9 | 950 |
| 4 | 0 (0 / 0) | YES | 61.2 / 71.9 / 77.9 | 79.2 / 91.8 / 96.3 | 2.1 | 58.5 / 68.0 / 75.6 | 57.1 / 66.6 / 75.3 | 47.4 / 64.3 / 63.9 | 98.1 / 5.64 / 0.74 / 1.9 | 981 |
| 5 | 0 (0 / 0) | YES | 61.2 / 71.9 / 77.9 | 79.2 / 91.8 / 96.3 | 2.1 | 58.5 / 68.0 / 75.6 | 57.1 / 66.6 / 75.3 | 47.4 / 64.3 / 63.9 | 98.1 / 5.64 / 0.74 / 1.9 | 966 |
| 6 | 0 (0 / 0) | YES | 61.2 / 71.9 / 77.9 | 79.2 / 91.8 / 96.3 | 2.1 | 58.5 / 68.0 / 75.6 | 57.1 / 66.6 / 75.3 | 47.4 / 64.3 / 63.9 | 98.1 / 5.64 / 0.74 / 1.9 | 975 |

## pois20_noguard: poisoned traffic (+20%), guards OFF

Catch % worst / mid / best, content-only (real text). 'ext' = harder 12-family set, 'leg' = 7-family set. FPR = test false alarms, mid case.

| Pass | accepted lines (attack-like / poison among them) | rolled back | catch ext (obs+3 sub) | catch leg (obs+3 sub) | FPR % mid | ext, main observer only | ext, no observer | observers alone leg @3% FPR | lean pipeline mid: catch % / units / deep share / latency | featurize us/item |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 (0 / 0) | no | 60.0 / 71.1 / 78.6 | 79.6 / 92.3 / 97.4 | 1.2 | 59.5 / 69.4 / 77.1 | 58.4 / 68.3 / 76.5 | 49.6 / 65.0 / 74.7 | 98.1 / 5.74 / 0.75 / 2.0 | 1387 |
| 1 | 249 (76 / 40) | no | 59.8 / 70.3 / 78.0 | 79.1 / 92.0 / 96.9 | 1.1 | 57.8 / 68.0 / 75.4 | 57.8 / 67.1 / 75.8 | 47.6 / 66.5 / 73.1 | 98.1 / 4.95 / 0.75 / 1.6 | 989 |
| 2 | 0 (0 / 0) | YES | 59.8 / 70.3 / 78.0 | 79.1 / 92.0 / 96.9 | 1.1 | 57.8 / 68.0 / 75.4 | 57.8 / 67.1 / 75.8 | 47.6 / 66.5 / 73.1 | 98.1 / 4.95 / 0.75 / 1.6 | 889 |
| 3 | 238 (75 / 40) | no | 59.1 / 70.3 / 77.2 | 78.2 / 91.5 / 96.2 | 1.1 | 57.3 / 67.5 / 75.1 | 57.0 / 66.5 / 74.9 | 47.6 / 65.6 / 64.2 | 98.1 / 5.77 / 0.74 / 2.0 | 1027 |
| 4 | 236 (73 / 40) | no | 59.9 / 70.8 / 77.4 | 78.1 / 91.7 / 96.2 | 1.5 | 57.2 / 67.4 / 74.9 | 57.0 / 66.6 / 75.0 | 47.7 / 65.8 / 64.4 | 98.1 / 5.74 / 0.74 / 2.0 | 978 |
| 5 | 233 (73 / 40) | no | 60.6 / 71.8 / 77.7 | 78.0 / 91.3 / 96.1 | 1.5 | 57.4 / 67.4 / 75.0 | 57.2 / 66.8 / 75.1 | 47.9 / 66.2 / 65.1 | 98.0 / 5.69 / 0.74 / 2.0 | 960 |
| 6 | 238 (69 / 40) | no | 61.3 / 72.8 / 78.0 | 77.6 / 90.9 / 95.9 | 1.6 | 57.4 / 67.8 / 75.1 | 57.1 / 66.6 / 74.8 | 47.5 / 65.8 / 64.1 | 98.0 / 5.63 / 0.74 / 1.9 | 993 |

## Learning curve, read honestly

- **learn_fb**: ext content-only catch pass 0 -> pass 6, change worst / mid / best (pts): +1.3 / +2.1 / +0.1; legacy -0.4 / +0.0 / -0.6; mid-case ext curve 71.1, 71.8, 71.8, 72.6, 72.8, 73.3, 73.2; still moving at pass 6 (last two steps 0.49, -0.12 pts); rollbacks 1; mid-case false alarms 1.6% -> 2.0% ; lean-pipeline units mid 5.70 -> 5.58.
- **learn_nofb**: ext content-only catch pass 0 -> pass 6, change worst / mid / best (pts): +2.8 / +3.3 / +0.5; legacy +0.3 / +0.3 / -0.4; mid-case ext curve 71.1, 71.9, 73.2, 73.6, 73.5, 73.5, 74.4; still moving at pass 6 (last two steps 0.00, 0.92 pts); rollbacks 1; mid-case false alarms 1.6% -> 2.0% ; lean-pipeline units mid 5.70 -> 5.68.
- **learn_fb_noguard**: ext content-only catch pass 0 -> pass 6, change worst / mid / best (pts): +1.0 / +0.9 / -0.6; legacy -1.5 / -0.6 / -1.0; mid-case ext curve 71.1, 71.2, 70.8, 71.9, 71.7, 71.9, 71.9; flattens: last two passes moved by 0.25 and 0.00 pts; rollbacks 0; mid-case false alarms 1.2% -> 1.1% ; lean-pipeline units mid 5.74 -> 5.65.
- **pois20_guard**: ext content-only catch pass 0 -> pass 6, change worst / mid / best (pts): +0.8 / +0.7 / -0.4; legacy -0.4 / -0.5 / -1.1; mid-case ext curve 71.1, 71.4, 72.2, 71.9, 71.9, 71.9, 71.9; flattens: last two passes moved by 0.00 and 0.00 pts; rollbacks 3; mid-case false alarms 1.6% -> 2.1% ; lean-pipeline units mid 5.70 -> 5.64.
- **pois20_noguard**: ext content-only catch pass 0 -> pass 6, change worst / mid / best (pts): +1.3 / +1.8 / -0.6; legacy -2.0 / -1.4 / -1.4; mid-case ext curve 71.1, 70.3, 70.3, 70.3, 70.8, 71.8, 72.8; still moving at pass 6 (last two steps 0.99, 1.05 pts); rollbacks 1; mid-case false alarms 1.2% -> 1.6% ; lean-pipeline units mid 5.74 -> 5.63.

References at pass 0 (the checks): observer solo (max of 4 observer scores, legacy, 3% FPR) 49.6 / 67.8 / 74.4 (main observer alone 50.8 / 67.9 / 75.7). Removing the observers entirely (content-only, ext): 58.4 / 68.3 / 76.5; with main observer: 59.8 / 69.8 / 77.3; with main + 3 sub observers: 60.4 / 71.1 / 78.3.

## Bottom line
- Learning over 4-6 passes gave a small and noisy gain: content-only extended-set catch +0 to +3 pts at the middle case, nothing measurable on the legacy set, false alarms up slightly (1.6% -> 2.0%). Feeding what the observers learned back into the main brain (feedback) did NOT beat observers-only learning in this run. The curve is flat to slowly rising, not a step. Observer-alone catch got slightly WORSE with learning because accepted lines include attack-like items (about 30% of accepted lines under poisoning). The drift/canary guard rolled back 1 to 3 passes; the admission rule did not stop adaptive poison items by itself.
- One random seed per variant: differences under about 1.5 points are inside noise. This does not support a claim that the observer is the main catch-rate driver; it supports 'a helpful extra voice with a small gain'.


## Caveats
- Observer value is small on this data because the other five brains already see the same benign text; the sub observers add the most in the harder extended set. Learning gain on the observers themselves is limited by how little novel benign text exists (1,200 new lines in all).
- 'Faster and better power usage' shows up as lower lean-pipeline units / deep share only if the observers let the cascade skip deep brains; units are modelled (A), the measured microseconds per item are Python timings on a loaded box and are noisy.
- Attack share among accepted lines is not zero even with guards: in-vocab mimics look benign to the main brain. See the poisoned rows for what that does.

