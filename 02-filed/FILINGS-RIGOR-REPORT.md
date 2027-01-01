# Filings rigor review

Private working review for counsel. Prepared December 28, 2026. This is not a legal opinion.

## Summary

All 61 filed U.S. provisional applications were examined individually: the 59 listed in the December 27 audit plus Bundle 10 (64/235,581) and Bundle 11 (64/235,584). No filing was left unassessed. Earlier audit verdicts were not relied on.

The problem found in Bundle 10 is not confined to Bundle 10, but it is also not everywhere. Of the 44 filings that use modeled or calculated figures, 10 have severe test problems, 20 have moderate ones, 12 have minor ones and 2 are sound. The other 17 rely on no performance model. Most of those 17 are thin descriptions rather than well-proven designs.

Overall, 3 filings are rated relatively stronger, 19 moderate and 39 weak. The weaknesses come mainly from two places: early filings that describe goals more than structure, and later filings whose headline figures were assumed inside the test scripts. Every filing sits in a crowded technical field, so prior art is a high concern across the board.

The useful next step is to bring a short list of the better filings to counsel and to rerun fair tests only for the ones worth paying to carry forward.

## Counts

| Test rigor | Filings | Rows |---|---|---| Sound | 2 | 17, 24 | Minor issues | 12 | 1, 2, 4, 6, 16, 20, 25, 29, 36, 38, 39, 40 | Moderate issues | 20 | 3, 5, 23, 31, 32, 33, 34, 35, 37, 42, 43, 44, 45, 46, 47, 49, 52, 53, 54, 61 | Severe issues | 10 | 27, 41, 48, 50, 55, 56, 57, 58, 59, 60 | No model relied on | 17 | 7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19, 21, 22, 26, 28, 30, 51 | Overall strength | Filings | Rows |---|---|---| Relatively stronger | 3 | 17, 25, 61 | Moderate | 19 | 1, 2, 4, 20, 24, 33, 35, 37, 41, 42, 43, 44, 45, 46, 47, 48, 52, 53, 54 | Weak | 39 | 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 21, 22, 23, 26, 27, 28, 29, 30, 31, 32, 34, 36, 38, 39, 40, 49, 50, 51, 55, 56, 57, 58, 59, 60 | Sufficiency | Filings |---|---| Concrete | 10 | Mixed | 29 | Mostly goals | 22 |

Prior-art risk: high for all 61.
Filings with no claims filed: 22 (19, 26, 30, 31, 32, 36, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 55, 56).

### How the ratings were applied

- Sound: figures are honest limits or a model checked against real alternatives, with losses reported.
- Minor: simple design arithmetic or limited model use with small inconsistencies.
- Moderate: a real calculation exists, but important inputs are assumed or the comparison is one-sided.
- Severe: key results are typed constants, follow automatically from an unfair setup, or rest on a grossly weak opponent.
- Relatively stronger: a concrete core, comparably careful testing and a serious prior-art search. This is a relative ranking within this portfolio, not a prediction that a patent will issue.
- Moderate: at least one reasonably concrete element worth counsel's time, with notable weaknesses.
- Weak: little concrete structure, or a core that depends on unsupported figures or very close art.
- High prior-art risk means the field is crowded and patentability would likely depend on a narrow, specific combination.

## Five stronger filings

- 17. 64/206,028 (JX-PPA-017), Color-coded optical processor core, multi-lane signal converter, and heat recovery. No performance claims are built on models, the claims contain no modeled numbers, and the prior-art screen is thorough. The k-of-M color instruction path has real structure.
- 25. 64/209,228 (JX-PPA-028), Steam-heating retrofit that converts existing risers to low-pressure heat-pump vapor one at a time. Every valve, sensor, interlock and conversion step is named, and the saved search addresses the known vacuum-steam art. Its core is the per-riser staged conversion.
- 61. 64/235,584 (MYSTERIUM-BUNDLE-11), Rocket with a hull-integrated nozzle and reentry skirt, modular spacecraft pods, and materials applications. The main rocket, joint and landing results come from checked engineering solvers, and the filed text reports the failures those solvers found.
- 2. 64/204,951 (JX-PPA-2), Floating fibre-reinforced ice module with buoyancy cells and passive cooling pipes. A concrete floating ice module with buoyancy cells and thermosyphons, sizing given as design estimates, and claims free of modeled performance.
- 24. 64/209,221 (JX-PPA-022), Pumped thin-fin liquid cooling block with fin shape chosen by liquid and pump size. The heat-transfer model is compared with named commercial products and lists where the design loses. The claims are limited by a mode table that gives no values.

## Five weaker filings

- 27. 64/209,246 (JX-PPA-029), Building retrofits using flood-water cooling, an ice store and ventilated walls. Performance figures rest on hand-typed constants, the description is mostly goals, and the filed claims begin at claim 11.
- 59. 64/235,176 (MYSTERIUM-BUNDLE-09), Fiber-reinforced ceramic panels and layered radiation shielding. Typed material properties of unbuilt panels are written into both main independent claims, and the modeled shield order differs from the filed one.
- 58. 64/235,175 (MYSTERIUM-BUNDLE-08), Horizontal vacuum and electrically heated mesh oil refinery with byproduct recovery. Typed filter durability and recovery rates appear in independent claims 13 and 19, and several other results are hand-tuned formulas.
- 60. 64/235,581 (MYSTERIUM-BUNDLE-10), Compute engines with residual-carry arithmetic, 3D interconnects, security hardware, a ceramic panel and a levitating console. The central arithmetic model had an unlimited residual store and a weak comparator, and later gains come from chosen or literal constants.
- 56. 64/229,174 (MYSTERIUM-BUNDLE-06), Peaceful energy containment and passive safety concept (sensitive subject, described generically). Goals and component names only, with typed safety margins. Sensitive subject matter for counsel.

The FS-A to FS-G filings (7 to 13), the parts-list filings (19, 21, 22, 26) and the PN-8 catalogs (28 to 32) are also thin as a group.

## Patterns across the portfolio

1. **Gains were often chosen rather than measured.** In the later Step 4 runs, worst, middle and best figures are frequently typed inputs or products of assumed fractions. Examples: 27, 41, 48, 50, 55 to 60.
2. **Weak or one-sided opponents.** Comparisons against an omitted feature, an inferior configuration or an earlier version of the same idea, instead of the standard industry approach. Examples: 41, 48, 53 (repair robots), 57, 59, 60.
3. **Checks that require a win.** Several unit-test files assert that the new design beats the baseline. Examples: 48, 50, 53, 60.
4. **Caveats dropped on the way into the spec.** Earlier models sometimes noted that a result depended on stretch assumptions or had a hidden cost, and only the favorable number was carried forward. Examples: 50, 54 and 57.
5. **Claims that recite model outputs.** These can be narrowed later if the structure is described. Most exposed are 52, 53, 57, 58 and 59, where independent claims depend on them. Dependents in 24, 25, 35, 37, 60 and 61 are also affected.
6. **Crowded fields.** Saved searches are often long, but many conclude that the combination is new without weighing whether combining known parts would be obvious. Bundle 10 missed Kahan and Kulisch-style exact accumulation, and the Bundle 07 search did not show steel-core fiber bars or prestressed fiber tendons.
7. **Thin early descriptions.** Rows 7 to 13, 19 and 21 to 32 are largely catalogs, parts lists or goals.
8. **Drafting residue and inventorship notes.** Internal labels such as "UNFILED DRAFT" and "optional design choice", chat excerpts, drafting notes inside claims, and inventorship wording appear in 19 and 21 to 34, 38 to 40, 49 and 50. Counsel should review these. Nonprovisional applications can be rewritten, but only material supported in the provisional keeps its original date.
9. **Drawings and dependencies.** Some early drawings are missing, mismatched or duplicated (23 to 25 and 27). Later follow-on filings (38 to 40, 51) fix or extend them but carry only their own later dates. Some specs cite internal dockets or unfiled claim numbers (43 to 45).
10. **Reused and duplicative material.** Bundle 09's assumed material properties recur in Bundles 10 and 11. The vision disclosure repeats between 42 and 48, the HX6 filings overlap, and the catcher reappears in 55.
11. **Undisclosed sources.** Figures from sealed runs were copied into 38 to 41 and 48 without the method being described.
12. **Where the work was more careful.** PPA-17 and PN-3, the December 10 to 11 packet runs, parts of Bundles 002 and 005, the coal mass balance and the solver work for Bundle 11 are more transparent and admit losses.

## Items to raise with counsel

- Rows 17 and 19: saved notes record a $90 size fee left unpaid at filing. Current status was not checked with USPTO.
- Bundle 10: weak modeled figures were exposed on the public tester page.
- Rows 15, 29, 42, 55 and 56: sensitive subject matter noted only at a high level.
- Row 1: a public page predates filing, which may affect foreign rights. The date of any earlier HelioMesh disclosure (rows 49 and 50) should also be pinned down.
- Inventorship wording and optional design choice labels listed above.
- The 12-month window to file nonprovisional applications begins to close for the earliest filings on November 23, 2027.
- Rows 58, 59 and 61 have only payment receipts on file here. Rows 35 to 57 and 60 were matched to USPTO file digests, and rows 1 to 34 to recorded local hashes.

## Limits of this review

- This is a fast screening review. For the largest specs I read the description, every independent claim and the numerical dependents, and traced the main figures. I did not trace every one of hundreds of numbers or reread every dependent claim.
- Prior-art judgments rely on the saved searches and well-known practice. No new patent search was run, so I cannot say any filing is free of closer art.
- Sealed material was not opened beyond the specific evidence cited.
- Ratings are judgment calls to help prioritize. Counsel's view controls.
- No filed material was modified, and no one was contacted.

## How to read citations

Specification line numbers refer to plain-text extracts of the filed PDFs. Any bare line number not attached to a file refers to the extract for that row.

## Filing-by-filing findings

### 1. 64/204,907, JX-PPA-001, filed 11/23/2026

**Self-propelled mobile service and care vehicle with safety-interlocked work bay**

- Test rigor: minor. No performance model. Sizing is design arithmetic. The 400 kWh low end cannot meet worst-case use (660 kWh), though the ranges are separate options.
- Evidence: 03-unfiled/03-nonprovisionals/NP-1/check_numbers_2026-11-16.py:7-20; spec 02-filed/01-self-propelled-mobile-service-and-care-vehicle-with-safety-inter/spec-01.txt:123
- Claims: 20 claims; independent 1, 10, 15. No modeled numbers.
- Prior art (high risk): Lift-truck and aerial-lift interlocks (US 6,595,330 B1, US 7,915,752 B2 cited in 03-unfiled/03-nonprovisionals/NP-1/CHECK-2026-11-16.md:13-17) and mobile service vehicles. The saved check found each individual interlock condition in prior art.
- Sufficiency (concrete): Specific components, a state sequence, and a 0.5 to 3 degree level tolerance. Level sensor 45 is described as associated with the stabiliser channel and is omitted from the independent-channel list (spec 02-filed/01-self-propelled-mobile-service-and-care-vehicle-with-safety-inter/spec-01.txt:154-166), which weakens support for claim 1's 'each of (i) to (v)' independence.
- Overall: moderate. Strongest element: Ordered interlock state machine for a single-body vehicle with an onboard vehicle lift.
- Counsel can consider: Move structural features from dependents into claim 1; drop dependence on internal-channel wording ambiguity; add the CHECK art to an IDS.
- Flags: Own SPLITBAY public page predates filing (12-business-and-licensing/04-novelty/NOVELTY-REPORT.md:12-18); possible loss of foreign rights.
- Filed spec:

### 2. 64/204,951, JX-PPA-2, filed 11/23/2026

**Floating fibre-reinforced ice module with buoyancy cells and passive cooling pipes**

- Test rigor: minor. Labeled design estimates from simple heat-balance arithmetic. The 13 kW leak assumes an insulated deck, but the spec only insulates sides and base. The 155 MWh first freeze is electrical energy, not stated as such. No competitor baseline.
- Evidence: 03-unfiled/03-nonprovisionals/NP-2/check_numbers_2026-11-16.py:3-40; spec 02-filed/02-floating-fibre-reinforced-ice-module-with-buoyancy-cells-and-pas/spec-02.txt:140-147
- Claims: 20 claims; independent 1, 11, 16. Claim 1's 20% reserve buoyancy and 2-14% fibre are design ranges, not modeled performance.
- Prior art (high risk): Thermosyphons in ice and ice-island art (US 3,990,253, US 4,431,346, US 4,325,656 in 03-unfiled/03-nonprovisionals/NP-2/CHECK-2026-11-16.md:43), pykrete literature. Addressed in saved check.
- Sufficiency (concrete): Materials, dimensions, layer thickness and build steps. Reserve buoyancy has no stated load basis; deck insulation option not added before filing.
- Overall: moderate. Strongest element: Distributed buoyancy-cell grid combined with embedded thermosyphons in a fibre-ice body, plus layered casting in a basin.
- Counsel can consider: Narrow with cell-grid spacing and thermosyphon placement from dependents; redefine cold and warm zones structurally. Cannot add deck insulation to original date unless support is found.
- Filed spec:

### 3. 64/204,976, JX-PPA-3, filed 11/23/2026

**Lightweight ship hull using welded sandwich panels and foam-glass filled voids**

- Test rigor: moderate. 4.5% and 7.3% displacement savings come from hand-chosen saving factors against a carrier-class baseline; no weight breakdown in spec. Fatigue penalty of thinner, stronger plate not counted.
- Evidence: 03-unfiled/03-nonprovisionals/NP-3/check_numbers_2026-11-16.py:6-27; spec 02-filed/03-lightweight-ship-hull-using-welded-sandwich-panels-and-foam-glas/spec-03.txt:108, 150-171
- Claims: 20 claims; independent 1, 9, 13. No modeled numbers. 450 MPa definition excludes the named HSLA-65 grade (448 MPa).
- Prior art (high risk): Preformed foam blocks in ship voids (DE 19907916 A1), steel sandwich plate (US 6,630,249 B2). Saved search addressed these.
- Sufficiency (concrete): Grades, fill fractions, panel construction and yard steps. Numeral 200 reused for pontoons.
- Overall: weak. Strongest element: Narrow hook: foam-glass blocks held in a gapped retaining grid in outboard voids, installed before closing.
- Counsel can consider: Lead with grid placement and installation step; drop sourcing-list claims.
- Flags: Export-control caution recorded in saved novelty report.
- Filed spec:

