# 032 Tiny negative-exponent scaling and power jumps

## Versions retained

- Nov 18 to 19: split values too big for a format and grow values too small (W2 card).
- Nov 27: pack more number into one space with safety nets for tiny pieces.
- Dec 27: tiny negative-exponent values multiplied and inflated at the exit, with no lower limit (to).
- Dec 27: power jumps with the best base found by Step 4.
- Dec 27: power-jump scales carried on EM waves and laser light.

## Latest complete design

Purpose: move and multiply very large numbers quickly by carrying them in a tiny form.

The design: values are carried as super tiny negatives and multiplied, then inflated to the size wanted. The scale can go as small as wanted so the result can be as large as needed. Squared counts and power jumps make bigger jumps easily, with the base chosen by Step 4. The same power jumps can drive the backup and color hopping, and EM waves and lasers can carry the b^k values.

Filed form: a compact signed mantissa below 1 plus a signed exponent and a sign bit. Mantissas multiply and exponents add; a renormalizer prevents underflow; leftover bits go to HoldGate registers or the underlanes; rare additions run in the underlanes; the HoldGate exit inflates the value. An exponent-jump counter uses any base, with repeated squaring as the default. In the carrier version each laser wavelength or EM band stands for one b^k scale tier and a prism or RF demultiplexer sorts them into HoldGate buckets.

Tiers: no tier options of its own; the negative-exponent payload appears inside the three-tier interconnect's Tier M option (T/60.txt:1317).

Works with: the Sub-level rounding underlanes, the Roots, veins and Flashpoints, the Three-tier interconnect, the Sandwiched lanes and the Sealed backup containers and color control.

## What is in the filed text

- Filing of 12/27/2026 (64/235,581), T/60.txt:1055-1108: Tiny negative-exponent scaling with final HoldGate rescale.
- Filing of 12/27/2026 (64/235,581), T/60.txt:1499-1523: Bidirectional arbitrary-base exponent-jump scaling.
- Filing of 12/27/2026 (64/235,581), T/60.txt:1554-1570: Carrier-encoded b^k parallel math.
- Filing of 12/27/2026 (64/235,581), T/60.txt:1589-1604: Reference code for HoldGate addition and carrier demultiplexing.
- Filing of 12/27/2026 (64/235,581), T/60.txt:3182-3208: Claims 92 and 93.
- Filing of 12/27/2026 (64/235,581), T/60.txt:3344-3356: Claims 115 and 116.
- Filing of 12/27/2026 (64/235,581), T/60.txt:3389-3398: Claims 122 and 123.
- Filing of 11/23/2026 (64/205,094), T/14.txt:318-327: Earlier splitting and growing of values to fit a format.
- Filing of 11/23/2026 (64/205,094), T/14.txt:425-429: Claim 11 for that handling.
- Filing of 12/01/2026 (64/209,401), T/28.txt:307-320: Earlier denser packing with tiny-piece safety nets.


## Missing or altered

- The negative-exponent scaling, power jumps and carrier-encoded math have no parts list, assembly steps or tier options of their own (T/60.txt:1109-1137, 2499-2566), although a request covered for those. 
- T/60.txt:1509 cites Section 8C.5 for the compact-mantissa path, which is Section 8C.4A. This is an draft notes error.
- The reference code holdgate_exact_add (T/60.txt:1589-1594) multiplies by pow(b, k), which gives a fractional result for the negative exponents of Section 8C.4A. This is optional code.
- The size-shift and split-then-shift options retained on Nov 19 (W2 card) are not in T/14.txt:318-327, which has only the equal split. Related scaling is now in T/60.

## Assumed values (not measured)

- Given value: -512x, factors of 1 or 2, and 2 to the 10th power as an example.
- Assumed value: 16-bit and 32-bit exponent fields, example bases, wavelengths and bands, the 64-bit guard span and all modeled results.

## Parts, assembly and drawings

No dedicated parts list or assembly. The sections point to FIGS. 1, 2, 7 and 14 to 16.

## Scope note

Read all 33 rows tagged to this entry in the source map, searched all rows for exponent, power, too big, too small and boost, and checked ALL-tagged design changes. Quoted 16 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter.

## Test inputs

- Intended purpose: Carry and multiply very large numbers in a compact form and restore them exactly.
- Metric that matters: Accuracy, bits moved, energy, latency and area.
- Strongest real-world alternative: Standard floating point or block floating point with the same field widths and a barrel shifter.
- Versions to test separately: Negative-exponent transit; power-jump counter with different bases; carrier-encoded b^k; the earlier split-and-grow handling.
- Combinations from the full day-one set: The Sub-level rounding underlanes, the Flashpoints, the Three-tier interconnect, the split-and-grow handling and denser packing with safety nets. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/sim_negexp_scaling_.py; 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/step4/run_step4_negexp_.py; 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/sim_4modality_telemetry_.py; 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/ncc_ssc_reference_sim_.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/032_negexp/test.py
