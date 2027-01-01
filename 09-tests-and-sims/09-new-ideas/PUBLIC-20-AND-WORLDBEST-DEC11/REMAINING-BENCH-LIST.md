# REMAINING-BENCH-LIST - what still needs a bench test, a datasheet, a site, or the input

Run: Fri Dec 11, 2026, after (America/Los_Angeles).. Public packets only. No claim text.
Type: BENCH (physical test), DATASHEET (published value still to find), SIM (can run on the box later), SITE (named-site data), the INPUT (the words or choice).

## From the 20 checks
| # | Packet (docket) | What is left | Type |
|---|---|---|---|
| 1 | F8 (055) | Sequential ray trace with the real relay drawing (field half-angle, aperture vignetting, eye-box clipping); photopic weighting of vendor reflectance curves | the INPUT (relay layout), then SIM |
| 2 | 384 (042), PN-9C (039) | Liquid-film resistance and wetting share on the contactor plate; vendor contactor curves; recheck of the transcribed Conde cp coefficients | BENCH + DATASHEET |
| 3 | V (051) | DSC fusion heat of the exact 388.5 C composition (49.0-18.5-32.5 mol %); published neighbour 199.3 J/g at 383.5 C is 1.2 mol % away | BENCH (DSC) |
| 4 | 383 (041) | Measured cell temperature under the pulse set; split-cell energy per kg | BENCH + DATASHEET |
| 5 | 045 | Published sludge BMP; mobile-unit yield share; recheck the Jenbacher efficiency on the datasheet itself | DATASHEET |
| 6 | 047 | Published low-end round trip; published regenerative-conveyor efficiency | DATASHEET |
| 7 | V (051) | 3-D eddy FE of the slotted plate; control power of the chosen permanent-magnet layout | SIM + BENCH |
| 8 | V (051) | Finite depth, barrier thickness and close-spacing coupling (BEM or tank test); prior-art search on barrier arrays | SIM / BENCH + counsel or search vendor |
| 9 | V (051) | Hull lines for Holtrop wave part, Ikeda hull-pressure part and seakeeping | the INPUT, then SIM |
| 10 | V (051) | Class-rule knockdown factors and FE on the ring-frame scantlings | SIM + rule book |
| 11 | 044 | Splitter (demultiplexer) loss; coupling loss; a published sub-100 ps switch figure for the gel version | DATASHEET |
| 12 | 046 | 3-D discrete-pin potential solve; published polarization curves for steel in pipe water; bench potential survey | SIM + DATASHEET + BENCH |
| 13 | F8 (055) | Drop test or nonlinear FE of 0.5 and 1.0 mm polycarbonate shells | BENCH |
| 14 | CX (049) | Nothing left for the share question (geometry-limited) | - |
| 15 | DC (050) | Named site: climate, soil, water price; capture share and night coil stay modeled until then | SITE |
| 16 | F7 (054) | The slot gap; clamped-strip mode-shape correction; Sanderson 2016 crossflow figures | the INPUT + DATASHEET |
| 17 | 382 (043) | Fong-Glover 1984 spacing values (library copy); weight vs atomic percent in S2 / S5 | DATASHEET |
| 18 | HY (048) | Optional: open the 1985 primary to confirm the secondary restatement | DATASHEET (optional) |
| 19 | C (053) | The chosen host and its measured spectrum | the INPUT / SITE |
| 20 | 382, 383, 384 locks | The frame and engine load cases; fatigue at the real root radius | the INPUT |

## Bench-only items carried from the Dec 10 lists (unchanged)
Trumpet lip model and bore impedance (052); flat-keel air-cushion drop test (051); salt carry-over from the wick and contactor (054, 042); shaper wear on soft channel walls (041, 042, 040); loop bend losses (044); static-field corrosion effect (046); split-cell C-rate (039).

## Leftovers to watch (exact gaps, kept)
- Exhaust low end 382.22 C vs Wei 2020 eutectic 383.5 C: 1.28 K short; vs Villada onset 388.20 C: 5.98 K short.
- Published fusion heats of near-eutectic sea-salt chloride mixes: 199.3 J/g (Wei 2020) vs 248.32 +/- 7.37 kJ/kg (Wang 2021): 24.5961 % apart.
- Wang-basis store at 450 C: this run 294.585 kJ/kg vs earlier 293.853 kJ/kg (0.249 %, integration start point).
- Wave barrier: Wiegel 0.71539 vs Ursell 0.417967 at draft/wavelength 0.1 (Wiegel high); Wiegel 0.864401 vs Ursell 0.89639 at 0.159 (Wiegel low). Crossover between 0.1 and 0.159.
- Wave barrier best spacing at draft/wavelength 0.1: FU1 0.3395 vs Ursell-phase 0.388 of a wavelength.
- Pins, middle case standard Mg: file 0.177167 m vs 2-D band 0.1424 m vs line + spreading 0.0752606 m (4 pins).
- Gel loop door: 0.889047 at FU7's 100 ps vs 0.0293587 at the published 3 ns switch.
- Contactor worst case Re 3020.77 sits in the transitional range, where the laminar Sherwood number is not strictly valid.
- 25 kg craft, 0.5 mm full shell: gust buckling margin 0.815582 at 30 m/s (0.2 knockdown); 1.83506 at 20 m/s.
- Relay best: 2 TIR prisms with AR faces 0.970387 vs file best 0.953 (0.017387 above).