### 4. 64/204,991, JX-PPA-4, filed 11/23/2026

**On-site powered computing campus with battery-backed grid export**

- Test rigor: minor. Design arithmetic with labeled assumptions. Spec's 'about 1.3 times' combined capacity conflicts with the nameplate totals in the example.
- Evidence: 03-unfiled/03-nonprovisionals/NP-4/check_numbers_2026-11-16.py:3-15; spec 02-filed/04-on-site-powered-computing-campus-with-battery-backed-grid-export/spec-04.txt:100-116, 133-142
- Claims: 20 claims; independent 1, 12, 17. Claims 7 and 19 use sizing ranges. Claim 7's 1.1-2.0x does not fit the example on a nameplate reading.
- Prior art (high risk): Flexible data-center load control (US 10,608,433 B1, US 12,244,147 B1) and 800 V DC rack power. Saved search addressed these.
- Sufficiency (concrete): Gen sizes, battery counts, DC voltage, coolant temperatures and control steps. A single medium-voltage tie at 1 GW scale is not realistic. Priority order ranking export third sits awkwardly with increased export under stress.
- Overall: moderate. Strongest element: Stop-import while continuing export over a shared interconnection under a fixed priority order.
- Counsel can consider: Counsel can recast combined capacity as average supply using spec 02-filed/04-on-site-powered-computing-campus-with-battery-backed-grid-export/spec-04.txt:115 and fold in heat export.
- Filed spec:

### 5. 64/205,008, JX-PPA-5, filed 11/23/2026

**Orbital solar computer that takes batch jobs off ground data centers**

- Test rigor: moderate. Radiator and mass figures are consistent physics estimates. Claim 2 allows a radiator pairing the saved check found inoperative (800 m2/MW at 27 C rejects about 0.66 MW per MW). Eclipse season omitted. Battery return-to-Earth is heavily net energy negative per saved check.
- Evidence: 03-unfiled/03-nonprovisionals/NP-5/check_numbers_2026-11-16.py:6-9, 18-43; spec 02-filed/05-orbital-solar-computer-that-takes-batch-jobs-off-ground-data-cen/spec-05.txt:100-125, 160-163
- Claims: 17 claims; independent 1, 8, 14. No modeled result claimed.
- Prior art (high risk): Google Project Suncatcher and orbital data-center filings (WO 2026/055239 A1); orbit-charged battery delivery (US 7,611,097 in 03-unfiled/03-nonprovisionals/NP-5/CHECK-2026-11-16.md).
- Sufficiency (mixed): Compute block sizing is concrete. Return-pack part is mostly a sequence of steps.
- Overall: weak. Strongest element: Ground scheduler offloading latency-tolerant jobs to reduce site electrical load.
- Counsel can consider: Replace claim 2 with paired temperature and area limits from the spec.
- Flags: Export-control caution.
- Filed spec:

### 6. 64/205,021, JX-PPA-6, filed 11/23/2026

**Shared-utility industrial park for several chip factories**

- Test rigor: minor. Only labeled schedule and storage estimates. A separate economics sheet sets build months by hand; those economics are not in the spec.
- Evidence: 03-unfiled/03-nonprovisionals/NP-6/check_numbers_2026-11-16.py:2-22; spec 02-filed/06-shared-utility-industrial-park-for-several-chip-factories/spec-06.txt:77, 98, 129
- Claims: 18 claims; independent 1, 11, 15. No modeled numbers.
- Prior art (high risk): Modular cleanrooms, on-site gas plants, helium recovery (US 5,795,356, US 2009/0185969 A1 in 03-unfiled/03-nonprovisionals/NP-6/CHECK-2026-11-16.md). Addressed.
- Sufficiency (mixed): Identifies bays, gas recovery and build sequence, but krypton and xenon recovery lacks the oxygen stream the saved check says is needed, and the arrangement is largely site planning.
- Overall: weak. Strongest element: Specific shared gas island recovering helium from tool exhaust across fabs.
- Counsel can consider: Refocus on the gas-island plumbing supported in the spec; algorithmic site-planning steps carry little weight.
- Filed spec:

### 7. 64/205,038, JK-PPA-FS-A, filed 11/23/2026

**Optical memory that only updates when the value changes, and faster paths for common values**

- Test rigor: none. No modeled performance numbers appear in the filed spec. Pre-filing modeling exists in 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16, but this filing does not rely on its numbers. Lines 40-44 of 02-filed/07-optical-memory-that-only-updates-when-the-value-changes-and-fast/spec-07.txt expressly disclaims a measured energy-per-bit result.
- Evidence: 02-filed/07-optical-memory-that-only-updates-when-the-value-changes-and-fast/spec-07.txt:40-44, 160-164
- Claims: 34 claims; independent 1-5. No modeled numbers.
- Prior art (high risk): Optical latches (US8363990B1 in 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/PRIOR-ART-SEARCH-2026-11-17.md:21) and unequal-length paths (US20080054968A1, line 57). The saved search did not take up standard write-skipping in memory (write only on mismatch, SRAM write-abort) or delta/event-driven signaling.
- Sufficiency (goals): Behavior is described functionally. No storage-element physics, dimensions or values; supplements speak of 'best material' and 'correct size'.
- Overall: weak. Strongest element: Frequency-based assignment of values to unequal-delay paths (claims 4-5) is the less crowded idea.
- Counsel can consider: Draft narrower claims using later build-detail filings only with their later dates; new enabling detail cannot reach this date.
- Filed spec:

### 8. 64/205,050, JX-PPA-FS-B, filed 11/23/2026

**Cone intake and indexing release for a computing package**

- Test rigor: none. No modeled performance numbers appear in the filed spec. Pre-filing modeling exists in 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16, but this filing does not rely on its numbers.
- Evidence: 02-filed/08-cone-intake-and-indexing-release-for-a-computing-package/spec-08.txt:8-50
- Claims: 28 claims; independent 1-4 and 16. No modeled numbers.
- Prior art (high risk): Rotary optical switches (US 4,470,662) and ordinary funnels, rotary feeders and conveyors. Addressed.
- Sufficiency (goals): Does not say what the flow is (light, particles, fluid), gives no sizes or materials, and treats a conveyor as part of a computing package.
- Overall: weak. Strongest element: Only a two-stage intake metering sequence; little specific structure to defend.
- Counsel can consider: Little can be repaired at this date. Consider combining with later filings at their own priority dates.
- Filed spec:

### 9. 64/205,061, JX-PPA-FS-C, filed 11/23/2026

**Multi-lane signal paths and branching inside a computing package**

- Test rigor: none. No modeled performance numbers appear in the filed spec. Pre-filing modeling exists in 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16, but this filing does not rely on its numbers. Claims 46, 47, 50, 51, 56, 59 include 'remaining under 100%' conservation boilerplate.
- Evidence: 02-filed/09-multi-lane-signal-paths-and-branching-inside-a-computing-package/spec-09.txt:160-162, 383-459
- Claims: 59 claims; independent 1-4. No modeled numbers. Claim 8 calls the tightest node 'a calculated or selected example node'.
- Prior art (high risk): Stacked and paired interconnects, fat-tree branching and optical circuit switching. Addressed. Supplement notes list only loose analogies.
- Sufficiency (goals): No dimensions. Supplemental 'capsule carrier' and 'hop' embodiments are metaphors without a physical carrier definition.
- Overall: weak. Strongest element: Placing an element at the most constrained node of a path, if tied to a concrete path type.
- Counsel can consider: Claims drafted later would need concrete path implementations, which this date largely lacks.
- Filed spec:

### 10. 64/205,065, JX-PPA-FS-D, filed 11/23/2026

**Rack-edge storage and recovery of unused energy or signal along a path**

- Test rigor: none. No modeled performance numbers appear in the filed spec. Pre-filing modeling exists in 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16, but this filing does not rely on its numbers.
- Evidence: 02-filed/10-rack-edge-storage-and-recovery-of-unused-energy-or-signal-along/spec-10.txt:8-44
- Claims: 20 claims; independent 1-3. Claim 1 is only a rack, a tray and a store reaching a rack edge.
- Prior art (high risk): Standard rack-mounted storage and waste-heat or energy recovery loops. No dedicated saved search located for this docket; the general landscape is.
- Sufficiency (goals): Store, loss node, recycle unit and grabber are undefined physically.
- Overall: weak. Strongest element: Capping recovered remainder at what is unused. Little defensible structure on its own.
- Counsel can consider: Requires a specific embodiment; that specificity is not in this filing.
- Filed spec:

### 11. 64/205,075, JX-PPA-FS-E, filed 11/23/2026

**Computing package with function-specific material regions and a multifunctional rack frame**

- Test rigor: none. No modeled performance numbers appear in the filed spec. Pre-filing modeling exists in 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16, but this filing does not rely on its numbers.
- Evidence: 02-filed/11-computing-package-with-function-specific-material-regions-and-a/spec-11.txt:8-50
- Claims: 28 claims; independent 1-5. Claim 2 places 'a selected element' at 'a mathematically or functionally chosen location'.
- Prior art (high risk): Heterogeneous integration, modular replaceable units, rack busbars; superconducting feeds (US 12,027,361 in). Addressed for the superconducting intake.
- Sufficiency (goals): Spec says no specific composition or recipe is disclosed. Very broad functional language.
- Overall: weak. Strongest element: Integrating power, heat and signal paths into one rack frame, if narrowed to a concrete frame layout.
- Counsel can consider: Counsel may use general material classes but cannot supply missing implementations.
- Filed spec:

### 12. 64/205,084, JX-PPA-FS-F, filed 11/23/2026

**Control layer for the computing-package hardware**

- Test rigor: none. No modeled performance numbers appear in the filed spec. Pre-filing modeling exists in 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16, but this filing does not rely on its numbers. Spec expressly says it does not invent a performance number.
- Evidence: 02-filed/12-control-layer-for-the-computing-package-hardware/spec-12.txt:10-31
- Claims: 27 claims; independent 1-3. Claims refer to hardware names (switchable midpoint, depot, recycle unit) defined mainly in sibling filings cited only by docket label.
- Prior art (high risk): Thermal-aware scheduling, DVFS, traffic shaping. Addressed.
- Sufficiency (goals): No algorithm, inputs, thresholds or timing. The sibling filings are referenced by label only.
- Overall: weak. Strongest element: Only in combination with a concrete host system.
- Counsel can consider: Pursue only as part of a later combined application with defined hardware.
- Filed spec:

### 13. 64/205,090, JX-PPA-FS-G, filed 11/23/2026

**Computing enclosures shaped as racks, housings in shared coolant, and flood-and-seal ports**

- Test rigor: none. No modeled performance numbers appear in the filed spec. Pre-filing modeling exists in 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16, but this filing does not rely on its numbers.
- Evidence: 02-filed/13-computing-enclosures-shaped-as-racks-housings-in-shared-coolant/spec-13.txt:8-77
- Claims: 33 claims; independent 1-7. No modeled numbers.
- Prior art (high risk): Containerized data centers, immersion cooling tanks, and rack-integrated cabinets. No dedicated saved search located for this docket.
- Sufficiency (goals): Shape is 'whatever shape is genuinely best'; no dimensions or coolant specifics.
- Overall: weak. Strongest element: Enclosure-as-rack and per-component housing ideas could be narrowed only with later build detail.
- Counsel can consider: Rely on later filings for concrete enclosure structure.
- Filed spec:

### 14. 64/205,094, JX-PPA-14, filed 11/23/2026

**Software bridge that migrates GPU programs between vendor and native platforms**

- Test rigor: none. No modeled performance numbers in the filed spec. The pre-filing modeled translator match rate was deliberately left out.
- Evidence: 02-filed/14-software-bridge-that-migrates-gpu-programs-between-vendor-and-na/spec-14.txt
- Claims: 22 claims; independent 1, 20, 21, 22. No modeled numbers.
- Prior art (high risk): Binary translation, CUDA porting layers such as ZLUDA and HIP, confidential computing enclaves and license tokens (US 6,343,280 noted at line 72 of the source-trace notes). The spec background (32-39) names these as public, including error-free transformations for compensated summation; a full dedicated search was only recommended.
- Sufficiency (mixed): Hybrid start and unlock steps and the remainder-retention rule are implementable. Much of the matching-zone text is metaphorical (meshing teeth, game boards, hidden carries).
- Overall: weak. Strongest element: Keeping a vendor-identical rounded result while retaining the exact remainder on a native path.
- Counsel can consider: Strip metaphor; anchor on the concrete deployment and rounding embodiments.
- Filed spec:

### 15. 64/205,101, JX-PPA-15, filed 11/23/2026

**Defensive containment system for malicious software agents with owner-only stop**

- Test rigor: none. No performance model in the spec. The 100% language is expressly labeled a design goal. The only related code is a mock lock-screen demonstration.
- Evidence: 02-filed/15-defensive-containment-system-for-malicious-software-agents-with/spec-15.txt:768-800; 09-tests-and-sims/09-new-ideas/kill-switch-sandbox/README.md
- Claims: 36 claims; independent 1, 8, 11. Claim 10 mentions a simulated kill only as a test mode.
- Prior art (high risk): Decoy sandboxes (US 12,199,993 B2), key-erase and heartbeat wipe (US 2017/0230179 A1, US 2020/0106607 A1). Addressed in the saved which notes independent claim 8 is closely anticipated by combinations.
- Sufficiency (mixed): Stop and zeroization steps are concrete. Many containment elements are named in metaphor and lack implementation detail.
- Overall: weak. Strongest element: Staged double-walled hand-off of a contained item (claim 11 family) was the least crowded concept in the saved search.
- Counsel can consider: Tie stop features to containment; define containment elements in implementation terms already present.
- Flags: Cybersecurity subject matter; reviewed only at high level and flagged for counsel.
- Filed spec:

