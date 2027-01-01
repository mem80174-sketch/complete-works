# RESULTS —: selected all 6 SC- (+ "best fins shapes n sizes")
PRIVATE. NOT A FILING. 100% the project. Run: Sat Nov 28, 2026, America/Los_Angeles. Nothing filed, sent, paid, contacted or unsealed. No over-unity. Every number is a model with ASSUMED inputs (labelled); bench tests flagged.

## 0. What happened
- "6 choices please" and  were appended verbatim to (backed up first; 9,713 -> 9,724 lines). **All six picks registered as the:** PICK--1..6 (+ HPICKS3267CONFIRM1, HFINSWEEP1). CHOICE--1..6 nodes stay as history. Errata in ERRATA-.md (old snapshots NOT edited).
- Full combine re-run: **2,305 items, 5,310,720 ordered pairs, both ways, 0 skipped, 0 missing** (416 new-knob rows); 2,674 messages checked, mean coverage 0.982, - all 1.0.
- 6 new sims (all worst / mid / best), registry 613 -> 619, **220/220 tests pass** (212 + 8 new in class), needs_sim **0**, picks unserved 0, unserved keys 0.
- Checksums: START 54/54 protected + 132/132 packets, END identical (section 7).
- All options stay selectable modes (picks_modes_: 6 pick families, nothing dropped).

## 1. The pick 4: best fin shapes and sizes (the sweep)
Sweep: **8512 designs per band** x 3 bands x 3 cooling modes; per m2 of footprint at 20 K, aluminium (k 200). Shapes: plate (rectangular, stretched vertical), plate (horizontal), round pin, hex pin, hex honeycomb, louvered, wavy, offset-strip. Sizes: fin height 10 / 20 / 40 / 60 mm; thickness 0.3-2.5 mm (pins 1-4 mm); gap 1-12 mm; pinholes none / 0.2 mm @ 5 % / 0.5 mm @ 10 % / 1 mm @ 20 %; bare (eps 0.05) vs black (0.9). Worst / mid / best: natural air x0.7 / 1.0 / 1.3 (correlation band); forced air 10 / 30 / 100 Pa of fan pressure; liquid-immersed = mineral-oil class / dielectric-fluorinated class / water.

### 1a. BEST FIN PER COOLING MODE (max W per m2, mid band)
| Cooling mode | Best shape and size (mid) | W/m2 worst / mid / best | Best per kg of fin | Best per pumping watt |
|---|---|---|---|---|
| **Natural air** | **plate, rectangular stretched vertical; H 60 mm (grid edge), t 0.6 mm, gap 8 mm, BLACK** (the gap = the chimney optimum, theory 7.5 mm at 0.1 m flow length) | 1083 / **1457** / 1814 | plate H 40, t 0.3, gap 12, 1 mm holes @ 20 %: 773 W/m2 at 367 W/kg | n/a |
| **Forced air** (fan pressure 10 / 30 / 100 Pa) | **louvered plate, H 60 mm, t 1.5 mm, gap 4 mm** (30 Pa; at 10 Pa and 100 Pa the offset-strip plate wins: gap 6 mm t 1.5 / gap 4 mm t 2.5) | 18723 / **28241** / 44022 | offset-strip, H 20, t 0.3, gap 6: 17180 W/m2 at 6681 W/kg | hex pin H 60, t 1, gap 1: 740 W per pumping W (hex honeycomb at 10 and 100 Pa) |
| **Liquid-immersed** (natural convection in a stirred bath) | **offset-strip plate, H 60 mm, t 1.0 mm, gap 1 mm** (dielectric-fluorinated class) | 36175 (oil) / **80487** (dielectric) / 123691 (water) | offset-strip H 10, t 0.3, gap 1: 44645 W/m2 at 7165 W/kg | no pump |

Shape ranking at each mode's best size (mid, W/m2): **natural** plate 1457 > wavy plate 1396 > hex honeycomb 1387 > louvered plate 1335 > offset-strip plate 1147 > plate (horizontal orientation) 867 > pin hex 523 > pin round 492. **Forced** louvered plate 28241 > offset-strip plate 28083 > wavy plate 26480 > plate 23709 > plate (horizontal orientation) 23709 > hex honeycomb 21834 > pin hex 16585 > pin round 16100. **Liquid** offset-strip plate 80487 > louvered plate 77266 > wavy plate 72151 > plate 66623 > hex honeycomb 60972 > plate (horizontal orientation) 46649 > pin hex 45361 > pin round 41309.

