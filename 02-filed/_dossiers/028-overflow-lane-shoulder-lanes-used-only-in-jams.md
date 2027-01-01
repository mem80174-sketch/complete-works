# 028 Overflow lane (shoulder lanes used only in jams)

## Versions retained

- Nov 21: traffic-style flow that splits work to pass through clutter, with fuel stops along the way.
- Nov 22: jam handling by recycling, dumping or diverting, lane shifting, magnetic pull and tilt (to).
- Nov 22: charged lanes with road marks and jam-only widening shoulder lanes.
- Nov 22: half-pipe lanes, emergency and bridge lanes, side circles, lobbing over jams and capsule hopping (to).
- Dec 23 to 27: the power-gated congestion-triggered overflow lane, an optional note retained.

## Latest complete design

Purpose: keep data moving through a multi-lane compute path during traffic jams without paying for extra lanes all the time.

The original design: a straight road of big and small lanes with shoulder lanes, or parts of them, that widen outward and are used only in jams. Around it added positive and negative lanes with marks that charge neutral carriers, magnetic pull or road tilt to open a lane, half-pipe lanes on a decline, emergency or bridge lanes with off-ramps, small side circles that swing carriers ahead instead of dumping them, lobbing carriers over jams, and a control layer that shifts lanes and gives priority traffic a clear path.

Filed Dec 27 form: always-on primary lanes flanked by segmented outward-widening shoulder lanes. A queue monitor and watermark controller keep the shoulders powered off, wake them when the queue passes a high mark, divert burst traffic onto them and turn them off below a low mark. Outputs merge into the HoldGate flush unit.

Tiers: Tier C software burst lanes or 8 plus 4 silicon lanes; Tier M multi-stage shoulders or rack bypass links; Tier P predictive one-cycle wake or a full combined node.

Works with: the Zero-drift HoldGate tensor engine, the Sandwiched lanes and Collatz folding, Multi-lane signal paths inside a computing package, and the Control layer.

## What is in the filed text

- Filing of 11/23/2026 (64/205,061), T/09.txt:206-214: Congestion handling: shoulder lanes, emergency and bridge lanes, side circles, half-pipe lanes and lobbing over jams.
- Filing of 11/23/2026 (64/205,061), T/09.txt:215-219: Charged lanes, road marks, magnetic pull and road tilt.
- Filing of 11/23/2026 (64/205,061), T/09.txt:234-235: Noise dampener.
- Filing of 11/23/2026 (64/205,061), T/09.txt:253-262: Capsule hopping past jams.
- Filing of 11/23/2026 (64/205,061), T/09.txt:324-338: Claims 29 to 33 for ramps, shoulder lanes, side circles, half-pipe and charged lanes.
- Filing of 11/23/2026 (64/205,084), T/12.txt:156-159: Control-layer priority traffic and lane shifting.
- Filing of 12/01/2026 (64/209,407), T/30.txt:1050-1066: Earlier traffic-style flow.
- Filing of 12/27/2026 (64/235,581), T/60.txt:384-426: Part III: power-gated overflow shoulder lanes woken by queue watermarks.
- Filing of 12/27/2026 (64/235,581), T/60.txt:608-610: Combination with HoldGate queue watermarks.
- Filing of 12/27/2026 (64/235,581), T/60.txt:2352-2391: Parts, assembly, materials and tiers.
- Filing of 12/27/2026 (64/235,581), T/60.txt:2784-2799: Claims 19 to 22.


## Missing or altered

- The positive and negative lanes and road marks are not in Part III, but they were already filed on Nov 23 at T/09.txt:215-219 and claimed at T/09.txt:336-338. On Dec 23 the owner retired that item from the new filing queue after the analysis described it as unfiled.
- The shoulder lanes themselves were also already filed at T/09.txt:208-209 and claimed at T/09.txt:327-328. T/60 adds the power gating and watermarks, which are optional additions retained.
- The other jam measures, emergency and bridge lanes, side circles, half-pipe lanes and lane shifting (to), are not carried into Part III. They are filed at T/09.txt:206-214 and T/12.txt:156-159.
- The supplement log's quote of is a paraphrase dated Nov 23; the real message is. This is an optional record error.

## Assumed values (not measured)

- Given value: None.
- Assumed value: 8 base and 4 overflow lanes, watermarks 12 and 4, 1 to 3 cycle wakeup, and all modeled figures.

## Parts, assembly and drawings

Filed parts, assembly, materials and tiers: T/60.txt:2352-2391. Drawing FIG. 6:.

## Scope note

Read all 28 rows tagged to this entry in the source map, searched all rows for overflow, shoulder, jam and congestion, and checked ALL-tagged design changes. Quoted 14 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 2377), (row 2378), (row 2380), (row 2390), (row 2391), (row 2403), (row 2485).

## Test inputs

- Intended purpose: Absorb traffic bursts on a compute path while saving idle power.
- Metric that matters: Dropped operations, queue latency, idle and switching power, and die area.
- Strongest real-world alternative: Ordinary idle power gating on the same number of lanes, or credit-based flow control with buffering.
- Versions to test separately: Jam-only shoulder lanes; charged lanes; half-pipe lanes; side circles and bridge lanes; filed power-gated overflow lane.
- Combinations from the full day-one set: The jam measures and charged lanes (to), the Zero-drift HoldGate tensor engine, the Sandwiched lanes, and the Self-refilling lanes. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 03-unfiled/bundle-10-tensor-ceramic-overflow-2026-12-27/step4/sim_bundle10.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/028_overflow/test.py
