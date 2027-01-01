# REMAINING-GAPS - what is still open in the 31

Run Thu Dec 10, 2026 (Pacific time). No claim text.

| # | Packet | What is done | Exact gap left | What closes it |
|---|---|---|---|---|
| 98 | T | nothing stated | Lip locking with two branches: needs measured lip mass, stiffness, damping and opening area per player; no source read gives them | Artificial-mouth bench on a built two-branch horn, or a published lip-parameter set |
| 80 | V | flat-face upper bound 12.4884 / 7.80527 / 4.68316 MPa and next-face Wagner values | Real flat-keel impact peak with air cushioning | Drop test of a flat-keel section |
| 81 | V | Ikeda normal-force damping, added ratio 0.00819781 / 0.017263 / 0.0271955 | Ikeda hull-pressure component (needs the pressure-integral data for the keel shape) and real ship size | Roll-decay tank test, or the full Ikeda method once hull lines exist |
| 82 | V | Holtrop form factor 1.34662 to 1.19515 across tapers | Wave resistance and seakeeping of the walnut plan forms | Hull lines on record, then tank or CFD |
| 84 | V | eddy drag and inner tilt | Active gap-control power and stability (passive magnetic support cannot be stable in all directions) | Magnet and sensor design, then bench |
| 88 | V | store sized with the measured 45.98-38.91-15.11 wt% eutectic (248.32 +/- 7.37 kJ/kg) | Fusion heat of the 388.5 C mix on file (49.0-18.5-32.5 mol%) not published in sources read | DSC on that mix, or a paper that reports it |
| 108 | F7 | wick water exchange 2.52788 / 9.58629 / 13.6051 g/kg (30 C, 70 %) | Salt carry-over from a held wick into the air | Bench: air downstream of a wetted LiCl wick, chloride sampled |
| 123 | XRUN-L6 | turbulence and entrance flow ratios | Shaper wear on soft cell walls | Wear data for the wall material, or a cycling bench test |

Also kept as leftovers to watch (not gaps in these 31, but worth rechecking later):
- #30 steel grain model reproduces the direction of S7 but is not calibrated; S7 fraction values still need reading.
- #15 / #118 / #136 lock capacities are computed, but a margin needs the frame and engine load cases.
- #40 loop trapping excludes bends; a tight bend lowers it (bench).
- #59 uses the pressure-vessel small-opening rule as a conservative reference; the pipeline code and the fitting datasheet set the real rating.
- #99 uses published offset-strip fin data as a proxy; the exact alternating-turn field needs CFD or bench.
- #86 prior-art search on barriers and wave energy was not part of the sims; it stays for the prior-art pass.
