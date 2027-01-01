## 33. Space, size and recombine pass: component optima, fill, places and ladder (content pass, pending the pick)

Added 18 November 2026, after project asked to check every component for optimal amounts, sizes, shapes, materials and positions, to use space perfectly, to confirm all climates, space and C / M / P, and to recombine from the smallest part to the full system with more slots, tiers, gens and levels as needed. Full text: `fresh-sim-2026-11-16/SPACE-AND-RECOMBINE-PASS-2026-11-18.md`; report `FULL-REPORT-2026-11-18.md`. Everything below is an **engineering estimate from saved or new model runs**, tagged "content pass, pending the pick". Items marked *optional-found option* become the only when selection open them. No claims were edited. The 28 new joins of §32 are the pick of 18 Nov 2026 ("inventor pick Nov 18") and are folded in by the redo the owner queued, not here.

**33.1 Latch count and place (the HoldGate, 'more latches, the two-way thingy').** One latch per lane at the receiving end plus one hub tile per tile group is the best count in the saved runs. Two per lane never beats it at its own best settings and loses up to 20.7% on the Private line. Extra latch sets inside the tower fit the heat margin (at least 10 full-width sets per tower on the Private line) and each adds 0.005 pJ/b. *Source:* 12 Nov, 16 Nov and, 17 Nov.

**33.2 Gates (the latch-driven laser gating).** One gate per lane is best for bursty traffic; random traffic saves under 3%. A shared gate for a group helps only if lanes change together (not measured). *Source:* 13 Nov.

**33.3 Endpoint area and tiles (optional-found options R1, R2).** Size the endpoint area per line (C, M, P): 5 of 36 saved builds gain, mean 9.4%, max 16.0%. Use a tile ladder of 6.25 / 12.5 / 25 / 50 mm2: mean round-up extra area 4.1% to 42.3%. Charge spare-lane area (5% C and P, 20% M); 13 builds need more area when spares are charged. *Source:* 16 Nov (hub tile, endpoint tiles), 17 Nov (scale down to components); the numbers are mine.

**33.4 Tower slot and hollow core (optional-found option R3).** The 121 mm2 column fills 85.9% of the 12.8 x 11 mm HBM4-class slot. A hollow core of 14.1% of the outer area fills it exactly. Model run: +7.9% TB/s against the plain square at Gen-2 ceiling. Hollow-core vertical waveguides are published art (K1). *Source:* 17 Nov "Hollow should help power, speed, heat".

**33.5 Package edge (optional-found option N12; no direct words of the).** Mix tower orientations along each GPU die edge. Short edge 26.0 mm: 2 towers (1 turned 12.8 mm, 1 turned 11 mm): leftover 1.2 mm = 4.6%. Long edge 30.8 mm: 2 towers (2 turned 12.8 mm, 0 turned 11 mm): leftover 4.2 mm = 13.6%. Gap 1.0 mm is an assumption.

**33.6 Places and C / M / P.** All 12 places x 3 lines x 3 horizons are feasible and keep C <= M <= P (36 of 36). Seven places have no screen row (corrosion, dust, deep pressure, moon surface, radiation dose, shock, winter start-up). *Source:* 16 Nov,.

**33.7 Ladder choices.** Twelve numbered choices N1 to N12 (new tier slots T2.5 and T0, place packs, an Ultra level, Gen-3a/b/c and Gen-4a/b labels, area rule R1, tile rule R2, slot-fill core R3, latch level, gate level, spare-lane level, edge rule) are in the pass file, Part F. None is adopted.

*Source:* 18 Nov 2026, and, together with the earlier directions cited in each item.