### 16. 64/205,358, JX-PPA-016, filed 11/24/2026

**Multi-chamber power and signal cable with boards wrapped around it**

- Test rigor: minor. Labeled geometry examples with stated worst, middle and best assumptions. The best-case volume ratio assumes zero access space. A stronger baseline (rear vertical bus) is reported and nearly ties. Weak overhead-tray case drives the headline contrast. Heat density not modeled, which the spec admits.
- Evidence: 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4b_superunit_.py:110-146; spec 02-filed/16-multi-chamber-power-and-signal-cable-with-boards-wrapped-around/spec-16.txt:628-645
- Claims: 59 claims; independent 1, 17, 25, 30, 37, 43, 49. No modeled numbers.
- Prior art (high risk): Composite power-and-fiber cables and short-range optical and radio board links. Only a brief lawyer-flag list; no dedicated pre-filing search located for this docket (later screening in 09-tests-and-sims/day-one-full-audit-2026-12-20/bundled-6-private/BUNDLE-04-MYSTERIUM-CORR-A1-A2-A3/A2-MYSTERIUM-CORR-PPA1-16__05-MYSTERIUM-CORR-PPA1-16-PRIOR-PATENT-AND-PRIOR-ART.md).
- Sufficiency (mixed): Some concrete cable elements and an example layout table. The 'discrete energy carriers' in cup groups have no defined physical form, and spec 02-filed/16-multi-chamber-power-and-signal-cable-with-boards-wrapped-around/spec-16.txt:574-577 leaves key values unmeasured.
- Overall: weak. Strongest element: Rack boards wrapped radially around a central multi-service cable, if paired with a concrete thermal design.
- Counsel can consider: Keep only implementable chamber and wrapping structure; drop undefined carrier embodiments.
- Filed spec:

### 17. 64/206,028, JX-PPA-017, filed 11/24/2026

**Color-coded optical processor core, multi-lane signal converter, and heat recovery**

- Test rigor: sound. The numbers in the spec are textbook physics ceilings (Carnot, thermoelectric, solar cell limits) presented as limits, not as proof the design wins. Supporting functional code is a toy model and is not relied on for performance claims.
- Evidence: spec 02-filed/17-color-coded-optical-processor-core-multi-lane-signal-converter-a/spec-17.txt:662-717
- Claims: 175 claims; about 25 independent (including 1, 14, 21, 30, 36, 45, 51, 61, 69, 75, 85, 95, 103, 108, 115, 120, 125, 133, 139, 145). No modeled numbers.
- Prior art (high risk): Wavelength-coded optical logic (US 6,151,428), electro-optic deflection ADCs (US 4,185,274), power over fibre. Thorough saved screen in 03-unfiled/ppa-17-packet-2026-11-24/private-notes/PRIOR-ART-PPA17.md.
- Sufficiency (mixed): The core and converter parts give real structure. Later independent claims (for example 61 spark ignition source, 95 foam, 108 vortex) are broad alternative lists of known elements.
- Overall: relatively stronger. Strongest element: k-of-M color instruction encoding with a count check and frequency-based fetch path (claim 1).
- Counsel can consider: Select one or two of the many families; drop alternative-list claims.
- Flags: Saved counsel notes say a $90 size fee was expected because only $65 was paid at filing (12-business-and-licensing/counsel/COUNSEL-DEC7-QUESTIONS.md:340). Status not rechecked with USPTO.
- Filed spec:

### 18. 64/206,175, JX-PPA-018, filed 11/24/2026

**Equal-length branching network shared across computing units**

- Test rigor: none. No modeled performance figures. Sharing benefits are described qualitatively, including the caveat that coincident peaks give no saving.
- Evidence: 02-filed/18-equal-length-branching-network-shared-across-computing-units/spec-18.txt:135-160
- Claims: 40 claims; independent 1, 9, 15, 21, 32, 35. Claims 21 and 40 mention simulated cores as hardware options, not results.
- Prior art (high risk): H-tree distribution, data-center power pooling, energy management. Noted in 03-unfiled/ppa-18-packet-2026-11-24/private-notes/PRIOR-ART-PPA18.md, which says a full search is still open.
- Sufficiency (mixed): Layout and control roles are described, without dimensions or a concrete sensing method for the 'total energy' quantities in claim 9.
- Overall: weak. Strongest element: One shared equal-length tree for several services with lending of spare capacity.
- Counsel can consider: Tie to a concrete host system; claim 9 risks being read as an abstract accounting idea.
- Filed spec:

### 19. 64/209,170, JX-PPA-020C, filed 11/30/2026

**Parts lists and assembly order for the software, containment, cable, processor and network filings**

- Test rigor: none. No performance model. All numbers are declared estimates.
- Evidence: 02-filed/19-parts-lists-and-assembly-order-for-the-software-containment-cabl/spec-19.txt:18-25, 177-214
- Claims: No claims filed.
- Prior art (high risk): Inherits the art of PPA-14 to PPA-18. No pre-filing search specific to this filing located; a later follow-on search exists.
- Sufficiency (goals): Re-indexes earlier text in tables. Roughly 390 cells say 'not stated' and many descriptions are truncated mid sentence.
- Overall: weak. Strongest element: Organized part indexing only; little new technical matter.
- Counsel can consider: Use only as an index; carry forward nothing that merely restates earlier filings.
- Flags: Internal 'optional design choice' labels (spec 02-filed/19-parts-lists-and-assembly-order-for-the-software-containment-cabl/spec-19.txt:22, 181) and HTML entities. A $90 size fee was recorded unpaid at filing; confirm status.
- Filed spec:

### 20. 64/209,179, JX-PPA-019, filed 11/30/2026

**Modular self-building factory of walking work units shipped in road-legal sections**

- Test rigor: minor. Few modeled figures, all labeled first-order or illustrative. The drone search-time model uses assumed detection rates and compares with helicopters and ground teams. The mission-planning example picks the fastest mode per trip from assumed carrier options, so it is guaranteed to do at least as well as any single option.
- Evidence: 09-tests-and-sims/STEP4-SIM-LIBRARY/simlib.py:2210-2235, 3092-3107; spec 02-filed/20-modular-self-building-factory-of-walking-work-units-shipped-in-r/spec-20.txt:475-481, 791-809
- Claims: 80 claims; 20 independent (1, 8, 12, 16, 22, 25, 29, 33, 38, 45, 47, 50, 52, 56, 63, 65, 71, 77, 79, 80). None uses modeled numbers.
- Prior art (high risk): Road-transported mobile factory modules (US 2021/0207359 A1), construction swarms (US 2026/0328003) and spring-applied fail-safe brakes. Both saved searches address these: 03-unfiled/ppa-19-packet-2026-11-27/private-notes/PRIOR-ART-PPA19.md.
- Sufficiency (mixed): Interlock logic and drone components are identifiable. The joints between sections have no specific mechanical structure (spec 02-filed/20-modular-self-building-factory-of-walking-work-units-shipped-in-r/spec-20.txt:322-340).
- Overall: moderate. Strongest element: The park-and-level rejoin interlock (claim 1) and the two independent mechanical interrupt paths of the stored-energy stop (claim 38).
- Counsel can consider: Split into a few focused families and add supported structural detail from dependent claims.
- Filed spec:

### 21. 64/209,196, JX-PPA-020A, filed 11/30/2026

**Parts lists and build methods for the vehicle, hull, campus, orbital, fab and optical-memory filings**

- Test rigor: none. Figures are labeled design estimates restating earlier filings; no performance model.
- Evidence: 02-filed/21-parts-lists-and-build-methods-for-the-vehicle-hull-campus-orbita/spec-21.txt:200-240
- Claims: 10 claims; independent 1, 3, 4, 6, 7, 9. Claim 3 uses fibre percentage and thickness ranges, not modeled results.
- Prior art (high risk): Mobile care units (US 8,733,813), water-based data centers (US 8,853,872), shared fab utilities (US 5,795,356). Screened in 20-21.
- Sufficiency (mixed): Adds example materials, a few dimensions and assembly sequences. Drawings are labeled-box schematics.
- Overall: weak. Strongest element: Build sequence for the optical memory package with die self-test before stacking (claim 7).
- Counsel can consider: Carry only genuinely new build detail into a nonprovisional; it gets this later date.
- Flags: Filed text is headed 'UNFILED DRAFT' and marks items as 'optional design choice' (spec 02-filed/21-parts-lists-and-build-methods-for-the-vehicle-hull-campus-orbita/spec-21.txt:8-9, 205-214).
- Filed spec:

### 22. 64/209,206, JX-PPA-020B, filed 11/30/2026

**Parts lists and assembly order for the intake, path, storage and enclosure filings**

- Test rigor: none. No performance model.
- Evidence: 02-filed/22-parts-lists-and-assembly-order-for-the-intake-path-storage-and-e/spec-22.txt:150-210
- Claims: 4 claims, all independent build methods. No modeled numbers.
- Prior art (high risk): Shared immersion cooling (US 12,507,375) and rack cooling manifolds (US 11,825,636). Screened in the path system was not screened (line 23).
- Sufficiency (goals): The material column repeats the part type ('Gate', 'Opening or door'). Assembly order simply lists earlier elements in sequence.
- Overall: weak. Strongest element: Little content beyond the earlier FS filings.
- Counsel can consider: Little standalone value; fold any useful order into the parent families.
- Flags: Filed text headed 'UNFILED DRAFT' with 'optional design choice' and internal turn labels (spec 02-filed/22-parts-lists-and-assembly-order-for-the-intake-path-storage-and-e/spec-22.txt:8, 152-168, 205).
- Filed spec:

### 23. 64/209,213, JX-PPA-021, filed 11/30/2026

**Ten small hardware improvements (diodes, dampers, fins, latches, optics) applied across earlier filings**

- Test rigor: moderate. Figures are labeled illustrative. Baselines are mostly the absence of a standard component: an ideal diode against a 0.7 V diode, and a black perforated wall driven by fan pressure against a bare plate with no airflow. The calculation omits fan power. Inputs are assumed values.
- Evidence: 09-tests-and-sims/STEP4-SIM-LIBRARY/simlib.py:6221-6224, 7108-7118, 7623-7644, 6210-6216; spec 02-filed/23-ten-small-hardware-improvements-diodes-dampers-fins-latches-opti/spec-23.txt:237-260
- Claims: 96 claims; 30 independent across ten families. Claims 19, 26, 27 fix an emissivity of at least about 0.9, a material property. No modeled results claimed.
- Prior art (high risk): Ideal-diode OR-ing (US 7,038,433), louvred radiator fins (GB 658,767), redundant latches. The saved screen rated most families crowded and is reproduced inside the spec (spec 02-filed/23-ten-small-hardware-improvements-diodes-dampers-fins-latches-opti/spec-23.txt:339-370).
- Sufficiency (goals): Four one-line parts per family. The cup-and-light family (claim 85) only says a coupler passes 'items or signal'. Method claims say 'connecting them; and operating them together'.
- Overall: weak. Strongest element: The hard-wired release inhibit on a diverse latch pair (claim 38) is the most concrete.
- Counsel can consider: Pick one family at most; strip embedded notes.
- Flags: The filed text records that distinguishing parts were optional proposals and flags inventorship for counsel. (spec 02-filed/23-ten-small-hardware-improvements-diodes-dampers-fins-latches-opti/spec-23.txt:650-678). The filing card says most of the 16 listed figures are not drawn (10-step4/09-new-ideas/run-file-packets/packets/JX-PPA-021-PN-4/PN-4-filing-card.md).
- Filed spec:

### 24. 64/209,221, JX-PPA-022, filed 11/30/2026

**Pumped thin-fin liquid cooling block with fin shape chosen by liquid and pump size**

- Test rigor: sound. Correlation-based heat-transfer model with labeled assumptions, checked against named commercial products and openly listing losing results. Compact-fin multipliers are assumed, so shape rankings are tentative. The mode-table entries the claim relies on are not disclosed.
- Evidence: 132-137; 10-step4/09-new-ideas/run-pick5-3/scratch/build_manifold3.py:7-35; spec 02-filed/24-pumped-thin-fin-liquid-cooling-block-with-fin-shape-chosen-by-li/spec-24.txt:158-181
- Claims: 23 claims; independent 1, 16, 21, 23. Claims 3, 6, 7, 10, 11 and 13 use model-derived or assumed ranges. Claims 3 and 11 contain parenthetical drafting notes; claim 11 undermines its own 5 kPa range. Claim 14 recites licensing terms.
- Prior art (high risk): Cold-plate fin geometry chosen to meet a pump-curve pressure drop (US 5,983,997) and thin manifolds (US 7,353,859). Addressed in inside the spec.
- Sufficiency (mixed): Parts, materials, minimum gaps and assembly steps are concrete, but the mode table that distinguishes claim 1 gives no gap or thickness values.
- Overall: moderate. Strongest element: Keying fin geometry jointly to liquid class and pump class, and the thin-header width range.
- Counsel can consider: Remove inline notes, fix claim 11 (lacks antecedent for the perforated wall), drop claim 14. Adding the missing table values later would be new matter.
- Flags: The filed text records that distinguishing parts were optional proposals and flags inventorship for counsel. (spec 02-filed/24-pumped-thin-fin-liquid-cooling-block-with-fin-shape-chosen-by-li/spec-24.txt:309-327). The drawings are a borrowed set with numerals 314/324 that do not match the spec's 1200-series numerals (10-step4/09-new-ideas/run-file-packets/packets/JX-PPA-022-PN-3/PN-3-filing-card.md).
- Filed spec:

### 25. 64/209,228, JX-PPA-028, filed 11/30/2026

