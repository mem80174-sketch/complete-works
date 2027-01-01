# #386 add-on tests (Wed Dec 2, 2026, PT) — first-order, worst / mid / best

Scripts: sim_.py (a-h, earlier) and sim_.py (i-m and media). Data: SIM-RESULTS-.json, SIM-RESULTS-.json. ASSUMED inputs are labelled; nothing measured or bench-tested. Not claim figures. Sand was only the video's picture: media tested are fluids, gases, gels, supers, plasma, powders and granular solids, magnetic or charged media, light, waves, and set solids.

## New items
| Idea | Verdict | Numbers (first order) | Gaps |
|---|---|---|---|
| (i) half-length arms on the plus, alone or mixed with full arms | **Mixed is useful; half-only is worse** | Area-mean completed rebuilds per turn (fill constant ASSUMED 0.5 / 0.2 / 0.05 of a turn). Plus with 4 full arms: 1.57 / 2.85 / 3.97. Plus with 4 half arms (reach half the radius): 0.39 / 0.71 / 0.99, reaching only 25% of the bed area. 2 full + 2 half: 1.34 / 2.09 / 2.49, whole bed reached. 4 full + 2 half: 1.61 / 2.99 / 4.43 (a little above the plain plus; the extras add rebuilds near the hub). Single bar: 1.26 / 1.84 / 2.0. Half arms save arm length (2 vs 4 for half-only) and let you work a zone harder; they do not replace full arms. | real demand map |
| (j) folding or jointed segments, angles narrower or wider | **Better for flexibility; geometry only** | Cross-track span of a segment = length x sin(angle to travel): 15 / 30 / 45 / 60 / 90 deg gives 0.26 / 0.50 / 0.71 / 0.87 / 1.0 of full span; along-travel contact 0.97 / 0.87 / 0.71 / 0.50 / 0. One set of hardware can switch coverage and pitch. | joint wear, load, sealing: needs_sim |
| (k) tilts, including a sweep | **A sweep is worth running; best tilt differs by medium** | Granular drag vs flat blade (friction angle ASSUMED 40 / 30 / 20 deg): tilt 15 / 30 / 45 deg = 1.7 / 3.0 / 6.5 at 30 deg friction (1.9 / 3.3 / 5.9 at 20; 1.7 / 3.3 / 13.6 at 40); the model blows up as tilt plus friction nears 90 deg, so steep tilts are worse for granular. Liquid or gas normal force goes with sin^2 of the tilt: 0.07 / 0.25 / 0.50 / 0.75 at 15 / 30 / 45 / 60 deg. Light: a bed tilt of 2 / 5 / 10 deg on a 5 deg beam changes bounce spacing to 0.71 / 0.5 / 0.33 of the untilted spacing. | gels, supers, plasma: needs_sim |
| (l) staggered placement | **Better (confirmed)** | Two bars: coincident (offset 0) = one bar: 1.26 / 1.84 / 2.0. Offset 0.2 of a half turn: 1.46 / 2.52 / 3.73. Evenly staggered (the plus, 90 deg): 1.57 / 2.85 / 3.97. Even stagger is x1.25 / x1.55 / x2.0 over coincident, and the peak simultaneous load is one shaper not two. | real loads |
| (m) prisms: whichever is best per use | **Right rule; neither is always better** | Normal vs reverse (4-way split) delivered share (loss ASSUMED 10 / 5 / 2% per pass): demand at half the heat limit: normal 0.90 / 0.95 / 0.98 beats reverse 0.81 / 0.90 / 0.96. At 1.5x the limit: reverse 0.81 / 0.90 / 0.96 beats normal 0.60 / 0.63 / 0.65. At 4x: reverse wins by far. A job that needs the full combined intensity at one point: normal. So: reverse where heat or spread limits, normal where it does not or where full intensity is needed; test each use. Replaces "reverse as default" in the run. | per-use test: needs_sim |

## Earlier items (a)-(h) are in SIM-VERDICTS-.md (unchanged except (a): k shapers) 

## Media first order (public physics; numbers only where public data exists)
- **Liquids (Newtonian):** flow at the same pressure goes as gap cubed: gap ratio 1.25 / 2 / 3 gives x1.95 / 8 / 27.
- **Gels and pastes (shear-thinning, power-law index ASSUMED):** flow goes as gap to the power 2+1/n. n = 0.5: x2.4 / 16 / 81; n = 0.8: x2.1 / 9.5 / 36. Wide-thin switching is stronger in a shear-thinning gel than in water. Real index of the gels: needs_sim.
- **Gases and air:** cube law only if continuum and incompressible; slip and compressibility at small gaps: needs_sim.
- **Superfluids, supersolids, supergases and plasma:** needs_sim (no honest first-order figure).
- **Powders and granular solids (including shell powder, ceramic and metal bits):** 1.69 to 1.86 times the fill per cell in a deep groove vs flat in the 1-D toppling model with dry fine-granular repose angles; other powders need repose and cohesion data: needs_sim.
- **Magnetic or charged media:** plain neutral grains need about 2,042 T^2/m, iron-bearing powder about 0.03 T^2/m; charged grain force over weight upper bound 1.8 / 20 / 184 at 0.3 / 1 / 3 MV/m.
- **Light:** bounce transmission at 0.95 / 0.98 / 0.995 reflectivity, thin 0.64 / 0.84 / 0.96, 2x wide 0.80 / 0.92 / 0.98 (smooth or set lanes).
- **Waves (sound, radio, pressure):** a lane of width w passes waves above a cutoff of about speed over twice w (public duct and waveguide physics): sound in air 17.2 kHz at 1 cm width and 5.7 kHz at 3 cm; radio 15 GHz at 1 cm and 5 GHz at 3 cm. A width switch moves the cutoff, which is a band filter in the lane.
- **Set solids (ceramic mats):** the shaper works at manufacture, then the lanes are set. In-service reshaping needs a softening or phase-change solid: needs_sim.

