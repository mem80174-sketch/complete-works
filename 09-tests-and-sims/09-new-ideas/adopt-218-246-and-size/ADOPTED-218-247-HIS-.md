# #218–#247 — now the (content only; not filed)

As of | America/Los_Angeles. 100% the project.

Source tags: "."; "All options"; "Things with options always keep all choices"; tail/227/233; mantis shrimp; "the combine will figure what's best... ". Each item was first written as a optional design choice (– runs) and became the when the owner took it.

Keep-all rule : every option below stays selectable. "Default" is the combine's recommendation , not a drop.

## Creature forms #218–#235 (PPA-19 family / new PPA-21 draft)

- **#218 (the):** Octopus form: 8 soft continuum arms with suction cups that wrap and hold odd shapes (pipes, wrecks, debris); ~0.4/1.2/3.4 kN suction hold at standard class.
- **#219 (the):** Inchworm form: two-anchor climber for poles, towers, pipes and hulls without a winch; ~3/7.5/21 m/min.
- **#220 (the):** Centipede/millipede form: many-segment body that follows bends in pipes, culverts and tunnels (water tunnels #321); ~2/7/23 km/day.
- **#221 (the):** Mantis form: fast fold-out front arms for picking and sorting (garbage loop, harvest); ~20/40/75 picks/min.
- **#222 (the):** Beetle form (rhinoceros/dung beetle): horn-lever lift and push-roll of heavy loads; ~5/10/18x own mass on rollers/wheels.
- **#223 (the):** Gecko form: whole-body dry-adhesive climber for glass, panels and hulls; safety factor 0.5/2.3/10 for a 20 kg unit (worst FAILS on rough or dirty surfaces). Default: hybrid gecko + suction + microspines (fix #250); gecko-only kept as an option.
- **#224 (the):** Mole form: digging forelimbs for small trenches (utility, irrigation); ~7/24/96 m/h of 0.1 m2 trench at mini class.
- **#225 (the):** Hermit-crab whole-shell swap: the unit swaps its whole protective shell per job (armored, insulated, flotation, solar); ~20/10/5 min.
- **#226 (the):** Tail-counterweight mode (new mechanism): scorpion/lobster tail swings back during heavy claw lifts; +0.17/0.30/0.46x own weight rated load. Kept . Pairs with the tail tool library and the mantis strike (#247) as reaction mass.
- **#227 (the):** Dual-jaw claws (like a real lobster): one crusher claw and one cutter claw, so mixed jobs skip a swap; ~0.5/1.2/2.8 swaps saved per shift. All three kept : crusher only, cutter only, dual. Default dual for mixed jobs.
- **#228 (the):** Pressure-compensated oil-filled limbs (new for the forms; PUBLIC subsea practice) for deep lobster/crab units; avoids air housings needing wall/radius ~0.24/0.08/0.01 at 3000/1000/100 m.
- **#229 (the):** Ant living bridge: micro units lock together into bridges and ramps; ~20/15/12 units of 0.1 m to span a 1 m gap.
- **#230 (the):** Mantis-shrimp spring-latch impact tool: stored-spring strike for breaking rock/concrete (civilian demolition only); ~300/1200/3000 J per strike at mini class. Kept; now also the strike engine of #247 (the mantis-shrimp form).
- **#231 (the):** Pill-bug roll-up: the unit rolls into a ball for compact transport and protection; stowed volume ~0.3/0.2/0.15 of walking volume.
- **#232 (the):** Jellyfish/manta swim form: low-power open-water survey and drift; ~50/100/200 h per kWh.
- **#233 (the):** Claw-as-coupler (new mechanism): the claw itself grabs a tool and locks it as the quick coupler; frees ~3/5/8% of arm payload. Both modes kept (/): claw-as-coupler and pneumatic vice-grip toggle (fails safe if air is lost). Default: vice-grip for heavy tools.
- **#234 (the):** Carousel tool caddy on the shell (mechanism detail for the "stock the old and swap new"): indexed slots, ~4/8/12 per unit, adds ~5-10% mass. Kept.
- **#235 (the):** [card@12098] when a unit's own arm is down (covers ~2/1/0.5% of swaps). Kept.

## Tail tool library (the)

