CONFIDENTIAL - TRADE SECRET OF the project

# SEALED - STEP 4 - optional-engineering items, numbered choices (2026-11-19)

Everything below came from the analysis, not from the words. None of it is decided; each line is a numbered choice that can be keep, drop or change later. the ideas (the AI/security design, the separate safety compute with backups, the slow-down-frees-energy idea, boosts without added input, the film wraps and strips, pendulums, AC/DC, the two-way combine) are in WORDS-MASTER.txt and INVENTIONS-MASTER.md and are not repeated here.

Security side (code: work-step4-combine-2026-11-19/s4_*.py)
1. Real OS isolation profiles P0-P8 (rlimits, namespaces, seccomp deny / allow list, + audit guard); P8 (namespaces + seccomp allow-list + audit guard) is the one that closed all 21 probes. The ctypes seccomp builder and the 21 probes are optional-made. Cgroups cannot be created without privileges on this box (stand-in: rlimits).
2. Availability model for the eight resources (R0-R7) as an inner option per design, and the per-invention weights in the DOMAINS table (how much each device leans on each resource).
3. Commutative-encryption private set intersection (1,536-bit group, decoys, probe budget) as the CUDA-side encrypted shield.
4. Pass-through wall swap with pinned X25519 keys, AES-GCM, sequence checks (tamper, drop, replay, key-swap all detected).
5. Keyed rotation of the length / dot-dash / braille code every ~15 symbols against frequency analysis.
6. Decoy slot count (64-256) and rotation, with unmarked-decoy (stealth) attacker as the test case.
7. Falsify as an erase option with a consistent keyed fake world (E5c) and freeze + snapshot first (E6).
8. Interceptor stacks: soft kind first (scramble / bounce / absorb) then a hard one (block); the real feature detector (bigram language model + length + unseen words + rate counter).
9. Cheap-check-first ordering by catch-per-cost (R1) for the check chain.
10. Stat-sweep often, hash-sweep rarely (R2); pulse period versus burst length trade-off.
11. Three-brain vote (R3) versus one tuned brain; the three detectors used.
12. Golden-angle layouts with a secret phase and CSPRNG jitter (R4); constant-time compare in the translator (R7).
13. Freeze buffer during failover (R8), air-gap / one-way diode layer (R9), fast rebuild (R10), all (A) effect sizes.

Hardware / physics side
14. The diversion-target lists and capacities per invention (where recovered energy goes), the recovery efficiencies, the path loss, coverage fractions; the worst / middle / best values.
15. The five zero- or low-added-input boost mechanisms M1-M5 (power-budget reallocation, resonance timing, existing temperature difference, phase / geometry / path shaping, stored or recovered energy) and their cover shares; "boost only when worth it" policy with lambda = 2.
16. DC distribution plus power-factor correction as the electrical base design; three-phase or DC to avoid the 2f ripple buffer.
17. Spiral strip wrap geometry search (width, overlap, turns) and the vacuum / still-air models for the film wrap.
18. SiC heat-expansion values tested: 4.0, 2.28, 2.525, 2.77, plus a 2.0-4.5 range.

Process
19. The no-misses audit classification of unmapped messages (chat, business, process, idea) and the 7 gap classes marked partial.
20. Plateau rule: change under 0.5% for two rounds in a row, measured on the availability-adjusted score against the LOOP2 round-8 flagship.

BAs film making (added after  / ; the five routes are in the main report; these are MY add-ons, choices only)
21. Lateral epitaxial regrowth over tile seams (grow a thin BAs bridge across the join) as a sixth join method; needs a growth reactor, so it is a different kind of line from the assembly line.
22. Diffusion bond with a thin metal interlayer (Cu or Au) at each seam, and joining below the arsenic-decomposition temperature, to avoid arsenic release; seam resistance rises slightly.
23. Use the BAs film as the bond layer only in towers with many bond layers (16 or more), since single-layer gain is under 1% (middle case 0.45%); in single-layer stacks keep the AlN film.
24. A diamond or cBN edge (not obsidian) for slicing BAs; obsidian kept only for soft stencil or carrier layers.
25. Two offset template layers (hexagonal pores, second layer shifted half a pitch) so stencil layers can close into a continuous film, then densify by pressure-assisted sintering.
26. Metrology-first tool shrinking: add a measurement step (interferometry or electron microscopy) between generations, because the smallest tool is limited by how well it is measured.
27. Enclosed, extracted process space with an arsenic-capturing filter for every melting, ablating or powder step (design flag only; no safety case written).

