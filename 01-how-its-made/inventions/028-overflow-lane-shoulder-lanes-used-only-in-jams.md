# Overflow lane (shoulder lanes used only in jams)

Keeps data moving through extra shoulder lanes that are used only during congestion.

[All inventions](../../README.md) | [Build guide](../02-devices-and-computing-BUILD-GUIDE.md) | [Specification](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt) | [Full dossier](../../02-filed/_dossiers/028-overflow-lane-shoulder-lanes-used-only-in-jams.md)

## How it works

Purpose: keep data moving through a multi-lane compute path during traffic jams without paying for extra lanes all the time.

The original design: a straight road of big and small lanes with shoulder lanes, or parts of them, that widen outward and are used only in jams. Around it added positive and negative lanes with marks that charge neutral carriers, magnetic pull or road tilt to open a lane, half-pipe lanes on a decline, emergency or bridge lanes with off-ramps, small side circles that swing carriers ahead instead of dumping them, lobbing carriers over jams, and a control layer that shifts lanes and gives priority traffic a clear path.

Filed Dec 27 form: always-on primary lanes flanked by segmented outward-widening shoulder lanes. A queue monitor and watermark controller keep the shoulders powered off, wake them when the queue passes a high mark, divert burst traffic onto them and turn them off below a low mark. Outputs merge into the HoldGate flush unit.

Tiers: Tier C software burst lanes or 8 plus 4 silicon lanes; Tier M multi-stage shoulders or rack bypass links; Tier P predictive one-cycle wake or a full combined node.

Works with: the Zero-drift HoldGate tensor engine, the Sandwiched lanes and Collatz folding, Multi-lane signal paths inside a computing package, and the Control layer.

## Parts, materials and assembly

Filed parts, assembly, materials and tiers: [Spec 60, lines 2351-2389](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2351-L2389). Drawing FIG. 6:.

## Versions, options and tiers

- Nov 21: traffic-style flow that splits work to pass through clutter, with fuel stops along the way.
- Nov 22: jam handling by recycling, dumping or diverting, lane shifting, magnetic pull and tilt.
- Nov 22: charged lanes with road marks and jam-only widening shoulder lanes.
- Nov 22: half-pipe lanes, emergency and bridge lanes, side circles, lobbing over jams and capsule hopping.
- Dec 23 to 27: the power-gated congestion-triggered overflow lane, an optional note retained.

## Specification details

- [Spec 09, lines 206-213](../../02-filed/09-multi-lane-signal-paths-and-branching-inside-a-computing-package/spec-09.txt#L206-L213)
- [Spec 09, lines 215-218](../../02-filed/09-multi-lane-signal-paths-and-branching-inside-a-computing-package/spec-09.txt#L215-L218)
- [Spec 09, lines 234-235](../../02-filed/09-multi-lane-signal-paths-and-branching-inside-a-computing-package/spec-09.txt#L234-L235)
- [Spec 09, lines 253-262](../../02-filed/09-multi-lane-signal-paths-and-branching-inside-a-computing-package/spec-09.txt#L253-L262)
- [Spec 09, lines 321-334](../../02-filed/09-multi-lane-signal-paths-and-branching-inside-a-computing-package/spec-09.txt#L321-L334)
- [Spec 12, lines 156-158](../../02-filed/12-control-layer-for-the-computing-package-hardware/spec-12.txt#L156-L158)
- [Spec 30, lines 942-952](../../02-filed/30-catalog-of-variants-intended-to-add-detail-to-generally-named-ea/spec-30.txt#L942-L952)
- [Spec 60, lines 384-423](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L384-L423): 7. DETAILED DESCRIPTION OF PART III: POWER-GATED CONGESTION-TRIGGERED OVERFLOW LANE
- [Spec 60, lines 608-610](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L608-L610)
- [Spec 60, lines 2351-2389](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2351-L2389)
- [Spec 60, lines 2783-2798](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2783-L2798)

## Test data

[Test data for this invention](test-data/028-overflow-lane-shoulder-lanes-used-only-in-jams.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Zero-drift HoldGate tensor engine (the gpu Cuda software tpu hybrid)](027-zero-drift-holdgate-tensor-engine-the-gpu-cuda-sof.md) | [Invention pages](README.md) | [Next: Sandwiched lanes and Collatz folding](029-sandwiched-lanes-and-collatz-folding.md)
