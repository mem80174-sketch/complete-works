# P07 verify / 

Sunday, November 29, 2026, 12:50 PT (America/Los_Angeles). Start checksums: protected 54/54, packets 132/132. Nothing filed or edited.

Verdict: PARTLY. P07/F3 (unfiled PPA-21 , optional-written) is a black perforated wall with a fin sweep, rejecting heat to air. F5 (dependent) is a black-coated radiator wall (no holes). Draft: F3 on PPA-2, 4, 6, FS-E, FS-G, 16, 17; F5 on PPA-2, 5, FS-E, 17.

Tests (ASSUMED, /): F3 wall 619 / 1,342 / 2,138 W/m² at 10 / 50 / 100 Pa (black + 0.2 mm holes @ 5%) vs bare 307 vs black-only 422. Holes need fan pressure. Best fins (different object, mid): natural 1,457 / forced 28,241 / liquid 80,487. F5: x3.46 still / x2.08 natural / x1.37 forced (eps 0.05→0.9); vacuum x18.: the wall is a vented tunnel-wall skin, not the best fin.

C-tier CPU/GPU and worst shapes are different. C (2 kPa ASSUMED, Al): oil elliptical pin 360,285; dielectric wavy 389,658; water wavy 1,327,357 — near best. Worst: natural pin round 492 / pin hex 523 vs plate 1,457; liquid gyroid last (oil Al 438,541 vs 843,640). PN-3 hybrid liquid holed wall can gain at C (water x1.23). trees are a catalog rule, not an F3 test label.

Filed: F3 wall NEW MATTER on PPA-2, 4, 6, FS-E, FS-G, 17; PPA-16 SUPPORTED-GENERIC (chamber fins). PPA-2 “finned radiators.” PPA-17 high-emissivity skin (F5 SUPPORTED-GENERIC). F5 NEW MATTER on PPA-2, 5, FS-E.

Confirm (not chosen): “not-good cheap-tree / worst-but-decent CPU/GPU fin” fits F3 only as the holed wall (1,342) vs the best fin table. It does not match C defaults, worst shapes, or the liquid hybrid.

 Q2/Q3 — two lowest sets: (1) Natural/still air: black coat + vertical plate fins. Perforations do not help without blown air (pinholes 200→205 at 10 Pa). Bare ~107; best natural 1,457. (2) Pump tier C: the three C defaults above.

Sources: PPA-21; MAP P07 (optional design choice not treated as the); RESULTS –; FILED-18; words, –. Workdir: run-p07-verify-/.
