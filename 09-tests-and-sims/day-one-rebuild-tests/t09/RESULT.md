# Interactive holo and all-in-one display

Inventor: project. First-order engineering models, not bench data. Inputs and ranges are in inputs.json.

## Validation
- Acoustic trap spacing at 40 kHz is 4.25 mm at 340 m/s, matching the published Pixie Dust spacing.
- One arcminute at 1 m is 0.29 mm, matching the filed registration limit.
- A 55 in panel draws 103 W at 150 nits average, against 133 W for the LG C5. A 32 in panel draws 38 W, against under 30 W for the ASUS XG32.

## Interactive holo
Purpose: a real interactive holo like in movies, glasses-free, bright and touchable in midair, looking as nice as a screen.
Compared with Voxon VX2 (8 million voxels), FlexiVol (about 8 million color voxels), Looking Glass 16 in (83,000 pixels per view) and Blaise VAST (no published specs).

- Projected 3D holoscreen: mixed. 419 nits and 2.07 million pixels, but it is a flat floating image with no true depth.
- Single trap shell with retroreflectors and laser filler: loses. 829 voxels at 129 W.
- 3 to 7 prism spheres around a central hub: loses. 2,287 to 5,202 voxels at 291 to 616 W. For 360 degree viewing each sector needs its own copy, leaving about 1,300 voxels per view.
- Static-field screen: depends on an unmeasured property. One cell can independently steer about 14 particles (768 voxels) at 25 kV. Splitting into 16 cells steers 170 (9,322 voxels). A 200 micron foam particle needs about 6.4 kV/m to hold against a light draft. Static fields alone cannot confine in 3D, so feedback or an AC trap near 200 Hz is needed. Ambient air charge is far too weak (1.6% of the hold field). The dust shell shifts 10 micron dust about 2.3 mm.
- Filed sealed housing: mixed. 3,744 to 11,033 voxels at 479 W plus a 2.07 million pixel background. The laser filler adds 100 points per frame at 79x the Class 1 average, so it must stay sealed. LED mode gives 7,289 voxels with no laser hazard.
- Combined latest design: mixed. 8,347 voxels at 481 W. Static assist adds 28% trap force.
- Best combination: 7 zones at 120 kHz with static assist and no laser, 17,318 voxels at 635 W.

Brightness: flooding the volume gives 6 to 18 nits. Steering light onto each capsule reaches 300 nits with 11 to 16 lumens per zone, against 5,100 to 15,400 lumens flooded.
Touch: a 16 mN ultrasonic push needs about 160 dB.
Afterglow: conserves light but smears moving points; 5 ms smears 4.4 voxels.
Diamagnetic graphite: needs 60 T2/m, more than typical magnets give.
Break-even: 91,500 capsules to match Voxon, which at today's emitter ratio is about 1.9 million emitters and 187 kW. 1,143 capsules give 100,000 voxels. Using the filed upper count of 276 capsules per zone gives 120,700 voxels but about 2.8 kW of emitters.
Spin sweep: a spinning swept screen is the Voxon approach and reaches millions of voxels, but needs an enclosure or elastic strips.

## All-in-one display
Purpose: a true 4K all-in-one display for the crystal and HyperID computers that stays cool, stiff, stable and light.
Compared with LG OLED evo C5 55 in (14.1 kg, 133 W), ASUS ROG Strix OLED XG32 (4.4 kg), iMac 24 and a monitor plus gaming PC.

- Crystal monitor concept: about even. Crystal core is 1.03x a standard chip package and needs active cooling.
- Four compute placements: mixed. At 32 in the chin holds 555 W, ring 433 W, spine 268 W, swappable core 250 W, and spine, chin and ring together 736 W.
- Mirror stack: mixed. 32 in holds 659 W, panel 46.9 C, 18.9 kg. A second visual layer pushes the panel to 51.6 C.
- Center-cooled stack: mixed. 32 in holds 728 W, panel 42.5 C, 20.7 kg, plus about 1 kg of radiator. Halving the radiator drops it to 506 W.
- Two-sided console screen: about even. 32 in is 12.1 kg against 8.8 kg for two ASUS panels.
- Mirrored double-concave with wedge projection: mixed. Solo viewing is nearly straight on (0.6 degrees off-axis against 22.6 flat); group viewing is about even with flat. The 55 in wedge is 284 mm deep and projects 214 nits. A moving diffuser keeps the full solo picture; PDLC costs 12% of the light.
- Spread-layer chimney screen: about even. 55 in two-sided is 27.3 kg (13.7 per face) at 34.9 C against 38.2 C closed. Holes and strip save 0.6 kg and 0.2 C. A single-sided chimney is 30.9 C against 32.3 C and weighs 17.0 kg. Full white at 1000 nits reaches 64 C.
- Split and fold dual screen: mixed. A 32 in half weighs 6.0 kg and the side fold needs 21 N m. A deflector keeps the top screen 2.6 C cooler.
- Gas, liquid and paste media: mixed. Gas alone runs at 124 C. Gas with a graphite skeleton, circulated liquid and paste run about 66 to 67 C, the same as a board.
- Combined latest design: about even. 55 in is 31.4 kg at 34.8 C with 111 raster and 64 ray tracing fps. 32 in is 14.6 kg at 102 fps.
- Best combination: chimney with 0.5 mm glass, holes and strip. 32 in with spine, chin and ring compute is 14.9 kg and 55 in with chin compute is 25.1 kg, both at 111 fps. Two 32 in panels plus a gaming PC weigh about 18.9 kg at the same speed.

Stands: the center disc has the smallest footprint (0.077 m2 at 55 in). A low hex base is steadier than a raised one.
Power: moving the supply outside drops core temperature from 71.1 to 66.1 C. Dual DC inlets halve cable loss to 2.5 W.
Graphics: 120 fps native 4K needs about 8% more speed than an RTX 5090.
Recovery: stray light recovery in the backlight cavity adds 3 to 23%. Thermoelectric reuse gives under 1 W.

## Partners
HyperIDs: used as the display core and as held holo pixels. Wired HyperID is 0.99x a standard package; the filed 80% wired case is 0.46x and light powered is 0.16x. Mixing with crystal is 1.02x but warmer. As holo pixels, a liquid-density HyperID droplet needs about 38 kV/m to hold.
GEM is about even with a board. The control layer saves 4% against a slow controller and ties a fast one. LightGate holds for a tiny fraction of a frame. A medical scan would show about 0.1% of its voxels.
52 combinations modeled and 144 owed. Private items are in private/.

## Inclusion
989 messages read, 346 modeled (WORDS-USED.csv). 59 earlier tests and Step 4 runs (PRIOR-TESTS.csv). 18 earlier and new combinations (BEST-COMBOS.csv).