**Steam-heating retrofit that converts existing risers to low-pressure heat-pump vapor one at a time**

- Test rigor: minor. Simple cost and radiator model against gas-boiler operation using assumed prices, COP and radiator oversize. Reports the zero-savings worst case. The model notes the conversion design itself was not simulated.
- Evidence: 09-tests-and-sims/STEP4-SIM-LIBRARY/simlib.py:5295-5309; spec 02-filed/25-steam-heating-retrofit-that-converts-existing-risers-to-low-pres/spec-25.txt:201-215
- Claims: 21 claims; independent 1, 13, 15, 20, 21. Claim 5 uses a model range and includes '(ASSUMED model range)'. Claim 13 says condensate enters the hot-water loop, which conflicts with the separate-loop description.
- Prior art (high risk): Vacuum-steam conversion (US 2011/0198406 A1, US 11,131,465 B2) and heat-pump steam generation (US 2007/0000267 A1). Thoroughly screened and reproduced inside the spec (02-filed/25-steam-heating-retrofit-that-converts-existing-risers-to-low-pres/spec-25.txt:228-272).
- Sufficiency (concrete): Each valve, sensor, interlock and conversion step is identified with a hardware type; leak rate and setpoints are left to the engineer.
- Overall: relatively stronger. Strongest element: Per-riser staged conversion with an interlocked swing connection and a leak-up test before feeding vapor (claims 1, 2, 15).
- Counsel can consider: Fix claims 5 and 13; strip notes.
- Flags: The filed text records that distinguishing parts were optional proposals and flags inventorship for counsel. (spec 02-filed/25-steam-heating-retrofit-that-converts-existing-risers-to-low-pres/spec-25.txt:387-389, 416-419). Shares an identical drawing set with 64/209,246.
- Filed spec:

### 26. 64/209,236, JX-PPA-20D, filed 11/30/2026

**Parts list and assembly order for the self-building factory**

- Test rigor: none. No performance model.
- Evidence: 02-filed/26-parts-list-and-assembly-order-for-the-self-building-factory/spec-26.txt:13-15, 117-135
- Claims: No claims filed.
- Prior art (high risk): Same as 64/209,179. No separate pre-filing search located.
- Sufficiency (goals): The spec says the arranged items 'are not new technical matter'. It mainly restates the parent filing.
- Overall: weak. Strongest element: Organization of the factory's parts.
- Counsel can consider: Absorb into any nonprovisional of 64/209,179.
- Flags: Proposed/option labels in filed text.
- Filed spec:

### 27. 64/209,246, JX-PPA-029, filed 11/30/2026

**Building retrofits using flood-water cooling, an ice store and ventilated walls**

- Test rigor: severe. Vault hydro power, vault heat sink and heat-recovery fraction are hand-typed constants. Ice-store hours is a size division. The passive wall figure assumes full temperature pickup and has no comparison. All are labeled illustrative.
- Evidence: 09-tests-and-sims/STEP4-SIM-LIBRARY/simlib.py:4976-4985, 5006-5012, 5176-5185; spec 02-filed/27-building-retrofits-using-flood-water-cooling-an-ice-store-and-ve/spec-27.txt:192-205
- Claims: 24 claims numbered 11 to 35; claims 1-10 and 15 are absent. Independent 11, 17, 20, 21, 30, 34, 35. Claims 21, 25, 26 and 30 contain drafting notes or turn ids.
- Prior art (high risk): Water-loop heat pumps (US 6,041,613 A), cooling of flooded underground vaults, hypocaust walls. Screened and reproduced inside the spec (02-filed/27-building-retrofits-using-flood-water-cooling-an-ice-store-and-ve/spec-27.txt:207-229).
- Sufficiency (goals): Field, Background and Abstract are blank. The service unit in claims 14 and 19 is undescribed, and assembly steps reference missing parts 1600 and 1608.
- Overall: weak. Strongest element: An isolated in-unit heat-pump loop rejecting to a shared ice store under a capacity cap (claim 35).
- Counsel can consider: Renumber and fully rewrite any claims carried forward.
- Flags: The filed text records that distinguishing parts were optional proposals and flags inventorship for counsel. (spec 02-filed/27-building-retrofits-using-flood-water-cooling-an-ice-store-and-ve/spec-27.txt:383-384). Embedded art table refers to claims 2-10 that are absent. Identical drawings to 64/209,228.
- Filed spec:

### 28. 64/209,401, JX-PPA-030, filed 12/01/2026

**Catalog of rack, signal-path and compute variants added to earlier filings**

- Test rigor: none. The spec states that model figures are not relied on and gives no performance figures. Sizes are left to later tests.
- Evidence: 02-filed/28-catalog-of-rack-signal-path-and-compute-variants-added-to-earlie/spec-28.txt:50-61, 155-215
- Claims: 12 claims; independent 1, 4, 6, 8, 9, 11, 12. No modeled numbers. Claim 8 requires diodes 'where they make the path better' and claim 12 widths 'chosen by tests', both indefinite.
- Prior art (high risk): Damped rack feet (US 10,398,046 B2), enclosure covers (US 9,668,369 B2), vented cable trays. Listed in 09-tests-and-sims/09-new-ideas/chain-coverage/packets/JX-PPA-030-PN-8A/PN-8A-prior-art-check.md, which only asserts novelty in the combined host and mode setup.
- Sufficiency (goals): 43 short sections restate chat messages with generic numerals; assembly says to run tests to choose sizes and materials. A few one-line catalog parts appear in section 11.
- Overall: weak. Strongest element: The vented stacked carrier pipe (claim 4) and the colour- or frequency-keyed burst timing (claim 11) are the clearest leads.
- Counsel can consider: Rewrite any retained subject matter as full embodiments.
- Flags: Filed text contains chat quotations with turn ids, truncated catalog entries and the docket label '(proposed)'.
- Filed spec:

### 29. 64/209,404, JX-PPA-031, filed 12/01/2026

**Catalog of building, vehicle, water and field-robot variants added to earlier filings**

- Test rigor: minor. Nearly all sections have no numbers. A couple of one-line catalog entries quote model values, such as a pile-belt result. The spec disclaims reliance on model figures.
- Evidence: 09-tests-and-sims/STEP4-SIM-LIBRARY/simlib.py:384-390; spec 02-filed/29-catalog-of-building-vehicle-water-and-field-robot-variants-added/spec-29.txt:58-72, 1071-1072
- Claims: 13 claims, all independent one-sentence claims. No modeled numbers. Claim 5 leaves the method to 'whichever tests show is best'.
- Prior art (high risk): Building steam cogeneration (US 4,438,340), per-wheel drive (EP 0673798), thermosyphon loops. The saved search lists section references and generic family references (09-tests-and-sims/09-new-ideas/chain-coverage/packets/JX-PPA-031-PN-8BC/PN-8BC-prior-art-check.md); I saw no reference for pump-free loops in the main section list.
- Sufficiency (goals): Most sections use the same template, saying the element 'carries out the feature as disclosed'. The pump-free loop has no described mechanism.
- Overall: weak. Strongest element: Crediting tenants for energy recovered from an isolated steam riser is a specific business and control combination, though technical support is thin.
- Counsel can consider: Develop only the few items with concrete support elsewhere.
- Flags: Filed text contains chat quotations with turn ids, truncated catalog entries and the docket label '(proposed)'. Includes a decontamination-options section (spec 02-filed/29-catalog-of-building-vehicle-water-and-field-robot-variants-added/spec-29.txt:791-800); counsel should review.
- Filed spec:

### 30. 64/209,407, JX-PPA-033, filed 12/01/2026

**Catalog of variants intended to add detail to generally named earlier features**

- Test rigor: none. No performance figures anywhere in the spec.
- Evidence: 02-filed/30-catalog-of-variants-intended-to-add-detail-to-generally-named-ea/spec-30.txt:180-215, 2508-2512
- Claims: No claims filed.
- Prior art (high risk): Standard practice in each area listed, such as heat-pump reverse heating, reflective coatings and passive damping. The saved prior-art check lists no references at all (09-tests-and-sims/09-new-ideas/chain-coverage/packets/JX-PPA-033-PN-8D/PN-8D-prior-art-check.md:7).
- Sufficiency (goals): All 56 sections follow one template: a named element that 'carries out the feature as disclosed', a mode selector and a link. No dimensions or materials are added, so the intended detail is absent.
- Overall: weak. Strongest element: Only a dated record of the short phrases.
- Counsel can consider: Very little to build on alone; rely on the earlier filings for these features.
- Flags: Filed text contains chat quotations with turn ids, truncated catalog entries and the docket label '(proposed)'.
- Filed spec:

### 31. 64/209,409, JX-PPA-034, filed 12/01/2026

**List of about 230 short variant and adopted-idea entries for earlier filings**

- Test rigor: moderate. A scattering of one-line entries quote model outputs without context. Sampled models use assumed inputs that set the result, such as an assumed guardband reduction for the GPU power saving, and most lack a strong standard alternative. The spec disclaims reliance on model figures.
- Evidence: 09-tests-and-sims/STEP4-SIM-LIBRARY/simlib.py:3587-3591, 3814-3817; spec 02-filed/31-list-of-about-230-short-variant-and-adopted-idea-entries-for-ear/spec-31.txt:1242-1243, 1829-1830
- Claims: No claims filed.
- Prior art (high risk): Each entry sits in its own crowded field, such as soft robotic grippers (US 10,889,004 B2). The saved search reuses a few generic family references for dozens of entries (09-tests-and-sims/09-new-ideas/chain-coverage/packets/JX-PPA-034-PN-8E1/PN-8E1-prior-art-check.md).
- Sufficiency (goals): Each entry is one truncated line followed by 'fit at that host ... size by tests'. The parts table is empty and the drawings group entries by numeral.
- Overall: weak. Strongest element: A dated index of ideas; an occasional entry names a concrete mechanism.
- Counsel can consider: Treat as an idea list; any usable item needs support in another filing.
- Flags: Filed text contains chat quotations with turn ids, truncated catalog entries and the docket label '(proposed)'.
- Filed spec:

### 32. 64/209,410, JX-PPA-035, filed 12/01/2026

**Protective spacer on a prism face plus about 127 short variant entries**

- Test rigor: moderate. One-line entries quote model values. One fault-reduction example compares a worst-case baseline with a middle-case improvement. The single concrete spacer example contradicts the optical note printed beside it. The spec disclaims reliance on model figures.
- Evidence: 09-tests-and-sims/STEP4-SIM-LIBRARY/simlib.py:464-466, 2023-2027; 09-tests-and-sims/09-new-ideas/chain-coverage/work/gen/split_.py:125; spec 02-filed/32-protective-spacer-on-a-prism-face-plus-about-127-short-variant-e/spec-32.txt:1391-1392, 1623-1627
- Claims: No claims filed.
- Prior art (high risk): Sealed gaps and low-index layers protecting prism reflection faces (US 7,576,932, WO 2010/121054 A1). The saved search found these close references (09-tests-and-sims/09-new-ideas/chain-coverage/packets/JX-PPA-035-PN-8E2/PN-8E2-prior-art-check.md:7-9).
- Sufficiency (goals): The spacer has six named parts without dimensions; the remaining entries are one-line fragments.
- Overall: weak. Strongest element: The combined spacer, edge seal and outer light shield on a prism face.
- Counsel can consider: Drop the contradictory spacer example; little room over the cited art.
- Flags: Filed text contains chat quotations with turn ids, truncated catalog entries and the docket label '(proposed)'.
- Filed spec:

### 33. 64/210,233, JX-PPA-037, filed 12/01/2026

**Single-unit stacked processor with built-in memory, cooling and optics, plus light-trapping rooms**

- Test rigor: moderate. Models are anchored to public GPUs and the filed table shows cases where earlier own designs trail. But the improvement levers and delivery resistance are assigned values that then produce the gain. The memory-cooling case assumes none of the logic heat reaches memory and halves the thermal path. Checks require the new design to beat the previous one. All figures are labeled illustrative.
- Evidence: 130-138; spec 02-filed/33-single-unit-stacked-processor-with-built-in-memory-cooling-and-o/spec-33.txt:233-254, 565-574
- Claims: 29 claims; independent 1, 14, 19. No modeled numbers in claims. Claim 6 refers to 'the copper crossover length' without a defined reference.
- Prior art (high risk): Hexagonal 3D modules with a central cooling duct (US 10,201,109), interlayer microfluidic cooling, phase-change burst buffers and rotating-cube processors. The saved search addressed each family (09-tests-and-sims/09-new-ideas/packet-JX-PPA-037-PN-9A/PN-9A-prior-art-check.md:7-20).
- Sufficiency (mixed): Layer order, processor block sizes, materials and assembly order are given. The rack pads and wrap required by claim 1, and the light path of claim 17, lean on the thin PN-8A text. Moving light-trap rooms have no mechanism for doors or motion.
- Overall: moderate. Strongest element: The hollow coolant core feeding interlayer tunnels (claim 2) and a gelled-water burst buffer sized by a burst controller (claim 5).
- Counsel can consider: Narrow claim 1 with claims 2 and 5; drop the product-ladder claim 14; trim model tables.
- Flags: Chat quotations and turn ids in filed text.
- Filed spec:

### 34. 64/210,235, JX-PPA-038, filed 12/01/2026

**Plug-in memory stick carrying stacked memory towers**

