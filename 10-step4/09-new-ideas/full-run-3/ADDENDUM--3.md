# ADDENDUM — ALL SIMS NEEDED and ALL FIXES added BEFORE any run
 (America/Los_Angeles). project (line 11724): ; (11726): "Always add that stuff before running"; (11728): "Yes fixes *". Also "." and "."

**THE FULL RUN / MAX LOOPS HAVE NOT STARTED.** No sent PDF was rewritten. Example inputs marked NOT the are public examples, not the specs. On-paper math is not tank, sea or class proof. E_out <= E_in. Nothing into #386/#385. Private rows named only. (rocket picture) is not part of this pass; BT-2 stays out.

## 1. Sims added and executed (16 + 1 keel + 138 row sims = 155; registry 3999 sims, executed_true 3957, was 3802/3844)
Honest labels: **closed on-paper** = the math closes for the stated example inputs (still not proof); **first-order pointer** = a public pointer, the real answer needs the sizes or a measurement; **generic pointer** = public family kernels only, NOT an item sim.

| sim | label | worst / mid / best | verdict (short) |
|---|---|---|---|
| sim_q394_hull_collapse_ | closed_first_order | 0.596 / 0.289 / 0.409 | PARTIAL: public thin-shell buckling + yield; stiffened/spherical/composite shells need FEA and the materials (needs_sim); pressure at depth |
| sim_q394_afloat_reserve_damage_ | closed_first_order | 0 / 2 / 9 | PARTIAL: afloat only, equal-volume compartments, no trim/heel/free-surface effect; provided no reserve (needs_sim as the spec); submerged res |
| sim_q394_powering_ | closed_first_order | 0.491 / 34.4 / 1780.0 | PARTIAL: friction only (no wave-making, appendage, air); shaft/fuel energy = this / (propulsive x engine efficiency) with efficiency <= 1 so |
| sim_q392_shell_active_centering_power_ | first_order_pointer | 17000.0 / 153000.0 / 612000.0 | PARTIAL / needs_sim: Earnshaw: static magnets alone cannot hold a body stably (sum of stiffnesses <= 0), so no-contact needs active feedback |
| sim_q394_hard_sink_own_ | closed_first_order | 51.7 / 5.17 / 0.283 | PARTIAL: goal "quite difficult to sink on its own, perhaps": time to use a reserve R of displaced mass M is R*M/inflow; subdivision c |
| sim_q394_hard_sink_submerged_ | closed_first_order | 6120.0 / 612.0 / 61.2 | PARTIAL: submerged reserve is ~0, so survival depends on blow capacity vs inflow and on subdivision; no dive/blow system is invented; needs_ |
| sim_q394_hard_sink_shell_ | first_order_pointer | 1.69 / 1.32 / 1.1 | PARTIAL: a shell is an extra barrier only if it is watertight-separate; a hole in the shell with a flooded gap adds mass but not necessarily |
| sim_q392_walnut_gm_ngon_ | closed_first_order | 0.943 / 0.944 / 0.994 | PARTIAL: hydrostatic KB+BM only; GM = KM - KG needs the KG (gyro, ballast, shell) = needs_sim; both V and upside-down V kept; n=2 has no inv |
| sim_q394_crane_place_heel_ | first_order_pointer | 5.71 / 0.716 / 0 | PARTIAL: static only, no dynamic swing; place of slide-open vs normal crane is NOT locked; an opening in a hull side/deck is a watertight-in |
| sim_q394_hex_hexcomb_all_types_ | closed_first_order | 4.56 / 4.0 / 3.72 | PARTIAL: shape does NOT change flooded volume share (still perm/N: 0.237 / 0.113 / 0.0531); it changes wall material and structure; structur |
| sim_q394_layers_382_geometry_ | first_order_pointer | 4.56 / 4.0 / 3.72 | PARTIAL / needs_sim: #382 meteorite-style microstructure strength, toughness, cooling rate are NOT computed (bench/materials needed; honesty |
| sim_q394_layer_flush_time_ | closed_first_order | 1064.0 / 168.0 / 23.8 | PARTIAL: gravity flush only; pumped flush adds energy (a cost); layer layout and pump are not invented; needs the size |
| sim_q394_layer_reuse_energy_closed_ | closed_first_order | 0.00503 / 0.0251 / 0.54 | PASS as closed first-order math: flood water is a one-way pressure/height source only; it is NOT free energy; sea salt gradient adds nothing |
| sim_q394_layer_filter_drink_closed_ | closed_first_order | 0.797 / 1.11 / real RO 2-4 (public range) | PASS as closed first-order thermodynamics; the filter is NOT invented; public RO/desal stay PUBLIC; per person ~3 L/day = 0.003 m3 -> a |
| sim_q394_type_scale_free_ | first_order_pointer | 3.52 / 2.16 / 2.03 | PARTIAL: scale-free first-order only. Type-specific closed numbers (tonnage, TEU, draft, power) need the sizes = needs_sim; equipment per ty |
| sim_q392_rerun_earlier_shell_models_ | closed_first_order | 8 / 8 / 8 | PASS |
| sim_q392_keels_ridges_all_modes_ | first_order_pointer | 0 / 0.0007311 / 0.003655 | PARTIAL: public lifting-line pointer; the keel shape, count, depth, placement are NOT invented (sketch 5 = the keel attempt); more k |

