# 012 Plug-in memory stick (#378, #448)

## Versions retained

- Path A: a standard-slot stick carrying the memory towers behind an interface bridge.
- Path B: a plug-in module or card using the protocol on an expansion link.
- Path C: ordinary sticks in the PC slots and the towers on the chip package.
- Each path with and without Syldrun.
- Later: the same family in storage-only, compute-only, mixed and pooled modes.

## Latest complete design

Purpose: a lower-cost buyer option that lets ordinary computers use the stacked memory towers.

Path A components: module board, edge connector, stacked memory towers, interface bridge that makes the towers answer standard memory commands, register and clock driver, power manager, configuration store, thermal pad and heat spreader. The host slot connects to the bridge, and the bridge connects to the towers.

Path B components: drive-form module or x16 card with a protocol controller, towers, power stage and a heat-spreading case.

Path C components: host board with ordinary DDR5 sticks and towers on the host package.

Control: an activity monitor gates idle towers and interface parts and reroutes saved energy. Each path is offered with and without this control layer.

Sizing: the number and height of towers are chosen to match the slot link's bandwidth.

Later additions: pooled multi-host use and tamper potting (T/48.txt:570-576); a bridge that can switch between standard and native protocol, error correction and health reporting, and a potted key-erase layer (T/51.txt:1151-1222).

Tiers: as filed, path C is C, path A is M and path B is P. The corrective follow-on adds generic C, M and P builds with two options each.

Works with: HoldGate and TwinPath, Control layer, Crystal unit, Four-mode computing and shared memory pool, Tamper-protected potted cores.

## What is in the filed text

- Filing of 12/01/2026 (64/210,235), T/34.txt:54-105: Field, background, summary and drawings.
- Filing of 12/01/2026 (64/210,235), T/34.txt:106-199: Tiers, the three paths, control layer and sizing.
- Filing of 12/01/2026 (64/210,235), T/34.txt:200-291: Build chain, connections and reference numerals.
- Filing of 12/01/2026 (64/210,235), T/34.txt:292-341: Claims 1 to 10.
- Filing of 12/21/2026 (64/225,561), T/48.txt:570-576: Four modes and multi-host pool.
- Filing of 12/21/2026 (64/225,569), T/51.txt:1151-1222: Corrective follow-on.


## Missing or altered

- A request covered for versions with and without Syldrun. The filing turns that into a generic idle-gating control layer (T/34.txt:177-187). This is a later variant.
- The filing quotes "Test all three in the full run and keep them as tiers" (T/34.txt:71-72). The recorded card answer is "Test all three" (card@15042). Keeping them as tiers was the optional wording. 
- The original card made the stick the lowest buyer tier (card@15013). The filing assigns the stick to M and gives C to ordinary sticks with on-package towers (T/34.txt:80-85). The stick tier was an optional proposal accepted, and the reassignment is draft notes.
- Tower height and capacity per stick were not modelled (T/34.txt:137-139). 
- Bridge and controller part choices and board stack-up were held back (09-tests-and-sims/09-new-ideas/packet-JX-PPA-038-PN-9B/HELD-FOR-COUNSEL.md). These are optional-drafted options held under design rule that anything risking a secrecy order waits for the lawyer. Sealed and unfiled items that can be reverse engineered were to be prepared.
- The corrective follow-on (T/51.txt:1151-1222) is a generic template and makes tamper protection mandatory on every build. 

## Assumed values (not measured)

- Given value: None given for this item.
- Assumed value: Tower energy of 3.47 pJ/bit carried over from an earlier tower model, the duty values, all power estimates and the tier assignment. The follow-on adds 4 to 8 towers per stick.

## Parts, assembly and drawings

Parts and assembly: T/34.txt:120-170 and T/34.txt:200-291, T/51.txt:1151-1222.

## Scope note

Read all 26 rows tagged to this entry in the source map, searched all rows for memory stick, DIMM, CXL and HBM, and checked ALL-tagged design changes. Quoted 16 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 829). #448 is only a pointer row for the same filing.

## Test inputs

- Intended purpose: Offer the stacked memory in a form that plugs into ordinary computers.
- Metric that matters: Capacity per stick, bandwidth at the slot, latency, power within the slot budget, temperature and cost per GB.
- Strongest real-world alternative: DDR5 RDIMM and SODIMM modules, and CXL memory expanders in E3.S form.
- Versions to test separately: Paths A, B and C, each with and without the control layer.
- Combinations from the full day-one set: A request covered for versions with and without Syldrun. Partner inventions named in the design: HoldGate and TwinPath, Control layer, Crystal unit, Four-mode computing and shared memory pool, Tamper-protected potted cores. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/improve-sizing/scripts/s2_fixes.py; 09-tests-and-sims/fair-retest-2026-12-29/batch1-reviewed/04-memstick/ms2.py
