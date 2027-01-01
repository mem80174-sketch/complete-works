# MORNING SUMMARY — 18 Nov 2026 — PRIVATE (one page)

[Chat quote omitted]

## What happened overnight

- **Space pass:** 32 chip parts, 18 places (Moon, Mars, orbit, deep sea and more), gaps and tiers.
- **Redo pass (media):** 125 materials in all forms. Water and CO2 boiling in the tiny tower cavities turned out to be invalid (vapour limit), fixed. Paste is contact-limited, so a new paste is not a big win. Every invention redone smallest to largest with sizes, counts and materials.
- **Keys, locks and clocks pass (this one):** 10 lock principles and 12 clock principles checked; 13 overlap patterns (including 3 in a triangle, and the triangle spinning), 9 sizes from 0.1 mm to 1 m, 6 speeds, 6 media; 15,288 heat rows, 680 aperture rows, 864 pump rows. 43 of 43 new checks pass, and all older suites still pass (25, 35, 27, 44).

## What I found (plain)

- **Overlapping rotors passing heat:** beats a plain copper bar only for big (0.1 to 0.3 m), slow, solid-copper pockets: best 3.8x. Small spinning parts pass almost nothing. A triangle of three spinning is the same as one; a nested 3-in-6 is the best chain.
- **Laser or bit passing:** the best mechanical gate window is about 45 ns (about 4,500 bit times at 100 Gb/s). So aperture stacks make a slow time-slot gate and router, not a bit switch.
- **Pumps:** a 10 to 20 mm gear pump meets one tower's coolant flow. A planetary set multiplies flow only if it can mesh (even rings). Odd rings, such as the triangle, lock up unless the rotors sit at different heights.
- **Heat wheel in the freed fan volume:** about 350 W per 20 K at 0.3 m for 3 W of fan (plan on 85 percent of that). No use in vacuum.
- **Clocks:** the balance wheel works anywhere; the grandfather pendulum fails in zero g and is weak on the Moon. A mechanical beat cannot be the core clock (ceiling about 190 MHz at 1 µm features).
- **One earlier number moved:** if the coolant pump is inefficient (0.25), the near-term water class is 15 to 18 percent lower. Everything else is unchanged.
- **Limits to remember:** bearing wear (13 to 127 rpm-years if rubbing), vacuum needs dry film, dust jams 10 µm gaps, thermal mismatch can exceed the gap. Most of these parts are existing art.

## Best builds (all choices, none adopted)

1. Aperture stack as slow burst gate and cycler (KC4, KC6). 2. Gear pump with buffer (KC3). 3. Heat wheel in the fan volume (KC2). 4. Slow regulator reference (KC5). 5. Counter-rotating pairs and contactless bearings (KC7, KC9).

## Questions waiting for you (answer any, in your own words)

- **35. What should rotating parts pass?** Heat only beats a plain copper bar at big sizes, while light, coolant and timing are where rotation is useful. Of heat, coolant, light, power and timing, which one do you most want overlapping rotors to pass?
- **36. Which rotating set first?** Do you want us to open first the aperture stack (slow burst gate and cycler), the coolant gear pump, the heat wheel in the freed fan volume, the slow regulator clock, or the magnet-coupled pairs?
- **37. Three in a triangle, spinning.** For the three rotors in a triangle (and the triangle spinning), do you want them meshed (needs an even ring or a sun gear) or at different heights overlapping without teeth? And what rides along: light, heat or coolant?
- **38. Layers or gears.** Do you prefer overlapping layers (no teeth, no wear from meshing) or true meshing gears (pumping flow multiple but wear)?
- **39. Size band.** Which size band do you want to focus on: micro (3 mm and under, light, apertures, regulators only), mid (10 to 30 mm pumps and gates), or macro (0.1 to 0.3 m wheels and conveyors)?
- **40. Bearings and life.** Do you accept contactless bearings (gas, magnetic, flexure) for anything that turns for years, or rubbing parts at low speed (about 13 to 127 rpm-years)?
- **41. Core clock (updates 4).** A mechanical beat cannot be the core clock (ceiling about 1.9e8 events per second). Is a slow mechanical or MEMS reference with electronics multiplying it acceptable for P4, or do you want the core to need no beat at all?
- **42. Heat wheel and gas.** In the freed fan volume do you want a gas heat wheel (not for vacuum) or a sealed liquid or solid-pocket carrier for sealed and space builds?
- **43. Moon, Mars and orbit.** For vacuum places do you want dry-film (MoS2) rubbing parts, contactless bearings, or no rotating parts at all? And for timing, the balance wheel instead of a pendulum?
- **44. Pump efficiency.** Do you want the near-term numbers rebuilt with a pump efficiency you choose, or keep the 10 W hydraulic cap and the disclosed sensitivity (water class down 15 to 18 percent at 0.25)?
- **45. Key hierarchy.** Do you want master-key style access and tamper levels on special variants (K32 idea)?
- **46. Existing art.** Gear pumps, heat wheels, rotary joints, MEMS motors, escapements and magnetic gears are all known. Do you want counsel to look at which parts, if any, are claimable?

Still open from before: questions 1 to 34 (the original nine, the space pass, the media pass). They are all in the full list.

Answers are logged word for word. Full list: `CPU-OPEN-PROBLEMS-2026-11-18.md`. Report: `FULL-REPORT-FINAL-2026-11-18.pdf`. Key pass details: `KEYS-LOCKS-CLOCKS-2026-11-18.md`.