- Test rigor: moderate. Simple power budget from public interface figures. The tower energy is one fixed value carried over from an earlier model, and the control-layer saving is just an assumed duty cycle that lowers work done. Power-conversion losses are omitted. Candidly states that bandwidth is capped by the slot.
- Evidence: 09-tests-and-sims/09-new-ideas/file-ready/scripts/s1_maximprove.py:6-30; 09-tests-and-sims/09-new-ideas/improve-sizing/scripts/s2_fixes.py:421; spec 02-filed/34-plug-in-memory-stick-carrying-stacked-memory-towers/spec-34.txt:140-148, 194-198
- Claims: 10 claims; independent 1 and 9. No modeled numbers. Claims 7 and 8 depend through claim 2 and then recite a family of products, which is grammatically awkward.
- Prior art (high risk): Buffered DIMMs (US 7,840,748 B2), CXL memory with stacked dies (US 12,664,087) and CXL modules adding memory packages for bandwidth (US 2025/0252074 A1). Addressed in 09-tests-and-sims/09-new-ideas/packet-JX-PPA-038-PN-9B/PN-9B-prior-art-check.md.
- Sufficiency (mixed): Board parts, materials, assembly and test sequence are concrete. The towers themselves depend on the thin FS-A filing, tower height is left to test, and the idle-energy reroute is not explained.
- Overall: weak. Strongest element: Sizing the tower set to the slot's link ceiling while fitting within the stick height limit (claims 1 and 6).
- Counsel can consider: Fold into an optical-memory family; fix claims 7 and 8.
- Flags: Chat quotations and turn ids in filed text.
- Filed spec:

### 35. 64/218,343, JG-2026-12-11, filed 12/11/2026

**Six improvements: one-way optical gate, cargo hull, staged ballast, wall textures, isolation mount and sensor admission**

- Test rigor: moderate. Inputs are labeled and several honest losses are reported. However, some headline gains follow from chosen inputs: the riblet cut scales an 8 percent published peak, the tree-tile gain uses an assumed 90 percent redirect, the equal-path manifold is typed in as zero maldistribution, and the combined hull saving clamps the heavier-hull penalty to zero. The unequal sensor channels scored only slightly above identical channels in the same model.
- Evidence: 09-tests-and-sims/09-new-ideas/064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/sims/sim_064_cargo_hull.py:510-517, 560-620, 724; 07-materials-and-making-methods/09-new-ideas/063-WAVE3-NEW-MATERIALS-DEC11/sims/sim_063_new_materials.py:241-252, 343-364; 09-tests-and-sims/09-new-ideas/PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/sims/sim_canal_lock_leftovers.py:465-469; 09-tests-and-sims/09-new-ideas/ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/sims/sim_asym_channels_tuning_fork.py:254-279; spec 02-filed/35-six-improvements-one-way-optical-gate-cargo-hull-staged-ballast/spec-35.txt:73-76, 87-110, 139-150, 244-248
- Claims: 28 claims; independent 1, 6, 13, 17, 21, 24. Claim 11 uses a model-derived riblet spacing. Claim 1's interlocked gate needs a way to hold light between chambers, which the sim says is required and the spec does not describe.
- Prior art (high risk): The spec's own background lists the main art for each family, including riblets, Faraday isolators, multistage letdown trims, pressure exchangers and skyhook damping (09-tests-and-sims/09-new-ideas/PHASE2-PUBLIC-REBUILD-DEC11/PRIOR-ART-VERIFICATION.md). Novelty rests on the combinations.
- Sufficiency (mixed): The six main families have named parts and operating sequences. The twenty 'family embodiments' are mostly lists of model numbers and short build-stage notes. The optical lock chambers and sensor-admission checks lack implementation detail.
- Overall: moderate. Strongest element: Staged ballast with pressure exchange between flooding and draining compartments (claim 13), and the combined mount (claim 21).
- Counsel can consider: Split by family; fix or drop claim 1 unless relay support exists in another filing; remove raw model dumps.
- Filed spec:

### 36. 64/218,617, JX-PPA-065-CATCHUP, filed 12/12/2026

**Common control firmware and safety module, plus parts lists and assembly steps for many hardware families**

- Test rigor: minor. No new performance model. A few parts-list dimensions reuse earlier model outputs, such as a riblet spacing of 541.752 um.
- Evidence: 02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt:292-316; 09-tests-and-sims/09-new-ideas/064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/sims/sim_064_cargo_hull.py:724
- Claims: No claims filed.
- Prior art (high risk): Secure boot with rollback protection, hardware watchdog interlocks and fail-safe PLC design are standard practice. No saved prior-art search for this filing was located.
- Sufficiency (mixed): The firmware and safety architecture in Section 1 is orderly and specific, and Section 2 bills of materials name real hardware. Most of Section 3 re-tabulates the PN-8 catalogs with a repeated 'fit each part ... in numeral order' sequence and refers to tests that are not given.
- Overall: weak. Strongest element: The admission gate that requires self-test, a matching signed calibration record and in-range readings before outputs are enabled (paragraph 0012).
- Counsel can consider: Combine with the families it supports in a nonprovisional; drop the repeated Section 3 sequences.
- Filed spec:

### 37. 64/219,979, MYSTERIUM-HX6-001, filed 12/14/2026

**Hexagonal game console ecosystem with controllers, storage cartridges, holsters and all-in-one displays**

- Test rigor: moderate. Extensive, labeled first-order models that report losses and compare fin-efficiency assumptions. The console cooling model adds assumed swirl and corner-vortex gains of roughly 13 to 37 percent and compares mainly against the earlier internal revision. The back-to-back display model uses ordinary sandwich-honeycomb stiffness for tubes that must run parallel to the faces to guide air upward. A weight sentence in paragraph 0277 reverses old and new values.
- Evidence: 03-unfiled/private-concepts/flipped-hex-airflow-sim-2026-12-12/flipped_hex_sim.py:20-43, 203-235; 03-unfiled/private-concepts/rev6-hex-diamond-drawerfree-2026-12-12/run_rev6_drawerfree_sweep.py:19-42, 61-90; spec 02-filed/37-hexagonal-game-console-ecosystem-with-controllers-storage-cartri/spec-37.txt:385-390, 924-955, 4723-4738
- Claims: 452 claims; 18 independent (1, 13, 24, 32, 38, 52, 118, 148, 149, 214, 265, 412, 421, 428, 431, 432, 436, 446). Claim 42 recites noise targets, claims 420 and 442 a temperature result, and claim 136 a gel formula. Claims 24, 428, 431, 432 fix dimensions tied to model ranges. Claim 30 widens the fixed size of claim 24.
- Prior art (high risk): Faceted cooling housings (US 10,462,929 B1), removable console storage (US 11,520,311 B2), separable controllers (US 8,882,597 B2), display chimney cooling (US 8,854,595 B2) and double-sided displays (US 7,545,341 B2). Searched and listed in the spec (02-filed/37-hexagonal-game-console-ecosystem-with-controllers-storage-cartri/spec-37.txt:62, 6134). External laptop-style power bricks make claim 214 especially exposed.
- Sufficiency (concrete): Dimensions, stack heights, fan layout, materials and assembly steps are detailed for the console, controller and cartridges. Later display and light-powered medium embodiments are broader and more dependent on models.
- Overall: moderate. Strongest element: The console cooling layout (claim 1), the reinforced trigger and bridge of the split controller (claim 13) and the dual-size cartridge bay.
- Counsel can consider: Divide into separate applications, replace results-based claims with structure, fix claim 30 and drop the three-version build-chain claim 436.
- Filed spec:

### 38. 64/224,714, MYSTERIUM-FIL-FS1519, filed 12/19/2026

**Follow-on parts tables and assembly order for eleven earlier filings**

- Test rigor: minor. Mostly an index, so few performance numbers. The tamper erase times labeled as modeled are fixed typed inputs passed straight through. The boilerplate says margins were derived, but the tables carry no such calculations.
- Evidence: spec 02-filed/38-follow-on-parts-tables-and-assembly-order-for-eleven-earlier-fil/spec-38.txt:4951-4957; private sealed run 58, 67, 92
- Claims: No claims filed.
- Prior art (high risk): Photonic memory fabrics (US12271595B2), mobile clean rooms (US9795957B2) and anti-tamper systems (US10007811B2) are in the saved screen. The screen distinguishes them by the presence of parts tables and potted tamper erase, neither of which is a strong point of novelty.
- Sufficiency (mixed): Part A and some later parts list real processes and sizes, largely repeating the PPA-20A tables. Hundreds of table cells are cut off with ellipses or say not stated, and many assembly steps just list parts in figure order.
- Overall: weak. Strongest element: The concrete assembly steps for the optical memory package in Part A and consistent numeral mapping.
- Counsel can consider: Use only the new detail from this filing's later date. Treat the earlier parents as the source for repeated text. Drop the licensing-tier section and the fixed erase-time numbers.
- Flags: An optional design choice note remains in the filed text at line 720. Saved screen: 03-unfiled/filed-follow-on-fixes-2026-12-17/MYSTERIUM-FIL-FS1519/private-claims-and-counsel/PRIOR-ART-SCREEN.md
- Filed spec:

### 39. 64/224,715, MYSTERIUM-FIL-PN3467, filed 12/19/2026

**Follow-on drawings, parts lists and tamper protection for cooling block, steam and water retrofits**

- Test rigor: minor. The steam supply temperatures repeat the PN-6 model. The tamper erase times labeled modeled are typed inputs. No new performance test was found.
- Evidence: spec 02-filed/39-follow-on-drawings-parts-lists-and-tamper-protection-for-cooling/spec-39.txt:1368-1370, 1944-1946; private sealed run 58, 67, 92
- Claims: No claims filed.
- Prior art (high risk): Microchannel cold plates (US8797741B2), vacuum steam heating (US1727965A) and tamper-resistant meshes (US10007811B2, Weingart 2000) are in the saved screen. The steam distinction is per-riser conversion staged beside live steam.
- Sufficiency (mixed): Gives a workable parts list and twelve-step assembly for the cooling block with some sizes. The mode table that sets fin shape is still not disclosed in text, and figure captions carry internal HELD and duplicated labels. 
- Overall: weak. Strongest element: The matched cooling-block drawings and assembly order repair the mismatched PN-3 drawings, and the steam retrofit drawing set is useful support.
- Counsel can consider: Use this as supporting material. Bring this detail into the PN-3 and PN-6 nonprovisionals with both priority dates. Narrow tamper protection, which the text calls required for every embodiment. Clean up captions.
- Flags: Figure caption labels one option optional design choices at line 179 and twelve HELD markers remain. Saved screen: 03-unfiled/filed-follow-on-fixes-2026-12-17/MYSTERIUM-FIL-PN3467/private-claims-and-counsel/PRIOR-ART-SCREEN.md
- Filed spec:

### 40. 64/224,716, MYSTERIUM-FIL-PN8-343, filed 12/19/2026

**Section-by-section bills of materials and assembly order for six chain-version filings**

- Test rigor: minor. Little modeled content. The tamper erase and containment figures come from separate sealed runs; the erase times are typed inputs. Table entries repeat earlier goals such as 99.9 percent detection.
- Evidence: spec 02-filed/40-section-by-section-bills-of-materials-and-assembly-order-for-six/spec-40.txt:4961-4968, 3580, 3645; 105; 58, 67
- Claims: No claims filed.
- Prior art (high risk): TIR light valves (US20100328748A1), optical circuit switches (US11506884B2) and tamper-resistant processing (US10007811B2) are in the saved screen. The stated differences rest mainly on bills of materials and grouping of subsystems.
- Sufficiency (goals): 184 section assembly orders repeat a template, and 464 rows reference a host item, many with the function 'further version of the host' and truncated names.
- Overall: weak. Strongest element: An index linking parent reference numerals to sections may help counsel organize the PN-8 families.
- Counsel can consider: Do not rely on this filing for new technical support. Confirm whether anything here was intended to remain sealed before conversion.
- Flags: Part names include truncated references to held elements (line 3648 in context). Saved screen: 03-unfiled/filed-follow-on-fixes-2026-12-17/MYSTERIUM-FIL-PN8-343/private-claims-and-counsel/PRIOR-ART-SCREEN.md
- Filed spec:

### 41. 64/224,718, MYSTERIUM-BUNDLE-001, filed 12/19/2026

**Combined quantum computing systems, clustered domes and a crater-sea city architecture**

- Test rigor: severe. Over 200 figures are labeled modeled. The photon router gives the new design three lanes that each finish in one time slot against a one-lane unbuffered baseline, and its switching savings ignore the entry routing. Extraction, loss and coherence gains are assigned fractions. Decoder hit rate assumes any error pattern up to weight three is solved, and the 58 percent recycle is typed in. The dome ranking requires the chosen shape to win. Trapped-ion and tamper figures are typed inputs, and several improvements come from sealed runs whose methods are not disclosed.
- Evidence: 319-405, 458-464, 700-714, 745-756, 815-857; 10-step4/09-new-ideas/run-step4-all3-quantum/step4/run_step4_all3_quantum.py:196-226; private sealed run 58, 67, 92; spec 02-filed/41-combined-quantum-computing-systems-clustered-domes-and-a-crater/spec-41.txt:117-167, 610-615, 655-666, 713-717, 3833-3841
- Claims: No claims filed.
- Prior art (high risk): Bullseye and solid-immersion diamond extraction (US 2025/0324820 A1, US 9,169,989 B2), serrodyne frequency shifting (EP 0358532 A2), color-code distillation and geodesic domes (US 2,682,235 A) are in the saved screen. The screen ranks wedges using the same modeled figures, and it does not test against a standard multi-lane buffered router or conventional dynamical decoupling as the baseline.
- Sufficiency (mixed): Many dimensions and parameter ranges are given. Key mechanisms such as the optical decoder, coherence shaping and stacking several competing extractors on one emitter are described mainly by function and result. The city section is an architectural concept.
- Overall: moderate. Strongest element: The zero-shift bypass lane with pre-matched emitters, and the hexagonal shared-wall dome cluster, are the most identifiable structures.
- Counsel can consider: Split into separate applications. Keep claims on structure rather than modeled percentages. Remove figures that depend on undisclosed sealed methods.
- Flags: Prior art: 03-unfiled/provisional-packets-new/MYSTERIUM-BUNDLE-001/04-MYSTERIUM-BUNDLE-001-PRIOR-ART-SCREEN.md
- Filed spec:

### 42. 64/224,720, MYSTERIUM-BUNDLE-002, filed 12/19/2026

**Eleven-invention hardware bundle from gel computing and vehicles to a floating display, cargo hull, fall-safety suit and vision system**

