# 006 Control layer (#441)

## Versions retained

- Syldrun as the control layer running all the hardware.
- Vending-machine metering so tokens pay only for what they need, with options to increase, decrease, store, divert or use.
- A redesigned internal clock tied to a smart throttle.
- Brains 1 to 3 plus observers and workers on all hardware functions.
- Traffic control: lights, signs, throttle, priority carriers, lookahead lane shifting and always-on monitors.
- Control of serializer ordering and converter codes, resolution and jitter.

## Latest complete design

Purpose: one control layer that times and dispatches the computing-package and rack hardware for efficiency.

Components and connections:
- Controller: reads the state of each controlled part and sends dispatch or timing commands. In the intent this is Syldrun, with one to three main brains, observers and workers assigned to hardware functions.
- Controlled parts: path midpoint and depot, recycle units, cooling actuators, inner door and indexing release, path assignment, light-source gating, rack frame paths and enclosures.
- Clock and throttle: an internal clock redesigned with the parts, tied to a smart throttle.
- Energy metering: pay-per-need tokens that can increase, decrease, store, divert or use energy.
- Traffic control: priority preemption, lookahead lane shifting, and continuous monitoring.
- Converter control: order and reorder at the serializer, and adjustment of converter codes, resolution and jitter.

Works with: HoldGate and TwinPath, Cone intake, Multi-lane signal paths, Rack-edge storage, Material regions and rack frame, Flood, empty and seal enclosures, Color-coded optical processor core, Syldrun containment. No separate tiers were set for this item.

## What is in the filed text

- Filing of 11/23/2026 (64/205,084), T/12.txt:8-49: Control layer tied to the package and rack hardware, and add-on commands.
- Filing of 11/23/2026 (64/205,084), T/12.txt:50-138: Claims 1 to 23.
- Filing of 11/23/2026 (64/205,084), T/12.txt:139-184: Traffic control and serializer and converter control, claims 24 to 27.
- Filing of 11/30/2026 (64/209,206), T/22.txt:346-379: Commanded parts and assembly order.
- Filing of 11/30/2026 (64/209,206), T/22.txt:380-1220: Section 6A: full parts list for the repeated drawing sheets.
- Filing of 12/01/2026 (64/209,401), T/28.txt:955-983: Catalog entry for vending-machine energy metering.
- Filing of 12/19/2026 (64/224,714), T/38.txt:1330-1739: Part F parts table and assembly sequence.
- Filing of 12/19/2026 (64/224,714), T/38.txt:4920-4922: Three-stage build chain for Part F.


## Missing or altered

- The brains, observers and workers on all hardware functions are not in T/12, which avoids naming the product. The brains and observers are filed with the software and containment systems (T/14.txt:98, T/15.txt:56). These are the ideas and were not held.
- The redesigned internal clock is not in T/12. A pulsed optical clock with deskew is in T/17.txt:456-469. These are the ideas, and no record shows held them.
- The always-on overhead monitors were not found in the filed texts. The priority carrier and side-to-side lane shifting from the same message are filed at T/12.txt:156-158. This is the idea, and 
- T/12 lists what the layer commands but gives no control rule or algorithm. 
- T/22.txt:346-379 keeps optional design choice notes. 
- Traffic lights, stop signs and slow signs are partly filed. A hold-until-change latch paired with a traffic-light amber band is at T/31.txt:355, and traffic-light path coding is at T/28.txt:150. Stop signs and slow signs were not found. These are the ideas, and no record shows held them. Traffic control is filed at T/12.txt:156-158 and a throttle at T/12.txt:38.

## Assumed values (not measured)

- Given value: one to three brains.
- Assumed value: No numbers were filed. The limit that utilization stays at or below the hardware's physical limit was added.

## Parts, assembly and drawings

Parts and assembly: T/22.txt:346-1220 and T/38.txt:1330-1739. Drawings: (FIG. 4).

## Scope note

Read all 27 rows tagged to this entry in the source map, searched all rows for control layer, Syldrun timing, clock, throttle, brains and observers, and checked ALL-tagged design changes. Quoted 21 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 2008), (row 2247), (row 2328), (row 2333), (row 2335), (row 2401), (row 2407), (row 2411). Syldrun's own security design is left for its own dossier.

## Test inputs

- Intended purpose: Coordinate timing, routing, power and cooling across the package and rack to raise useful work per watt.
- Metric that matters: Useful throughput per watt and latency under load, after counting the controller's own power.
- Strongest real-world alternative: A modern GPU power-management controller with dynamic voltage and frequency scaling, plus a rack management controller and congestion-aware network routing.
- Combinations from the full day-one set: A request covered that Syldrun be in every test, simulation and combine and on all hardware functions. Partner inventions named in the design: HoldGate and TwinPath, Cone intake, Multi-lane signal paths, Rack-edge storage, Material regions and rack frame, Flood, empty and seal enclosures, Color-coded optical processor core, Syldrun containment. No separate tiers were set for this item. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4b_sims_.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/002-007_early_package_notes.md
