# Step-4 run: Syldrun bait and deception layer (defensive only), with Syldrun in every combine

PRIVATE.. Sole inventor the project. Nothing filed, sent or paid. Bait placement and triggers are TRADE SECRETS: sealed, named only.

The words (verbatim): " 🙏"

## Plain summary

- **Worth it.** Baits have no legitimate use, so anything that touches one exposes itself, and false alarms are near zero.
- **The bait types** sit everywhere across the inventions:
  - fake credentials and keys, canary files and decoy data, decoy services and slow-down tarpits;
  - decoy hardware ports and boards;
  - the versions: decoy light lanes and decoy prism-memory regions inside core A, and decoy energy pockets.
- **How fast it catches:**
  - With 1 / 5 / 10% of reachable objects baited, an intruder touches one within 50 actions 39.5 / 92.3 / 99.5% of the time. On average that is after 100 / 20 / 10 actions.
  - A swarm of 100 bots exposes itself almost at once (99.996% to ≈100%).
  - Unknown attacks are caught when they touch a bait or break the correct-behavior specs (#131). The catch rate is OPEN.
- **What happens when a bait is touched:**
  - the behavior fingerprinting (#132) builds a fingerprint;
  - the lock, mazes and quarantine (#42), kill-switch stamp (#134) and shadow copies (#137) take over;
  - baits rotate and fade on their own (#54);
  - legitimate tools are kept on the marked list (#128).
- **Defensive only:** observe, isolate, expose. No hack-back. A Lean proof (`defensive_only`) states this.
- Syldrun is in every combine. The upload calls it the "control layer".

## No-misses counts

- Messages checked: 2280 (through).
- Messages on bait, decoy, trap, maze, shadow, attack, hacker or kill-switch topics: 47.
- New knobs: 10. Pairs: 3710. Skipped: 0.

## Knobs

| Knob | What | Source |
|---|---|---|
| HBAITCRED | honeytokens / canary credentials and keys | |
| HBAITDATA | canary files, decoy data and records | |
| HBAITSVC | decoy services and APIs, tarpits | |
| HBAITHW | decoy hardware ports, boards and devices in the units | "baits placed all over" |
| HBAITLIGHT | decoy light lanes and decoy prism-memory regions in core A | + core A / #7 |
| HBAITPOCK | decoy energy pockets and decoy stores | + #61–63 |
| HBAITFP | behavior fingerprinting of bot swarms, hackers and unknowns | "identify and exposure it's true nature"; #132 learning-brain fingerprint |
| HBAITEXP | fast exposure into the lock, quarantine, kill-switch stamp and fade rules (defensive only) | #42 lock (shadows, mazes, quarantine), #65, #73, #134 stamp, #137 shadow copies, #54 fade |
| HBAITROT | baits rotate and fade on their own so they stay fresh | #54 short-lived; |
| HBAITMARK | baits marked on the correct-behavior list so legitimate use is never flagged | #128, #131 |

## Sims (worst / mid / best; (A) = bracket)

| Sim | Worst / mid / best | The counter |
|---|---|---|
| B1 chance an intruder touches a bait within 50 actions, bait share p 1/5/10% (A) | 39.5% / 92.3% / 99.5% | raise p in high-value places; light-lane and memory-region decoys inside the core |
| B2 expected actions to first bait touch = 1/p | 100 / 20 / 10 | — |
| B3 bot swarm of 100 bots × 10 actions each | 99.996% / ≈100% / ≈100% | swarms expose themselves almost at once |
| B4 false alarms | baits have no legitimate use → near zero (public principle) / legit scanners listed on the marked list (#128) / zero by rule (Lean bait_no_legit) | — |
| B5 unknown attacks | caught only if they touch a bait or break the correct-behavior spec (#131) / fingerprint clustering across baits / OPEN rate — no invented numbers | combine with the correct-behavior specs |
| B6 response | observe + isolate + expose only / quarantine bubble / stamp / shadow copy (the rules) / no hack-back (Lean defensive_only) | — |

## Lean
- `Bait.lean`: 30 theorems, all clean. New ones: `defensive_only` (hack-back is never allowed); `bait_no_legit` (an alarm means no legitimate use); more baits never detect less.

## Prior art (generic search terms only)

| Area | References | Overlap |
|---|---|---|
| Distributed honeytokens and decoy credentials | US 10,623,442; US 9,954,878; WO 2017/120076 | HIGH |
| Decoy services and attacker-motive analysis | US 10,873,601 | HIGH |
| Adaptive deception and behavior-based honeypots | US 2025/0254196 | HIGH |
| Decoy light lanes and prism-memory regions in an optical core; decoy energy pockets; baits tied to stamp, quarantine and fade rules with a marked-list exemption | none found | not found (counsel should search deeper) |


## add-on: natural ventilation (doors, windows, stack effect), applied to all

The words (verbatim): ""

- **Worth it.** Warm air rises and cool air sinks (stack effect). Wind pushes on one side and pulls on the other. Opening a door or window gives a burst of flow until the pressures equalize. A liquid loop circulates itself when one end is warmer and higher (thermosiphon).
- **Combined with the pieces:**
  - self-moving latches and flaps (#270) as passive vents that open by temperature or pressure;
  - suction zones (#271) assisting the stack;
  - vortex outlets (#273);
  - pockets and foam linings (#272, #273);
  - sealed and secret media (named only).
- **Honest energy:** this is not free energy. It is free-moving air driven by temperature and pressure differences that already exist, and it saves fan energy where it replaces fans. Flow varies with weather and load, so a fan or suction backup stays.

| Sim | Worst / mid / best | The counter |
|---|---|---|
| N1 stack pressure ΔP=ρ·g·h·ΔT/T, h 2/10/40 m, ΔT 10/20/30 K (Pa) | 0.78 / 7.85 / 47.09 | taller channels and hotter exhaust; pair with suction zones  |
| N2 stack flow through 1 m² opening, Cd 0.6 (A) (m³/s) | 0.69 / 2.17 / 5.32 | flaps open wider at low ΔP (latches) |
| N3 heat carried ρ·cp·Q·ΔT (kW per m² opening; idealized upper bound) | 8.3 / 52.3 / 192.3 | — |
| N4 wind pressure ½ρv²·Cp, v 2/5/10 m/s, Cp 0.5 (A) (Pa) | 1.2 / 7.5 / 30.0 | wind-side inlets, lee-side outlets; vortex outlets |
| N5 door/window opening: flow until pressures equalize | seconds-scale burst (OPEN per volume) / OPEN / OPEN | pressure-relief flaps sized to the burst |
| N6 thermosiphon liquid loop (no pump) | works only with height and temperature difference / flow OPEN / OPEN | — |
| N7 ledger | air moved only by existing temperature and pressure differences / fan energy saved where it replaces fans / no free energy (Lean stack_needs_difference) | — |

- **Lean:** `stack_needs_difference` (no temperature or pressure difference means no flow) and `stack_mono` (more height or temperature difference never gives less pressure).
- **Prior art:** natural ventilation, stack effect, passive dampers and thermosiphons are public building and data-centre art (HIGH). What is the is the combination with the self-moving flaps, suction zones, pockets and control layer.


## add-on: nose principles (hairs, mucus, turbinates, smell array, sneeze), applied to all, plus control-layer (Syldrun) roll-up

The words (verbatim): " 💫"

- **Worth it.** The nose principles, made of any of the materials:
  - hairs (fibre, wire or flexure arrays) that catch particles;
  - cilia-type beating arrays that move caught particles toward a purge;
  - sticky (mucus-type) renewable traps;
  - turbinate swirl channels that warm, cool and humidify incoming air using the reuse heat;
  - a smell array (many broad sensors whose pattern identifies a gas, smoke, coolant leak, or arcing and ozone);
  - sneeze-type purge bursts from the stored-pressure and suction zones.
- **Placed everywhere:** cable and chamber inlets, stack vents , suction zones , foams , pockets , battery packs (gas-vent early warning), and racks.
- **Control layer (Syldrun) roll-up of this whole run:**
  - smell-array, pocket, vent and battery readings feed GPU (CUDA) job placement and throttling, sending work to cooler and cleaner zones;
  - the same readings feed safety alarms and the bait layer (fingerprints).
  - Upload wording is generic ("control layer", "parallel processor workloads").
- **Honest:** filtering and purging cost pump and fan energy, and no energy is created.

| Sim | Worst / mid / best | The counter |
|---|---|---|
| M1 sensor-array patterns, n sensors × 2 levels = 2^n (math), n 4/8/16 | 16 / 256 / 65536 | the prism/light sensors as array elements (#12, #132) |
| M2 turbinate warming ρ·cp·Q·ΔT, Q 0.01 m³/s, ΔT 5/10/20 K (W) | 60 / 121 / 241 | warmth from the reuse-of-excess heat |
| M3 hair/cilia filter capture fraction | OPEN (needs material and test) / OPEN / OPEN | layered hair of the materials; electrostatic hairs with ionized-air zones |
| M4 cilia-type conveyor clearing rate | OPEN / OPEN / OPEN | — |
| M5 sneeze-type purge burst | uses the stored-pressure / suction burst of; energy = pump work (no gain) / OPEN / OPEN | pressure-relief flaps of |
| M6 sticky (mucus-type) trap life | OPEN; renewed by flow or replaced / OPEN / OPEN | — |
| M7 control-layer use | array fingerprints feed thermal/flow-aware GPU (CUDA) job placement and throttling, and bait/safety alarms / gain OPEN / no free energy | — |

- **Lean:** `array_patterns` (more sensors never give fewer patterns).
- **Prior art:** electronic noses (sensor arrays), artificial cilia, fibrous filters and fluidic warming are public (HIGH). What is the is the combination with the core, vents, zones, batteries and control layer.


## / add-on: waves that pass through (wireless power) to the units

The words (verbatim): 

- **Correct and worth it, with limits.** Near-field links work best at short gaps, as the owner says. These are inductive and resonant magnetic links (through non-metal walls) and capacitive links. RF/microwave links with rectennas and optical power beaming (to the photovoltaic converter Z) lose energy quickly with distance. Ultrasonic links pass through metal walls.
- **Placement:** transmitters and receivers in or around the chambers, cable segments, rack boards, pockets and stores. Outside feeds (data-centre power, other plants; nuclear is sealed and named only) couple at short gaps.
- **Receivers:** feed the local stores and battery packs, and the control layer caps power.
- **Benefits:** fewer connectors and moving parts. Speed and usage gains are OPEN.
- **Honest:** the received power is never more than the power sent, and losses become heat that the reuse methods can recover. Exposure limits apply: the FCC general-public limit for 1.5–100 GHz is 1.0 mW/cm² (47 CFR 1.1310), and laser beaming falls under eye-safety standards.

| Sim | Worst / mid / best | The counter |
|---|---|---|
| W1 near-field resonant link max efficiency k²Q²/(1+√(1+k²Q²))², Q=100 (A), k 0.01/0.1/0.5 (far/mid/close gap) | 17.2% / 81.9% / 96.1% | short gaps in or around the chambers (k up); receivers store in local stores (#267) and battery packs (#268) |
| W2 RF 5.8 GHz Friis Pr/Pt, 10 dBi each end (A), d 1 / 0.3 / 0.1 m (0.1 m is at the far-field edge) | 0.17% / 1.88% / 16.94% | keep RF links short; shielded chambers; use near-field instead |
| W3 rectenna RF→DC conversion | OPEN / OPEN / OPEN | — |
| W4 optical power beaming end-to-end (laser × photovoltaic) | OPEN / OPEN / OPEN | the light lanes, prisms and photovoltaic converter Z |
| W5 ultrasonic through-wall power | OPEN / OPEN / OPEN | — |
| W6 exposure limit, general public, 1.5–100 GHz (47 CFR 1.1310) | 1.0 mW/cm² cap / 1.0 mW/cm² cap / 1.0 mW/cm² cap | enclosed chambers and the control layer power caps; nose/bait alarms |
| W7 ledger | received ≤ sent; losses become heat (reuse via the excess-heat methods) / fewer connectors/moving parts; speed gain OPEN / no free energy | — |

- **Lean:** `wave_no_gain` (received ≤ sent) and `closer_better` (higher coupling never lowers the bound).
- **Prior art:** resonant wireless power (WiTricity line), Qi inductive charging, capacitive coupling, rectennas, laser power beaming, and ultrasonic through-wall power are public (HIGH). What is the is the placement in and around the multi-chamber cables, rack boards and pockets, with receivers into the stores, under the control layer.


## / add-on: one-or-few unified cell, scaled up and down and folded back into everything (run in the order)

The words (verbatim): 

1. **Content and combines:** the unified cell is a honeycomb tile with the same interfaces at every scale. It carries:
   - a core lane slice and converter lanes;
   - a chamber segment with a local store and battery cell (spark trigger optional);
   - latch and flap vents and diodes;
   - suction and ionized zones;
   - foam lining and pocket faces;
   - vortex and swirl;
   - a nose-like inlet;
   - wave power link Tx/Rx;
   - baits and a control-layer agent;
   - materials from.

   Cells tile up (board, rack, room, building) or shrink (chip, board). They are folded back into each invention at the size and shape the scaling rules pick. Secrets, nuclear and space media are sealed (named only).
2. **Sims (scale factor ×0.1 / ×1 / ×10, math only):**

| Sim | Small / base / large | The counter |
|---|---|---|
| U1 surface/volume ratio vs. scale L (×0.1 / ×1 / ×10) | ×10 / ×1 / ×0.1 | small cells for cooling-heavy spots; large cells for storage-heavy spots |
| U2 conductor resistance, same shape (R=ρl/A ∝ 1/L) | ×10 / ×1 / ×0.1 | shorter, thicker links at small scale; the light lanes avoid I²R |
| U3 stack pressure (∝ height) | ×0.1 / ×1 / ×10 | tall stacks only at room/building scale |
| U4 vortex shedding frequency f=St·v/D (∝ 1/D at same v) | ×10 / ×1 / ×0.1 | size meters to wanted frequency band |
| U5 near-field coupling k when gap scales with coil size | unchanged / unchanged / unchanged | — |
| U6 cells per fixed volume (∝ 1/L³) | ×1000 / ×1 / ×0.001 | tile count chosen by control layer per placement |
| U7 absolute power, throughput, cost per cell | OPEN / OPEN / OPEN | — |
| U8 ledger | merging removes connectors/parts; no energy created / gains OPEN / no free energy | — |

3. **Tests and math:** Lean `area_le_volume` (for n ≥ 1, the n² surface cells never exceed the n³ volume cells, so large cells need more cooling paths) and `merge_fewer_parts` (merging parts never adds parts).
4. **Priors and checks:**
   - Public art: modular data-centre pods, chiplets and tiles, self-similar heat exchangers, modular robotics (HIGH).
   - The: one cell that carries all of the rows #267–#278, with scale rules and fold-back.
   - Inclusion: all 12 rows #267–#278 are in the cell. The log check covers – (and were not relayed to this run).
5. **Max-improve pass:** each topic keeps its best counter from its own table, and the best case is the base cell at the size its scaling rule favours. Absolute gains stay OPEN until built and measured.


## add-on: forced compression of energy, both polarities (run in the order)

The words (verbatim): "."

1. **Content (honest physics; included only where it is worth it):**
   - **Worth it:**
     - magnetic and electric field compression stores in the chamber segments and capsules, with pressurized or insulating fill raising the breakdown limit;
     - pulse compression that releases the same energy in a shorter pulse, for more peak power and speed (electrical, and chirped optical in the laser and light lanes);
     - superconducting and short low-loss paths, which are the only real loss reducers;
     - plasma and ionized-gas confinement in the ionized zones;
     - normal and reversed polarity (bipolar pulses through the diodes and flaps) to limit build-up and wear.
   - **Limits:** compression stores what was put in, minus losses; it never creates energy. Charge-density (space-charge) and breakdown limits cap electric storage.
   - **Flagged:** positrons are impractical. Neutron and nuclear details are sealed (named only), and secrets and new compounds stay sealed.
2. **Sims:**

| Sim | Worst / mid / best | The counter |
|---|---|---|
| K1 electric field energy ½ε₀E² in air, E 1 / 2 / 3 MV/m (≈ air breakdown 3 MV/m) (J/m³) | 4.4 / 17.7 / 39.8 | pressurized or insulating-liquid chambers  raise the field limit |
| K2 magnetic field energy B²/2μ₀, B 1 / 5 / 20 T (MJ/m³) | 0.40 / 9.95 / 159.15 | magnetic stores in chamber segments; superconducting coils |
| K3 pulse compression peak-power ratio, same energy, 1 ms → 1 µs / 1 ns / 1 ps | ×1,000 / ×1,000,000 / ×1,000,000,000 | release from local stores (#267) and pulse buffers (#268); chirped optical pulse compression in the light lanes |
| K4 energy after compression | ≤ input (switch and field losses OPEN) / ≤ input / ≤ input (Lean compress_no_gain) | — |
| K5 superconducting path DC loss | 0 below Tc; cooling power OPEN / AC loss OPEN / net saving OPEN | cold from the cooling paths (vortex, space radiator) |
| K6 pressurized gas in chamber raises breakdown (Paschen, p·d) | allows higher field density; vessel cost OPEN / OPEN / OPEN | — |
| K7 polarity normal / reversed | bipolar pulses limit charge build-up and electromigration / benefit OPEN / OPEN | the diodes and polarity flaps  switch polarity |
| K8 positrons | IMPRACTICAL (annihilate on contact; production costs far more than they store) — FLAGGED, not used / — / — | — |
| K9 neutrons / nuclear | SEALED, named only / — / — | — |

3. **Lean:** `compress_no_gain` (energy out ≤ energy in) and `shorter_pulse_more_peak` (the same energy over a shorter time never gives a lower peak).
4. **Priors:** pulsed-power compression (Marx generators, magnetic pulse compression), chirped pulse amplification (2018 Nobel), superconducting magnetic energy storage (SMES), gas-insulated (SF6/pressurized) equipment, bipolar pulsing. All HIGH. What is the: placement in the chamber segments, capsules, light lanes and unified cell, under the control layer.


## add-on: breathable materials and sweating skins (run in the order)

The words (verbatim): ""

1. **Content (worth it):** breathable skins for the units, cables, racks and battery packs:
   - porous and breathable membranes;
   - wicking layers that feed water to a sweating surface (transpiration);
   - vapor-permeable, liquid-proof layers that let a sealed unit or pack breathe out moisture or vent gas while keeping liquid out;
   - self-regulating pores (thermo-responsive hydrogel, or the bimetal and shape-memory flaps) that open when hot;
   - hydrogel sweat layers that absorb moisture and release it as cooling, refilled from condensate.

   These combine with foams (wicking), pockets (water reservoirs), vents and stacks (carrying vapor away), nose inlets (keeping dust out of pores), the unified cell, and the materials. Secrets and sealed media stay named only.
2. **Sims:**

| Sim | Worst / mid / best | The counter |
|---|---|---|
| S1 evaporative heat removal, evaporation 0.1 / 0.5 / 1.0 g/(m²·s) (A) × latent heat ≈2.43 MJ/kg at ~30 °C (W/m²) | 243 / 1215 / 2430 | wicking from the foams  to pocket faces ; air from the vents and stacks  carries vapor away |
| S2 water used per kW removed (L/h) | 1.48 / 1.48 / 1.48 | — |
| S3 lowest reachable surface temperature | wet-bulb temperature of the air (limit) / same / same | pair with vortex cold side or space radiator when below wet-bulb is needed |
| S4 vapor-permeable, liquid-proof layer (e.g. expanded PTFE type) | passes vapor, blocks liquid; flux OPEN / OPEN / OPEN | — |
| S5 self-regulating pores (thermo-responsive hydrogel or the bimetal/SMA flaps) | open when hot, close when cool; thresholds OPEN / OPEN / OPEN | the self-moving latches  as pores |
| S6 hydrogel sweat layer refill/regeneration | refill from condensate or absorption at night; rate OPEN / OPEN / OPEN | condensate from the cooling loops reused (reuse-of-excess) |
| S7 ledger | heat removed = latent heat × water evaporated; water and fouling costs real / no free energy / — | — |

3. **Lean:** `evap_heat_bounded` (heat removed never exceeds latent heat × water evaporated).
4. **Priors:** evaporative cooling, ePTFE breathable membranes (Gore-Tex type), hydrogel sweat-cooling for batteries and electronics (research), breathable battery vents, transpiration cooling (already in). All HIGH. What is the: sweating skins with self-moving pores on the cable segments, packs, pockets and unified cell, fed by the condensate reuse.


## + add-on: every addition combined into making methods, manufacturing and secrets (combine only, no new claims per)

The words (verbatim): ""

1. **Content: a method of making the unified cell and its parts**
   - (a) Form the honeycomb tile body by additive manufacturing, extrusion or casting, from the materials (graded, laminated and composite builds).
   - (b) Laminate the multi-material latch flaps and diodes, then cut or stamp them.
   - (c) Embed chamber segments, local stores, battery cells and field-compression stores; fill and pressurize the chambers .
   - (d) Form pockets and fill or seal them; apply foam linings.
   - (e) Deposit breathable membranes, wicking and hydrogel sweat layers .
   - (f) Insert the hair and cilia arrays and the sensor array of the nose inlet .
   - (g) Wind or print the coils and antennas for the power links .
   - (h) Install the stack and vent paths .
   - (i) Load the bait set and the control-layer agent .
   - (j) Size each cell by the scaling rules and fold it into the target arrangement .
   - (k) Test each cell with its own nose array and power-link telemetry before tiling.

   The secret recipes, process windows and bait maps are sealed (named only). Nuclear stays sealed. The same steps apply to space builds, where vacuum and radiation tolerance is a material choice that stays OPEN.
2. **Sims:** yield, cycle time and cost per cell are OPEN (no plant data). The make-and-test loop is Lean `test_before_tile` (an untested cell is never tiled).
3. **Priors:** additive manufacturing of heat exchangers, lamination, coil printing and membrane coating are all public (HIGH). What is the: the step order building the element set into one cell, with self-test by its own sensors.


##: secret making combined with everything, plus the full-log line-by-line check

The words (verbatim): ""

- The secret making and manufacturing methods are combined with every addition, the new materials and the periodic-table creations. They are SEALED (SEALED-MAKING-.md, named only). The upload says only that the making methods may be used to make the materials and compositions.
- **Full-log check:** all 2,291 messages were checked word by word; see FULL-LOG-COMPLETENESS-.md. One real gap was found and closed: #0971, radar/sonar/spectral echo sensing, now in 10.21 and row #283. making ideas are now carried in 10.26.


## standing rule, applied to this run

The rule: all of the words, ideas, principles, concepts, inventions, materials and sealed making methods are applied in every way, so the owner can create new things and has the means to make them, faster and cheaper.

Applied here:

- every addition in this run is carried in the unified cell (#279);
- every addition is built by the combined making method (#282, sealed parts named only);
- the full-log check covered all 2,291 messages.

Faster and cheaper making is expected wherever parts merge into one cell, connectors drop away, and cells self-test before tiling. Actual cycle time, yield and cost stay OPEN until there is plant data, so no numbers are invented.


## add-on: waves carrying messages and power together, relays, hotspots, backhaul (the order)

The words (verbatim): "?"

1. **Combine (worth it):**
   - The same wave links  carry data and power together (SWIPT): the receiver splits what it gets between decoding and storage.
   - Relay chains in the cable segments and unified cells pass signals from one side of a building to the other and act as hotspots and small cells for calls.
   - One entry point joins the outside power feed and outside communication lines (cellular and satellite backhaul) to the light lanes, fiber chambers and cables.
   - Spare RF energy is harvested for µW-class sensors (nose arrays, baits, pocket sensors).
   - Everything uses the materials, breathable and foam enclosures, and the making methods; secrets, nuclear, control-layer internals and CUDA stay sealed.
2. **Sims:**

| Sim | Worst / mid / best | The counter |
|---|---|---|
| C1 link capacity B·log2(1+SNR), B 20/100/400 MHz, SNR 10/20/30 dB (Mb/s) | 69 / 666 / 3987 | the light lanes / fiber chambers for backhaul carry far more than radio |
| C2 SWIPT power split ρ 0.9/0.5/0.1 at received SNR 20 dB | harvest 90% / info 3.46 b/s/Hz / harvest 50% / info 5.67 b/s/Hz / harvest 10% / info 6.51 b/s/Hz | control layer sets ρ per moment: data-heavy vs power-heavy |
| C3 spare-RF harvest, 1 W EIRP source (A), 2.4 GHz, 0 dBi, at 5/2/1 m (µW, before rectifier) | 4.0 / 24.7 / 98.9 | feeds nose arrays, baits, pocket sensors (µW-class loads) |
| C4 rectifier efficiency at µW levels | OPEN / OPEN / OPEN | — |
| C5 wall/floor penetration loss | OPEN (material dependent) / bypassed by the in-building relay chain / OPEN | relays in cable segments and unified cells around walls |
| C6 exposure cap (47 CFR 1.1310, 1.5–100 GHz public) | 1.0 mW/cm² / 1.0 mW/cm² / 1.0 mW/cm² | — |
| C7 ledger | power harvested + power used for data ≤ power received / spare energy reused, not created / no free energy | — |

3. **Math (Lean):** `swipt_split` (harvested + data-used ≤ received) and `more_band_more_cap` (more bandwidth never lowers the bound).
4. **Priors:** SWIPT (Varshney 2008; Grover & Sahai 2010), RF harvesting (Powercast-type), distributed antenna systems and small cells, power-over-fiber, power-line communication, satellite and cellular backhaul. All HIGH. What is the: relays inside the chambered cable segments and unified cells, SWIPT feeding the local stores and sensors, and one entry joining outside power and communication lines to the light lanes.


## add-on: eyes of all kinds (the order)

The words (verbatim): ""

1. **Combine (worth it):**
   - camera-type eyes (lens and focus);
   - compound (insect) arrays for a wide view with no moving parts;
   - mantis-shrimp polarization and multi-band channels using the prisms and polarity flaps;
   - a cat-tapetum reflector behind the core photodetectors and PV converter Z, for double-pass absorption;
   - pit-viper IR pits for hot-spot and arcing watch;
   - eagle-fovea dense centers;
   - iris and pupil apertures (the latches) to control light into lanes;
   - layered retina-type detector stacks;
   - blink and tears: a latch eyelid wiper plus a breathable-skin fluid film for self-cleaning windows.

   Uses: sensing, light lanes, cores, nose and echo sensing, making-line inspection and quality control (cells checked before tiling, #282), and racks.
2. **Sims:**

| Sim | Worst / mid / best | The counter |
|---|---|---|
| E1 compound-eye angle between units ≈ √(4π/n), n 100 / 1,000 / 10,000 (deg) | 20.3 / 6.4 / 2.0 | compound arrays in nose inlets, racks and making lines (wide view, no moving parts) |
| E2 diffraction limit 1.22λ/D, λ 550 nm, D 1 / 3 / 10 mm (mrad) | 0.671 / 0.224 / 0.067 | fovea: dense center where detail is needed |
| E3 iris light gain ∝ D², D ×1 / ×2 / ×4 | ×1 / ×4 / ×16 | — |
| E4 tapetum double pass absorption 1−(1−a)², single-pass a 0.3 / 0.5 / 0.7 | 0.51 / 0.75 / 0.91 | reflector behind the core photodetectors and PV converter Z |
| E5 polarization + multi-band channels (mantis-shrimp type) | more channels distinguish more materials; count per build OPEN / OPEN / OPEN | the polarity flaps and prisms (#12) |
| E6 pit-viper IR pit sensitivity | OPEN / OPEN / OPEN | — |
| E7 blink/tear self-cleaning window | wiper + fluid film; dust removal rate OPEN / OPEN / OPEN | breathable skin fluid  as tear film; latch flap as eyelid |
| E8 ledger | sensing only; energy from local stores or harvested RF  / no free energy / — | — |

3. **Math (Lean):** `double_pass_no_worse` (adding a second pass never lowers absorption).
4. **Priors:** artificial compound eyes (e.g. Song et al., Nature 2013), polarization cameras, bio-inspired mantis-shrimp sensors, tapetum-like back reflectors in photodetectors and solar cells, uncooled IR bolometers, foveated imaging, adjustable irises, wiper and washer self-cleaning of camera windows, and machine-vision inspection. All HIGH. What is the: these placed in the light lanes, core, converter Z, inlets and making line, with eyelids from the latches and tear film from the breathable skins.

## Sealed
- Bait placement maps, densities, trigger rules and fingerprint features are trade secrets in SEALED-BAIT-PLACEMENT-.md (named only). optional suggestions are C20–C21.