Truly closed with no open caveat: flood-water reuse energy (turbine max vs pump-back min, E_out <= E_in), filter-to-drink thermodynamic minimum (public RO stays PUBLIC; the filter not invented), and the earlier shell models re-evaluated (8 of 8 reproduce their stored results; no result file rewritten). All others carry PARTIAL / needs_sim caveats listed in section 3.

Keels ("",  "Including full length ridges"): modes NONE / little / many / full-length ridge on ships and boats, all sizes, surface and underwater, #392/#394. The keel shape, count, depth and placement are NOT invented (""; sim_q392_keel_ already existed). Example sweep (NOT the sizes): lift gain per hull wetted area at 5 deg leeway 0 / 0.00073 / 0.0037 for none / 1 / 5 keels; full-length ridge 0.00004 (low aspect, lift small) at similar added wetted share to one keel. Run decides; not locked.

## 2. The 144 Q20 rows that had no sim
- 138 now have a **generic pointer** sim (family kernels chosen from the row's own name; inputs are public examples). This does NOT close those rows; each still needs an item-specific sim.
- 6 stay needs_sim: #44, #88, #120, #124 (standing rules / tiers, not physics; audit-checked) and #61, #64 (no public formula family matched; needs the input).
- The 119 rows that were generic stay generic: an item-specific sim would need inputs on record not given; I did not invent them.
- 19 private rows stay named only: #30, #43, #294, #296-299, #303, #304, #306-315.

## 3. Still needs_sim and why
- Hull strength: unstiffened-cylinder math only; no material or thickness on record; stiffened, spherical, composite need FEA. Pressure shell mass is a large share of displacement (about 29-60% for the three public materials at the 200 m top plus an example 15 m hull) and is size-independent in this model, so cargo fraction is limited; not proof.
- Shell active centering: Earnshaw says static magnets alone are unstable, so active feedback is needed; power density per m3 of copper coil computed (17 / 153 / 612 kW per m3 at 1/3/6 A per mm2, NOT the); the closed loop (mass, gap, sensors, controller) and the wattage are needs_sim.
- Hard-to-sink ("perhaps"): hole inflow and blow-air rates computed for example holes; NOT proven; needs the size, a damage case, trim and heel; submerged reserve is about zero.
- Afloat reserve as the spec: provided none; matrix only.
- Closed powering: friction-only scale-free sweep; wave-making and the size/speed needs_sim.
- Walnut 2-9: KM/R hydrostatics only; KG (the gyro, ballast) and Cd (CFD/tank) needs_sim; V and upside-down V both kept; n=2 no invented geometry.
- Crane place (slide-open vs normal): heel pointer; watertight opening of the hull needs_sim; place not locked.
- #382 interlocking layers: geometry pointer only; microstructure strength not computed.
- Type-specific closed numbers for the listed civilian uses: scale-free pressure only; needs the sizes.
- C M P more-robust (sealed): intentionally not simmed in open files.
- Registry still not executed (42): the 14 private sims, long benches (reused), and backfills, as in the loop report.

## 4. Fixes
1. Q20 V3 (new): Q20-TABLE--V3.md/.pdf. Split of displayed best: **112 own dedicated / 257 generic pointer (119 + 138 new) / 6 needs_sim / 19 private named only = 394.** The old sent Q20 PDF is unchanged. An unsent V2 draft is kept as Earlier but its counts are not to be used. No row uses another item's sim; recording-only live-add entries are not used as best.
2. Live adds - are back-filled below the V3 table as notes, not locked, including keels/ridges.
3. STATUS.md: honest update appended (older section untouched; sent loop PDF not changed).
4. Eighteen earlier live-add sims are now labelled recording_only (not physics) in the registry; 21 labelled first-order pointers.
5. Earlier shell models re-evaluated, not edited.
Earlier registry/status/master backups are in backups/ with the stamp in scratch/stamp_.txt.
