# REMAINING-BENCH-LEFTOVERS

Kept, not tossed. Exact gaps as recorded.

## Need a physical bench or prototype test (18)
| # | Packet | Leftover | Exact gap now |
|---|---|---|---|
| 1 | PN-9C | Exact zone limits per cell type: set by test; the run uses the spec windows 400-600 C and 600-1000 C. | Zone lower limits per real cell still set by test; CSZ/YSZ conductivity table narrows the electrolyte choice only |
| 13 | 384 | Salt carry-over into supply air: test item only. | Salt carry-over is a test item |
| 19 | 382 | Sim for [claim reference omitted]py and sim_claim17_coupled.py, results in the JSON files beside them. Analytic model, assumptions ASSUMED (see spec 6.9.1). Nothing built or measured. | Analytic sim only; nothing built |
| 23 | 382 | v2 (2) titanium cooling-rate window differs between sources: partly fixed. Gap kept: S9 calls about 100 degrees C per second martensite, while S8 calls 410 to 20 massive; neither reports a rate between 10 and 20; S12 (Ren 2026) reports basket-weave at a quoted 10^3 to 10^5 K/s with a 740 degrees C preheat, which the furnace window does not cover. [claim reference omitted] | No published rate between 10 and 20 C/s |
| 25 | 382 | v2 (4) [claim reference omitted] Gap kept: the model shows matched angles give fewer plate crossings for cracks along the lamellae (three sets 1.732051 matched vs 2.000000 at 30 degree offset; four sets 2.414214 vs 2.613126 at 22.5 degree offset), so offset angles may be better for that crack path. Not verified; assumptions unverified. [claim reference omitted] | Angle model unverified |
| 26 | 382 | v2 (5) benefits are directions to test: kept. | Benefits are test directions |
| 29 | 382 | Gap, steel spacing: no published spacing-by-rate value; S13 values not readable; S16 gives only one 3-D sideplate size at 7 degrees C per second. The modeled thickness brackets S16 (3.013168 um window A, 10.31957 um window B versus 6.15 and 7.05 um published heights) but the window is assumed. Spacing = twice thickness is assumed. | No readable published spacing-by-rate |
| 31 | 382 | Near-miss, titanium window: [claim reference omitted]1 and about 10 degrees C per second; no published rate between 10 and 20 degrees C per second, and S9 names about 100 martensite while S8 names 410 to 20 massive. | Same window gap as 23 |
| 36 | 044 | Loops lower and longer for gravity : model gives 1.09e-16 per metre shift, about 1e-10 to 2e-10 of one linewidth, net zero around a closed loop. Gap: no loss mechanism found that depends on up or down; recheck if a gel shows a direction-dependent loss. | Needs a measured direction-dependent gel loss |
| 37 | 044 | Spinning pin magnet per loop : fixed garnet in the feed beat it in the model; inside the loop the hold fell from 351 ns to 35 ps. Gap: no data on a spinning pin's field at loop scale. | No spinning-pin field data |
| 47 | 045 | Mobile unit at 0.70 / 0.80 / 0.90 of hub yield ASSUMED. | Mobile-unit yield share needs a built unit |
| 51 | 046 | Magnetic field from the pins : no published mechanism found by which a static field stops corrosion in protection practice; protection here is by current. Gap: untested; recheck with any new data. | Static-field corrosion effect untested |
| 57 | 046 | Drinking-water approval of a zinc-bearing liner (NSF/ANSI 61 or the local rule) not checked. | NSF/ANSI 61 needs a tested product |
| 71 | CX | Orb power 0.31831 W/cm2 at 0.05 m vs pad power: gap is the reason the source is timing first; recheck with a brighter source. | Needs a brighter source |
| 92 | T | Model peaks do not match a real trumpet (no mouthpiece cup or bends); needs a bench impedance measurement. | Bench impedance measurement |
| 105 | F7 | A: whether the lane flow noise masks the strip in a real pipe was not run. | Lane noise masking in a real pipe |
| 127 | XRUN-L10 | the #382 material-version plates as a wear surface for the #386 shaper were considered and NOT proposed: no published figure on file ties plate microstructure to wear in this use (test direction only). | Plate wear test |
| 134 | XRUN-U6 | an allowed C-rate for split cells (PN9C-P2 as first drafted): none on file. | Split cells (water-splitting) C-rate needs test |

Also from this pass (new bench needs that the sims exposed):
- Cell temperature rise with and without the capacitor (B6 heat route; 1.514342 x fade per +10 K).
- Real regeneration rate above the threshold for working LiCl with 35-45 C heat (B3).
- Real hold time of a built NaCl store including edges and supports (B7 counts flat walls and latent heat only).

## Need site data, a regulator, certification paperwork, or the own words (not a bench) (22)
| # | Packet | Status | Note |
|---|---|---|---|
| 8 | 383 | OPEN - needs the drive profile | No drive profile in #386 |
| 17 | 382 | OPEN - needs the load inputs | No frame or engine load cases in the words |
| 34 | 382 | DUPLICATE of 25 | Tracked under 25 |
| 45 | 045 | OPEN - site data | Site waste mix, tipping fees, power prices |
| 49 | 045 | OPEN - jurisdiction | Permits and digestate rules per site |
| 52 | 046 | OPEN - the meaning | Barrier mode used; not a card |
| 61 | 047 | OPEN - the inputs | Rebound, mass and hop height not in the words; sweep kept |
| 70 | CX | OPEN - the input | 5.82 link unknown; watch |
| 74 | DC | OPEN - site data | Soil alpha and site |
| 75 | DC | OPEN - later option | Later stage |
| 76 | DC | OPEN - later option | Kept out; watch |
| 78 | DC | OPEN - site data | Local water price |
| 90 | V | OPEN - the input | Field or ion shell options left out; not sealed |
| 100 | C | OPEN - site data | Host vibration spectra |
| 119 | XRUN-L2 | OPEN - the weights | Cost and speed weights |
| 125 | XRUN-L8 | OPEN - product spec | Water treatment step |
| 126 | XRUN-L9 | OPEN - the words | Version B and build chain paragraphs for #383 and #384 |
| 129 | XRUN-U1 | OPEN - the inputs | Unit load profile |
| 130 | XRUN-U2 | OPEN - the inputs | Spider service role |
| 131 | XRUN-U3 | OPEN - the inputs | Desiccant unit on a work unit |
| 132 | XRUN-U4 | OPEN - the inputs | Waste heat figure for hives, carriers, factories |
| 133 | XRUN-U5 | OPEN - the inputs | Channel width basis |

## Held for the private sealed / lawyer run (C, not computed here)
- 4 (PN-9C): HELD for private run
- 16 (382): HELD for private run
- 35 (382): HELD for parent / counsel
- 60 (047): HELD (private framing)
- 64 (047): HELD for private run
- 69 (HY): HELD for counsel
- 117 (F8): HELD for counsel