- Test rigor: moderate. Uneven. The cargo-hull stability model and laser-safety analysis use published standards, compare against a conventional hull of the same size and report failures. The display voxel counts multiply assumed factors, and the best capsule count is a typed input. The vision power gain is measured against an always-on shell and follows from an assumed 5 percent wake duty; the chaos search refines the grid's own winner. Gel and cable figures come from the earlier display study.
- Evidence: 09-tests-and-sims/09-new-ideas/064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/CARGO-HULL-EXTRATIER-STABILITY-PAYBACK-DEC18.md:11-33; 09-tests-and-sims/09-new-ideas/064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/CARGO-HULL-COST-AND-REOPT-DEC18.md:154; 03-unfiled/workspace-unfiled-ideas/interactive-holo/HOLO-EYE-SAFETY-AND-MAX-VOXEL-DEC18.py:333-393; 09-tests-and-sims/09-new-ideas/VISION-062-FULL-PUBLIC-COMBINE-DEC11/sims/vision_062_full_combine.py:66-68, 87-88, 207-236; 407-408; spec 02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt:337-340, 376-379, 526, 571-576, 608-611, 1819-1820, 1868-1872
- Claims: No claims filed.
- Prior art (high risk): Immersed data centers (US9713290B2), combined optical and power cable (US9488793B2), cargo loading computers (US3329808A), riblets (US4706910A), aerial displays (US12118136B2), soft exosuits (US9351900B2), shear-thickening armor (US7226878B2) and image token pruning (US20260162278A1) are all in the saved screen. Each part sits in a busy field.
- Sufficiency (mixed): The enclosed display, cargo hull and vision processing parts give concrete structure and control logic. The vehicle, medical scanning, acoustic wall and armor parts are about a page each and mostly list functions.
- Overall: moderate. Strongest element: The laser-contained floating display with touch kept outside the trap field (Part V-B) and the cargo-hull stack controller (Part X).
- Counsel can consider: Split out the better-supported parts. Replace label-like figures with design ranges. Counsel should review the medical scanning and protective armor parts for support and regulatory concerns.
- Flags: Protective armor part noted only at a high level for counsel. Prior art: 03-unfiled/provisional-packets-new/MYSTERIUM-BUNDLE-002/04-MYSTERIUM-BUNDLE-002-PRIOR-PATENT-AND-PRIOR-ART.md
- Filed spec:

### 43. 64/224,723, MYSTERIUM-BUNDLE-003, filed 12/19/2026

**Six-part computing bundle: gel-held light-powered modules, unit arrays, light storage, one-way light entry, see-through relay and stirring coolant paths**

- Test rigor: moderate. Transparent first-order models that label assumptions and report losses, including the bands where the bistable harvester loses. Later placement text repeats only the winning band for that harvester, uses assumed cancel shares and applies one dimensionless mixing map to many hosts. Light-storage gains come from relying on a standard silicon nitride ring, and the data-entry check skipped commercial data diodes.
- Evidence: 09-tests-and-sims/09-new-ideas/packet-B2-chaos-uses/runs/runs_chaos.py:5-69; 10-step4/09-new-ideas/SUPER-COMBINE-DEC10/sims/sims.py:12, 35-38; 09-tests-and-sims/09-new-ideas/CEILING-UPGRADE-PASS-DEC11/sims/ceiling_upgrades_dec11.py:218-224, 285-296; 09-tests-and-sims/09-new-ideas/packet-450-airgap-prism-gate/RUNS-DEC11.md:7-11; 09-tests-and-sims/09-new-ideas/packet-B2-runs/runs_b2.py:24-35; spec 02-filed/43-six-part-computing-bundle-gel-held-light-powered-modules-unit-ar/spec-43.txt:298-299, 432-436, 1032-1036, 1572-1580, 1782-1783
- Claims: No claims filed. The text cites an unfiled claim 11 of docket JX-PPA-053.
- Prior art (high risk): Cybula's light-powered computing balls in a container (US7280350B2), Toyota prism cloaking (US 10,444,480), chaotic-advection heat exchange (US 7,690,833), bistable harvesters and one-way data transfer (US20120042357A1) are each in the saved screen, several marked as closest.
- Sufficiency (mixed): Each part lists components and design rules, and several upgrade sections give usable sizing relations. Much text is dense run output, and 33 repeated chaos-placement paragraphs give only a generic template. Some stages depend on the PN-9A filing.
- Overall: moderate. Strongest element: The band rule that switches a vibration harvester between linear and bistable settings, and the density-sorted module layers in the computing medium.
- Counsel can consider: Split the parts. Use the per-band results rather than the repeated headline band. Replace cross-references to internal dockets; the subject of JX-PPA-039 and JX-PPA-040 appears only in shortened form in the later 64/225,565.
- Flags: Counsel should check whether references to outside internal dockets leave gaps. Prior art: 03-unfiled/provisional-packets-new/MYSTERIUM-BUNDLE-003/04-MYSTERIUM-BUNDLE-003-PRIOR-PATENT-AND-PRIOR-ART.md
- Filed spec:

### 44. 64/224,725, MYSTERIUM-BUNDLE-004, filed 12/19/2026

**Six-part infrastructure bundle: buried data center, desiccant cooling, hybrid storage, waste-to-energy, pipe protection and earth sensors**

- Test rigor: moderate. Most runs are open, assumption-labeled balance calculations that compare with published benchmarks and report unfavorable cases. The data-center efficiency gain is obtained by typing in better upgrade values. The earth-sensor network relies on the best band of a harvester model and assumed cancellation shares.
- Evidence: 09-tests-and-sims/09-new-ideas/CEILING-UPGRADE-PASS-DEC11/sims/ceiling_upgrades_dec11.py:143-173; 09-tests-and-sims/09-new-ideas/packet-B2-runs/runs_b2.py:68-150; 09-tests-and-sims/09-new-ideas/REAL-RESULTS-VS-PACKETS-DEC10/sims/followup_opt_sims.py:203-229; 10-step4/09-new-ideas/SUPER-COMBINE-DEC10/sims/sims.py:35-38, 67; 09-tests-and-sims/09-new-ideas/packet-057-earth-detector-network/RUNS-DEC11.md:7-11; spec 02-filed/44-six-part-infrastructure-bundle-buried-data-center-desiccant-cool/spec-44.txt:523-552, 911-915, 1350-1366, 1587-1593
- Claims: No claims filed.
- Prior art (high risk): Cooling-tower water recovery (US9976810B2) and underground buildings with farms above (US20100325973A1) could be combined by an examiner. Hybrid supercapacitor and battery storage (US10333319B2), internal pipe cathodic protection (US7081187) and snap-through powered sensors (US11510148B2) are in the saved screen.
- Sufficiency (mixed): The pipe anode spacing rule, waste dispatch rule and desiccant contactor sizing are concrete. The facility, hybrid store and sensor network lean on other dockets, including repeated references to JX-PPA-039 split cells.
- Overall: moderate. Strongest element: The spacing rule for internal pipe anode pins and the waste-hub dispatch threshold.
- Counsel can consider: Split the stronger parts into their own applications. The split-cell references point to internal docket JX-PPA-039, whose short later description in 64/225,565 does not appear to restate those cells.
- Flags: References internal docket JX-PPA-039 twelve times. Prior art: 03-unfiled/provisional-packets-new/MYSTERIUM-BUNDLE-004/04-MYSTERIUM-BUNDLE-004-PRIOR-PATENT-AND-PRIOR-ART.md
- Filed spec:

### 45. 64/224,727, MYSTERIUM-BUNDLE-005, filed 12/19/2026

**Five-part bundle: stabilized vessels, mobile underwater tunnels, interlocking layers, anatomy-inspired sensors and gravity movers**

- Test rigor: moderate. One of the more careful sets. Tunnel buoyancy, pressure hull, eddy drag and wave-barrier models use published relations and state limits and failures. The vessel roll stack adds both devices' damping together, so a smaller roll is built in, and early runs are dimensionless with assumed inputs.
- Evidence: 09-tests-and-sims/09-new-ideas/GAP-SIMS-AND-BENCHMARKS-DEC11/sims/barge_tunnel_sim.py:6-13; 09-tests-and-sims/09-new-ideas/batch2-B2-work/runs_vessel_gyro.py:129-152; 09-tests-and-sims/09-new-ideas/REAL-RESULTS-VS-PACKETS-DEC10/sims/followup_opt_sims.py:22-26, 117-180; 09-tests-and-sims/09-new-ideas/packet-B2-runs/runs_b2.py:176-191; spec 02-filed/45-five-part-bundle-stabilized-vessels-mobile-underwater-tunnels-in/spec-45.txt:183-189, 333-350, 586-667, 1750
- Claims: No claims filed, yet the interlocking-layers part repeatedly refers to claim numbers from its unfiled draft.
- Prior art (high risk): Inner vessels inside outer hulls (US4713030), submerged tunnel bridges (US3849821A) and commercial immersed-tube tunnels, interlocking metasurfaces (US20240057729A1), artificial cochleas (US11924611B2) and gravity storage (US10788020B2) are all in the saved screen.
- Sufficiency (mixed): The tunnel sections and alloy processing limits are concrete. The vessel sections lack full hull lines, and the gravity mover and later stages of several parts are thinner or rely on earlier filings.
- Overall: moderate. Strongest element: The mobile dry tunnel section with its ballast and sealing design, and the staged damper and gyroscope control.
- Counsel can consider: Convert the references to draft claims into ordinary descriptive text. Split the parts and tighten claims around the specific control and joint structures.
- Flags: Text cites an internal script name at line 742 and unfiled claim numbers around lines 1056 and 1092. Prior art: 03-unfiled/provisional-packets-new/MYSTERIUM-BUNDLE-005/04-MYSTERIUM-BUNDLE-005-PRIOR-PATENT-AND-PRIOR-ART.md
- Filed spec:

### 46. 64/224,730, MYSTERIUM-HX6-002A, filed 12/19/2026

**Follow-on game console filing with extra inlets, actuators, screen electronics and bills of parts**

- Test rigor: moderate. Most numbers are carried over from HX6-001 with the same limitations. The new inlet and heat-strip figures are simple, honestly labeled derivations, and the strip is credited with only about one to two watts. Power-delivery losses written out from PN-9A keep that model's weaknesses.
- Evidence: 03-unfiled/private-concepts/flipped-hex-airflow-sim-2026-12-12/flipped_hex_sim.py:41-42; 03-unfiled/MYSTERIUM-HX6-002-console-follow-on-2026-12-17/work/content.py:8-17; 130-138; spec 02-filed/46-follow-on-game-console-filing-with-extra-inlets-actuators-screen/spec-46.txt:30-36, 2510-2514, 2648-2656, 2699-2705
- Claims: No claims filed.
- Prior art (high risk): Redundant power inlets (US 12,614,885 B2), display thermal links (US 9,201,262 B2) and tamper mesh enclosures (US 6,929,900 B2) are in the saved screen. The additions are largely standard hardware applied to the console.
- Sufficiency (concrete): Repeats the detailed HX6-001 console description and adds practical additions plus a long bill of parts and assembly sequence. Some paragraph references resolve only in the companion filing.
- Overall: moderate. Strongest element: The same console, controller and cartridge structures as HX6-001, with fuller build detail. The per-screen mode switch tied to the console's network mode is the most distinctive addition.
- Counsel can consider: Combine with HX6-001 and HX6-002B in conversion, claiming the earlier date for repeated matter and the later date only for additions. Replace companion-docket citations with application numbers.
- Flags: Prior art: 03-unfiled/MYSTERIUM-HX6-002A-console-dock-handheld-2026-12-17/private-claims-and-counsel/PRIOR-ART-SCREEN-MYSTERIUM-HX6-002A.md
- Filed spec:

### 47. 64/224,732, MYSTERIUM-HX6-002B, filed 12/19/2026

**Follow-on all-in-one display filing with layered display stack, stand, chimney screen and tamper protection**

- Test rigor: moderate. The layered-stack thermal model uses published flow correlations. The inherited chimney-screen stiffness assumptions and the reversed weight sentence remain. The comparison is mainly against an internal closed-stack version rather than a commercial display.
- Evidence: spec 02-filed/47-follow-on-all-in-one-display-filing-with-layered-display-stack-s/spec-47.txt:2530-2533, 3203-3207
- Claims: No claims filed.
- Prior art (high risk): Vapor chambers in display backplanes (US 12,189,370 B2), back-to-back display cooling (US 10,687,446 B2, US 8,373,841 B2) and tamper enclosures are in the saved screen.
- Sufficiency (mixed): Display layers, stand and assembly have dimensions and parts lists. The light-powered computing medium carried in from earlier work is more conceptual, and references to companion paragraph numbers need the other filing.
- Overall: moderate. Strongest element: The layered display stack and the central chimney between two screens, if limited to the specific structural arrangement.
- Counsel can consider: File with the rest of the HX6 family. Correct the reversed weights only as a later-dated correction. Recheck chimney stiffness before relying on it.
- Flags: Prior art: 03-unfiled/MYSTERIUM-HX6-002B-display-stack-screens-2026-12-17/private-claims-and-counsel/PRIOR-ART-SCREEN-MYSTERIUM-HX6-002B.md
- Filed spec:

### 48. 64/225,561, MYSTERIUM-BUNDLE-01, filed 12/21/2026

**Compute bundle: four selectable storage and compute modes, tamper protection, a hybrid GPU runtime and change-driven vision**

