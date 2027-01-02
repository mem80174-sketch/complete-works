# Tiny negative-exponent scaling and power jumps

Moves and multiplies very large numbers quickly using a compact numerical representation.

[All inventions](../../README.md) | [Build guide](../02-devices-and-computing-BUILD-GUIDE.md) | [Specification](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt) | [Full dossier](../../02-filed/_dossiers/032-tiny-negative-exponent-scaling-and-power-jumps.md)

## How it works

Purpose: move and multiply very large numbers quickly by carrying them in a tiny form.

The design: values are carried as super tiny negatives and multiplied, then inflated to the size wanted. The scale can go as small as wanted so the result can be as large as needed. Squared counts and power jumps make bigger jumps easily, with the base chosen by Step 4. The same power jumps can drive the backup and color hopping, and EM waves and lasers can carry the b^k values.

Filed form: a compact signed mantissa below 1 plus a signed exponent and a sign bit. Mantissas multiply and exponents add; a renormalizer prevents underflow; leftover bits go to HoldGate registers or the underlanes; rare additions run in the underlanes; the HoldGate exit inflates the value. An exponent-jump counter uses any base, with repeated squaring as the default. In the carrier version each laser wavelength or EM band stands for one b^k scale tier and a prism or RF demultiplexer sorts them into HoldGate buckets.

Tiers: no tier options of its own; the negative-exponent payload appears inside the three-tier interconnect's Tier M option ([Spec 60, line 1317](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1317)).

Works with: the Sub-level rounding underlanes, the Roots, veins and Flashpoints, the Three-tier interconnect, the Sandwiched lanes and the Sealed backup containers and color control.

## Parts, materials and assembly

No dedicated parts list or assembly. The sections point to FIGS. 1, 2, 7 and 14 to 16.

## Versions, options and tiers

- Nov 18 to 19: split values too big for a format and grow values too small (W2 card).
- Nov 27: pack more number into one space with safety nets for tiny pieces.
- Dec 27: tiny negative-exponent values multiplied and inflated at the exit, with no lower limit.
- Dec 27: power jumps with the best base found by Step 4.
- Dec 27: power-jump scales carried on EM waves and laser light.

## Specification details

- [Spec 60, lines 1055-1107](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1055-L1107)
- [Spec 60, lines 1499-1523](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1499-L1523)
- [Spec 60, lines 1554-1570](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1554-L1570)
- [Spec 60, lines 1589-1604](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1589-L1604)
- [Spec 60, lines 3181-3206](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L3181-L3206): Claim: A tiny signed negative-exponent multiplicative scaling architecture for tensor and compute lanes (100, 700, 714)
- [Spec 60, lines 3343-3355](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L3343-L3355)
- [Spec 60, lines 3388-3397](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L3388-L3397)
- [Spec 14, lines 315-323](../../02-filed/14-software-bridge-that-migrates-gpu-programs-between-vendor-and-na/spec-14.txt#L315-L323): 10. Instruction handling (FIG. 10)
- [Spec 14, lines 421-424](../../02-filed/14-software-bridge-that-migrates-gpu-programs-between-vendor-and-na/spec-14.txt#L421-L424)
- [Spec 28, lines 290-300](../../02-filed/28-catalog-of-rack-signal-path-and-compute-variants-added-to-earlie/spec-28.txt#L290-L300)

## Test data

[Test data for this invention](test-data/032-tiny-negative-exponent-scaling-and-power-jumps.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Sub-level rounding underlanes](031-sub-level-rounding-underlanes.md) | [Invention pages](README.md) | [Next: Roots, veins and Flashpoints](033-roots-veins-and-flashpoints.md)