Magnetic carrier for BAs (added after ; MY add-ons, choices only)
28. Use a ferrofluid-style carrier liquid around the flakes (iron-oxide particles suspended in the liquid, not bonded to the BAs) so rinsing removes the carrier and nothing is left on the flake surface; weaker pull per flake but far less residue.
29. Use a removable non-iron carrier (a sacrificial polymer or oxide shell that holds a few magnetic particles, dissolved afterwards) so no iron can diffuse into the film or reach a silicon-device line.
30. Add a conductivity-and-residue test (thermal measurement and surface analysis after clean-up) as a gate before any magnetic-carrier film is stacked.

Enablers, heat-as-light, coated channels, inclusion pass (added after,  , ; MY add-ons, choices only)
31. Treat optical data links as an energy saver but never light as a bulk power carrier (it costs several times the energy it delivers); use light for isolation only where galvanic separation is worth the loss.
32. Dual-use channels: the coolant channel carries both fluid and (with a mirror coating) guided light, so one tree / vein / helix network serves cooling and optical data; mirror coating lifts transmission, hydrophobic slip coating lowers pump power and fouling.
33. Convert waste heat to power only where the hot side is above about 350 K; below that, the better use of the same heat is heat storage or preheating, because the conversion fraction is a few percent.
34. Anti-Stokes (optical refrigeration) cooling stages only for cryogenic or small-mass targets; at chip power it is orders of magnitude too weak.
35. Stack all add-ons as per-invention switches with their costs and overlaps charged, and keep a switch only when it frees more energy than it spends (the stacked improvement loop).
36. Pump-free thermosiphon loops (buoyancy) as a run-on-its-own cooling path wherever there is height and gravity (not orbital designs); many small loops instead of one pump.
37. Ultrasound or ion-wind enhancement of convection only in designs where the pump or fan share is large (cooling plants); elsewhere the drive electricity costs more than it saves.
38. Hydrogen (electrolyser plus fuel cell) as a store only for recovered energy that would otherwise be wasted, since round trip is under 60%.
39. Gate script (s4_gate.py) and inclusion pass (s4_inclusion.py) as a permanent pre-filing check: nothing appended to the record may go unaudited.

Pulsing, heat-driven cooling, conduit media (added after ; MY add-ons, choices only)
40. Pulsatile (not on/off) flow in the tree / vein / helix channels, small relative amplitude, tuned to thin the boundary layer; never hard on/off pumping (it costs 1/duty times the pump power).
41. Resonant (LC) pulse driver for the BAs-flake magnet so most of the pulse energy is returned each cycle, combined with a latching step (flake held by friction or a permanent magnet) so the coil is off while holding.
42. Burst-mode converters and wake-on-activity links wherever the load has long idle stretches; keep full-load paths constant.
43. Warm-water coolant return (about 345 K or more) on purpose, so an absorption or adsorption chiller can run on the waste heat; below about 328 K use the heat for storage or preheating instead.
44. Pulsed-pressure stop (short backflush pulses) for the stencil so thickness is set by pressure timing, not by drag, and clogged pores are cleared; fluorinated or oil carriers for non-wetting pores to cut the capillary barrier.
45. Phase-change slurry as the first conduit medium to try in the channels (about the same pump power as water, higher heat capacity), liquid metal only for thin spreaders, dielectric liquids only where electrical safety demands them.

