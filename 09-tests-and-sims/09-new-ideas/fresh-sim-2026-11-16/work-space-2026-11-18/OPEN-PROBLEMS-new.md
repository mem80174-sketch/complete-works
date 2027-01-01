# CPU / qubit / space open problems for project (rebuilt 18 Nov 2026)

[Chat quote omitted]

Asked verbatim 18 Nov: "Then ask questions again". Your 18 Nov pick of the 28 new joins is recorded (inventor pick Nov 18). The redo you queued is not started.
Results behind the new problems: `SPACE-AND-RECOMBINE-PASS-2026-11-18.md`, `FULL-REPORT-2026-11-18.md`.

## The old problems (unchanged, 1 to 9f)


**1. P1 Core.** How would you have your core fetch an instruction, know what it means, and run it?
   Your pieces nearest: the optical memory link into the processor, HoldGate, TwinPath, the early gate, the activity signal. Narrower: the feed path is covered. Decode and run are open.

**2. P2 Math unit.** How would your chip add, subtract and compare numbers while using little power?
   Nearest: the same-or-different bit test, the different arrival times of a 0 and a 1, the early gate. Open. Only a same-or-different test exists.

**3. P3 Cache levels.** How many levels of fast memory do you want near the core, what lives in each, and what decides what stays?
   Nearest: the latch, the tower, the three placements, 1, 2, 4 or up to 48 towers. Narrower: levels by placement can be built from your pieces. The rules are open.

**3b. P3 Registers.** What should hold the numbers the core is working on right now?
   Nearest: HoldGate holds. Open.

**4. P4 Core clock.** What keeps every part of the core in step? Does your core need a beat at all?
   Nearest: the common timing reference, the early gate, pulsed light, shutters, bounces. Narrower: timing for your links is covered. A core clock is open.

**5. P5 Fan space.** Is there any use for that space that is not on either list below?
   Already in your drafts (claim 197 and §31): Pump or micro-assist in the freed fan volume; Heat-to-energy path in the freed volume; Power or charge the top piece; Extra tower or lane in the freed volume; Shutter, cycler or flood gate in the freed volume; Outboard insulation blocks in the freed volume. New joins from your own words (your pick, Nov 18 - inventor pick Nov 18): Battery or storage device in the freed volume; Heat store and heat-and-power loop in the freed volume; Magnetic shielding in the freed volume; A coil next to a pump to harvest power from moving or changing fields; A finned condenser or radiator extension in the freed volume; A foil or space-blanket cover that holds heat where it helps, from your words. Nearly closed.

**6. P6 Qubit.** What would you make that holds a 0 and a 1 at once without being disturbed?
   Nearest: none. Your two-path split routes by bit value. It is not a qubit. Open. Nothing of yours is here.

**7. P7 Quantum errors.** How would you catch and fix errors in a qubit?
   Nearest: none. Your fault tolerance is classical. Open.

**8. P8 Cold fridge.** How would you make cooling near absolute zero smaller or cheaper?
   Nearest: cold-running latches, warm-side pumps, a cold space-facing site, a fibre-ice cold store. Narrower: warm side is covered. The cold stage is open.

**9a. P9a Quantum control and readout.** Which part of the link between the warm rack and the cold system should be yours?
   Nearest: your control paths, HoldGate, gating, the early gate. Covered as a use. What is yours to add is open.

**9b. P9b Quantum timing.** Where should your common timing reference come from?
   Nearest: the latch that lines paths up to one reference. Open.

**9c. P9c Quantum memory.** Do you want to store a quantum state, and what would hold it?
   Nearest: none. HoldGate holds a classical bit. Open.

**9d. P9d Photon sources and detectors.** Do you want your own sources or detectors for single photons or photon pairs, and what kind?
   Nearest: your gated classical sources and your detector plus latch. Open.

**9e. P9e Quantum sensing.** What would you sense, and how would your pieces read it?
   Nearest: your data path and gating. Open.

**9f. P9f Secure links.** Do you want a link that can tell when someone listens, and how would it know?
   Nearest: your path monitor. It is not a quantum key link. Open.


## New problems from this pass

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

**16. Places with no screen yet.** Which of these do you want covered: salt air and humid corrosion, dust and sand, deep-sea pressure, a moon or planet surface, radiation dose, shock and seismic, winter start-up below freezing?
   Nearest: sealed enclosures, hermetic ceramic, rad-hard latches (draft), reverse heat mode. Open.

**17. New slots.** Which of the twelve choices N1 to N12 do you want as real slots (T2.5 rack node, T0 micro, place packs, Ultra level, Gen-3a/b/c and Gen-4a/b labels, per-line area rule, tile ladder, slot-fill hollow core, latch level, gate level, spare-lane level, edge rule)?
   Nearest: your words . Open.

**18. Hollow core in the slot.** Do you want the hollow core sized so the column fills the HBM4-class slot exactly (14.1%), or the bigger saved cores (20% and 30%) that need more footprint?
   Nearest: your 17 Nov "Hollow should help power, speed, heat". Open.

**19. Later generations in every place.** Do you want the place study repeated for Gen-2.5, Gen-3 and Gen-4 (saved projections, not proven)?
   Nearest: your 16 Nov "optimize for each place and climate". Open.

**20. Hot places.** For hot desert and tropics, do you want the cooler-but-costlier setting (chiller or water) as the default pack, or the efficiency setting (about half the speed)?
   Nearest: your place-and-climate words. Open.

**21. Spare lanes.** Do you want the area for spare lanes charged in every build (5% C and P, 20% M), which makes 13 saved builds need more endpoint area?
   Nearest: pick A6 (partly failed tower as a lower tier). Open.

Rules that still hold: the ideas stay the; any answer is logged verbatim with the date; nothing is filed, sent, paid or shared; military stays generic and held for counsel; trade secrets stay under NDA; nuclear stays separate.