What the sweep says, plainly:
1. **Natural air: plates win, pins lose** (pins about one third of plates), horizontal orientation costs 40 % (the record 8 vs 15 W/m2K, kept), and interrupted shapes (louver / wavy / offset) do NOT win because they choke the chimney. **Black helps most on shallow fins**: x1.33 at H 10 mm, x1.18 at 20 mm, only x1.05 at 60 mm (a deep slot already looks black to itself). Gap about 8 mm for 0.1 m tall fins.
2. **Forced air: the interrupted fins win** (louver, offset, wavy beat the plain plate by 12-19 %), hex honeycomb and pins only win per pumping watt (small gap, low velocity). The best size grows to the tallest allowed.
3. **Liquid: shape matters less, size matters most**: tall (60 mm), thin (1 mm), close (1-2 mm). **Edge-limited**: the sweep is capped at H 60 mm and gap 1 mm, so the true optimum is beyond both; that is a model grid limit, not a finding of a perfect fin.
4. **Pinholes do not help a fin between parallel channels**: relative to a bare plate the three hole patterns give x0.95 / 0.91 / 0.83 (natural), x0.90 / 0.83 / 0.71 (forced), x0.86 / 0.78 / 0.64 (liquid) because there is no pressure difference to push flow through them (ligament conduction loss + lost area). They win only per kg (a 20 % perforation cuts mass 20 %) and on a vented WALL (section 2).
5. Copper instead of aluminium (a mode): x1.04 natural, x1.19 forced, x1.31 liquid on the same fin.
6. **Open bench item (art disagrees with my assumption):** US 5,653,285 (Lee) says offset / corrugated strips PREVENT boundary-layer choking in natural convection; my model assumes a 0.75 choke (and shows offset 21 % below plate). With no choke the model gives offset = plate (no credit), never above it. Bench test needed before dropping offset-strip from natural air.
7. Honest limits: correlations (Bar-Cohen-Rohsenow channel law, Teertstra laminar plates, Zukauskas-type pins, Shah-London hex duct) are textbook but applied to ideal arrays; the louver / wavy / offset multipliers (j 1.7 / 1.35 / 2.0, f 2.2 / 1.6 / 3.5) are ASSUMED public compact-HX orders; air heat-up is capped by effectiveness; the liquid bath is assumed stirred / large (bulk isothermal), so the outside loop still decides (section 3).

## 2. Pick 4 itself: the black perforated fin (as a vented wall skin)
W per m2 of wall at 10 / 50 / 100 Pa: **black + perforated (0.2 mm @ 5 %, 2 mm wall): 619 / 1342 / 2138** vs plain bare wall 307; black alone 422; perforated bare 504 / 1227 / 2023. Black adds a fixed ~115 W/m2 (radiation); the holes add 197 / 920 / 1,716 W/m2 of through-flow ONLY with a pressure difference (fan or air piston) and a pumping cost (dT_air 10 K ASSUMED). So pick 4 is right as a **vented tunnel-wall skin**; the best **fin** is the sweep table above.

## 3. - fin ways re-run with the sweep-best fins (mid, W per m2 of base)
Underneath cold plate (h 2,000 W/m2K equivalent) 40000; top natural fins 1457; **BOTH SIDES** cold plate + natural fins 41457, + forced fins 68241, + liquid-immersed fins 120487. **Gel / water ENCASING:** fins in a gel (k 1 W/mK, 2 mm gap) reach 114933 W/m2 inside, but only **299** once the case's outside film (15 W/m2K, still air) is in series: **the outside film decides**, so gel / water encasing needs forced air or a liquid loop outside. design rule holds: fins WITH the medium when the outside is air; instead of fins only when the medium reaches a cold plate or loop. Worst / best both-sides (cold plate + natural fins): 17083 / 101814 W/m2.

