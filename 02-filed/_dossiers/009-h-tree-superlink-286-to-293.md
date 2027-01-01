# 009 H-tree superlink (#286 to #293)

## Versions retained

- Superunits joined by an H-tree superlink that shares spare capacity.
- The whole chain from the power source through cables, towers and racks as one superlink, with sections that can opt out.
- Energy accounting with the three H quantities, an energy-degradation cleaner, crystal test cores, sensing and relay, and two-way transducers (to).
- The cleaner reused inside chips to hold down heat and warping (to).
- Dec 27: H-tree inside the 3D cone with a W overlay.

## Latest complete design

Purpose: link all the units of a computing system into one balanced network that shares spare power, cooling and capacity and keeps working when parts fail.

Components and connections:
- Power source feeds a root. Equal-length H-shaped branches split down to every end point, carrying energy, coolant, light and data. Branches may use the tree-root, vein, helix and coated-channel paths.
- Linked units: chambered cables and super cable, memory towers, rack wraps, pull-out board racks and superunits.
- Control layer reads each unit's spare capacity and lends it to units under heavier load.
- Opt-out switches or valves isolate a branch; physically separate alternate branches provide backup.
- Energy ledger in each unit: baseline energy, effective energy and molar heat content, compared with measured energy.
- Energy-degradation cleaner (follower stage) along each loss path, capturing heat, vibration, stray light, stray radio and leftover charge and routing it to stores, recapture, cooling or sensing.
- Test cores, physical, virtual, hybrid or quantum, holding crystal elements; gravity sensors on linked units.
- Surroundings mesh with consent-gated help to outside systems; deep-space relay nodes; through-pass and radar-like mapping and health checks.
- Two-way transducers that harvest, drive, damp or amplify hum and vibration.
- Later: cleaner placed in front of or behind chip parts against heat and warping; nesting inside cables and superunits; superlink between crystal hyperlink units.

Tiers: C, M and P build depths (T/19).

Works with: Super cable and Superunit, Color-coded optical processor core, Control layer, Flood, empty and seal enclosures, Crystal unit, Crystal hyperlink, 3D conical X-hub, Roots, veins and Flashpoints.

## What is in the filed text

- Filing of 11/24/2026 (64/206,175), T/18.txt:75-100: Summary.
- Filing of 11/24/2026 (64/206,175), T/18.txt:132-164: Equal-length branching superlink, sharing, opt-out and alternate branches.
- Filing of 11/24/2026 (64/206,175), T/18.txt:165-192: Three energy quantities and ledger.
- Filing of 11/24/2026 (64/206,175), T/18.txt:193-211: Energy-degradation follower.
- Filing of 11/24/2026 (64/206,175), T/18.txt:212-243: Crystal test cores, gravity sensing and combination with earlier apparatus.
- Filing of 11/24/2026 (64/206,175), T/18.txt:244-330: Surroundings mesh, deep-space relay, mapping and two-way transducers.
- Filing of 11/24/2026 (64/206,175), T/18.txt:347-533: Claims 1 to 40.
- Filing of 11/30/2026 (64/209,170), T/19.txt:2698-3038: Parts table, assembly order and tier labels.
- Filing of 12/19/2026 (64/224,714), T/38.txt:4382-4841: Part K parts table and assembly sequence.
- Filing of 12/19/2026 (64/224,714), T/38.txt:4938-4941: Three-stage build chain for Part K.
- Filing of 12/01/2026 (64/209,401), T/28.txt:1375-1383: Catalog entry for the cleaner against warping.
- Filing of 12/01/2026 (64/209,404), T/29.txt:1161-1170: Catalog entry for nesting inside cables, superunits and superlink.
- Filing of 12/01/2026 (64/209,409), T/31.txt:840-848: Catalog entry for spreading heat with prism and eye tech.
- Filing of 12/19/2026 (64/224,723), T/43.txt:608-608: Crystal hyperlink units linked by the superlink.
- Filing of 12/27/2026 (64/235,581), T/60.txt:729-745: W-overlay delay matcher and mini-H cells in the 3D conical X-hub.


## Missing or altered

- Section 6.1 was drafted from the optional relayed description because the exact words for to were not available to that run. The filed text does match those messages in substance. 
- Bending gravity and time travel are the exploration ideas. retained them sealed out of the filing because no known physics supports them, and gravity appears only as sensing (T/18.txt:212-231).
- The H-tree inside the cone with a W overlay is filed as a W-overlay serpentine delay matcher on the cone and mini-H local hub cells in place of a full H-tree (T/60.txt:729-745). This is the idea, changed in draft notes.
- The Part K build chain (T/38.txt:4938-4941) describes only network links, leaving out power and coolant sharing. 
- T/19.txt:2698-3038 keeps optional design choice notes and lists unmatched numerals. 
- A note recorded that rack-scale systems such as NVIDIA NVL72 were not raised as prior art while this was developed. This was an optional oversight in the prior-art review.
- The Dec 20 corrective follow-on for the parts-list filing (T/51.txt:939-1009) says it resolves 34 unmatched numerals but instead lists a generic set of parts such as a spine, actuator and motion control hub. 

## Assumed values (not measured)

- Given value: Three H quantities.
- Assumed value: No performance numbers were filed. The C, M and P build depths in T/19 are the optional.

## Parts, assembly and drawings

Parts and assembly: T/19.txt:2698-3038 and T/38.txt:4382-4841.

## Scope note

Read all 243 rows tagged to this entry in the source map, searched all rows for H-tree, superlink and cleaner, and checked ALL-tagged design changes. Quoted 31 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 3776). The infiltration part of and the signal interception in are left out. Shared general instructions from Nov 18 and 19 are not repeated.

## Test inputs

- Intended purpose: Balance and share power, cooling and data across linked units with fault tolerance.
- Metric that matters: Peak power capacity needed, distribution loss, timing and flow uniformity, availability after a failure, and wiring cost.
- Strongest real-world alternative: A rack-scale system such as NVIDIA GB200 NVL72 with a shared power shelf, busbar, coolant manifold and NVLink fabric.
- Versions to test separately: Superlink sharing; energy ledger; follower recapture; full combined system.
- Combinations from the full day-one set: A request covered to combine everything with Syldrun and to use all the stuff since day one. Partner inventions named in the design: Super cable and Superunit, Color-coded optical processor core, Control layer, Flood, empty and seal enclosures, Crystal unit, Crystal hyperlink, 3D conical X-hub, Roots, veins and Flashpoints. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/ref-item14-run/sims/ref-item14_sims.py; 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/sim_cone_htree_w.py; 09-tests-and-sims/fair-retest-2026-12-29/batch1-reviewed/11-superlink/superlink2.py; 09-tests-and-sims/fair-retest-2026-12-29/batch1-reviewed/11-superlink/capacity.py
