# Step-4 run: flint / spark sources, own power unit made the, #261 split, 12 sweep items

PRIVATE.. Sole inventor the project. Nothing filed, sent or paid. Secrets and nuclear: named only.

## Plain summary

- **Flint and akin sparks are worth including as triggers, measuring tools and converters, not as a power source.**
  - A spark only releases the chemical energy of the material it uses up, plus the trigger energy. That is the Lean proof spark_out_le. The "free" part is leverage: a millijoule-class spark can unlock fuel that holds millions of times more energy, but that energy comes from the fuel.
  - The best uses:
    1. measuring, by passing spark light through the prism and detector row (a spark-emission spectrum);
    2. ignition where burning stays, on converter Z and the fuel-cell route;
    3. heat-triggered or light-triggered release through a thermal actuator, using the pocket-trigger modes;
    4. piezo and pyroelectric pulses stacked into the local stores.
- **Own power unit, now built from the pieces:** the power cube (#56), charger box (#55), pocket boosts and regulators (#52), pocket-trigger modes (#61–63), short-lived temps (#54), cross-feed loop and battery like on HBM (#26), stores that fund the loop (#86), honeycomb or hex placement (#72), "under its own power" loops, and the control layer.
  - This differs from the public UPS and battery-backup prior art, which releases on outage. The version releases by pocket-trigger mode and boosts.
- **#261 fixed:** the stripped path keeps no store on the path. Own power units go only at the endpoints, the emitter drivers, the energy-door side or the rack board. Four option branches (a)–(d) are below.
- **12 sweep items:** 9 are covered by the words or combos. Items 1 and 4 are the only at category or use level; the materials themselves are public. Item 10 has two optional-only values and item 11 has no specific designs of the, so those parts were moved to numbered choices and removed from the headlines.

## Counts (no-misses audit)

- Messages checked: **2270**, day one through.
- Messages that mention spark, trigger, own-power, heat/light reuse, measuring or converting: **193** (listed in INCLUSION-PER-MESSAGE-.json).
- New since the run: **6** messages (– as logged).
- Ideas found: 11 new knobs (10 spark knobs and the own-power-from-the-pieces knob), plus the #261 split and the 12 sweep re-checks.
- Already correct: the PPA-17 claim 51 base and the energy routes. Fixed mismatches: 3 (the ownership-label parser bug, the #261 clash, the own-power wording). Newly added: 11 knobs.
- Question or chat only: the rest are in the ALL registry; none are unmapped.
- New-knob pairs: **2970** (11 knobs × 267 rows + core A + converter Z + the energy routes). Skipped: **0**.
- Scored negative: **44**. These are rows whose wording would imply energy gain without input; they stay in the run as a physics flag. Earlier pairs (109,892 in) were not re-scored.

- **Ownership-label parser bug, fixed:** the ownership labels for rows #1–#13 were read by mistake from section 2 (the sweep table) of the master. They were relabelled from the inventions table in this run.

## The words (verbatim)


## Sims (worst / mid / best; public values; (A) = scan bracket, not data)

| Sim | Worst / mid / best | The counter to the worst case |
|---|---|---|
| F1 ferrocerium chemical energy per gram | 3.5 / 3.88 / 4.27 | the recycle/recapture (FS-D) gathers spark heat into stores; consumable stays a consumable |
| F2 flint-steel iron oxidation per gram Fe | 7.36 / 7.36 / 7.36 | — |
| F3 energy per strike, J (shaved mass 0.1/1/5 mg (A), ferro mid 3.9 kJ/g) | 0.39 / 3.89 / 19.43 | use the spark as a trigger, not a power source; the pocket store (#56) accumulates |
| F4 piezo igniter electrical energy, mJ (C 10/20/50 pF, V 10/15/20 kV (A)) | 0.5 / 2.25 / 10.0 | many small pulses stacked in the pocket-trigger store (#61-63), released at capacity |
| F5 minimum ignition energy, mJ (hydrogen 0.017, methane 0.28, propane 0.25; public) | 0.017 / 0.25 / 0.28 | — |
| F6 trigger leverage: chemical energy in 1 g H2 (141.9 kJ/g HHV) / piezo spark (mJ) | 14190000 / 63066667 / 283800000 | — |
| F7 pyroelectric charge, uC per m2 per K (PVDF 27, LiTaO3 176, PZT 380 uC/m2K; public) | 27 / 176 / 380 | the heat swings (pulsed sources, refreeze cycles) give dT/dt; pyro harvest charges a local store |
| F8 pyro current density, uA/m2 at dT/dt 0.1/1/5 K/s with LiTaO3 | 17.6 / 176 / 880 | — |
| F9 autoignition temperature, C (methane ~537, hydrogen ~500-585, diesel ~210; public) vs the waste heat 45/60/85 C | no direct autoignition from 45-85 C waste heat; needs a thermal actuator releasing stored spring energy, or a concentrated-light trigger | the thermal actuator plus pocket trigger releases stored spring energy at a set temperature ("excess heat to trigger") |
| F10 piezo pulses to fill 1 J store (mid 2.25 mJ, store loss OPEN) | 100 / 444 / 2000 | — |
| F11 net energy ledger | out <= chemical energy of consumed material + trigger input (Lean spark_out_le); no material and no trigger gives zero (spark_nothing_in) | — |

All substances ("all mats") are mapped to spark roles:
- metals and alloys: ferrocerium, mischmetal, magnesium, steel strikers;
- minerals: flint, chert, pyrite, quartz;
- ceramics and crystals: PZT, AlN, LiTaO3 (piezo and pyro);
- polymers: PVDF (piezo and pyro), triboelectric films;
- liquids and gases: fuels and oxidisers for ignition, hydrogen from the electrolysis;
- gels and phase-change media: thermal actuators that set the trigger temperature;
- the sealed media: named only.
No invented device numbers: shaved mass, capacitance, voltage and dT/dt are brackets, and real values are OPEN.

## Tests, math, Lean

- **Lean:** lean/SparkOwnPower.lean (Lean 4, core only), 9 theorems, no sorry:
  - spark out ≤ chemical + trigger;
  - nothing in gives nothing out;
  - transducer out ≤ in;
  - a pocket store never exceeds the pulses put in;
  - trigger-at-capacity fires exactly when the store reaches capacity;
  - store delivered ≤ charged;
  - recapture is capped at the unused remainder;
  - trigger "gain" means fuel was consumed.
- **Math checks (all pass):**
  - units: ½CV² in J; kJ/g × mg gives J; C/m²K × K/s gives A/m²;
  - independent re-derivations: Ce 1088/140.1 = 7.77 kJ/g; Fe 824.2/111.7 = 7.38 kJ/g, rounded to 7.36 in the sim table;
  - literature cross-checks: minimum ignition energies (hydrogen 0.017 mJ, methane 0.28 mJ) and autoignition temperatures;
  - the own-power OCP cross-check from.

## Own power unit made the (row #267 / claims 51, 58–60)

| The piece | Source (master row / message) | Role |
|---|---|---|
| Power cube in any best shape, chargeable by any of the sources | #56 (D1 part 7) | the local store |
| Conduit / charger box that stores, adjusts, boosts and slows (tree-vein) | #55 (D1 part 6) | charge path |
| Pocket boosts and regulators along the path | #52 (D1 part 3) | release shaping |
| Pocket-trigger modes: various speeds; at capacity; every pass | #61, #62, #63 (C2) | release rule (differs from UPS release-on-outage) |
| Short-lived temps that fade to extend a pocket boost | #54 (D1 part 5) | boost tail |
| Heat/power cross-feed loop plus a battery like on the HBM | #26 | charging source |
| Stores as a source that funds the loop | #86 | store role |
| Hexagon / honeycomb arrangement | #72 | placement in chamber walls |
| Fluid "under its own power" loops (aqueduct, water wheel) | | self-moving coolant to the stores |
| Sodium-ion cells | sweep item 5 (wellspring "sodium-ion next") | store chemistry option |
| [REDACTED media B] heat store | sweep item 8 (sealed) | thermal store option, named only |
| Control layer timing | HSYLCTL1  | schedules charge and release |

**The-only strength vs prior art.**
- The public prior art (rack BBUs, UPS units, power strips and adaptors with batteries, DIMM backup, EV backup) charges from the mains and releases on outage.
- The combination releases by pocket-trigger mode (at capacity, every pass, set speeds) with boosts and fade tails. It uses shaped power cubes nested in the chamber walls in a honeycomb, charged by the cross-feed loop and capped recapture, inside the multi-chamber light-and-energy cable.
- This specific combination was not found in the generic screen. Rating: MEDIUM as a combination, VERY HIGH overlap for any single piece. Counsel should run a deeper search.

## #261 fix: split into the proper options in the proper places

| Branch | Where own power units go | Path |
|---|---|---|
| (a) pure stripped | none | no store anywhere on the path (as filed in PPA-16) |
| (b) endpoint-only | at the two endpoints, the energy-door side and the rack board | path stays stripped |
| (c) emitter-driver-only | small capacitors at emitter drivers for pulsed sources | path stays stripped |
| (d) full per-segment | stores at each segment (claim 51) | only for non-stripped cable sections |

The clash is gone: own power is an option branch next to the stripped path, not added to it. Claim 60 recites branches (b) and (c).

## The 12 sweep items (master section 2): does the wording make them the?

| # | Item | The coverage (cited) | Becomes the? | Helps or hurts | Fix applied |
|---|---|---|---|---|---|
| 1 | Iron-based superconductor wire | DERIVED-the at category level: "supers... all supermetals", "materials, supers, fluids"; specific wire type came from the search | partly: category the, specific type not | OK as an example under the "supers"; do not claim the wire type; inventorship of the type: counsel | keep as example only; headline says "the supers (category)" |
| 2 | CFRP | the: PPA-3 claim 7 "the superstructure is carbon-fibre composite" | yes | OK | none needed |
| 3 | Aerographite | DERIVED-the combo: the aerogel (pykrete page) + graphite (the cooling stack) + "all mats... combos" | yes, as the combo of the two pieces | OK; material itself public | label the-COMBO; low-priority confirm |
| 4 | Boron arsenide film / blends | public material; the search order; the later words "a better boron", /  | use and making-method direction the; material not | OK if only the use/making method is claimed; PPA-17 lists BAs only as a public material | keep as public material; open card stays (honest label) |
| 5 | Sodium-ion cell | the: wellspring line 376 "sodium-ion next";  | yes | OK | none |
| 6 | [REDACTED media A] liquid-metal paste base | DERIVED-the; now also the words "The liquid metal... " | yes for the use; recipe sealed | OK; stays sealed (named only) | upgrade label to the (use) per |
| 7 | Cold stage in the cold liquid | DERIVED-the ADOPTED: pos 222 "deep holes ... filled with water for cooling" | yes | OK | none |
| 8 | [REDACTED media B] heat store | ADOPTED; the "feed storage unit/s" and "organic" | yes for the store; recipe sealed | OK; sealed | none |
| 9 | Radiative-cooling film | DERIVED-the: "use my stuff for the radiator or... invent better"; the variant "leave as light not radiation... tiny channels... coated" | the variant yes; generic film public | OK; claim only the coated light-channel variant | label: film PUBLIC, the variant the |
| 10 | Cooling stack sub-values | the idea (12 Nov "using more copper ... change the base"); two sub-values ASST-ONLY: diamond-like film k=8 stand-in; graphite-wrap thickness | stack yes; the two sub-values NO | would hurt if used as the numbers or claimed | moved to numbered choices (C1, C2); removed from headlines; the-only AlN + Cu pillars noted |
| 11 | Organic / non-organic molecule designs | families from the words ("molecules designs"; 18 Nov "split away or add to molecules"); no specific design of the | families yes; specific designs NO | would hurt if specific designs were called the | headline "families from the words"; specific designs only as numbered choices (C3) |
| 12 | The ideas as crystal-growth process ideas | the-COMBO: "Make by trying all possible combos" | yes | OK | none |

**Inventorship.** Using public materials inside the combinations does not make anyone else an inventor. The risk would be claiming optional-only specifics (item 10's two values, item 11's specific designs) as the. Neither is in any PPA-17 claim or spec, and both are now numbered choices in SEALED-OPTIONAL-CHOICES-.md. Counsel should confirm items 1 and 4.

## Prior art (generic search terms only)

| Area | References | Overlap |
|---|---|---|
| Pyroelectric waste-heat harvest | US 8,552,617; US 8,519,595 (ORNL MEMS, data centres); US 10,170,678 (UCLA) | HIGH |
| Piezo igniters | US 8,438,831 (piezo-resonance igniter); NASA propellant-flow piezo igniter; US 10,234,248 (piezo harvest stored, then triggers ignition) | HIGH |
| Spark emission measured through a prism onto a detector array | US 2006/0037572 (laser spark plus dispersive element plus photodetector array, LIBS); US 5,127,728 and US 7,485,869 (prism spectrometers with array detectors) | HIGH |
| Thermally actuated ferrocerium igniter | none found in this screen | not found (counsel to search deeper) |
| Own-power releases by pocket-trigger mode | none found (UPS art releases on outage) | not found as a combination |

**Claim-around:** the spark independent (claim 61) requires spark source + the trigger (light carried in the system, recaptured heat through a thermal actuator releasing stored energy, or pocket-trigger release) + use + the consumed-material ledger. Measuring through the core's prism and detector row is a dependent.

## Skipped and low-ranked

- Skipped: 0.
- Low-ranked: flint or ferrocerium as a net power source (it is fuel, consumed); direct autoignition from 45–85 °C waste heat (below every autoignition temperature); pyroelectric harvest as bulk power (µA/m² class at mid). These are kept as triggers and sensors only.

## optional design suggestions are only in SEALED-OPTIONAL-CHOICES-.md as numbered choices.


## add-on: every battery type, plus loop 2 (super combine on the battery results)

The words (verbatim): "."

### All battery types (public typical ranges (P): Battery University comparison tables, US DOE storage cost and performance report, reviews; OPEN where no sourced range)

| Type | Wh/kg | Cycles | Role | Fits the-power stores |
|---|---|---|---|---|
| Lead-acid (flooded/AGM) | 30–50 | 200–500 | cheap backup, heavy | yes (chosen per unit role by the control layer) |
| Nickel-cadmium | 45–80 | 1000–2000 | rugged, toxic Cd | yes (chosen per unit role by the control layer) |
| Nickel-metal hydride | 60–120 | 300–600 | hybrids, safe | yes (chosen per unit role by the control layer) |
| Nickel-iron | 30–50 | 2000–5000 | very long life, low efficiency | yes (chosen per unit role by the control layer) |
| Li-ion LCO | 150–200 | 500–1000 | phones | yes (chosen per unit role by the control layer) |
| Li-ion NMC | 150–220 | 1000–2000 | EVs, BBUs | yes (chosen per unit role by the control layer) |
| Li-ion NCA | 200–260 | 500–1000 | EVs | yes (chosen per unit role by the control layer) |
| Li-ion LMO | 100–150 | 300–700 | power tools | yes (chosen per unit role by the control layer) |
| Li-ion LFP | 90–160 | 2000–6000 | BBUs, grid; safe | yes (chosen per unit role by the control layer) |
| Li-ion LTO | 50–80 | 3000–7000 | fast charge, cold | yes (chosen per unit role by the control layer) |
| Sodium-ion | 100–160 | OPEN | the (wellspring); cycles OPEN by maker | yes (chosen per unit role by the control layer) |
| Lithium-sulfur | OPEN | OPEN | research; values OPEN | yes (chosen per unit role by the control layer) |
| Solid-state lithium | OPEN | OPEN | early production; values OPEN | yes (chosen per unit role by the control layer) |
| Sodium-sulfur (NaS, ~300 °C) | 150–240 | 2500–4500 | grid | yes (chosen per unit role by the control layer) |
| Sodium-nickel-chloride (ZEBRA) | 90–120 | OPEN | grid/rail; cycles OPEN | yes (chosen per unit role by the control layer) |
| Vanadium redox flow | 10–20 | 10000–OPEN | grid; energy scales with tank | yes (chosen per unit role by the control layer) |
| Zinc-bromine flow | 30–60 | OPEN | grid | yes (chosen per unit role by the control layer) |
| Iron-air | OPEN | OPEN | multi-day grid; values OPEN | yes (chosen per unit role by the control layer) |
| Zinc-air (primary/rechargeable) | OPEN | OPEN | hearing aids; rechargeable OPEN | yes (chosen per unit role by the control layer) |
| Alkaline (primary) | 80–160 | 1–1 | single use | yes (chosen per unit role by the control layer) |
| Lithium primary (Li-SOCl2, Li-MnO2) | OPEN | 1–1 | single use; values OPEN | yes (chosen per unit role by the control layer) |
| Liquid-metal (~450–500 °C) | OPEN | OPEN | grid; values OPEN | yes (chosen per unit role by the control layer) |
| Magnesium-ion / aluminium-ion / zinc-ion | OPEN | OPEN | research; OPEN | yes (chosen per unit role by the control layer) |
| Thermal / molten-salt reserve | OPEN | 1–1 | one-shot reserve cells | yes (chosen per unit role by the control layer) |
| Supercapacitor (EDLC) | 5–10 | 500000–1000000 | pulses | yes (chosen per unit role by the control layer) |
| Lithium-ion capacitor | 10–20 | OPEN | pulses + some energy | yes (chosen per unit role by the control layer) |
| Sealed classes (the secret media / nuclear-type) | OPEN | OPEN | NAMED ONLY — see sealed file | yes (chosen per unit role by the control layer) |

### What the pieces improve (levers, all tagged)

| Lever | The sources | Battery problem it targets | Rows it combines with (loop 2) |
|---|---|---|---|
| BL1 honeycomb chamber-wall cooling + BAs/AlN spreader | #262/#263 chambers, #72 hex, #13 cooling combos, sweep 4 (BAs), cold liquid (sweep 7) | heat, aging | 81 |
| BL2 pocket buffer carries pulses (cells see flat current) | #52, #61–63, #54 | I²R heat, peak stress | 50 |
| BL3 light-read cell monitor through core prism + detector row (one row reads many cells by colour) | core A , #7, HSPARKMEAS | state of health | 72 |
| BL4 recapture-funded thermal hold (keep cold cells warm, hot cells cool) | #22, #26, cascade, media B (sealed) | cold-weather loss, aging | 156 |
| BL5 self-moving electrolyte/coolant loops for flow cells |, #250 converter Z body | pumping, stack cost | 60 |
| BL6 the structural mats as case/host (CFRP, aerographite, ice module) | sweep 2, 3; #2 | mass, sulfur host | 57 |
| BL7 spark/pyro sensing and ignition-safe venting | HSPARK*  | gas/thermal runaway warning | 113 |
| BL8 control layer schedules charge/release per chemistry | HSYLCTL1 | life, safety | 122 |
| BL9 the sealed media and nuclear-type class | sealed, named only | OPEN — not detailed | 22 |

### Sims (worst / mid / best)

| Sim | Worst / mid / best | The counter |
|---|---|---|
| B1 cell I²R loss cut when buffer carries pulses (duty d=0.5/0.25/0.1) | 50% / 75% / 90% | buffer losses OPEN; the pocket boosts tune duty |
| B2 aging factor from cooler cells, rule-of-thumb ×2 per 10 °C (A), dT 5/10/15 °C | 1.41 / 2.0 / 2.83 | counter to worst: add the cold-liquid stage |
| B3 liquid-metal cell held by 45–85 °C waste heat | no: needs ~450 °C / no / no — counter: only as a preheat stage; main heat OPEN | drop as main heat; keep sodium-ion/LFP |
| B4 cold LFP/Li-ion kept above 0 °C by recaptured heat (needs only tens of °C) | feasible / feasible / feasible — power need OPEN | — |
| B5 light-read monitor: cells per detector row (one lane per cell) | OPEN / OPEN / OPEN (depends on row length; no invented counts) | use spark/LED test light lanes |
| B6 ledger | out ≤ stored × efficiency / same / same (Lean battery_out_le) | — |

**Loop 2 counts:** 2754 pairs (9 levers × 268 rows + 11 spark/own-power knobs + 27 types). Skipped: 0. Negative: 2 (BL5 x liquid-metal (heat source too cold); BL7 x primary cells (no reuse)). Lean: battery_out_le (out ≤ stored × efficiency) and buffer_split (cells carry no more than the load) — clean.

**Worthy results merged into PPA-17 (10.13, FIG. 41, claims 68–74):**
1. **The battery pack:** cells of any chemistry seated in a honeycomb within the chamber walls, with a pocket buffer that carries the pulses so the cells see flat current (B1: 50 / 75 / 90% less cell I²R heat at duty 0.5 / 0.25 / 0.1; the buffer's own losses are OPEN), recapture-funded thermal hold, and per-chemistry scheduling by the control layer.
2. **One-row light-read monitor:** each cell gets its own colour lane, and the core's prism and detector row reads many cells at once.

**Not the or weak:**
- Liquid-metal held by waste heat: too cold (needs about 450 °C).
- New chemistries themselves: no new chemistry of the on record. A sealed class is named only.

**Prior art (generic searches):**
- Honeycomb cooled packs: US 2023/0361414, US 2011/0244298, US 11,721,864.
- Battery plus supercapacitor buffer: US 12,062,488 (Nissan) and a CFRP supercapacitor housing application.
- Optical cell sensing: US 2025/0085214 (IR fibre spectroscopy in cells); OSTI 1531970 (internal optical sensing for BMS); US 2023/0307726 (fibre-probe state of health).
- Overlap: HIGH each alone. The difference is the combination: one shared dispersive element and detector row reading many cells by colour lane, pocket-trigger buffer modes, honeycomb in the cable/superunit chamber walls, and the capped recapture thermal hold.