## 4. Picks 1-6 as combined (model)
Pilot loop 10.586 Tb/s x lane layout 0.988 x water-jacket 0.9801 = **10.251 Tb/s** (worst 3.171, best 10.387; paper lane 11.18 ceiling, so no over-unity). Latch ladder: P(fail to seal) 2.5e-04 mid (5.0e-04 worst, 5.1e-05 best), set by the common-cause term (single latch ~5 %). Ledger (pick 2) adds metering 0.023 % steps without changing throughput; fin (pick 4) adds cooling per section 1-3. **No new standalone keeper.** Combination open lead only (see prior-art screen).

## 5. Prior art, claim by claim (picks 1-6 as combined; full table in PRIOR-ART-CLAIM-SCREEN-.md)
- **1 stabilizer:** US 5,203,220 claim 1 recites a gimbal + gyro rate signal through a high-pass filter + a gimbal-angle position servo through a complementary low-pass filter = the frequency-split idea in terms: PUBLIC (defensive only). US 7,609,972 / 11,667,406 / 11,290,183 / 8,355,635 cover beacon + FSM + gimbal and IMU feed-forward. Not found: a hop-local receiver loop inside a packed carrier duct.
- **2 ledger:** US 2006/0201962 (optical capsule counting), EP 0370604 (optical level metering), US 2010/0192523 (optical capsule fill imaging): counting / metering public; **dots inside an energy capsule read as a ledger: not found (open, LOW).**
- **3 lane edge on rows:** no patent; lattice geometry; sim gives within ~3 % of any flat strip.
- **4 black perforated fin:** US 2005/0145366 (perforated fins, dependent claims < 30 % open, each hole < 12 mm2, air forced through the perforations), US 5,854,739 (perforated panels, free-flow 0.4-0.7), US 7,063,131, US 6,371,200 (Navy; lapsed for non-payment 2010 per Google Patents), US 2012/0293952 (black fins), US 5,653,285 (offset strips in natural convection), US 7,697,293 (honeycomb), US 8,345,423 (immersion fins). **Public in principle; and my 0.2 mm @ 5 % window sits inside the stated ranges of US 2005/0145366's dependent claims: a freedom-to-operate flag for counsel (status unknown), not a novelty gain.**
- **5 water-jacket tube:** US 7,099,533 (watertight jacket, water circulated, hollow core dry), US 6,167,177, DE 4212392 (fluid-core guide with cleaning loop), JP S55-64202 (cooled sleeve): PUBLIC concept; only the carrier-duct use is mine.
- **6 latch ladder:** US 8,291,707 (pilot + main soft seals, cascaded), US 6,474,362 (pilot-operated latching valve), CN 119042370 (2-of-3 voting), CN 120871572 (diverse 2oo3), US 2014/0183392 (primary / secondary / tertiary seals): PUBLIC components; assembly in a carrier neck not found.
- **Combined (1-6):** no single patent found reading on all six; elements 1, 4, 5, 6 are public. Open leads (LOW): (a) light-aimed hop caught by a half-pipe trough; (b) dot ledger capsule; (c) the combined lane array + gyro/pilot + jacket tube + latch ladder as one system.

## 6. Filing-update candidates (content only; NOTHING filed; details in FILING-UPDATE-CANDIDATES-.md)
Seven additions, FU-15 to FU-21, each extends an earlier FU: fin shape / size / mode table (PPA-16 claim 7 fins; PPA-17; PPA-20A), vented wall skin with pressure difference, ladder + 2-of-3 across diverse latches, jacket-as-loop, frequency-split with local receiver loop (defensive; art above), dot ledger, lane edge on rows. Everything is the and counsel's (counsel Dec 7) call.

## 7. Checks and counts
- Tests 220/220 pass; registry 619 sims; needs_sim 0; picks unserved 0; combine 5,310,720 pairs, 0 skipped.
- Checksums: START and END 54/54 protected + 132/132 packets, identical to the END (logs in scratch/).
- Backups: `.bak-<ts>-pre--`; simlib / REGISTRY / test_simlib / COUNSEL-DEC7-QUESTIONS `.bak-<ts>-pre-`; BACKUP-START tgz; SNAPSHOT tgz +.sha256.
- Files modes 600 / dirs 700, umask 077.

## 8. Still open
Bench: louver / wavy / offset multipliers; offset strips in natural convection; pinhole through-flow on a real vented wall; liquid-bath stirring; carrier throughput (absolute) and dot material density. Legal: status / FTO of US 2005/0145366 and a real art search. Not done: any paid search, any filing.