"." Tools (all quick-swap, all kept): wrecking ball, water cannon, paint sprayer, pressure washer, sand/soda blaster, spray nozzle (seed, foam, sealant), vacuum/suction head, magnet, hook/winch, light/camera mast, sensor pod, mantis strike club (#247), stinger drill/probe, counterweight (#226), solar/antenna mast, brush/scrubber, cutter/saw, gripper, extinguisher nozzle, anything else ("whatever. Lots of options").
Sim (standard 1.5 t class): PASS with limits: wrecking ball ~[338.0, 1500.0, 4410.0] J/swing (a 1 t crane ball at 5 m/s is ~12.5 kJ, so tail balls suit light demolition; giant units scale up); water cannon ~[89.0, 324.0, 1118.0] L/min, reach ~[20.4, 40.8, 81.5] m (drag/breakup derated to 20% of vacuum range); paint ~[0.5, 1.0, 2.0] m2/min. Tool library has 20 tail tools, all quick-swap and all kept as options .

## #247 Mantis-shrimp form (the,  "")

A spring-latch strike arm (club) that stores energy slowly and releases it in about a millisecond, plus the cavitation bubble that hits a second time in water. Uses: breaking and demolition, cleaning (hull, pipe, tank), and stunning only for civilian permitted jobs (e.g. invasive-species control). Weapon or military uses: sealed line S-CR, named only. Tiers: C = spring-latch strike only (impact); M = spring + cavitation second hit in water + quick-swap clubs; P = M + Syldrun strike timing + rebound recapture (<= unused rebound, no over-unity) + tail counterweight/anchor.

| Class | Strike energy J (w/m/b) | Peak force kN | Reload s | Cavitates at 10 m depth | Cavitation extra J | Standoff m | Recoil jolt m/s |
|---|---|---|---|---|---|---|---|
| micro | [2.5, 7.5, 15.0] | [0.5, 1.25, 3.33] | [1.0, 0.71, 0.59] | [False, True, True] | [0.0, 0.8, 4.5] | [0.023, 0.042, 0.06] | [1.0, 1.5, 2.0] |
| mini | [100.0, 300.0, 600.0] | [20.0, 50.0, 133.33] | [1.0, 0.71, 0.59] | [False, True, True] | [0.0, 30.0, 180.0] | [0.079, 0.143, 0.206] | [1.0, 1.5, 2.0] |
| standard | [7500.0, 22500.0, 45000.0] | [1500.0, 3750.0, 10000.0] | [1.0, 0.71, 0.59] | [False, True, True] | [0.0, 2250.0, 13500.0] | [0.332, 0.603, 0.869] | [1.0, 1.5, 2.0] |
| large | [100000.0, 300000.0, 600000.0] | [20000.0, 50000.0, 133333.33] | [1.0, 0.71, 0.59] | [False, True, True] | [0.0, 30000.0, 180000.0] | [0.787, 1.429, 2.061] | [1.0, 1.5, 2.0] |
| mega | [1000000.0, 3000000.0, 6000000.0] | [200000.0, 500000.0, 1333333.33] | [1.0, 0.71, 0.59] | [False, True, True] | [0.0, 300000.0, 1800000.0] | [1.695, 3.079, 4.441] | [1.0, 1.5, 2.0] |

Cavitation needs a club speed of at least 13.9 m/s at the surface and 19.73 m/s at 10 m depth. PASS with limits: mini strikes ~[100.0, 300.0, 600.0] J, peak ~[20.0, 50.0, 133.33] kN, reload ~[1.0, 0.71, 0.59] s; cavitation needs >= 19.7 m/s at 10 m (13.9 at the surface), so the worst 10 m/s club does not cavitate (pure impact), mid is just above and best cavitates with ~30% extra energy. Recoil jolt ~[1.0, 1.5, 2.0] m/s on a free body, so anchoring, the tail counterweight (#226) or claws must hold the body. In air: impact only, no cavitation. Uses: breaking/demolition, cleaning (cavitation hull/pipe cleaning), stunning only for civilian permitted jobs (e.g. invasive-species control); any weapon use is a sealed named-only line (S-CR).
- mantis_demolition_247: 0.036 / 0.355 / 2.075 m3/h of concrete broken, mini class — PASS as a pointer: ~[0.036, 0.355, 2.075] m3/h; scales with class mass (standard ~75x).
- mantis_cleaning_247: 0.0 / 15.12 / 55.08 m2/h cleaned by cavitation (worst = no cavitation, 0) — FAIL at worst (no cavitation at low speed or in air), PASS mid/best ~[0.0, 15.1, 55.1] m2/h; PUBLIC cavitation-jet hull cleaners are prior art for the cleaning effect.

Combines (in the main combine): with quick-swap clubs (#233/#248), tail counterweight (#226) and claws/anchors for recoil, lobster/crab underwater forms (cavitation works only in water), garbage loop and demolition, hull cleaning, Syldrun strike timing and rebound recapture (no over-unity).

## Syldrun bait options #236–#246 (PPA-17 / PPA-15 family; own systems only)

- **#236 (the):** Inflate by raising the apparent value of a decoy (for example a fake high-privilege credential) rather than by making the bait visually loud, to try to keep legit-user false positives lower. Kept with loud inflation as a second option .
- **#237 (the):** Inflate only at entry and exit, and keep interior baits quieter (ties to the marker and false-door words without adding a new mechanism of the). Kept with inflate-everywhere as a second option.
- **#238 (the):** A quiet mode by default, and a higher-inflate mode only while a forward or backward trace is already running.
- **#239 (the):** The marker-carried element is a pointer to a bait in the next enclosed space, not a payload in the marker field, so it is more likely to survive a protocol hop (IB4). Kept with the payload-marker option.
- **#240 (the):** A hard inventory check: a trace bubble drops baits only on assets in the register; a flush command that names a non-inventory target is rejected. This is an implementation of the already-stated own-systems-only limit, not a new the mechanism. Kept.
- **#241 (the):** Trail density heavier on hops closer to a suspected upstream source, lighter downstream, to cap overhead (IB5/IB7). Kept with uniform trails as an option.
- **#242 (the):** Inflated baits fade faster than ordinary baits (using the already-logged rotate-and-fade, #54 / PPA-17 claim 130), so a curiosity false-positive window is short. Kept with normal fade as an option.
- **#243 (the):** Run the false door always-on at low legit load, and switch to problem-gated during peak legit traffic — a scheduling option for the already-stated "always unless better during possible problems." Both door modes kept; default = always-on at low legit load, problem-gated at peak (this is #243 itself).
- **#244 (the):** Marked-list legit traffic (#128) gets a short, clearly real path so the false door's slowdown falls mostly on unmarked or mismatched traffic.
- **#245 (the):** The owner-authorized control plane requires the existing owner-only verifier (/  / PPA-15 owner-kill layer) plus an inventory check before any black-hole or teleport-to-quarantine command is armed.
- **#246 (the):** In any later filing, avoid the word "backdoor"; use "owner-authorized control link." The typo-accurate word stays only on the words master and in private source traces. Delegated pick by project ("you pick Best option"): use "owner-authorized control link" in any filing; never "backdoor" (avoids a malware connotation). Typo-accurate original stays only in the words master.

Sim detail (worst, mid, best): 236_value_inflation: [0.056, 0.0075, 0.0004]; 237_entry_exit_only: [0.154, 0.0413, 0.0108]; 238_quiet_default_loud_on_trace: [0.132, 0.0338, 0.0084]; 239_pointer_marker_survival_per_hop: [0.8, 0.9, 0.97]; 240_non_inventory_flush_executed: [0.0001, 1e-05, 1e-06]; 241_trail_gradient_overhead: [0.187, 0.0525, 0.0144]; 242_fast_fade_fp_window_s: [60, 20, 5]; 243_door_always_low_gated_peak_legit_slowed: [0.03, 0.008, 0.001]; 244_marked_list_legit_slowed: [0.01, 0.003, 0.0005]; 245_wrong_arm_of_blackhole_cmd: [1e-05, 1e-06, 1e-07]; 246_wording: n/a (filing wording rule: "owner-authorized control link"; no sim needed)

## Fixes applied ("Do all fixes"; sealed #248–#250, the to keep or drop)

- creature_swap_reliability_fixed_248: 0.00438 / 4.38e-05 / 1.46e-07 undetected, unheld bad locks per unit over 10 years — PASS all three cases after the fix (was worst 0.438): ~[0.00438, 4.4e-05, 0.0]; target <0.01 per unit per 10 years.
- splitbay_interlock_fixed_249: 0.0022 / 8.25e-05 / 5.5e-07 undetected interlock faults per year per body — PASS all cases after the fix (was worst ~1.1/yr): ~[0.0022, 8.2e-05, 1e-06] per year.
- gecko_hybrid_fixed_250: 1.78 / 7.9 / 20.03 holding safety factor, 20 kg mini unit (worst = rough dirty wall) — IMPROVED, not fully closed (was worst 0.51): rough/dirty worst SF ~1.78 holds the unit (>1) but is under the 2.0 target, so on rough dirty walls add the safety tether or a second spine row; smooth SF ~[2.8, 7.9, 20.03] PASS. Keeps the gecko pad as one option (keep all).
- closed_box_203_rev_: 25 / 50 / 50 states where the closed box is legal without a permit (worst=45 ft, mid/best=40 ft) — CHOICE 203 rev. (OPEN, sealed): 45 ft legal in 25 states (33% of people); 40 ft legal in 50 states (100%; GA has no stated single-vehicle limit). Fix = offer both lengths (keep all options).
- power_nose_208_rev_: 1.71 / 4.33 / 10.42 supply / day demand — CHOICE 208 rev. (OPEN): PASS all cases (was worst 0.59): [1.71, 4.33, 10.42].
- dual_jaw_options_227: 0.9 / 6.3 / 15.0 minutes saved per shift by the dual-jaw option (single-jaw options stay selectable) — PASS: dual saves ~[1.8, 4.2, 5.0] swaps/shift; single jaws kept for max force per job (keep all).
- vice_grip_coupler_233: 1.5 / 13.6 / 68.3 grip safety factor, 50 kg tool at 3 g — PASS mid/best, under target at worst (SF 1.5 with a 40 mm cylinder at 6 bar, so size the worst case at >=50 mm bore or >=8:1 toggle): clamp ~[3.8, 24.9, 100.5] kN through the toggle; over-center lock holds if air is lost (fail-safe), release needs a deliberate push. Both modes kept: claw-coupler (#233) and pneumatic vice-grip .

Filing placement (content only, no drawings, no claims): creature forms #218–#235, #247 mantis, tail library, 227/233 options, fixes #248/#250 → PPA-19 family content and the new PPA-21 draft (filed PPA-19 not edited). Baits #236–#246 → PPA-17 (bait/deception) and PPA-15 (owner-kill / control layer) family content for a later filing (filed packets not edited). SPLITBAY fix #249 and the size study → PPA-1 family content (new detail = new date).