## Which ideas fit which media (Y fits, P partial, N no, S needs_sim)
| medium | a more shapers | b zoned | c adj. pins | d no-moving-part fields | e diodes | f all-light bounces | g prisms around | h/m prism per use | i half arms | j jointed segments | k tilts | l staggering |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| liquid | Y | Y | Y | P(needs | conductive/magnetic | liquid) | Y | N(lanes | not | light) | N | Y | Y | Y | Y | Y |
| gas | Y | Y | P(needs_sim | pins | in | a | gas | stream) | P(ion | wind) | Y | N | N | Y | Y | Y | Y | Y |
| gel | Y | Y | Y | P | Y | N | N | Y | Y | Y | Y | Y |
| super-states | S | S | S | S | S | N | N | S | S | S | S | S |
| plasma | S | S | N | Y(field | is | native) | S | N | N | S | S | N | S | S |
| powder/granular | Y | Y | Y | Y(if | responsive) | Y | N | N | Y | Y | Y | Y | Y |
| magnetic/charged | Y | Y | Y | Y | Y | N | N | Y | Y | Y | Y | Y |
| light | Y | Y | P(mirrors/guides | set) | N(no | field | force) | Y | Y | Y | Y | Y | Y | Y | Y |
| waves | Y | Y | P | P | Y | P(guide | width | = | cutoff) | Y | Y | Y | Y | Y | Y |
| set solid | Y | Y | Y | N | P | N | N | Y | Y | Y | Y | Y |

Honest read: nothing here depends on sand. Light and wave lanes use the width switch and prisms, not a loose-carrier refill; magnetic, charged and plasma media suit the field-formed version; fluids, gels and gases suit the coolant mode and the cube-law flow switch.

##: planforms and parts in all materials and shapes
- **Zigzag, wavy, curved arms: useful for timing and load spreading, not for more rebuilds.** Curved arm lagging 30 / 90 / 180 deg spreads crossing instants over 0.08 / 0.25 / 0.5 turn; wavy arm length x1.02 / 1.09 / 1.46 (amplitude 0.05 / 0.1 / 0.25 of wavelength); zigzag with 45 deg legs x1.41. Mean crossings per turn unchanged to first order; longer arms add drag and wear. Effect on each medium: needs_sim.
- **All shapes, sizes, thicknesses, patterns, and all material combos and hybrids for every part:** far too many to test by hand; this is the run's job (Q67). No figures invented.

##: dimples and diodes along the shaper lines (worst / mid / best; first order)

| Idea | Verdict | Numbers | Gaps |
|---|---|---|---|
| Dimples along the line, for light | **Better at catching stray light, modestly** | Fraction of isotropic stray light in a cone of half-angle 15 / 30 / 45 / 60 deg: 0.017 / 0.067 / 0.146 / 0.250. Times packing (ASSUMED 0.3 / 0.5 / 0.7) at 45 deg: about 0.044 / 0.073 / 0.102 of stray light. | real acceptance and packing |
| Diodes along the line, for light | **Better than tips only, if waste is spread along the line** | Upper bound, no shadowing: N diodes catch N/2 times as much as two tip diodes (N=4 / 8 / 16 → x2 / x4 / x8). | shadowing, overlap, absorption length: needs_sim |
| Dimples for heat | **Modest area gain** | Hemispherical dimples, area ratio 1.2 / 1.5 / 1.9 at packing 0.2 / 0.5 / 0.9. Real heat-transfer gain is less than the area ratio. | fin efficiency: needs_sim |
| Dimples for sound or RF | **Only if sized to the band** | Rayleigh scatter falls as (size/wavelength)^4: 0.00001 / 0.0001 / 0.0039 at size 0.05 / 0.1 / 0.25 of a wavelength. Small dimples do almost nothing to long waves. | needs_sim per band |
| Dimples in liquids, gels, powders | **May be worse** | Extra wetted area 1.2 / 1.5 / 1.9; dimples may clog in a powder or paste and add drag in a liquid. Keep as a mode and test. | needs_sim |
| Together vs each alone; some or all of the line; best planform | For the run. Both together and each alone stay options. The line follows whatever planform tests show is best (claim 53 family). | — |

Sand is not required as a #386 medium. Claim 50 already allows a powder or granular solid, which could include sand if a later test showed a use. See the sand-search notes in the report.
