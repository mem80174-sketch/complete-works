# CPU, qubit, space and media: newest open problems for project (rebuilt  18 Nov 2026)

[Chat quote omitted]

Asked verbatim 18 Nov: "Then ask questions again". Your 18 Nov pick of the 28 new joins is recorded (inventor pick). Your ask to "... plus any new questions" is done here: the nine are kept with all bullets, results are added below each, and new questions follow.

Results behind these: `FULL-REPORT-REDO-2026-11-18.md` (with PDF), `HEATING-COOLING-MEDIA-2026-11-18.md`, `REDO-ALL-INVENTIONS-2026-11-18.md`.

## The original nine problems (1 to 9f), with what the redo adds

**1. P1 Core.** How would you have your core fetch an instruction, know what it means, and run it?
   Your pieces nearest: the optical memory link into the processor, HoldGate, TwinPath, the early gate, the activity signal. Narrower: the feed path is covered. Decode and run are open.
   Redo result: cooling and power around a core are covered, and the media pass lets a core package carry more heat (class MA +31 percent today). Decode and run are still open.

**2. P2 Math unit.** How would your chip add, subtract and compare numbers while using little power?
   Nearest: the same-or-different bit test, the different arrival times of a 0 and a 1, the early gate. Open. Only a same-or-different test exists.
   Redo result: nothing new. Still open.

**3. P3 Cache levels.** How many levels of fast memory do you want near the core, what lives in each, and what decides what stays?
   Nearest: the latch, the tower, the three placements, 1, 2, 4 or up to 48 towers. Narrower: levels by placement can be built from your pieces. The rules are open.
   Redo result: the level counts per placement are unchanged. Rules still open.

**3b. P3 Registers.** What should hold the numbers the core is working on right now?
   Nearest: HoldGate holds. Open.
   Redo result: nothing new.

**4. P4 Core clock.** What keeps every part of the core in step? Does your core need a beat at all?
   Nearest: the common timing reference, the early gate, pulsed light, shutters, bounces. Narrower: timing for your links is covered. A core clock is open.
   Keys pass : a mechanical or MEMS beat can be a slow reference (Hz to MHz) with electronics multiplying it, but it cannot be the core clock (ceiling about 1.9e8 events per second). See 41.
   Redo result: nothing new.

**5. P5 Fan space.** Is there any use for that space that is not on either list below?
   Already in your drafts (claim 197 and §31): Pump or micro-assist in the freed fan volume; Heat-to-energy path in the freed volume; Power or charge the top piece; Extra tower or lane in the freed volume; Shutter, cycler or flood gate in the freed volume; Outboard insulation blocks in the freed volume. New joins from your own words (your pick, Nov 18 - inventor pick Nov 18): Battery or storage device in the freed volume; Heat store and heat-and-power loop in the freed volume; Magnetic shielding in the freed volume; A coil next to a pump to harvest power from moving or changing fields; A finned condenser or radiator extension in the freed volume; A foil or space-blanket cover that holds heat where it helps, from your words. Nearly closed.
   Redo result: the freed fan volume can hold a heat store (sodium acetate in foam, 506 J/cm3) or a heater pack; this joins your picks.

**6. P6 Qubit.** What would you make that holds a 0 and a 1 at once without being disturbed?
   Nearest: none. Your two-path split routes by bit value. It is not a qubit. Open. Nothing of yours is here.
   Redo result: nothing of yours here; nothing new.

**7. P7 Quantum errors.** How would you catch and fix errors in a qubit?
   Nearest: none. Your fault tolerance is classical. Open.
   Redo result: none.

**8. P8 Cold fridge.** How would you make cooling near absolute zero smaller or cheaper?
   Nearest: cold-running latches, warm-side pumps, a cold space-facing site, a fibre-ice cold store. Narrower: warm side is covered. The cold stage is open.
   Redo result: the cold stage is still open. Cold-side media (ammonia, CO2) exist but need a cryo stage that is not yours.

**9a. P9a Quantum control and readout.** Which part of the link between the warm rack and the cold system should be yours?
   Nearest: your control paths, HoldGate, gating, the early gate. Covered as a use. What is yours to add is open.
   Redo result: none.

**9b. P9b Quantum timing.** Where should your common timing reference come from?
   Nearest: the latch that lines paths up to one reference. Open.
   Redo result: none.

**9c. P9c Quantum memory.** Do you want to store a quantum state, and what would hold it?
   Nearest: none. HoldGate holds a classical bit. Open.
   Redo result: none.

**9d. P9d Photon sources and detectors.** Do you want your own sources or detectors for single photons or photon pairs, and what kind?
   Nearest: your gated classical sources and your detector plus latch. Open.
   Redo result: none.

**9e. P9e Quantum sensing.** What would you sense, and how would your pieces read it?
   Nearest: your data path and gating. Open.
   Redo result: none.

**9f. P9f Secure links.** Do you want a link that can tell when someone listens, and how would it know?
   Nearest: your path monitor. It is not a quantum key link. Open.


