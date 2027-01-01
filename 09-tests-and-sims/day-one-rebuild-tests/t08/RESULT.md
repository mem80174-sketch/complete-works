# Hex game console and floating console

All figures are model results, not bench measurements. Cooling is the watts removed at 30 dBA with a 95 C chip and 25 C room. Frame rates are native 4K raster / ray tracing from Tom's Hardware GPU results.

## Baseline
An equal-volume compact gaming PC box with a heat-pipe tower cooler of the same fin volume, two or three pairs of 120 mm fans, the same noise limit and the same fin optimization. It also gets an outside power supply and, where compared, the same aluminum wall, because external bricks and aluminum cases are standard in small PCs. The PS5 Pro (230 W, 3.1 kg, $699) and Steam Machine (176 W, $1,049) are reference points for price and power.

Validation: the flagship volume reproduces the filed 10.68 L, the cupola 8.62 L, and a 120 mm tower cooler comes out at 0.058 K/W.

## Hex game console versions
- Flat hexagon: loses. 388 W with default fins, 503 W with heat pipes. It has only one intake.
- Hex Cupola 145 and 150 mm: loses. 402 and 404 W default, 517 and 519 W with heat pipes. Same single-intake limit.
- Flagship hex diamond: about even. 723 W against 699 W for the box; 109/63 against 107/62 fps. With plain aluminum fins it is 623 W against 550 W for an aluminum box. At the default 0.5 mm fins and 2 mm gap it is 481 W and runs an RTX 5080 at 75/41 fps. With the 5 mm pitch fins of the earlier model it is 362 W.
- Sleek 140 mm: about even. 708 W, 108/62 fps.
- Compact 290 to 300 mm: about even. 720 to 721 W, assuming the same fin ring and fans fit.
- Shell shape itself barely changes airflow. The gain from the cupola to the diamond comes from the two side intakes in Layout F and G (481 W against 407 W).
- Drop-in, flat and inverted bays: match standard practice. An 8 W cartridge reaches about 99 C bare, 59 C on a passive spreader and 40 C when the spreader sits in fan air. The eight-layer strap is 2.4 W/K, so the spreader to the room is the limit. The 10 degree hook self-locks only above friction 0.18. The arc lead-in needs 8.7 N against 12.7 N for a straight one of the same length.
- Outside DC supply: matches standard practice. GPU budget rises from 494 to 546 W. The 48 V cable loses 12 W, or 6 W with dual inlets.
- Freed space: cooling fill 557 W GPU (about even), two XL storage 532 W and nine drives 505 W (mixed), mixed fill 545 W (about even).
- Tank and Morph controllers: mixed. A three-click grip fits 96% of hands against 61% for one size. The 25 degree cant reduces forearm rotation. Morph's seam adds a wear point. Comfort needs a hand test.
- PC tandem: depends on an unmeasured property. If a second RTX 5080 adds half its speed, 148/84 fps for 360 W more. Games must be able to split frames across two GPUs.

## Best combination
Of 240 combinations of the knobs, the best is Layout F or G (they tie), 69.74 mm heat-pipe fins, 130 cm3 of cooling fill, aluminum walls and dual DC inlets: 775 W, 111/64 fps. The box with the same wall reaches 739 W and 110/64 fps, so this is about even. Without the metal wall it is 735 W and 0.86 kg lighter. Parts cost is about $2,740 for either, mostly the $1,999 GPU. Mass is 4.7 kg against 5.0 kg for the box.

Break-even: 60 fps ray tracing needs die-to-fin resistance under 0.073 K/W. At 0.09 K/W the console removes 552 W (box 538 W); at 0.12 K/W 446 W (box 437 W). If the GPU must stay above 80% of its rated power, those cases drop to an RTX 5080 at 77/42 and 73/39 fps.

## Floating console versions
- Magnetic levitation as filed: loses to a wired stand. The filed magnets are too strong and would float the console at 51 to 65 mm. Sized magnets weigh 0.5 to 1.5 kg each. Hover takes about 20 W at a 0.5 N disturbance, and wireless power is 86 to 88% efficient.
- Diamagnetic support: loses. Pyrolytic graphite cannot lift itself at 0.5 T and 50 T/m.
- Fluid levitation: mixed. A water bearing needs 1.6 W at a 1 mm gap, an air bearing 45 W, and a 0.2 m jet 37 W. Charged walls at 3 MV/m give 2 N.
- Tiers C1 to C3, M1 to M3, P1 to P3: lose. A sealed interior sheds only 4 to 46 W, so gaming loads need vents and fans. Each adds about 60 W at a 250 W load. C1's link carries only 1080p; M1, P1 and P3 carry uncompressed 4K120.
- Combined latest design: loses. The best retail hex console floating at 25 mm weighs 6.9 kg against 5.5 kg and draws 992 W at the wall against 827 W, for 109 against 111 fps. The open underside sheds about 6 W. A controller or flip screen tilts it 1 to 3 degrees. Magnets cost roughly $100 to $210.

## Combinations
43 combinations modeled and 152 owed (COMBOS-DONE.csv, COMBOS-OWED.csv). Private items are in private/.
- Crystal unit: about 5% more compute in the top tier.
- HyperIDs: wired modules 7% behind a standard package; the standalone vessel with vortex 24% behind; mixing crystal and HyperID 29% behind.
- GEM with close graphite: about even.
- Liquid cooling fin block: 725 to 1,054 W depending on the cold plate.
- Control layer: predictive fan control 1,622 J against 1,561 J for a fast standard controller.
- HoldGate saves 2 to 9 W; LightGate recovers 1 to 5 W; tamper potting costs up to 20 W.
- Golden-ratio fan spacing is worse than an even spread. Textured fins and chaos cooling lose once friction is counted.
- Own GPU and HBM need 1.43 times an RTX 5080 for 60 fps ray tracing.
- Heat reuse recovers 4 to 14 W. A fuel cell for the console weighs 29 kg. A ground engine burns 0.32 L/h.
- Ceramic shells can be lighter than polymer at equal stiffness if thin ceramic can be made.

## Coverage of the words and earlier tests
733 messages were read; 291 fed the model (WORDS-USED.csv). 55 earlier tests are listed in PRIOR-TESTS.csv and 38 combinations in BEST-COMBOS.csv. The 137 later knobs from the Dec 27 runs are listed as owed in private/. Catalog items are grouped in catalog-and-knob-review.csv.

## Limits
Lumped airflow, not CFD. Swirl, heat-pipe resistance and internal fit are not modeled. Die resistance, installed noise and bypass are assumed and swept. The lookup check passes; the two unmatched entries are the reuse lever.

## Files
run_all.sh reruns everything. inputs.json, raw/, SUMMARY.csv, combination-screen.csv.
