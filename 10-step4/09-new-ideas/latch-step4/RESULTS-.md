# Step-4 run: self-moving latches, levers and flaps in every material

PRIVATE.. Sole inventor the project. Nothing filed, sent or paid. Secrets and nuclear: named only.

The words (verbatim): "."

## Plain summary

- **Worth it, mainly for efficiency, speed and fewer parts, not as a power source.**
- **Biggest honest win:** latches that hold in either position without power (snap-through, bistable or magnetic detent) replace held coils, solenoids and always-on gates. A held coil burns power the whole time; a bistable latch spends energy only when it switches.
- **Self-moving levers** (bimetal or shape-memory) open, close or strike using heat that is already there:
  - coolant bypass and pocket-store release;
  - striking the flint, ferrocerium or piezo spark source (ties to);
  - an optical shutter in the core's light path, as a zero-hold HoldGate.
- **Flexures** (one-piece compliant levers) replace pin, bushing, spring and clip with one part. They have no sliding wear, and life is OPEN.
- **Flow flaps** give only milliwatts. They count as gain only in exhaust or waste flow; in fan-driven supply flow the net is negative. They suit powering sensors.
- **Levers never add energy:** they trade force for travel (Lean `lever_work`).

## No-misses counts

- Messages checked: 2272 (through).
- Messages mentioning latches, levers, flaps, snaps, contacts or self-moving parts: 46 (listed in LATCH-.json).
- New since:,.
- New knobs: 10. Pairs: 2920 (10 knobs × 269 rows, plus core A, converter Z, the energy routes, the 11 spark/own-power knobs and the 9 battery levers). Skipped: 0.
- Physics flags: 60. These come from 6 rows whose wording sounds like over-unity, flagged once for each of the 10 knobs. They are not fresh problems; the ledger stays.
- Also fixed: the message loader now reads my log-format entries, so and are included.

## Knobs (each tagged to the words)

| Knob | What | Source |
|---|---|---|
| HLATSNAP | snap-through / bistable member, holds each state with zero holding energy |; #9 HoldGate latch, #61–63 pocket triggers |
| HLATBIMET | bimetal or shape-memory lever that moves itself with heat |; heat trigger |
| HLATREED | reed / contact latch: touch closes a path (light, power, coolant) | "touch in various ways" |
| HLATFLAP | flow-driven flap / flutter in exhaust air or coolant | "flap" |
| HLATFLEX | flexure / compliant one-piece lever replaces hinges, pins, springs | "use less parts or moving parts" |
| HLATMAG | magnetic latch / detent | "metal"; the magnets idea (sweep 6 screen) |
| HLATPIEZO | piezo-flap: flap bends a piezo layer into a local store |; HSPARKPIEZO |
| HLATRATCH | ratchet / one-way pawl: one-way release, step storage |; #61–63 |
| HLATSPARK | latch strikes the spark source (thermal snap → flint/ferro/piezo) | "included with the flint" |
| HLATLEVER | lever ratio trades force for travel (no energy gain) | "levers" |

## Materials and principles (all mats)

- Metals and alloys: spring steel, beryllium copper, phosphor bronze; bimetal strip (Fe-Ni with brass or steel); nickel-titanium and copper-based shape-memory alloys; magnets (ferrite, NdFeB); amorphous metal.
- Polymers: PEEK, polyimide and acetal flexures; shape-memory polymers; PVDF piezo flaps.
- Composites: carbon-fibre (the sweep item 2) snap shells; glass-fibre flexures.
- Ceramics and crystals: PZT and AlN piezo flaps; silicon MEMS bistable beams.
- Liquids, gels and phase-change: wax-pellet actuators (thermostat type); liquid metal as a self-healing contact .
- The sealed media and the nuclear class: named only.

Principles covered: snap-through and bistable, bimetal and shape-memory, reed and contact, flutter and flow flaps, flexure and compliant, magnetic latch, piezo flap, ratchet and pawl, lever ratio.

## Sims (worst / mid / best; (A) = bracket, not data)

| Sim | Worst / mid / best | The counter |
|---|---|---|
| L1 bistable latch vs held solenoid/coil: energy over 1 h with N switches (E_sw=1 J (A), hold 0.2/0.5/1 W (A)) | N=10: 10 J vs 720 J / N=100: 100 J vs 1800 J / N=1000: 1000 J vs 3600 J (latch still lower) | use pocket-trigger modes to keep N low |
| L2 flap in exhaust air, P=½ρAv³·Cp, A=10 cm², v=2/3/5 m/s (A), Cp=0.01/0.05/0.15 (A) | 0.048 mW / 0.81 mW / 11.2 mW | put flaps only in exhaust; tiny output → sensor power only |
| L3 net if the flap sits in fan-driven flow upstream of parts | negative (fan pays + drag) / ~0 at best / only exhaust/waste flow counts — honest | never in supply flow |
| L4 bimetal/SMA snap: stored spring energy ½kx², k=100/500/2000 N/m (A), x=2 mm | 0.2 mJ / 1 mJ / 4 mJ | the heat swings + refreeze cycles reset it |
| L5 snap energy vs spark ignition need (0.017–0.28 mJ,  F5) | 0.2 mJ ≥ H2 MIE; marginal for methane / 1 mJ: enough for H2/propane/methane spark (via piezo/ferro strike, conversion losses OPEN) / 4 mJ: enough | piezo/ferro strike from the snap |
| L6 SMA actuator work efficiency (public typical, A) | ~1% / ~3% / ~5% — use only as trigger, not bulk work | bimetal where efficiency matters |
| L7 compliant flexure parts count vs pin hinge (pin, bushing, spring, clip) | 4 → 1 / 4 → 1 / 4 → 1 (count only; life OPEN) | — |
| L8 lever | out work = in work − friction / same / ratio trades force for travel; no gain (Lean lever_work) | — |

