# HyperIDs: gel computing (the HyperID all-in-one) and HyperID standalone, with GEM and the three-tier interconnect

Job: a complete computer whose parts sit in one filled container, judged at the loads it was meant for: the display slab (424 W over 0.274 m2, about 1,550 W/m2) and the console core (424 W over 5,773 mm2, about 73,500 W/m2). Layer 10 mm, cooled on both faces, coolant 25 C, limit 90 C. Cold plate 3.0e-5 m2K/W is counted on every side.
Baseline: chips on a board with a 100 um, 6 W/mK gap pad to a liquid cold plate, board power delivery 0.84 of wall power (normal case).
Checks: bare gel matches the closed form within 1e-13; energy balance within 1e-13. Light chain reproduces the filed normal delivery, 70.4 W of 424 W.

## Power delivery (normal case, of 424 W)
- Light through the medium, 20 mm path: 0.166, 70.4 W to modules. Best case 0.445, 188.7 W. Worst 0.034, 14.2 W.
- Wired power fix, 0.8 wired share: 0.707, 300.1 W.
- Fully wired or super cable: 0.843, 357.6 W. Baseline board 0.839, 356.1 W.
So the wired fix brings HyperIDs to about even with a board. Light alone delivers about a fifth of what a board delivers, and every lost watt becomes heat in the unit.

## Heat, rise of the hottest module plane at 424 W (slab / console core)
- Gel 0.6 W/mK, no channels: 6.5 K / 308 K. Gel 0.2: 19.4 K / 921 K. Filed coarse graphite: 6.1 K / 291 K.
- GEM closer graphite, staged 17 um at 1.24 mm: 0.29 K / 13.8 K. Best fit for 1 mm modules: 0.18 K / 8.6 K. Best fit for 0.2 mm modules: 0.07 K / 3.2 K.
- Baseline board: 0.07 K / 3.4 K.
- Circulated liquid (water class, fluorocarbon or oil), flow set to hold 10 K: slab 9.2 to 9.9 K at 0.6 to 1.7 L/min, pump under 0.001 W; console core 9.2 to 9.9 K at 0.6 to 2.7 L/min. Circulated air: 13.5 K on the slab at 1,570 L/min, and 94 K or more on the console core at 5 m/s.
- Vortex spin at 300 rpm: lower bound 0.01 to 1.2 W for water or fluorocarbon, up to 10 W for oil in a 0.15 m vessel. Sorting only; it does not remove heat.
Reading: on the display slab every gel version stays far below the limit. On the console core, plain gel fails and needs GEM graphite, circulation, or both.

## Versions
- Dec 4 hyper unit, crystals floating in a fluid rack: circulation result above. Works on both loads if liquid circulates.
- Dec 11 sealed modules, light powered, spin sorted: loses on power (70 W of 424 W). Heat as the gel or circulation rows.
- Light-weight carrier (skin, foam-gel, aerogel web): saves mass, but needs the circulation loop running; same heat as circulation.
- Wired power fix (Dec 13): about even with the board on power, 300 to 358 W against 356 W.
- Diode-made media: depends on an unmeasured property. D1 polymer network switches at 10 kHz to 1 GHz with 1e6 to 1e8 junctions per cm2, against about 1e10 transistors per cm2 at GHz clocks for silicon. D2 needs held contacts (filed loose-contact penalty about 10,000 times). D3 at 4 K costs about 2,300 to 23,000 W of cooling per watt removed. No logic circuit is specified, so a bench test is required.
- The HyperID substance made by the private method: unmeasured. It would need to compute at least as much per watt as the modules it replaces.
- Plug-in HyperID module: same results as the container it copies.
- HyperID standalone, filed readout vessel: no compute elements, so it cannot be scored as a computer. Radio heating in one litre at 1 kV/m: fluorocarbon 0.07 W at 2.45 GHz and 0.0002 W at 5.82 MHz; water gel 1,420 W at 2.45 GHz.
- HyperID standalone carrying gel computing modules, with vortex circulation: same as the matching gel computing version. Vortex adds sorting at low power.

## HyperIDs and crystal units, separate and mixed
- Plain HyperID modules in gel 0.6: 6.5 K / 308 K. With crystal units at 0.30 loading: 2.9 K / 137 K. At 0.01 loading: 6.3 K / 300 K.
- With GEM graphite: plain 0.29 K / 13.8 K; mixed 0.30 loading 0.23 K / 11.0 K.
- Power is the same for both module types on the same power route.
- Outcome: about even on power. Mixed is slightly cooler, by 0.06 K on the slab with graphite, too small to matter there, and by 2.8 K on the console core. Separate is fine on the slab; on the console core neither plain gel works without graphite or circulation.

## Combinations with GEM and the interconnect
- GEM cheap gel holding HyperID modules: the gel is the carrier. Its value is the closer graphite spacing, which cuts console core rise from 308 K to 13.8 K.
- GEM silicon hybrid: a 100 um hybrid layer at 0.6 W/mK rises 0.26 K on the slab and 12.2 K on the console core. Matching silicon needs 148 W/mK, far above published gels; matching polyimide needs 0.46 W/mK, which gels reach.
- Three-tier interconnect between modules: neighbour pitch 0.26 mm (0.2 mm modules) to 3.9 mm (3 mm modules). Copper costs 15 to 220 fJ per bit there, against 400 fJ assumed or 6,250 fJ commercial for optics and 2,000 fJ wireless. Copper or wired links win between neighbours. Suspended modules scatter light: mean free path 0.44 mm for 0.2 mm modules at 0.30 share, so free-space light links only reach neighbours. Guided optical links can serve long hops if their conversion energy is low enough.

## Combinations screened
187 items screened both ways: 8 modeled (super cable, crystal unit, GEM, interconnect, console, display, and the two HyperID dossiers), 108 owed (COMBOS-OWED.csv and private/COMBOS-OWED-private.csv), 71 out with item reasons. Named partners LightGate, 4 K quantum computer, probe stack, air-gap computer, self-refilling lanes and Syldrun are owed, not dropped.

## Limits
Uniform heat, no contact resistance, slot flow model for circulation, laminar lower bound for spin power, geometric scattering only, no cost data. Nothing built or measured.
