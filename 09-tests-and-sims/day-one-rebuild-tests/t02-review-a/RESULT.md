# Retest of HoldGate and TwinPath, cone intake, and multi-lane signal paths

One shared model (model.py) drives all three. Traffic is real Qwen2.5-0.5B activations and weights in 16-bit and 8-bit form. Energies are pJ per bit unless noted. Per-version numbers, baselines, break-evens and limits are in SUMMARY.csv.

## What changed from the first pass
- HoldGate and TwinPath: real AI traffic replaced synthetic traffic. HoldGate now saves driver and receiver activity as well as laser light. Added the photodiode-driven latch from the early design, burst gating, the default-light reading of TwinPath, low-idle receivers on extra paths, color per layer, shaft-to-edge routing, reach beyond the GPU edge, total memory access energy and in-stack vias.
- Cone intake: added the fixed-throat cone, the detector concentrator, alignment tolerance, the store feed door, electronic release and the revolver as buffers. The open side is now compared with the real eight-shelf NVL72 layout instead of a single-end busbar.
- Multi-lane signal paths: the second store now pays off with reuse, the loss map includes store placement, branching has passive and optical trees, capsules include the converter hybrid, media by distance faces a same-parts mix, and a combined design was added.

## HoldGate and TwinPath
Purpose: replace memory wiring with light and fire only when needed.
- HoldGate: about even, 0.685 against 0.685 for a standard on-off link. On real data 42 percent of bits change, so the saving just pays for the latch (break-even 5.8 fJ).
- Flip and per-lane choice: mixed, 0.67. Slightly better than on-off, worse than bus inversion at 0.63.
- Photodiode-driven latch: depends on an unmeasured property. 0.37 at 32 Gb/s and 0.31 at 8 Gb/s, near HBM4 at 0.29. Needs a detector of a few fF and a 0.2 V latch; a bench build is required.
- Burst gating: matches standard practice, 0.76 on both sides at half use.
- TwinPath as default light for the common value: about even, 0.68 against 0.69.
- TwinPath as two physical paths: loses, 1.35, or 1.10 with low-idle receivers.
- TwinPath on routes already unequal: mixed, about 6 percent shorter average route.
- Four to eight paths: loses, 0.74 at best with 2 to 2.7 times the area.
- Optical tower in the package: loses, 0.67 against HBM4 0.29. Total memory access 3.80 against 3.40. Electronics would need to fall below 0.22; best lab parts at 8 Gb/s reach 0.27.
- Farther memory: mixed. Beats copper beyond 61 mm (0.69 against 0.86 at 100 mm) and is about even with a standard light link.
- Color per layer and shaft-to-edge: mixed. 3.0 dB against 3.6 dB, and 3.3 colors match UCIe edge density. Replacing in-stack vias with light costs 612 fJ against 24 fJ.
- Add-ons: coatings and recaptured light save under 0.01; heat reuse returns 2.3 percent; a HoldGate buffer at a clog cuts drops from 7.3 to 0.1 percent.
- Combined latest design: loses, 1.07, or 0.83 with low-idle receivers.

## Cone intake
Purpose: bring power or data into a store with less loss and less clogging.
- Power cone: loses. A 4 to 1 cone loses 8.6 W; a bar with the same copper loses 7.3 W.
- Optical cone on a detector: matches standard practice, 0.37 against 0.42 bare, the same as a microlens. A wider mouth also tolerates offset better.
- Feed door: matches standard practice; throughput stops at the path limit.
- Revolver release: matches standard practice as a buffer; data needs electronic release.
- Open side: about even, 121 W against 131 W for the NVL72 shelf layout.
- Superconducting takeoff: loses, 4.7 kW of cooling to save 86 W.
- Combined latest intake: about even, 105 W against 114 W with the same contact area.

## Multi-lane signal paths
Purpose: move signals through a package with fewer jams and less loss.
- Lane shapes: mixed. Tall lanes are faster but use more energy; spaced lanes save energy and use more width.
- Reversed lane widths: about even.
- Loss map: mixed. 82 W against 114 W, and a store at the tightest node loses 21.5 percent against 24.3 percent.
- Branching: mixed. An optical tree matches direct links on energy with 37 percent less route; a switched tree loses.
- Second store: mixed. Pays after 1.8 reuses at 500 mm, 22 at 100 mm, never at 25 mm. Merging store and cache cuts 1.31 to 0.79.
- Shoulder lanes: mixed. Delay 0.04 ticks against 0.17 for low-power idle, at 24 percent more energy.
- Side circles, ramps, half pipe: mixed. Circles act as a buffer; half pipe is fastest and costs the most.
- Media by distance: matches standard practice, 0.496 against 0.501.
- Capsule carriers: about even, 0.65 against 0.63 for four-level signaling.
- Cup packing and straight light path: mixed. Close packing fills 74 percent; a 1 mm beam keeps 85 percent over 1 m.
- Combined latest design: about even, 0.456 on both sides once both get compression.

## Whole rack and best combination
- Combined latest design of all three: loses, 9.1 percent more rack power.
- Best kept combination: per-lane choice of HoldGate or polarity coding on one path at 8 Gb/s with the photodiode latch, spread feeds on the intake, and copper near with light far. 0.305 pJ/bit against 0.308 for the same latch with on-off coding, and 0.1 percent more rack power. With standard receivers it is 0.61 pJ/bit and 2.7 percent more rack power. 72 settings were searched.

## Combinations
96 combinations were modeled (COMBOS-DONE.csv) and 219 are owed (COMBOS-OWED.csv). The screen check passes. Many partner results are single estimates, and some are shared across the three inventions.
- HyperIDs: the gel link was modeled with unmeasured loss; at 100 mm it beats copper if the gel adds under 9 dB. A standalone HyperID module on a 10 mm link is cheaper on copper. GEM cladding permittivity was swept from 2.5 to 6, giving 69 to 165 fJ per wire. Bench measurements are needed.
- Super cable: removing one conversion stage saves about 2.7 kW. Color-coded optical core: needs to save about 50 W per package to pay for the light link.
- Earlier winning combinations were retested in BEST-COMBOS.csv.

## Inclusion
WORDS-USED.csv lists 3462 messages. They were sorted by topic rules, with the key design messages mapped by hand. PRIOR-TESTS.csv lists 259 earlier files; related runs share one retest model.

## Validation and limits
validate.py checks the standard link against the published 0.4 to 1.02 pJ/bit range, random-data statistics, conductor resistance, the Carnot limit and queue conservation. Sources are in inputs.json and ../t02/common/SOURCES.md. The model leaves out manufacturing yield, clocking detail, and vacuum and climate settings.
