# SKIPPED-AND-LOW-RANKED 

Pairs skipped for volume or budget: **0** of 7,030,452 (all scored both ways). Combinations cycled back: **0 needed**, because everything was scored the first time.

## Tested badly (kept on the list with scores; lesser versions kept as modes)

| Sim | Worst / mid / best | Verdict |
|---|---|---|
| am_ane_harvest_ | 2.5e-07 / 2.5e-05 / 0.00063 | FAIL for power (1e-7 to 6e-4 of a thermoelectric). KEPT (recapture rule): as a self-powered heat-flux SENSOR feeding Syldrun cooling timing; trickle r |
| am_cache_capacity_W2_ | 1.011 / 1.062 / 1.176 | SMALL-TO-MODERATE: 1.01-1.18x. Any dense on-package memory gives the same effect; AM is one route, not a unique one. |
| am_motor_shield_ | 0.0 / 0.0 / 0.0 | FAIL as magnets or shields: keep the #23 magnets, #24 shielding, #161 maglev, #172 mag-slide, #244-#246 timed magnets on their current materials. AM r |
| am_read_margin_ | 0.005 / 0.2 / 1.0 | WEAK SPOT: pure-AM readout today is 0.005-0.2x of FM MRAM. HYBRID mode (AM reference/pin layer, FM free layer) keeps full read margin and still remove |
| am_stray_qubit_ | 56.5 / 0.209 / 5.65e-08 | SMALL: even a 1-Gbit FM array 1 mm away gives only ~tens of nT; random arrays give far less. AM helps only field-sensitive qubits at very close placem |
| am_thz_link_ | 12.6 / 3.6 / 1.0 | FAIL today vs the optical links (~5x-70x worse per bit even with generous assumptions). Keep as P-only research mode / sensing, needs_bench; electrica |
| unified_die_yield_ | 33.1 / 3.32 / 1.86 | FAIL for one single die (over the reticle, and DRAM cannot share a logic die); PASS for one PACKAGE / 3D stack with known-good chiplets. Wafer-scale w |

## Lowest combine scores vs the new knobs (scored, not dropped)
89 items score <= 0 against every new knob. Most are filing/fee/tier bookkeeping knobs or rows with no physical overlap. The lowest 40 are:

- INV289: -3.159
- INV020: 0.0
- INV044: 0.0
- INV337: 0.0
- INV356: 0.0
- ACC5: 0.0
- ACC7: 0.0
- EN-APP_PPA-15: 0.0
- EN-APP_PPA-2: 0.0
- EN-APP_PPA-3: 0.0
- EN-APP_PPA-4: 0.0
- EN-APP_PPA-FS-B: 0.0
- EN-APP_PPA-FS-C: 0.0
- EN-APP_PPA-FS-D: 0.0
- EN-APP_PPA-FS-E: 0.0
- EN-APP_PPA-FS-F: 0.0
- EN-APP_PPA-FS-G: 0.0
- INV-020: 0.0
- INV-044: 0.0
- MAT11: 0.0
- MAT2: 0.0
- MAT3: 0.0
- MAT4: 0.0
- MAT5: 0.0
- MAT6: 0.0
- PICK200: 0.0
- HCMPORDER1: 0.0
- HOPTIONS1: 0.0
- HTIERGRADE1: 0.0
- HGPFEE1: 0.0
- HWTCOST1: 0.0
- HWTNATION1: 0.0
- HWTPHASE1: 0.0
- HWTBETTER1: 0.0
- H2PUBLIC1: 0.0
- HFANSTICKFTO1: 0.0
- HTIERS1: 0.0
- HCROSS2: 0.0
- HGPUFILE1: 0.0
- HGPUSECR1: 0.0

## Rows with no direct altermagnet fit (combine only, not skipped)

- #3 Wellspring power and compute campus (PPA-4), incl. "Grid battery blocks (LFP now, sodium-ion next)"
- #5 Swiftforge fab park (PPA-6)
- #14 Ceramics in the inventions
- #15 Sound / frequency / vibration methods
- #16 Vacuum at every level
- #17 Radiator made with the methods
- #19 Angle tuning everywhere related, America/Los_Angeles: using prisms and ang
- #20 Fallback variants, plus US / allies / world supply versions
- #21 Egg, shell and golden-ratio shapes
- #31 Superfluids, supersolids, supergases: invent new or better versions
- #32 Ionization, electrolysis, filaments, adding to or splitting molecules related, 
- #37 Scale every invention down to components and up to full equipment
- #38 Translator / matcher (color-light frequency, sound, flashes, Braille, Roman numerals, golden ratio and pi, maz
- #39 DMZ with keys locked tooth-by-tooth; 1, 2, 3 or more mesh keys
- #50 D1 part 1: a second stack in that spot
- #53 D1 part 4: QR codes and the concept behind them, plus tweaks from the things
- #54 D1 part 5: short-lived temps that vanish or fade on their own so a brief extra can extend the pocket boost a b
- #57 D1 part 8: 
- #58 D1 part 9: rocket-engine / nozzle concept — take lots in and fire it out
- #60 D1 part 11: optical spinner
- #61 C2 pocket-trigger mode: various speeds
- #62 C2 pocket-trigger mode: trigger when it reaches capacity
- #63 C2 pocket-trigger mode: trigger every time things pass through
- #64 C2 pocket-trigger mode: storing mode
- #66 C4 burst-timing dimension: by light color
- #67 C4 burst-timing dimension: by speed
- #68 C4 burst-timing dimension: by any type of weight relevant
- #69 C4 burst-timing dimension: by frequency
- #70 C4 burst-timing dimension: by priority
- #74 D1 part 12: meshing teeth/locks that squeeze things through, plus swivel teeth that compress and shoot it out;
- #77 D1 part 13: magnifying glass and its concepts — a focusing / concentrating lens for a beam of energy or light 
- #83 AC and DC current concepts (include in the combine)
- #84 Pendulum concepts, plus the goal of making things that can run non-stop or on their own like pendulums (with t
- #267 OWN POWER UNIT + PLUG-IN SOURCE applied to everything: like extension cords and power boxes that have their ow
- #326 SOLVENCY — US NATIONAL DEBT SOLVER MODEL (the project-tooling share "Solvency: Interactive 3D US National Debt So
- #329 Creature-form combos (armor + pill bug + mole / best diggers) with missile- or cannonball-style fast deploymen
- #335 , for electrical-signal handling and other uses
- #336 Noise-dampening things run in reverse, to force or use those effects
- #337 Better or new screens and lenses, including useful or improved folding like foldable screens
- #348 Backup tapped into the grid itself, double-connected, to handle  t
- #352 Splitbay detail: each tire has its own independent drive shaft; engine, battery and whatnot on the sides, not 
- #354 Factory-built unit hitches a ride or rents launch cargo, deploys, then either returns on its own (parachute or
- #356 For fully pump-free operation, try a multi-loop and compression chambers
- #357 Everything above tier C should be backwards compatible so C or M can step up; having it both ways could be goo
- #359 Diode joining  for electrical noise and vibrations (many 
- #363 The big spider / hive unit can be air-delivered by a ship-like airship, and can transform into smaller section
- #366 The carrier flies a deployable pack out using the new engines or batteries, the short-distance ones, like 1200
- #367 Canal-lock-style doors that close off each water-tunnel section, each section having surface drains so pressur
- #368 Master flush, auto and manual (both kept), that fast-seals everything in proper order; pumps, gravity, or plum
- #373 Combo of old and new thought no places use; iirc fewer parts and maybe fewer moving parts; quick setups