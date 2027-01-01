# STILL-NEEDS-RUNS - public packet rough numbers with no real-datasheet swap or deep sim yet

Run: Thu Dec 10, 2026, after. No claim text. Public packets only. Ranked by how much each one moves filing strength (the core number a packet rests on comes first). "Type" says what closes it: SIM (can run on the box), DATASHEET (published value to find), BENCH (physical test), the INPUT (the words or choice).
Count of ASSUMED tags left in each spec (indicator only): 382 15, DC 15, CX 9, HY 8, V 8, F7 7, F8 6, 383 5, 384 4, 046 4, 045 4, PN-9C 4, 044 3, 047 3, C 2, T 2.

| Rank | Packet (docket) | Rough number still on file | Why it matters | Type | Suggested next run |
|---|---|---|---|---|---|
| 1 | F8 (055) | Relay transmission 0.582 / 0.782 / 0.953 from the Nov 26 model; per-coating spectral and polarization loss not modeled; relay half-angle 2 to 6 deg ASSUMED | Every S* and top-up number in 055 rests on T | SIM + DATASHEET | Ray-trace the prism relay with published coating reflectance curves (protected silver and aluminum, dielectric stacks) and real glass absorption |
| 2 | 384 (042) and PN-9C (039) | Contactor effectiveness and regenerator efficiency 0.5 / 0.7 / 0.85 ASSUMED | Sets delivered cooling and warm-loop water output | SIM + DATASHEET | NTU-effectiveness model for a falling-film contactor with published LiCl mass-transfer correlations; vendor curves if found |
| 3 | V (051) | Fusion heat of the 388.5 C MgCl2-KCl-NaCl mix not published; store sized on the 401.4 C mix | Store size of the sea-salt unit | DATASHEET, then BENCH (DSC) | One more literature pass (DLR / NREL chloride reports), else DSC |
| 4 | 383 (041) | Split-cell energy per kg not on file; R2 usable share 0.75; cell temperature rise not measured | High-energy side of the pair, and the heat-and-life case that now carries the pair | DATASHEET + SIM | Thermal model of the A123 cell under the pulse set using published entropic and resistance data |
| 5 | 045 | Dry share, volatile solids, methane yield, engine efficiency, mobile-unit yield share all ASSUMED | Every hub and d* number | DATASHEET | Swap in published biochemical methane potential ranges for food waste and sludge and published CHP efficiencies |
| 6 | 047 | Round-trip efficiencies 0.70 / 0.80 / 0.85 ASSUMED | Every kWh per tonne value | DATASHEET | Published round-trip values for gravity storage, pumped hydro and regenerative conveyors |
| 7 | V (051) | Active gap-control power for magnetic supports; 3-D eddy check of slotted plates (FU3 used a first-order scaling) | Whether magnetic supports beat rolling supports | SIM | 2-D or 3-D eddy FE of a slotted plate and a control-power estimate from published maglev data |
| 8 | V (051) | Wave-barrier reflection phase (sets where the FU1 windows sit); barrier and wave-energy prior art not searched | Array spacing rule | SIM + prior-art pass | BEM or linear potential-flow run on the actual barrier shape |
| 9 | V (051) | Ikeda hull-pressure damping component, wave resistance and seakeeping of the walnut forms | Hull performance numbers | the INPUT (hull lines), then SIM | Once the owner gives hull lines: Holtrop full resistance and strip-theory seakeeping |
| 10 | V (051) | Ring-frame tripping, frame-shell sharing, out-of-roundness (FU4 is conservative) | 200 m hull scantlings | SIM | Class-rule check (ABS or DNV submersible formulas) on the FU4 sizes |
| 11 | 044 | Merged splitter and switch insertion loss at the tip | Net loop budget | DATASHEET | Published thin-film lithium niobate switch insertion-loss figures |
| 12 | 046 | Reach model: half the driving voltage at the pin ASSUMED | Pin spacing and count | SIM | 2-D potential solve inside the pipe with published polarization curves |
| 13 | F8 (055) | Clear shell stiffness and impact at 0.5 mm (FU2 used mass only) | Whether thin canopies hold up | SIM | Plate and shell buckling and drop-impact estimate with published polycarbonate modulus and impact data |
| 14 | CX (049) | Orb power 0.31831 W/cm2 at 0.05 m vs pad power | Source sizing | DATASHEET | Brighter published source datasheets |
| 15 | DC (050) | Water capture share 0.165 vs 0.3655 ceiling; night air coil 10 MW ASSUMED; rain-pole pumping cost vs local water price | Water-reuse numbers | SITE DATA | Published soil and climate data for a sample site |
| 16 | F7 (054) | Added-mass G 0.5 to 0.8 for a strip in a slot; Sanderson crossflow phi not converted | Sensor band and filter share | DATASHEET | Literature pass for strip-in-slot added mass; convert Sanderson figures |
| 17 | 382 (043) | Steel plate spacing by cooling rate (S13 values unreadable); titanium 10 to 20 C/s window; nickel basis in S2 / S5; additive preheat primary source | Material-version wording only | DATASHEET | Literature pass |
| 18 | HY (048) | Beris yield-number definition to verify against the paper | One stated relation | DATASHEET | Read the Beris 1985 definition |
| 19 | C (053) | Host vibration spectra for the harvester (run is nondimensional) | Harvester output in watts | SITE DATA / the INPUT | Published vibration spectra for pumps, fans and vehicles |
| 20 | 382, 383, 384 locks | Frame and engine load cases | Lock margins (FU5 gives capacities only) | the INPUT | The load cases, then a margin table |

Bench-only items that no sim can close (kept from REMAINING-GAPS and the leftovers list): trumpet lip model and bore impedance (052), flat-keel air-cushion drop test (051), salt carry-over from the wick and contactor (054, 042), shaper wear on soft channel walls (041, 042, 040), loop bend losses (044), static-field corrosion effect (046), split-cell C-rate (039).

Leftovers to watch (exact gaps, kept, not dropped):
- Chloride eutectic onset 388.20 C vs exhaust low end 382.22 C: 5.98 K short.
- NaCl melt 800.7 C (CRC) vs 802.05 C (NIST 1075.2 K): 1.35 K.
- 200 m pressure printed 2012370 in DEEP-SIMS-31 vs unrounded 2,012,365.76793 Pa: 4.23207 Pa print rounding.
- Loop trapping seed spread: silica 0.911717 vs 0.911938 (0.000221), gel 0.899362 vs 0.899543 (0.000181).
- FU6 mixed regime 43.0922 vs DEEP-SIMS-31 both-turbulent 15.7846 at gap ratio 5 (different regime assumptions; both kept).
- FU1 model: a badly spaced second row blocks less than one row (0.830019 vs 0.923485 at 6 s peak); recheck with the real reflection phase.