## New problems from this pass
   Redo result: none.

## From the space pass (10 to 21), kept or dropped

**10. Shutters and cycler.** How many cycling elements per tower or tile, how many lens strengths, how big, and where do they sit?
   Nearest: your eye-test-machine words (17 Nov), the early gate, the shutters. No sizes exist. Open.

**11. Flood gates.** How many gravity gates per cooling loop, how big, and what do they hold back (gas, liquid, solid, powder)?
   Nearest: your 17 Nov words, the nautilus coolant path. Open.

**12. Magnets and shielding.** Which of your four magnet uses do you want first, how big, and where (lasers, pumps, power lines)?
   Nearest: your 17 Nov 1:25 to words. Open.

**13. Freed fan space.** What should the freed volume hold, and how big is it for each package size?
   Nearest: your 17 Nov words, claim 197 uses. The volume is not measured. Open.

**14. Latch cell size.** How small can one HoldGate latch be, and does it have to fit inside one lane's cell at 40, 30 and 20 um pitch?
   Nearest: the latch energy (0.005 pJ/b). No cell area exists in your files. Open.

**15. Lanes that move together.** Do neighbouring lanes change together in real traffic, so one gate could serve a group of them?
   Nearest: per-lane gating (math says one gate per lane when lanes are independent). Not measured. Open.

**17. New slots.** Which of the twelve choices N1 to N12 do you want as real slots (T2.5 rack node, T0 micro, place packs, Ultra level, Gen-3a/b/c and Gen-4a/b labels, per-line area rule, tile ladder, slot-fill hollow core, latch level, gate level, spare-lane level, edge rule)?
   Nearest: your words . Open.

**18. Hollow core in the slot.** Do you want the hollow core sized so the column fills the HBM4-class slot exactly (14.1%), or the bigger saved cores (20% and 30%) that need more footprint?
   Nearest: your 17 Nov "Hollow should help power, speed, heat". Open.

**20. Hot places.** For hot desert and tropics, do you want the cooler-but-costlier setting (chiller or water) as the default pack, or the efficiency setting (about half the speed)?
   Nearest: your place-and-climate words. Open.

**21. Spare lanes.** Do you want the area for spare lanes charged in every build (5% C and P, 20% M), which makes 13 saved builds need more endpoint area?
   Nearest: pick A6 (partly failed tower as a lower tier). Open.

**Dropped (answered or now covered):** 16 *Places with no screen yet* is covered by the gap screens (Moon, planets, shock, corrosion, dust, deep sea, radiation, cold start). Remaining places are asked as 34. 19 *Later generations in every place* is covered: Gen-2.5, Gen-3 low/mid/high and Gen-4 low/high were run for every place (saved projections, A). Problem 17 now also covers the Gen-3a/b/c labels.

## New problems from the media, places and gaps pass (22 to 34)

**22. Organic line.** Do you want a named family of plant- and animal-derived pastes, waxes, esters and fibres (beeswax and soy-ester pastes, soy wax, fibre-ice) as one of your cooling-media lines?
   Why it is asked: Your words 'organic for example'. Best organic paste about 6.5 mm2K/W; commodity pastes are known art, so this is a trade-secret line (MC2, MC3).

**23. Boiling fluid for the ceiling.** The ceiling classes (C5 to C7) need a boiling fluid in the cavities. Do you want ammonia (toxic, most heat), propane (flammable), R1233zd (a PFAS-class fluid, below C5), or to keep the ceiling as a goal only?
   Why it is asked: Water and CO2 boiling were found impossible in 150 um cavities. Each fluid needs a hazard review before use (MC1).

**24. Side wrap size.** Do you want the graphite side wrap sized 50 to 100 um (4 to 6 W/K) instead of the 25 um in your drafts (2 W/K)?
   Why it is asked: A sizing option from the media pass; it changes no claim. About +31 percent tower heat today.

**25. Water or dielectric in the cavities.** For the near-term package, do you want passivated water (best, conducts electricity if it leaks) or a dielectric single-phase fluid (about half the heat)?
   Why it is asked: Class MB versus MB-d: 1,123 W versus 525 W per tower.

**26. Heat store and heater.** Which should be the default pack: sodium acetate in foam (best store), copper block (fast and cheap), zeolite (best heater, needs a dry charge), or sodium acetate click-pack (heat on demand)?
   Why it is asked: Choices MC5 and MC10. Practical sodium acetate heat is 20 to 35 percent below the lab value.

**27. Moon and Mars.** Which surface do you want first: Moon equator (long 354-hour night), Moon pole (cold shadow, warm ridge), or Mars (thin gas, weak convection)? Do you want regolith burial for Moon modules as an insulator (it is not a radiator)?
   Why it is asked: Screens are done (gap table). Choices MC6 and MC12.

**28. Shock and seismic.** Do you want powder-damping cells and gel mounts as the standard shock and seismic pack?
   Why it is asked: Powder damping is best in every case tested; the solder-ball margin falls to 1.6 only at 2,000 g pyroshock (MC7).