- Test rigor: severe. The hybrid runtime's work-per-watt multipliers are products of typed-in utilization and facility-power assumptions against a weak conventional baseline, and a related check requires a speedup above one. Its throughput and containment figures come from a sealed run. The four-mode section extrapolates the unverified PN-9A compute estimate to whole racks and prints capacities to fifty digits. Vision figures repeat Bundle 002.
- Evidence: 10-step4/09-new-ideas/STEP4-SUPER-COMBINE-2026-12-17/SYLDRUN-CUDA-ADDON-2026-12-17/run_syldrun_cuda_open_addon.py:182-210, 224-230, 243-249; 20; spec 02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt:247-271, 1684-1698, 1758-1760, 2466
- Claims: No claims filed.
- Prior art (high risk): Pooled KV-cache memory across hosts (US20260056904A1 in the earlier screen, US12737364B2 and PagedAttention in the final screen), tamper erasure (US6292898B1), GPU scheduling (US11720399B2) and scene-change processing (US12032972B2) are cited. The final screen lists references without explaining differences.
- Sufficiency (mixed): The shared KV-cache pool describes lock states, leases, fencing and directory fields in a buildable way. The tamper section is a recurring potted-core pattern. The hybrid runtime is largely a list of named components.
- Overall: moderate. Strongest element: The shared KV-cache pool's locking and ownership handoff, and the power-budget controller that admits units within the available power.
- Counsel can consider: Keep the KV-cache pool as its own application. Drop unsupported multipliers. Align the duplicated vision disclosure with Bundle 002 and clean up the mixed internal docket headers and repeated numeral ranges.
- Flags: Vision disclosure largely repeats 64/224,720. Prior art: 09-tests-and-sims/day-one-full-audit-2026-12-20/bundled-6-private/BUNDLE-01-MYSTERIUM-COMPUTE-TAMP/B5-MYSTERIUM-UNF-COMPUTE-TAMP-001__05-MYSTERIUM-UNF-COMPUTE-TAMP-001-PRIOR-PATENT-AND-PRIOR-ART.md
- Filed spec:

### 49. 64/225,563, MYSTERIUM-BUNDLE-02, filed 12/21/2026

**Space power relay chain versions, orbital platforms, propulsion and trapped-ion quantum hardware**

- Test rigor: moderate. The PN8H half says model figures are illustrative and embeds a few entry-title numbers, such as the near-Sun solar gain from a simple thermal balance. The UNF-001 half states almost no performance numbers. The pre-filing tests behind UNF-001 mostly pass through typed inputs, and none compares against a standard alternative at equal mass or cost.
- Evidence: 09-tests-and-sims/09-new-ideas/heliomesh-prime/sims/sims_hm.py:16-25; 03-unfiled/unfiled-sealed-nonsecret-2026-12-20/step4/run_unfiled_nonsecret_step4.py:182-217; spec 02-filed/49-space-power-relay-chain-versions-orbital-platforms-propulsion-an/spec-49.txt:54-56, 696-697, 1996-2003, 2198-2200
- Claims: No claims filed.
- Prior art (high risk): Relay solar satellites (US 4,305,555 A), redundant rocket pumps (US 4,912,925), electric pump engines (US 2024/0426262 A1), ion-trap packaging (US 12,531,227 B2), artificial gravity (US10099805B2) and hurricane reduction by ocean upwelling (US20090272817A1) are cited in the spec or saved screens.
- Sufficiency (goals): About forty pages are a repeated template around roughly one hundred quoted inventor statements, with sizes left to tests. UNF-001 supplies named components and assembly order, but most parts get a single overview paragraph and quantum features are described by name only.
- Overall: weak. Strongest element: The decoupled hybrid rocket feed with an independent fallback loop and pre-ignition valve diagnostics.
- Counsel can consider: Keep only the parts with real structure. Leave the quoted chat statements out of any nonprovisional draft. Counsel should review inventorship for material the text attributes to an optional, and any export-control issues for propulsion.
- Flags: Inventorship wording in the filed text at spec lines 198 and 701. Prior art folder: 09-tests-and-sims/day-one-full-audit-2026-12-20/bundled-6-private/BUNDLE-02-MYSTERIUM-PN8H-UNF001
- Filed spec:

### 50. 64/225,565, MYSTERIUM-BUNDLE-03, filed 12/21/2026

**HelioMesh space-based power network, generic civil power and logistics systems, and thermal and air-gap hardware**

- Test rigor: severe. The December HelioMesh test script is mostly a table of typed constants, and its tests check those same constants. Some values trace to earlier approximation models whose caveats were dropped: the 3.43x solar gain is worse per kilogram, and the energy cost depends on cost assumptions the model called a stretch. Radar range, mapping cadence and shelter endurance are typed in directly. The UNF-002 tests also rely on typed inputs, though few of those results are in the text.
- Evidence: 10-step4/09-new-ideas/heliomesh-step4-2026-12-20/step4/run_heliomesh_step4.py:178-263; 10-step4/09-new-ideas/heliomesh-step4-2026-12-20/step4/run_extended_step4.py:202-239; 09-tests-and-sims/09-new-ideas/heliomesh-prime-v2/sims/sims_hm2.py:3, 21-29, 66; 201; 03-unfiled/unfiled-sealed-nonsecret-2026-12-20/step4/run_unfiled_nonsecret_step4.py:219-252; spec 02-filed/50-heliomesh-space-based-power-network-generic-civil-power-and-logi/spec-50.txt:207-209, 270-298, 332, 350-362
- Claims: No claims filed.
- Prior art (high risk): Space solar power (US3781647A) and relay satellites (US4305555A) are in a long, well-documented HelioMesh screen. Multi-stage waste-heat storage (US 12,135,169 B2) and interlocked air gaps (US 3,826,520 A, US 11,687,478 B2) address UNF-002. The PN-5 screen is a short list for sixteen generic systems.
- Sufficiency (mixed): HelioMesh and UNF-002 name components, layouts and some operating ranges. The PN-5 groups describe publicly known parts in general terms only.
- Overall: weak. Strongest element: The mutually exclusive mechanical air-gap transfer bridge and the passive optical relay feeding a single conversion hub.
- Counsel can consider: Separate HelioMesh from the thermal and air-gap hardware. Recheck HelioMesh figures and the date of any earlier public disclosure of that idea before paying for conversion. Counsel should review inventorship and export control for the space power and radar parts.
- Flags: Quoted inventorship wording at spec line 467. Prior art folder: 09-tests-and-sims/day-one-full-audit-2026-12-20/bundled-6-private/BUNDLE-03-MYSTERIUM-HELIOMESH-PN5BD-UNF002
- Filed spec:

### 51. 64/225,569, MYSTERIUM-BUNDLE-04, filed 12/21/2026

**Follow-on drawing repairs and parts tables for seventeen earlier filings**

- Test rigor: none. No modeled performance numbers. It supplies repaired drawings, part lists and assembly steps.
- Evidence: spec 02-filed/51-follow-on-drawing-repairs-and-parts-tables-for-seventeen-earlier/spec-51.txt:10-40, 1088-1095, 1137-1149
- Claims: No claims filed.
- Prior art (high risk): Inherits the art of the underlying filings. The saved screens are short lists, such as 3D stacked die thermal management (US12266585B2), with little analysis.
- Sufficiency (goals): Part lists add names and materials. Assembly sequences are a shared template that mislabels parts, for example calling the optical bus the thermal exchange stage and the logic dies the power/routing assembly.
- Overall: weak. Strongest element: Repaired drawings for PN-6 and HX6, and the hollow-core crystal processor layout as drawn.
- Counsel can consider: Anything new here dates only from this later filing. Use it to support later applications that claim it alongside the originals, and drop the template text.
- Flags: Prior art folder: 09-tests-and-sims/day-one-full-audit-2026-12-20/bundled-6-private/BUNDLE-04-MYSTERIUM-CORR-A1-A2-A3
- Filed spec:

### 52. 64/227,083, ROW-451-COAL-REFINERY-V3, filed 12/22/2026

**Coal-plant retrofit that turns ash, sulfur and waste heat into acid, minerals and building blocks**

- Test rigor: moderate. A mass, heat and acid balance that keeps conservation, counts fan and auxiliary power, and admits CO2 capture is only a few percent. Most yields, recovery rates and prices are assumed inputs, and there is no comparison with a costed standard emissions-control and ash-processing setup. Particle capture and the acid-synthesis and carbon-conversion energy are not separately modeled.
- Evidence: 10-step4/09-new-ideas/coal-stack-refinery-step4/step4/sim_coal_stack_v2.py:8-20, 59, 86-97, 128, 142-205; 10-step4/09-new-ideas/coal-stack-refinery-step4/v3-step4/sim_coal_stack_v3.py:14-23; 10-step4/09-new-ideas/coal-stack-refinery-step4/v3-step4/run_coal_step4_v3.py:262, 292; spec 02-filed/52-coal-plant-retrofit-that-turns-ash-sulfur-and-waste-heat-into-ac/spec-52.txt:69, 214-216, 240-248, 315-317
- Claims: One independent claim (1) requires 100% of leaching acid from on-site sources, a result that follows from the assumed sulfur content and acid dose. Claim 2 also requires heat recovery to exceed auxiliary load, which the model enforces by design. Claims 2 and 4 reuse the assumed water-recycle and carbon-slip inputs. Claims 7 and 9 recite design sizes.
- Prior art (high risk): Acid leaching of rare earths from coal ash (US8968688B2, US12221672B2), flash Joule heating, activated carbon injection and electrostatic precipitators. The saved search is broad and organized by subsystem. The main answer offered is the combination.
- Sufficiency (mixed): Process order, heat priorities, acid allocation and commissioning are concrete. The sub-furnace interception and ion-repulsion collector lack dimensions, voltages and equipment detail.
- Overall: moderate. Strongest element: The ranked flue-heat allocation and the interlock that cuts alumina leaching to stay within available on-site acid.
- Counsel can consider: Restate claim 1 around the allocation interlocks and fail-open bypass rather than a self-sufficiency result. Narrow to what is described in detail.
- Flags: Prior art: 09-tests-and-sims/09-new-ideas/coal-stack-refinery-ppa-451/PRIOR-PATENT-SEARCH-451.md
- Filed spec:

### 53. 64/227,522, ROW452CATCHERV2MOONMARS, filed 12/22/2026

**Split-arch landing catcher for spacecraft on the Moon or Mars, with a depot and robot builders**

- Test rigor: moderate. Rocket-equation and load calculations are transparent, compare against landing legs, and the spec reports where regolith building fails to finish in time. The arch-heat reduction uses a chosen exponent, plume spread and joint reliability are assumed, pod mass and cargo volume are inputs, and comparison layouts get less arch and a hand factor on tile area. Tests require the chosen design to win. The builder power saving is simply half the fleet running, and repair-robot uptime is compared with a fleet that has no repairs at all.
- Evidence: 10-step4/09-new-ideas/catcher-v2-maxed-step4-2/step4/sim_catcher_v5.py:40-43, 62-64, 84, 91, 122-124, 171-179, 449-453; 10-step4/09-new-ideas/catcher-v2-maxed-step4-2/step4/test_sim_catcher_v5.py:21-35; spec 02-filed/53-split-arch-landing-catcher-for-spacecraft-on-the-moon-or-mars-wi/spec-53.txt:37, 51, 59-60, 286; 10-step4/09-new-ideas/catcher-v2-maxed-step4-2/step4/sim_catcher_v5.py:804-808, 1036-1039
- Claims: Independent claim 1 requires at least 15x lower impingement, a modeled result that barely clears the threshold in the worst case. Independent claim 12 requires zero boil-off with fixed array and cooler sizes. Dependents 2, 3 and 14 restate modeled values. Independents 9 and 16 are methods; 20 is a tiered kit.
- Prior art (high risk): SpaceX's rocket-receiving tower (US20240409243A1) and landing cradles (US20180044035A1) were searched, as were planetary landing pads. Moving a catch cradle onto a planet's surface is open to an obviousness challenge. The depot and construction parts sit in crowded fields.
- Sufficiency (concrete): Gives geometry, heights, masses, anchoring, manifests and operating sequences. How the pods drop and descend, and how the catch lip absorbs impact, are thinner.
- Overall: moderate. Strongest element: Two or three separately anchored, outward-leaning arch segments that form a catch rim with open corridors between them.
- Counsel can consider: Remove the 15x result and other modeled figures from the claims. Drop competitor brand names from the later application. Separate the depot and construction parts.
- Filed spec:

### 54. 64/228,045, ROW-453-STEEL-FURNACE-V2, filed 12/23/2026

**Steel scrap furnace without graphite electrodes that first melts off aluminum and copper**

- Test rigor: moderate. Uses an electric arc furnace baseline and counts fuel alongside electricity in internal totals. The filed headline compares electricity alone with the arc furnace although much heating moves to fuel. Copper recovery, pressure drop, layout differences and peak shaving are typed assumptions, and layout shapes and pour timing rest on chosen values.
- Evidence: 09-tests-and-sims/09-new-ideas/tiered-graphite-free-steel-furnace-453/step4/sim_453_v2.py:36, 53, 76-78, 102-114, 142-146, 196-205, 295-304, 327; spec 02-filed/54-steel-scrap-furnace-without-graphite-electrodes-that-first-melts/spec-54.txt:223, 230-236, 334, 475-478; 09-tests-and-sims/09-new-ideas/tiered-graphite-free-steel-furnace-453/provisional-packet/STEP4-DELTA-SIM-AND-PRIOR-CHECK-453-PACKET.md:11
- Claims: Independents 1, 26 and 29 are structural or method claims and do not recite modeled performance.
- Prior art (high risk): Sweating copper from steel scrap (US 3,776,718 A), staged continuous induction steelmaking (US5272720A) and tiltable metallurgical vessels (GB1400060A) were found by a thorough saved search, which itself says each building block is known.
- Sufficiency (concrete): Layouts, temperatures, crucible support, tilt-and-pour and alternatives are described with parts and sequences.
- Overall: moderate. Strongest element: The inner crucible tilting on cooled bearings inside a fixed sealed shell, and the laterally offset liquation zones.
- Counsel can consider: Claim the crucible and tilt mechanism on its own merits. Vacuum induction furnaces with tilting crucibles should be checked as closer art for claim 26.
- Filed spec:

### 55. 64/229,159, MYSTERIUM-BUNDLE-05-452M, filed 12/23/2026