Growth chemistry, vessels, molds and seeds (added after -; MY add-ons, choices only; the ideas are in the results file with the message ids)
46. Cold-spot arsenic reservoir (about 450 K, held within 1 K) as the dosing source, with a pulsed valve, rather than a continuous bleed; the reservoir temperature is the dose control.
47. Pair every hot BAs step with a cold trap and reflux return of the arsenic, and keep the whole system closed and extracted with an arsenic filter; arsenic is toxic and the leak limit is a design flag, not a detail.
48. Flux / solution growth only with a flux that forms no stable arsenide (bismuth or tin first), cooling-cycle growth, and a solvent mass penalty counted in the energy.
49. Filler choice for voids and boundaries: diamond or cubic BN where interface conductance is good; avoid galinstan paste inside the film (it does not help); ALD / CVI nano-fill for open boundaries.
50. Vessel: funnel lid to one outlet with condenser and reflux; walls cold and sloping back; deep tub or hole in the ground only with a sealed lid (open it loses most of the arsenic).
51. Spin: use forced rotation for separation, an inflow vortex only for the last inward delivery, and pulsed spin with regenerative braking; Stokes limits cap bubble speeds (use rise-speed caps).
52. Staged gated transfer (canals and locks) with 6-8 stages for the cool-down from growth temperature (shock limit), 2-3 stages for cooling water steps, 4-7 for power converters; only insulated chambers (vacuum plus foil) are worth holding hot.
53. Generic multi-chamber designs (cluster tool, cascade reactor, ampoule, multi-zone CVD) used only as PUBLIC baselines; the designs are claimed only for what is the (liquid canal, staged gradient, funnel-to-one-spot geometry, web layouts, pulsed / inward flows as a combination).
54. Mold: pyrolytic BN first (public precedent for arsenide growth), SiC or tungsten as CTE-matched alternatives; split mold with 1-3 degree draft and a non-wetting coating; never steel, nickel or titanium.
55. Ported mold: two ports (one in, one out) when the reach covers the part; thick parts by liquid / flux or powder + overpressure, vapour infiltration only for thin struts, webs, veins and shells; fill plugs for the port scars.
56. Seed: a clean, <100>-oriented seed with low tilt beats a big dirty one; grow at the fastest rate that keeps about 85% of the crystal's conductivity (below the critical rate); keep a seed slab for reuse; wire-saw kerf wastes about 29% of grown thickness.
57. Trade-secret handling of the BAs growth method (the 1:49 AM card answer: keep private for now, decide with the lawyer later): method details stay only in the private step-4 files and are left out of the safe summary.
58. Rocket track baseline: methane / LOX full-flow staged combustion, regeneratively cooled chamber and bell, built only from PUBLIC numbers; the baseline wall is calibrated to a 900 K working point because real wall data are not public. All of the pairings are compared against that baseline, never against a claim.
59. Throat: the coated channel shapes (root / web lattice core best in the middle case) plus PUBLIC film cooling give the largest wall-temperature drop; helix shapes cost 1.6x pump pressure drop, tree / vein shapes none. Thinner wall and higher chamber pressure trade against each other; the equal-weight choice is the channels with a thinner wall.
60. Fuels: methane stays the baseline (no coking, storable at launch temperatures, reusable); hydrogen and ammonia run cooler walls but have density, handling or toxicity costs; RP-1 sits at the coking limit without the channels. Treat the table as a sensitivity, not a recommendation.
61. Heat shield tile: a spreading layer lowers the surface and back-face temperature in the first-order model; staged slow-down lowers the surface temperature but raises hull back-face temperature, so it is only worth it with an extra sink. Light-channel cooling is about 0.03% of throat flux, so it is a footnote.
62. Combustion instability: many small chambers raise the chamber's acoustic frequency and lower the thrust lost if one engine fails, at the price of a hotter throat flux (D to the minus 0.2) and more cooled area; Helmholtz resonators are PUBLIC practice.
63. Export control: rocket propulsion and thermal-protection work may fall under US export control (ITAR / EAR). The lawyer step checks this before anything about this track is shared outside; the public marking in the inclusion matrix is only about where the inputs came from, not about legal status.
64. Card answers (2:18 to) were all 'keep all for step 4' except Filing ('decide after step 4 results'); nothing was filed, and none of the answers were turned into new typed ideas.
65. Throat modules : copper sheet 0.1 mm is the first choice for the self-sealing layer (it survives normal wall temperature and seals before the hole reaches the leak limit); aluminium fails; swirl number 0.05 is the largest swirl worth its thrust cost; magnetic forces barely change throat heating at realistic fields and are kept for power extraction; BAs is a buried or floating insert with a compliant seat, never the pressure wall.
66. Cycle-in : combinations left out for volume were tested rather than argued away: all triples and a random sample of the combine space, and the full product of the engine, vehicle and spin options; a result that looks too good (very large scores) is capped and flagged, not believed.
67. Vehicle shapes (-): round blunt eggs (shape index near 1, blunt end or belly forward) beat pointed-end-forward and elongated eggs; sharp diamond and double-cone tips need a blunt cap; the umbrella removes the sharp-tip problem because the canopy sets the nose radius; fins only matter as pumped-channel radiators (plain conducting fins carry under 5% of the heat); forward opposing-jet and shallow aft film vents are the best vent directions, normal ejection the worst.
68. Spin : rotate only the nozzle first (lowest inertia), at modest speed, with counter-rotating engine pairs; spinning the whole engine costs 8x the inertia and a de-spin before the catch; the ascent-better-than-landing hypothesis holds per flight in the middle and best cases, not in the worst case.
69. Reuse kit : REUSE-STEP4-2026-11-20.md records how to rerun the whole step 4; no skill was created here (that is the parent's decision).
70. Shed jacket : use it on the heat shield, catch-arm / pad and nozzle skirt where the flux is moderate, with layered shedding and a peel-off release layer so only the damaged layer is replaced; do not use it on the throat; add overlapping scales and a sensor layer (pit-organ style) first, the other snake features are small gains.
71. Counter agents and pulsed injection : at the same average amount of agent, open-loop pulsing is usually worse than continuous injection (convex blowing law; wall swings at the throat unless pulses are near 1000 Hz); use layer-forming agents (gel, pykrete, powders) when pulsing, and sensor-triggered bursts aimed at hot spots where the wall time constant allows (heat shield, nozzle skirt); lithium-type agents are hazardous, superfluid helium works only near 2 K, supersolids have no engineering data.