**29. Salt air, humidity and dust.** Do you want a sealed dry case with desiccant and a hermetic seal as the rule for corrosion places, with an outside radiator instead of air filters for dust?
   Why it is asked: Silicone seals let in 77 g of water over 15 years (0.31 kg desiccant); epoxy 3.9 g; hermetic none (MC8).

**30. Deep sea.** For deep modules do you want an oil-filled pressure-compensated case (thin 3 mm wall, oil thickens 9 times at 11 km) or a sealed steel cylinder (18, 85 or 482 mm wall at 1, 4 or 11 km)?
   Why it is asked: Foam glass crushes near 100 m (MC9).

**31. Cold start.** For winter and polar places do you want potassium formate in the loop (the only coolant that stays liquid to -45 C; none survive -55 C) plus a heat-on-demand pack, or a drain-back loop?
   Why it is asked: MC10. Warm-up pack sizes are in the gap table.

**32. Recipes: trade secret or patent.** Should paste, gel and powder recipes stay trade secrets under NDA, or do you want counsel to look at any of them for protection?
   Why it is asked: Nothing is sent to counsel without your OK. Recipes are held as trade-secret options.

**33. Tiers T1 to T3.** Do you want the saved T1, T2 and T3 builds re-opened one by one with the new media, for cost and size (they are not heat-limited, so speed will not change)?
   Why it is asked: Honest limit of this pass.

**34. Limit of 'all the climates n space'.** Do you also want screens for lightning and electrical storms, fire and wildfire smoke, flood and tsunami, and hail or ice loading?
   Why it is asked: Not yet screened. Gap list, section 7.2 of the full report.




<!-- PASS3-BEGIN (keys, locks, clocks; added  18 Nov 2026) -->
## New problems from the keys, locks and clocks pass (35 to 46)

**35. What should rotating parts pass?** Heat only beats a plain copper bar at big sizes, while light, coolant and timing are where rotation is useful. Of heat, coolant, light, power and timing, which one do you most want overlapping rotors to pass?
   Why it is asked: Sims X1 to X4.

**36. Which rotating set first?** Do you want us to open first the aperture stack (slow burst gate and cycler), the coolant gear pump, the heat wheel in the freed fan volume, the slow regulator clock, or the magnet-coupled pairs?
   Why it is asked: Order of work.

**37. Three in a triangle, spinning.** For the three rotors in a triangle (and the triangle spinning), do you want them meshed (needs an even ring or a sun gear) or at different heights overlapping without teeth? And what rides along: light, heat or coolant?
   Why it is asked: Odd rings lock up in one plane (KC1, KC10).

**38. Layers or gears.** Do you prefer overlapping layers (no teeth, no wear from meshing) or true meshing gears (pumping flow multiple but wear)?
   Why it is asked: Choice KC1 vs KC3.

**39. Size band.** Which size band do you want to focus on: micro (3 mm and under, light, apertures, regulators only), mid (10 to 30 mm pumps and gates), or macro (0.1 to 0.3 m wheels and conveyors)?
   Why it is asked: Heat passing only pays at macro size.

**40. Bearings and life.** Do you accept contactless bearings (gas, magnetic, flexure) for anything that turns for years, or rubbing parts at low speed (about 13 to 127 rpm-years)?
   Why it is asked: Bearing life is the limit on continuous rotation.

**41. Core clock (updates 4).** A mechanical beat cannot be the core clock (ceiling about 1.9e8 events per second). Is a slow mechanical or MEMS reference with electronics multiplying it acceptable for P4, or do you want the core to need no beat at all?
   Why it is asked: P4 stays open; this narrows it.

**42. Heat wheel and gas.** In the freed fan volume do you want a gas heat wheel (not for vacuum) or a sealed liquid or solid-pocket carrier for sealed and space builds?
   Why it is asked: KC2 and KC11.

**43. Moon, Mars and orbit.** For vacuum places do you want dry-film (MoS2) rubbing parts, contactless bearings, or no rotating parts at all? And for timing, the balance wheel instead of a pendulum?
   Why it is asked: Pendulum fails in zero g and is weak on the Moon.

**44. Pump efficiency.** Do you want the near-term numbers rebuilt with a pump efficiency you choose, or keep the 10 W hydraulic cap and the disclosed sensitivity (water class down 15 to 18 percent at 0.25)?
   Why it is asked: The only place the pass moved earlier results.

**45. Key hierarchy.** Do you want master-key style access and tamper levels on special variants (K32 idea)?
   Why it is asked: KC12.

**46. Existing art.** Gear pumps, heat wheels, rotary joints, MEMS motors, escapements and magnetic gears are all known. Do you want counsel to look at which parts, if any, are claimable?
   Why it is asked: Nothing is sent to counsel without your OK.


<!-- PASS3-END -->

Rules that still hold: the ideas stay the; any answer is logged verbatim with the date; nothing is filed, sent, paid or shared; military stays generic and held for counsel; trade secrets stay under NDA; nuclear stays separate; HoldGate and TwinPath are classical.