**Defense-adjacent protective, signature-management and robotic platforms, plus a military variant of the landing catcher**

- Test rigor: severe. The protective and vehicle performance figures are typed directly into the script and reported as modeled results. One thermal figure is a radiation formula applied to assumed temperatures. The catcher variant reuses the filing 53 model. The remaining parts state goals without modeled results.
- Evidence: 03-unfiled/unfiled-sealed-nonsecret-2026-12-20/step4/run_unfiled_nonsecret_step4.py:259-281; 10-step4/09-new-ideas/catcher-v2-maxed-step4-2/step4/sim_catcher_v5.py:804-808; spec 02-filed/55-defense-adjacent-protective-signature-management-and-robotic-pla/spec-55.txt:97-100, 133-136, 164-166, 206-208, 1086, 1165-1177
- Claims: No claims filed.
- Prior art (high risk): Established protective armor, vehicle stabilization, adaptive camouflage and legged robotics. Saved screens exist for each part; the first is lengthy and the others are short.
- Sufficiency (goals): Mostly named functional blocks and assembly lists. One part is explicitly conceptual, and several sections deliberately withhold supporting subsystem detail.
- Overall: weak. Strongest element: Described only generically here: the defensive logistics and servicing arrangements. Counsel should judge which, if any, has enough structure.
- Counsel can consider: Counsel review before any further step, including secrecy-order and export-control review.
- Flags: Sensitive defense-adjacent subject matter. For counsel only.
- Filed spec:

### 56. 64/229,174, MYSTERIUM-BUNDLE-06, filed 12/23/2026

**Peaceful energy containment and passive safety concept (sensitive subject, described generically)**

- Test rigor: severe. Output figures come from assumed temperatures and an assumed fraction of the Carnot limit, and the safety margin is a typed input. No plant design is modeled.
- Evidence: 03-unfiled/unfiled-sealed-nonsecret-2026-12-20/step4/run_unfiled_nonsecret_step4.py:283-288; spec 02-filed/56-peaceful-energy-containment-and-passive-safety-concept-sensitive/spec-56.txt:239-243
- Claims: No claims filed.
- Prior art (high risk): Long-established underground siting and passive cooling practice in this field. A short and an expanded private screen exist.
- Sufficiency (goals): Lists functional components and a generic build order with almost no engineering values. Some options are labeled conceptual.
- Overall: weak. Strongest element: None identified that is described concretely enough to single out.
- Counsel can consider: Counsel review before any further step, including secrecy-order and regulatory review.
- Flags: Sensitive energy subject matter. For counsel only.
- Filed spec:

### 57. 64/234,306, MYSTERIUM-BUNDLE-07, filed 12/25/2026

**Mineral refinery, hybrid battery, quick-release wheel, basalt rebar and modular transformer collection**

- Test rigor: severe. Many headline figures are products of chosen inputs: panel weight saving compares assumed thicknesses without equal crash performance, and transformer savings, drag and surge recapture are typed fractions. The pretension model checks only bar strain, leaves remaining stretch, and ignores creep, while the spec says stretch is canceled completely. Credit for disclosing the failing latch cases and labeling the economics as sensitivity models.
- Evidence: 10-step4/09-new-ideas/step4-full-power-christmas-2026-12-25/step4/sim_full_power_xmas.py:673-683, 729-731, 765-789, 804-816, 883-885, 912-914, 1003-1008; spec 02-filed/57-mineral-refinery-hybrid-battery-quick-release-wheel-basalt-rebar/spec-57.txt:182-189, 236-238, 310-313, 321, 335-341
- Claims: Independent 17 claims a modeled modulus range and independent 19 claims modeled pre-strain meant to cancel deflection. Independents 11 and 27 use design targets (torque rating, 2 to 5 days). Claims 24 and 30 recite conservation bounds. Independent 28 bundles the rest together. Dependent 10 describes tiers missing parts required by claim 7.
- Prior art (high risk): Basalt rebar (US20230257995A1) and modular transformers (US20150183330A1) were searched. Each pillar got only about five patents. Established steel-core fiber rebar and prestressed fiber-reinforced tendons were not found in the screen, and those bear on claims 17 and 19.
- Sufficiency (mixed): Temperatures, dimensions and process steps appear in places, but much is a fast survey of many products.
- Overall: weak. Strongest element: The fuel-cell waste heat warming the aluminum-sulfur battery bay, and the spare-transformer rotation method.
- Counsel can consider: Split the five pillars. Remove the stretch-cancellation wording from any later claims and check the ignored prior art.
- Flags: Prior art: 03-unfiled/christmas-5pillar-bundle-07-2026-12-25/01-PRIOR-PATENTS.md:73-109
- Filed spec:

### 58. 64/235,175, MYSTERIUM-BUNDLE-08, filed 12/26/2026

**Horizontal vacuum and electrically heated mesh oil refinery with byproduct recovery**

- Test rigor: severe. Many performance outputs are typed table values, including filter durability, salt and water recovery, uptime and emissions capture. Hand-tuned formulas set the slope benefits. The coking comparison assumes a fixed minimum rate below a cutoff, and vacuum-pump loads are scaled constants. The high-voltage limit uses a fixed breakdown strength that does not reflect vacuum operation.
- Evidence: 10-step4/09-new-ideas/step4-oil-vacuum-refinery-2026-12-26/step4/sim_oil_vacuum_refinery.py:73-78, 135-144, 160-162, 211-213, 226-245, 338-343, 405-407, 443-468; 10-step4/09-new-ideas/step4-electric-mesh-cascade-refinery-2026-12-26/step4/sim_electric_mesh.py:121-123, 156-158; spec 02-filed/58-horizontal-vacuum-and-electrically-heated-mesh-oil-refinery-with/spec-58.txt:149, 280-283, 313, 326, 343, 631-659
- Claims: Independents 13 and 19 depend on typed performance values. Independents 8 and 15 recite design settings and allocations. Dependents 5, 11 and 14 reuse typed inputs. Independents 1, 12, 17 and 18 are mainly structural.
- Prior art (high risk): Horizontal flash distillation (US2875139A), staged vacuum distillation (US2698282A), electrostatic desalting (US7008536B2) and electric cracking furnaces (US20230407186A1). The saved search is reasonably broad by subsystem and relies on the specific combination.
- Sufficiency (mixed): Named components, pressures, temperatures and flows are present. Chamber transfer between pressure stages and filter fabrication are thinly described.
- Overall: weak. Strongest element: The horizontal compartment manifold with tilted floors and corner sumps in claim 1.
- Counsel can consider: Drop typed performance limits from claims and rewrite claim 19 as a process sequence. An engineer should check high voltage under vacuum before anyone relies on it.
- Filed spec:

### 59. 64/235,176, MYSTERIUM-BUNDLE-09, filed 12/26/2026

**Fiber-reinforced ceramic panels and layered radiation shielding**

- Test rigor: severe. The radiation model uses tabulated attenuation data, but it compares against plain lead or aluminum rather than an established layered shield, uses chosen field weights and hand factors, and penalizes the benchmarks. Panel hardness, toughness, wear and corrosion life, ion-peening density, energy savings and launch-mass savings are typed properties of an unbuilt material.
- Evidence: 07-materials-and-making-methods/09-new-ideas/step4-layered-radiation-shielding-2026-12-26/step4/sim_radiation_shielding.py:53, 76, 103-104, 115, 144-146, 209-219, 227-228, 262-272; 07-materials-and-making-methods/09-new-ideas/step4-basalt-silica-ceramic-panel-2026-12-26/step4/sim_basalt_silica_panel.py:105-111, 120-126, 217, 252-253, 266-267; spec 02-filed/59-fiber-reinforced-ceramic-panels-and-layered-radiation-shielding/spec-59.txt:353-354, 608, 662-666, 712
- Claims: Independents 1 and 8 both require the typed 98.5 to 99.4% density. Dependents 3, 6, 7, 9 to 13, 15 and 20 recite modeled or typed results. Independents 17 and 19 are assemblies and 22 combines earlier panels.
- Prior art (high risk): Graded-Z shielding (US11724834B2, US10039217B2) and ion-beam densification of ceramics were searched. Fiber-reinforced ceramic composites with rare-earth sintering aids are long established.
- Sufficiency (mixed): Compositions and layer orders are named. The filed shield puts the neutron absorbers in the front layer, whereas the model behind the claimed attenuation put them in the middle layer.
- Overall: weak. Strongest element: The modular interlocking panel construction and the sealed encapsulation of an oxidation-sensitive phase.
- Counsel can consider: Remove the typed values from claims and reconcile the layer order with whatever support the spec has. Have counsel check export controls on the shielding material. Do not rely on the material properties without lab samples.
- Filed spec:

### 60. 64/235,581, MYSTERIUM-BUNDLE-10, filed 12/27/2026

**Compute engines with residual-carry arithmetic, 3D interconnects, security hardware, a ceramic panel and a levitating console**

- Test rigor: severe. The residual accumulator keeps leftovers in unlimited double precision and beats a coarse fixed-step comparator; no 32-bit accumulator is tested and storage cost is ignored. Energy and switching gains follow from chosen constants and unfair baselines, throughput figures are literals, one drift test compares an expression with itself, security figures replay assumed probabilities, and unit tests require wins. Some physical estimates for the panel and console are more ordinary engineering.
- Evidence: 03-unfiled/bundle-10-tensor-ceramic-overflow-2026-12-27/step4/sim_bundle10.py:53-76, 133-136, 276; 03-unfiled/bundle-10-tensor-ceramic-overflow-2026-12-27/step4/test_sim_bundle10.py:12-15, 39; 03-unfiled/bundle-10-tensor-ceramic-overflow-2026-12-27/part4_sim/sim_part4.py:63-64, 138, 207-209; 03-unfiled/bundle-10-tensor-ceramic-overflow-2026-12-27/part4_sim/test_part4.py:11-21; 03-unfiled/bundle-10-tensor-ceramic-overflow-2026-12-27/part6_sim/sim_part6_security_gem.py:22-27; 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/ncc_ssc_reference_sim_.py:393, 488-490; 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/sim_4modality_telemetry_.py:172-174; spec 02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt:444, 1568, 1574
- Claims: None of the 41 independent claims recites a modeled percentage. Claims 9, 14 and 21 recite modeled results, and 135 reuses the typed ceramic density from Bundle 09. Claim 52 opens with 'zero-skew' and 115 and 122 are other arithmetic claims to recheck.
- Prior art (high risk): Block-scaled microscaling formats (OCP MX, US20250285207A1), residual carry and error feedback, Kahan compensated summation and Kulisch-style exact accumulators. The long saved search found microscaling, error feedback and US20200005125A1, but not Kahan or Kulisch accumulators or the standard 32-bit GPU accumulator. Power gating is also known (US11502934B2).
- Sufficiency (mixed): Arithmetic steps, lane layouts and some widths are described. Many later security and interconnect parts are named functions, and the residual bucket's finite width is not worked out.
- Overall: weak. Strongest element: The congestion-triggered, power-gated overflow lanes and the ceramic sandwich panel, if narrowed to specific structure.
- Counsel can consider: Keep only parts with measurable benefit after a fair hardware comparison. Remove modeled numbers and tier kits from claims. Check whether the arithmetic claims cite a structure rather than a goal.
- Flags: Weak figures from this filing were used publicly on the tester page.
- Filed spec:

### 61. 64/235,584, MYSTERIUM-BUNDLE-11, filed 12/27/2026

**Rocket with a hull-integrated nozzle and reentry skirt, modular spacecraft pods, and materials applications**

- Test rigor: moderate. The main rocket, joint and landing results come from standard flow and structural solvers checked against theory, and the spec reports failures such as lost thrust efficiency and local yielding. Limits remain: the lug comparison also changes corner radius, the base-drag case is an inviscid wake estimate, the service-arch saving compares a lightly loaded frame with an assumed fixed primary mass, and the materials parts inherit Bundle 09's assumed properties.
- Evidence: 09-tests-and-sims/bundle-11-high-fidelity-sims-2026-12-27/HIGH-FIDELITY-SIM-REPORT.md:14-18, 28-30; 09-tests-and-sims/bundle-11-high-fidelity-sims-2026-12-27/run_fea_suite.py:775; 09-tests-and-sims/bundle-11-high-fidelity-sims-2026-12-27/run_6dof_montecarlo.py:279; 09-tests-and-sims/bundle-11-high-fidelity-sims-2026-12-27/cfd_axi_hllc.cpp:848-850; 03-unfiled/bundle-11-rocket-nozzle-skirt-2026-12-27/BENCHMARK-BUNDLE11-ROCKET.md:12-30; 03-unfiled/bundle-11-rocket-nozzle-skirt-2026-12-27/bundle11_b09mats_sim.py:32-33, 45-61; spec 02-filed/61-rocket-with-a-hull-integrated-nozzle-and-reentry-skirt-modular-s/spec-61.txt:236-257, 600-610, 909-911
- Claims: Claims are interleaved with text across sections 1 to 142, with 19 independents. None of the independents recites a modeled percentage. Dependents 67 and 87 use modeled arch savings and the buckling factor, which sits just above 3.0 in the solver, and 98 reuses the typed density from Bundle 09.
- Prior art (high risk): Dual-bell nozzles (US8220249B2), clustered plug nozzles (US3314609A), deployable decelerators (US12570412B2) and modular spacecraft (US7219859B2). The saved searches identified these and NASA and DLR work. Parts V to IX reuse Bundle 09 materials across unrelated industries.
- Sufficiency (concrete): Gives dimensions, contours, materials, loads and operating sequences for the rocket and pods, plus bills of materials. The later materials applications are broader.
- Overall: relatively stronger. Strongest element: The interlock ring with bulb-shaped lugs and local wall thickening around the slots, and the stowed skirt that clears the aft hull.
- Counsel can consider: Pursue the rocket and pod interlock separately from the borrowed-materials parts. Replace the results in claims 67, 87 and 98 with structure. Counsel should check export controls on launch-vehicle hardware.
- Filed spec:
