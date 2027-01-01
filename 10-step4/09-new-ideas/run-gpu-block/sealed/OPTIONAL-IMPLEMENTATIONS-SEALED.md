# SEALED — Optional implementations (optional suggestions, numbered choices; NOT the words, NOT for filing unless selection open)
CONFIDENTIAL. the project. Generated. Each choice is a selectable option. The tests used them as working values only.

- OI-1 Unit size: 4,096 FP8 MAC/cycle per unit at C (MI355X CU-class) and 8,192 at M/P (B200 SM-class). Alternatives: 16,384 (Rubin-class guess, not public), mixed big/small units.
- OI-2 SRAM per unit: C 512 KB, M 768 KB, P 1 MB (registers + L1/shared). LLC: 0.5 / 1 / 2 MB per unit.
- OI-3 Put the LLC in the 3D-bonded base die (SoIC_H-style SRAM cube) at M/P, freeing tile area for MACs.
- OI-4 Wide-and-slow power-capped design: fix many units in silicon, sized for the best node at 2.0 GHz, and let the clock drop under the power cap.
- OI-5 P tier at 2x package power on about the M footprint, using the two-face cooling and channels (needs power-delivery bench).
- OI-6 Budget classes reuse the GPU-v5 reference classes (130/600/1200/1800 W). An alternative is to size by rack slot.
- OI-7 Graphics SKU: one raster/texture block per cluster of units (to be sized by a graphics sim; no number given).

## Added improvement pass (optional choices, sealed)
- OI-8 P-hard layer cap: 4 / 6 / 8 logic layers (allows 3 / 6 / 13 at 0.6 W/mm² per layer; capped at 8 for stack yield).
- OI-9 DVFS working constants: Vt 0.30 V, alpha 1.3, 0.75 V nominal at 2.0 GHz, Vmin floor 0.68 / 0.65 / 0.62 V (alpha-power form is public; constants are mine).
- OI-10 Catch-net side list: the k worst values per 32-value block (k = 1 / 2 / 3) kept at FP8 with a 5-bit index; FP6 (E2M3) as the main narrow format where FP4 misses FP8 accuracy.
- OI-11 Units fixed in silicon: the mid case is sized at its DVFS clock, and the best case must fit under 2.4 GHz.
- OI-12 P-hard power caps reuse GPU-v5 package caps (T3 8 kW; T4 12 / 25 / 25 kW).

## – additions (optional choices, sealed; Dec 1, 2026 PT)
- OI-13: LED color count 2/3/4 and laser comb 8/8/16, positions 1/2/4, slots 1/2/4 for the ID count; boost bundle sizes 200 Gb/s and 1.6 Tb/s.
- OI-14: Convection share of thermal resistance 0.4/0.5/0.6 for the surface headroom; picked TPF worst = blade dimple, mid = teardrop-dimple low end, best = dimple + secondary protrusion.
- OI-15: Die counts for the single-unit yield (8 GPU layers + 8×12-high HBM + CPU + 2 converter dies = 107); 19 pre-tested units; saw street 60 µm.
- OI-16: Hex-capsule defined as a hex column with domed two-face coolant caps, dome volume loss 5–10 %; per-tier clear materials (C glass/fused silica, M SiN, P SiN + Ge PIN).
- OI-17: Hollow core fractions 5/10/15 % (round core); body ranking weights 0/0.3/0.6 (C/M/P) on the edge-distance term.
- OI-18: H-tree root as a ring around the hollow core; pimple gain = 0.30× dimple gain, both = 1.78× (from public TPF ratios); grooves+dimples 5 % interaction loss; serpentine 8 passes; spiral 6 turns; wavy path amplitude 0.25 pitch; "heat per pumping" metric Nu/(fRe)^⅓; gel cube sizes 1/10/100 cm³ and a 10 % (180 W) burst; non-stick heat-at-equal-pump mid = 15 %.
- No new sensitive or military item in this run; SENSITIVE-TRACKS--SEALED.md unchanged.

## additions (my assumptions / implementations, not the words; sealed)
- OI-19: On-die droop margins of 5 / 7.5 / 10 %; backside power removes 30 % of that margin (public >30 %), and the voltage won back is reinvested as perf/W ×1.031 / 1.047 / 1.063.
- OI-20: The bottom face is given to power (base converters). Interlayer tunnels plus the hollow core take over the cooling the bottom face used to do. Delivery cap = GCM-class 1,000 A modules: floor(footprint / 990 mm²) under the base, plus floor(hex perimeter / 33 mm) at the rack-pad sides. T1 / T2 keep their product caps of 0.6 / 2 kW. Burst cap uses the 1,800 A peak.
- OI-21: Four-side feed through the rack pads halves the lateral R (50→25 µΩ). The H-tree power grid on top of the base converters cuts R a further ÷1.5 (5→3.3 µΩ).
- OI-22: HBM tunnel layer. HBM4 footprint 11 × 11 mm, 35 W, 12 interfaces. The tunnel plus hollow core cools both ends, giving a half heat path. The GPU heat flux does not pass through the memory.
- OI-23: 1–2 spare units out of 19, pre-tested and mapped out at test, with Syldrun HSYLCTL1 reroute. PICK265 spare cores serve for field faults (no failure rate assumed).
- OI-24: Package-option PF scales at the T4-P unit density (units/mm² × layers/4), using the same cooling limits × crystal headroom and a 2.4 GHz clock cap. Gel burst = +10 % power for 4.6–46 s.

## - additions (my choices, not the words; sealed)
- OI-25: Market verdict thresholds. "Beats" means the worst-case (or mid-case) PF is at or above the same-size public part. "Just under" means the mid case is at least 0.8x. Market anchors: Thor / RTX PRO 6000 / B200-in-GB200 / Rubin.
- OI-26: The buyer-ladder picks per buyer type and the per-tier default option sets.
- OI-27: The order of the 10 assembly steps (FIG. 14) and the PN-9A reference numeral block 9101-9262.
- OI-28: The claim wording of PN-9A claims 1-18, drafted from the words. Claims 10-13 (altermagnet uses) are run results requested to include ; approving them in chat adopts them.
- OI-29: The conservative hold of the wafer-scale P-max crystal for counsel. Backside power and higher-voltage input are described in PN-9A as known options, not claimed.
- OI-30: The combine-loop rule: each round, every knob absorbs its top-5 partners, until a fixed point or 8 rounds.