## Tests, math, Lean

- `Latch.lean` (core only): 14 theorems, clean. It adds latch hold energy = switches × energy per switch, a lever cannot gain work, and a flap gives out no more than it takes from the flow, on top of the 11 earlier theorems.
- Math checks:
  - units: ½ρAv³ in W; ½kx² in J;
  - L2 at 2 m/s: 0.5 × 1.2 × 0.001 × 8 × 0.01 = 0.048 mW (checked by hand);
  - L1: a 0.2 W hold for 1 h is 720 J.

## Best combinations (curated by judgment)

1. **Snap or bimetal latch + spark source + pocket store:**
   - heat that is already there snaps the latch;
   - the snap strikes piezo or ferrocerium, which ignites in the converter Z path or makes a measuring spark;
   - a 1 mJ mid snap covers published ignition minimums.
2. **Bistable optical latch in core A's light path:** a zero-hold gate or shutter for HoldGate (#9) and the pocket triggers (#61–63).
3. **Bistable or ratchet release on the battery-pack buffer and own-power stores** (#267, #269): a one-way, step-wise release with no hold power.
4. **Bimetal coolant bypass flaps in the chamber walls and converter Z body:** self-moving, no motor or sensor; set points OPEN.
5. **Compliant one-piece flexures** for the vehicle and robot arms, cable docks and superunit trays: fewer parts.
6. **Exhaust-only piezo flaps** feeding local stores for sensors (milliwatts).
7. **Magnetic detent latches** for the cable segment docks.

## Prior art (generic search terms only)

| Area | References | Overlap |
|---|---|---|
| Flow flap and flutter harvesters | EP 2953259 (piezo fin in air ducts); US 12,103,434 (piezo flags in a Venturi) | HIGH |
| Piezo flapping fans and flutter cooling | US 10,184,493; US 2026/0096054; US 9,422,944 | HIGH |
| Bistable or latching optical switches | US 8,203,775 (MEMS bistable optical switch); US 6,968,100 (Xerox latching waveguide shuttle) | HIGH |
| Bimetal snap discs and thermal shutters | US 3,852,697; US 2,456,153; US 5,017,954 (bimetal camera shutter with a spring-energy element) | HIGH |
| Snap latch striking a spark source with ledger and pocket-trigger modes, in a computing system | none found | not found (counsel should search deeper) |

**Claim-around:** heat-, light- or flow-moved bistable latch + zero hold + at least one of the uses (pocket-store release, spark strike, light-path gate in the core, coolant bypass in the chamber walls) + the energy ledger.


## add-on: mixed materials, lining, polarization, reversal, diodes

The words (verbatim): "."

| Knob | What | Source |
|---|---|---|
| HLATMULTI | multi-material latch: laminates, bimetal/trimetal, composites, functionally graded layers, any substances |  |
| HLATLINE | latch lined or coated with the pieces: BAs/AlN spreader skins, the coated light channels, liquid-metal self-healing contacts, the sealed media (named only) | "lined with useful things of mine" |
| HLATPOL | polarization: latch flips a polarizer or waveplate to gate or steer light; polarization as an extra lane in the core | "polarization" |
| HLATREV | reversal: bistable state reverses flow, light direction, current or heat (reverse-mode heating #22) | "reverse"; #22 |
| HLATDIODE | diodes: electrical (one-way power to stores), optical isolators/diodes, thermal diodes, mechanical diodes (ratchet, check-flap) | "diodes" |

| Sim | Worst / mid / best | The counter |
|---|---|---|
| L9 series diode loss on a bus (public forward drops: Schottky ~0.3 V, Si ~0.7 V) | 12 V bus, Si: 5.8% / 12 V Schottky: 2.5%; 48 V Si: 1.5% / 48 V Schottky: 0.6% (ideal-diode MOSFET lower, OPEN) | use a latch (zero drop when closed) or an ideal diode at low voltage; put diodes only where one-way matters |
| L10 polarizer gate extinction (public typical ranges, A) | 100:1 / 1000:1 / 100000:1 (OPEN for the parts) | stack two polarizers or use the prism split |
| L11 optical isolator isolation (public typical, A) | 20 dB / 30 dB / 40 dB | — |
| L12 laminated latch (bimetal = 2 layers; trimetal/graded) snap set point | OPEN / OPEN / OPEN — set by layer choice; no invented values | tune with the layer combos |

- **Findings:**
  - Mixed materials are what make self-moving latches work at all: a bimetal is two layers, and graded or trimetal stacks set the snap point.
  - Lining them with the heat spreaders and liquid-metal contacts gives cooler, self-healing contacts.
  - A latch that closes a contact has no diode drop. A series diode costs 0.6–5.8% of the voltage on 12–48 V buses, so latches beat diodes where one-way flow is not needed every instant.
  - Polarization latches give the core a zero-hold light gate and a possible extra lane.
  - Optical isolators stop back-reflection into the sources.
  - Thermal diodes and check-flaps make heat and coolant flow one way.
- **Prior art:** polarization switches, optical isolators, ideal-diode controllers, thermal diodes and laminated bimetals are all public (HIGH alone). What is the is the combination with the zero-hold latch and the pieces.
- **Updated totals:** 4395 pairs, 0 skipped, 15 knobs.

## Checks
- Done after the rebuild; see the PPA-17 README.

## Sealed
- Optional numeric brackets (k, x, Cp, v, hold power, SMA efficiency) are choices C7–C9 in SEALED-OPTIONAL-CHOICES-.md.

