# v2 drawings — closer to 37 CFR 1.84 (still needs a registered draftsperson's review)
Files: `drawings/FIG1–FIG9.png` (200 dpi), `drawings/DRAWINGS-v2-FIG1-9.pdf`, generator `drawings/make_drawings_v2.py`. The v1 drawings are untouched.

**Rules applied:**
- US letter sheet; margins top 2.5 / left 2.5 / right 1.5 / bottom 1.0 cm.
- Black lines only; no colour or grey fill; hatching only for sections; FIG. 8 dots are open circles.
- Reference numerals 14 pt (cap height about 0.35 cm, above the 0.32 cm minimum).
- "FIG. n" under each view; sheet numbers "n/9" at the top centre inside the sight area.
- No titles or captions. Minimal one-to-three-word legends only in the block, flow and timing diagrams (FIG. 5, 6), which 1.84(o) allows.

**Remaining for the draftsperson:**
- Exact line weights and scale.
- Numerals placed so leader lines never cross.
- Choose 8.5 × 11 in or A4.
- Confirm that FIG. 7 (a bar graph) is acceptable. The lineup **table** moves to the specification as TABLE 1 (see `../DRAWINGS-KEY.md`, FIG. 7 rows), because tables belong in the specification under 37 CFR 1.58.

| FIG. | View | Numerals |
|---|---|---|
| 1 | Tower section | 100–122 (unchanged from v1) |
| 2 | Prism / unequal paths | 202–216 |
| 3 | Package top view | 302–310 |
| 4 | Cooling layer cutaway | 402–414 |
| 5 | Gating block + timing | 502–508 |
| 6 | Method flowchart | 602–614 |
| 7 | Package bandwidth per embodiment (bar graph; labels: generation 1/2, level V/M/B, line C/M/P) | 702 Commercial (open bar), 704 Military (single hatch), 706 Private (cross hatch) |
| 8 **new** | Die top view: shaft + edge rows | 802 die; 804 central optical shaft; 806 beam positions in shaft (rings); 808 first edge lane row; 810 second edge lane row; 812 shaft-to-edge route |
| 9 **new** | Graded cooling die over a processor hotspot | 902 processor die; 904 hotspot region; 906 normal-density pin fins; 908 high-density pin fins above the hotspot; 910 memory dies of the tower |
