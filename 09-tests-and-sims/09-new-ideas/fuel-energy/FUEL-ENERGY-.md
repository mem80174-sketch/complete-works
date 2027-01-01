# Fuel and energy sweep for the multi-section spider / superstructure (#305) — 

PRIVATE. (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed or bought.
Numbers are first-order public orders for 2025–26, with prices varying by region and month. Unknowns are marked needs_sim.

The words (verbatim): "."

## Setup

- One energy section is a road-legal hybrid section (F4): 17.7 / 19.2 / 20.5 t payload and about 100 m³ of space.
- It carries its tank or pack and a 300 kW converter. It sends power to the other sections through the superlink (#264/#286).
- "Usable" means electric or shaft work after conversion.
- Range is the distance that energy would drive one 36 t rig (1.6 / 1.3 / 1.1 kWh per km).
- Build hours assume a 400 kW average site load for a 6-section factory.

## Usable MWh per section (worst / mid / best), range, build hours, cost

| Option | Usable MWh | Range km (mid) | Build h at 400 kW (mid) | $ per kWh of work (mid) | US supply | International |
|---|---|---|---|---|---|---|
| Diesel (ULSD / JP-8 class) | 46.4 / 66.9 / 81.4 | 51,426 | 167 | 0.24 | everywhere | everywhere; NATO single-fuel (JP-8/F-34) in military |
| Renewable diesel (HVO, drop-in) | 47.6 / 68.5 / 83.5 | 52,722 | 171 | 0.34 | mostly CA / Pacific NW / some Midwest | EU, Nordics wide; limited elsewhere |
| Biodiesel B100 | 39.2 / 56.9 / 69.5 | 43,761 | 142 | 0.32 | Midwest blends common; B100 limited; cold-flow limits | EU/Brazil/Indonesia blends |
| CNG 250 bar (Type IV) | 7.1 / 13.9 / 23.9 | 10,670 | 35 | 0.18 | ~800 public stations + pipeline gas | Asia/S. America common; EU moderate |
| LNG | 35.1 / 54.6 / 72.5 | 42,034 | 137 | 0.19 | ~50 truck stations; boil-off 0.3–1%/day | China, EU corridors |
| Hydrogen 700 bar + fuel cell | 11.1 / 16.5 / 23.0 | 12,680 | 41 | 1.0 | ~50 retail (CA, light-duty), few heavy-duty | Japan, Korea, Germany; thin |
| Liquid hydrogen + fuel cell | 14.8 / 24.0 / 35.3 | 18,443 | 60 | 1.0 | very few; boil-off | very few |
| Ammonia (ICE or cracker + FC) | 12.3 / 17.3 / 23.1 | 13,279 | 43 | 0.37 | ag distribution wide (Midwest); no vehicle fueling; toxic | ports (ship bunkering pilots) |
| Methanol | 21.6 / 29.4 / 37.8 | 22,640 | 74 | 0.31 | chemical supply; few fueling points | China wide; ports (ship bunkering) |
| LFP battery | 1.77 / 2.55 / 3.38 | 1,963 | 6 | 0.25 | grid/MCS charging; long life; safe; constant mass | China leads cell supply; EU/US growing; tariffs and FEOC rules matter (US) |
| NMC battery | 2.37 / 3.23 / 4.32 | 2,486 | 8 | 0.25 | higher energy; more fire risk; cobalt/nickel supply | China leads cell supply; EU/US growing; tariffs and FEOC rules matter (US) |
| Sodium-ion battery | 1.33 / 1.85 / 2.6 | 1,423 | 5 | 0.25 | cheap, cold-tolerant, no lithium; US supply small | China leads cell supply; EU/US growing; tariffs and FEOC rules matter (US) |
| LTO battery | 0.94 / 1.23 / 1.54 | 946 | 3 | 0.25 | very high power, cold, 10k+ cycles; low energy | China leads cell supply; EU/US growing; tariffs and FEOC rules matter (US) |
| Solid-state (emerging) | 2.96 / 4.42 / 5.64 | 3,402 | 11 | 0.25 | not at heavy-duty scale yet (needs_sim / availability) | China leads cell supply; EU/US growing; tariffs and FEOC rules matter (US) |

## Hybrids (85% fuel system + 15% LFP buffer, genset at its best point, plus the recapture loops)

| Hybrid | Usable MWh (w/m/b) | Range km (mid) | Build h (mid) |
|---|---|---|---|
| Diesel (ULSD / JP-8 class) + LFP buffer hybrid | 41.4 / 67.9 / 99.0 | 52,258 | 170 |
| Renewable diesel (HVO, drop-in) + LFP buffer hybrid | 42.4 / 69.6 / 101.5 | 53,568 | 174 |
| Biodiesel B100 + LFP buffer hybrid | 35.0 / 57.9 / 84.5 | 44,517 | 145 |
| CNG 250 bar (Type IV) + LFP buffer hybrid | 6.6 / 14.4 / 29.5 | 11,094 | 36 |
| LNG + LFP buffer hybrid | 31.3 / 55.6 / 88.2 | 42,772 | 139 |
| Hydrogen 700 bar + fuel cell + LFP buffer hybrid | 10.3 / 17.3 / 28.7 | 13,300 | 43 |
| Liquid hydrogen + fuel cell + LFP buffer hybrid | 13.6 / 25.0 / 43.8 | 19,202 | 62 |
| Ammonia (ICE or cracker + FC) + LFP buffer hybrid | 11.0 / 17.6 / 28.2 | 13,572 | 44 |
| Methanol + LFP buffer hybrid | 19.4 / 30.1 / 46.3 | 23,184 | 75 |

How the hybrids are modelled:
- The part-load gain is 5 / 15 / 30%, banded below public hybrid-genset reports of 20–50% at low load. Fuel cells are already efficient at part load, so their hybrid gain here is overstated.
- The recapture add-on is 2 / 6 / 12%. It comes from lowering cranes, braking and the flyback recapture pick #21, and it is capped by losses, so there is no over-unity. The recapture check passes.

## What it means

- **Most energy per section:** diesel and renewable diesel (HVO) win by far, at about 67–70 MWh usable (mid). With a battery buffer at changing site loads, that reaches about 68–70 MWh, and up to about 100 MWh in the best case.
- **Next best:** LNG at about 55, then methanol at about 29.
- **Gaseous fuels are weak per section:** hydrogen (16–24), ammonia (17) and CNG (14). Their tanks are heavy or bulky.
- **Batteries:** only about 1.2–4.4 MWh per section (LFP about 2.6), which is about 6 h of building at 400 kW. They are best as a buffer, for silent or indoor work, for peak power and for regen, or when a grid or MCS charger is on site.
- **Cost per kWh of work (mid):** CNG and LNG about $0.18–0.19, diesel $0.24, grid-charged batteries about $0.25, HVO $0.34, H2 about $1.00.
- **Pick #26 (tank as counterweight):** a battery section keeps the same mass all day, so it is the steadiest counterweight. A diesel section loses about 2.2 t for every 10 MWh of work, so top it up with water ballast or keep a reserve.
- **Pick #29 (corner space):** weight is the limit for liquid fuels and batteries, so the corner space only helps gaseous fuels (CNG/H2).
- **the energy pieces** (stores, converters, recapture loops beyond the banded add-on) are needs_sim. They are left out of the numbers rather than guessed.

## Best combos by tier (regraded : C < M < P — C least, M middle, P best; listed C, M, P; P at any scale)

The words: "."; .

- **C (Commercial), base:**
  - One energy section with a diesel/HVO-capable genset plus an LFP buffer.
  - Grid or MCS charging up to about 100 kW where the site has it.
  - In the mid case, one section runs a 6-section build for about 170 h.
- **M (Military), middle:**
  - Two energy sections with a JP-8/diesel multi-fuel genset plus LFP (or LTO for cold and high power): one fuel everywhere, batteries for silent watch, swap convoys (#31).
  - Grid or shore power up to about 500 kW.
  - Avoid hydrogen and ammonia (logistics, hazards).
  - Advanced or dangerous M items stay in secrets and are named only . Counsel/export flag for any defense sale.
- **P (Private), best, at any scale (estate, island, port, largest builds):**
  - Two or more energy sections with an HVO/diesel hybrid plus LFP or Na-ion (Na-ion where cold or cheap).
  - The full solar set: fold-outs, a 2 MWp site array, and the roofed ring (#33), plus small wind.
  - Grid/MCS up to about 1.5 MW, swap (#31), waste heat (#32), and the LFP counterweight (#30).
- **All tiers:** drive the road legs on the tractor's own fuel. The energy sections are for building on site and for site moves.

## The declined walker kit (#28): what the "small gain" was

- It gave +3.6% fleet payload for 6 sections (115.2 → 119.3 t), but site moves are slower.
- It is declined at and kept on record as declined.

## Sealed new choices #30–#32 (not picked; the tsunami run uses #40 and up)

- #30 Use a battery section as the pick #26 counterweight, because its mass stays constant. The fuel section gets water-ballast top-up.
- #31 Swap energy sections: drop a used tank or pack section and pick up a full one, like a trailer swap. This gives refuelling without stopping work.
- #32 Route genset waste heat (30–50% of the fuel) to site heat or drying through the recapture loops. It counts as heat, not extra work.

Files: fuel_sweep.py, FUEL-SWEEP--RESULTS.json.

---

# Addendum: buyer options menu and best combos with picks #30–#32

 (America/Los_Angeles). PRIVATE. Nothing filed or bought.
Numbers are first-order public orders. All cases assume a 6-section build running at 400 kW average, which needs 9.6 MWh per day. Cases are worst / mid / best.

The words (verbatim): "." Picks #30, #31 and #32 are now tagged "picked ".

## Options menu

| Option | Size (w/m/b) | Energy (w/m/b) | Build hours | $/kWh (w/m/b) | Best-fit buyer (Commercial / Military / Private) |
|---|---|---|---|---|---|
| Solar fold-out panels, 1 section | 42 / 84 / 125 m² | 19 / 66 / 151 kWh/day | 0.05 / 0.16 / 0.38 h/day | 0.2 / 0.1 / 0.06 | all tiers as a top-up; Military for silent watch |
| Solar fold-out, 6 sections | 252 / 504 / 750 m² | 114 / 396 / 906 kWh/day (1.2 / 4.1 / 9.4% of need) | — | as above | top-up only; area-limited |
| Solar site array (carried in) | 0.5 / 1.0 / 2.0 MWp; 3000 / 5700 / 11000 m²; 2 / 3 / 6 sections to carry | 1.2 / 3.7 / 10.4 MWh/day | 2.9 / 9.3 / 26.1 h/day | 0.15 / 0.08 / 0.05 | Commercial (sunny, long builds); Private; Military fixed bases |
| Solar on the roofed hex ring (sealed #33) | 678 m² | 211 / 452 / 773 kWh/day | ~1 h/day | ~0.10 | Commercial and Private with pick #27 roof |
| Small wind (10 kW trailer turbines) | 4 / 6 / 10 units | 0.1 / 0.29 / 0.72 MWh/day | 0.2 / 0.7 / 1.8 h/day | 0.35 / 0.2 / 0.12 | windy rural Private / Commercial; small share |
| Grid / shore / MCS charging | 100 / 500 / 1500 kW | 2.4 / 12.0 / 19.2 MWh/day | 6.0 / 24 / 24 h/day | 0.3 / 0.18 / 0.1 | Commercial at grid or port sites (shore power); Private |
| Swap-out energy sections (#31) | 1 swap = 1 section | LFP 1.77 / 2.55 / 3.38 MWh; diesel 46.4 / 66.9 / 81.4 MWh per swap | LFP needs 5.4 / 3.8 / 2.8 swaps/day | as the energy carried | Military convoys; Commercial fleets |
| Diesel (ULSD / JP-8 class), 1 section | — | 46.4 / 66.9 / 81.4 MWh | 116 / 167 / 204 h | 0.37 / 0.24 / 0.18 | all; Military (single fuel) |
| Renewable diesel (HVO, drop-in), 1 section | — | 47.6 / 68.5 / 83.5 MWh | 119 / 171 / 209 h | 0.53 / 0.34 / 0.26 | Commercial/Private with low-carbon goals (CA/EU) |
| LNG, 1 section | — | 35.1 / 54.6 / 72.5 MWh | 88 / 137 / 181 h | 0.3 / 0.19 / 0.12 | Commercial on gas corridors |
| Methanol, 1 section | — | 21.6 / 29.4 / 37.8 MWh | 54 / 74 / 95 h | 0.5 / 0.31 / 0.19 | Commercial near ports/chemical supply |
| Hydrogen 700 bar + fuel cell, 1 section | — | 11.1 / 16.5 / 23.0 MWh | 28 / 41 / 57 h | 2.0 / 1.0 / 0.45 | niche: H2 hubs, zero-emission mandates |
| Ammonia (ICE or cracker + FC), 1 section | — | 12.3 / 17.3 / 23.1 MWh | 31 / 43 / 58 h | 0.57 / 0.37 / 0.25 | niche: ag/port sites; toxic, trained crews only |
| LFP battery, 1 section | — | 1.77 / 2.55 / 3.38 MWh | 4 / 6 / 8 h | 0.45 / 0.25 / 0.12 | all; best counterweight (#30) |
| NMC battery, 1 section | — | 2.37 / 3.23 / 4.32 MWh | 6 / 8 / 11 h | 0.45 / 0.25 / 0.12 | weight-limited Commercial |
| Sodium-ion battery, 1 section | — | 1.33 / 1.85 / 2.6 MWh | 3 / 5 / 7 h | 0.45 / 0.25 / 0.12 | Private / cold sites; cheap |
| LTO battery, 1 section | — | 0.94 / 1.23 / 1.54 MWh | 2 / 3 / 4 h | 0.45 / 0.25 / 0.12 | Military / cold, high power |
| Solid-state (emerging), 1 section | — | 2.96 / 4.42 / 5.64 MWh | 7 / 11 / 14 h | 0.45 / 0.25 / 0.12 | later (needs_sim / availability) |
| Diesel (ULSD / JP-8 class) + LFP buffer hybrid, 1 section | — | 41.4 / 67.9 / 99.0 MWh | 103 / 170 / 247 h | as its fuel | the default energy section, all tiers |
| Renewable diesel (HVO, drop-in) + LFP buffer hybrid, 1 section | — | 42.4 / 69.6 / 101.5 MWh | 106 / 174 / 254 h | as its fuel | the default energy section, all tiers |
| LNG + LFP buffer hybrid, 1 section | — | 31.3 / 55.6 / 88.2 MWh | 78 / 139 / 220 h | as its fuel | the default energy section, all tiers |
| Methanol + LFP buffer hybrid, 1 section | — | 19.4 / 30.1 / 46.3 MWh | 48 / 75 / 116 h | as its fuel | the default energy section, all tiers |

## Picks #30–#32 in numbers

- **#30 battery counterweight:** 17.7 / 19.2 / 20.5 t of constant mass. It also stores daytime solar and runs 4.4 / 6.4 / 8.4 h of night work at 400 kW.
- **#31 swap-out sections:** one diesel swap covers about 7 days at 400 kW (mid). LFP needs about 4 swaps a day, so batteries alone only suit grid or charging hubs nearby.
- **#32 waste heat:** a diesel section gives about 32 / 55 / 68 MWh of useful site heat (drying, curing, shelter). This counts as heat, not extra work, so the recapture rule is kept.

## Best combos (share of the 9.6 MWh/day covered by sun, wind or grid, worst / mid / best; regraded , C < M < P)

- **C sunny site:** fold-outs + 0.5 MWp array + LFP counterweight (#30) + diesel/HVO hybrid → 13% / 24% / 37% (1.3 / 2.3 / 3.5 MWh/day).
- **C grid site:** 100 kW grid + fold-outs + LFP counterweight + diesel/HVO hybrid → 26% / 29% / 34% (2.5 / 2.8 / 3.3 MWh/day).
- **M sunny site:** fold-outs + 1 MWp array + roofed ring (#33) + LFP/LTO counterweight + JP-8 multi-fuel hybrid + swap (#31) + heat (#32) → 28% / 48% / 72% (2.7 / 4.6 / 6.9 MWh/day).
- **M grid site:** 500 kW grid + fold-outs + LFP/LTO counterweight + JP-8 hybrid backup → 100% / 100% / 100% (9.6 MWh/day). Headroom is about 1.25x of the 400 kW build.
- **P sunny site:** fold-outs + 2 MWp array + roofed ring (#33) + small wind + LFP/Na-ion counterweight + HVO hybrid + swap (#31) + heat (#32) → 53% / 90% / 100% (5.1 / 8.6 / 9.6 MWh/day).
- **P grid site:** 1.5 MW grid/MCS + fold-outs + roofed ring + LFP/Na-ion counterweight + HVO hybrid backup → 100% / 100% / 100%. Headroom is about 3.75x, so P can run builds up to about 1.5 MW, the largest sizes.
- In every case the rest comes from the hybrid fuel section.
- Order check: C ≤ M ≤ P in every case (asserted in options_.py). The old grading is kept in OPTIONS--RESULTS.json under BEST_COMBOS_pre_.

## Honest limits

- **Solar on the sections is area-limited:** 6 sections with fold-outs cover only about 2–8% of a 400 kW build.
- **Real solar help needs a carried-in site array:** 1 MWp, about 5,700 m² and 3 sections to carry, covers about 40% (mid), and more on sunny sites. Night work runs from the #30 battery.
- **Wind:** small trailer turbines add 1–7%.
- **Grid:** 500 kW or more of grid power can cover everything.
- **Private builds** run at any scale. Smaller P builds get higher percentages. The P grid option carries builds up to about 1.5 MW.
- **the stores and converters** are still needs_sim and are not counted.

## New sealed choice (not picked)

- #33: put solar panels on the pick #27 roof over the hex ring (678 m², about 0.2–0.8 MWh/day), so the roof is also an array.

Files: options_.py, OPTIONS--RESULTS.json.
