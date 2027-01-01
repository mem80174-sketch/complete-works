# HEADER WIDTH DECISION — PN-3 thin-header independent claim 

**PRIVATE. Draft aid. Nothing filed.** Sat Nov 28, 2026 (Pacific time). The words : "".

## 1. What "1.5 mm" refers to

- **1.5 mm does not appear as a header width anywhere in your logged words or in the PN-3 files.** The only place "1.5mm" appears in your words is this message. The decision list you approved on showed the thin header as **wider than 2 mm and narrower than 5 mm** (dependent claim about 2.5 to 4.5 mm).
- The nearest numbers in the files are: the thin-manifold prior art **US 7,353,859 (manifolds 0.5 to 2 mm)**, so 1.5 mm sits **inside that old range**; and the fin gap and wall, which are at least about 0.2 mm (a different dimension).
- So I treated "1.5 mm" as a header width. **If you meant a different dimension, tell me which**, and I will redo the check for that one.

## 2. What the simulation says (header sweep, 792 modes)

The header sweep ran 792 modes (liquid, base material, pump class, height, shape) at header widths 1, 1.25, 1.5, 1.75, 2, then 2.5 to 6 mm in 0.5 mm steps, and 7, 8, 10, 20 mm, scoring the worst-channel heat flux (ASSUMED model inputs; bench test B11 needed).

- A **1.5 mm header is the best width in 0 of 792 modes**; it gives a median of **about 60 % of the best flux** (only 3.5 % of modes reach 95 % of best).
- The best width is most often **3.5 to 5 mm** (3.5: 86 modes, 4: 120, 4.5: 113, 5: 88, 5.5: 60, 6: 86); only 6 of 792 are best at 2 mm and 26 at 20 mm.

| Claim range tried | Modes where the best width is inside it | Median flux vs best | Modes within 95 % of best |
|---|---|---|---|
| 1.5 mm only | 0.0 % | 59.6 % | 3.5 % |
| above 1 mm, up to 2 mm (art-covered) | 0.8 % | 78.3 % | 17.0 % |
| above 2 mm, up to 4.5 mm | 50.3 % | 100.0 % | 81.7 % |
| above 2 mm, up to 5 mm | 61.4 % | 100.0 % | 85.6 % |
| above 2 mm, up to 6 mm (CHOSEN) | 79.8 % | 100.0 % | 86.7 % |
| above 2 mm, up to 7 mm | 87.6 % | 100.0 % | 92.3 % |
| above 2 mm, up to 10 mm | 96.0 % | 100.0 % | 97.0 % |

(The worst mode in each range is 0 % because in some modes no width in the range works; those modes want a wide header.)

## 3. Decision (taken on your "do what you think is best here")

1. **Independent claim 6 stays: wider than 2 mm and not wider than 6 mm.** Best in 79.8 % of modes, within 95 % of best in 86.7 %, and it stays clear of US 7,353,859 (0.5 to 2 mm).
2. **Your approved 2.5 to 4.5 mm range stays as dependent claim 7** (best in 50.3 % of modes; nothing you approved is lost).
3. **1 to 2 mm headers (including 1.5 mm) are recorded as an art-covered mode, not claimed**: weak in the sim (best in 0.8 % of modes) and inside the old art.
4. **7 to 10 mm headers are kept as modes** (up to 7 mm would cover 87.6 %, up to 10 mm 96.0 %); they can be claimed later if the two-days-before re-screen finds no art in that range. A wider claim is weaker against art, so I did not widen it now.
5. PN-3 was backed up, rebuilt and re-checked: 23 claims, 5 independent, 0 machine-check problems. The flag-A note in the draft is now marked "decided ".

## 4. Plain-words reasoning

A claim has to be wide enough that a copycat cannot slip under it, and narrow enough that older documents do not already cover it. The old art covers thin headers up to 2 mm, and the sim shows that wide headers (7 mm and up) are only best in a minority of designs. 2 to 6 mm is the band where most designs do best and where the old art does not reach. 1.5 mm is inside the old art and is not the best width in any mode, so claiming it would be both weak and unsupported.
