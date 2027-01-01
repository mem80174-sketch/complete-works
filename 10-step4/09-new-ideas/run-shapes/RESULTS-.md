# — CAPSULE / PILL forms + HOLLOW (empty / filled) bodies, qubit trap AND GPU block, using ALL the cooling + reuse pieces

Owner: the project (sole inventor). Everything here is the and source-tagged. optional ideas appear only as sealed numbered choices (sealed/SEALED-.md).
**Nothing was filed, paid, sent, ordered or contacted.** This is a free screen, not a paid FTO or a legal opinion.

- Run: Fri Nov 27, 2026, ~11:00–.
- Checksums: start 54/54 + 132/132; end, see scratch/verify-end-.log.
- **Combine:** 2,090 items; 4,366,010 pairs scored both ways; 0 skipped; 327/327 rows; 201 knobs from on (16 new).
- **needs_sim 0.** Tests 134/134 pass (5 new). Registry 530 sims (5 new).
- Messages audited: 2,641, through. and are 100 % covered.

## The words (verbatim, now in)


## New knobs
- **Shapes:** HCAPSULEQ1, HPILLQ1 (qubit); HCAPSULEG1, HPILLG1 (GPU).
- **Hollow / solid:** HHOLLOW1, HHOLLOWEMPTY1, HHOLLOWFILL1, HSOLIDBODY1.
- **Fills:** HFILLCOOL1, HFILLPCM1, HFILLSTRUCT1, HFILLMAT1, HFILLGEL1.
- **Cooling / reuse umbrellas:** HCOOLCHAN1, HREUSEALL1, HCOOLALL1.
- **All 300 of the cooling / heat / reuse / recapture / cold / loop knobs** (list in step4/COOL-REUSE-KNOBS-.json) were scored both ways against every new shape and fill knob.

**Scorer fix (tag-fix):** 25 knobs matched none of the scorer's 15 tag patterns, so they scored 0 against everything. That included the older HQUBITHEX1, HQUBITSWISS1 and HQUBITBOX1 from.
- For the 17 technical knobs I appended honest descriptive words (meaning unchanged, tagged "tag-fix "). They now score normally.
- The 8 policy/process knobs were left as they are.
- scores for those three shape knobs were therefore understated.

## QUBIT side — per shape (numbers: worst / mid / best)

| Shape | Key numbers | Call | Named art |
|---|---|---|---|
| **Capsule** (vacuum body / trap host) | Wall mass vs box, same volume: **0.53 / 0.46 / 0.37×**. Walls barely flex, while box faces bow 28–79 µm under 1 atm. Trap electrode area per volume vs a planar chip in a cube: **1.0 / 1.72 (mid-plane chip with the hex layout) / 5.25 (whole inner wall, 3D-printed electrodes)** | **ANTICIPATED** as a form. Capsule + the hex trap + jacket fill = **COMBINATION ONLY** | Duke/ColdQuanta US 12,237,162 B2 (≤10 cm³ UHV trap package); ColdQuanta US 12,531,227 B2 and US 2026/0321566 A1 (getter-wall vacuum cell with ion trap); US 12,588,526 (microtrap UHV package); WO 2013/026063 A1 (cylindrical-electrode toroidal trap); US 6,781,119 B2; Sandia microfabricated cylindrical ion trap (OSTI 1175286); 3D-printed traps, Nature 2025 (s41586-025-09474-1) |
| **Pill** (flat tablet) | As a same-volume vacuum body it is **worse than the box**: 395 / 326 / 285 g of wall vs 141 / 115 / 100 g; faces bow 56–159 µm | Low-ranked for vacuum; kept as a mode (works as a planar chip carrier) | Ceramic LCC packages (US 12,588,526) |
| **Hollow-empty** | **Required**: the trap volume must stay UHV | **ANTICIPATED** (every UHV trap) | As above |
| **Hollow-filled** | Fills go only in a **jacket**, never in the trap volume. Cryogen/coolant jacket → cryogenic surfaces (published heating 7,022 → 58 → 0.33 quanta/s across cleaning and cryo). Vacuum jacket (dewar) for warm racks | **COMBINATION ONLY** | Dewar/cryostat practice; ColdQuanta / Duke packages above |
| **Solid** | Kept as a mode (support block) | Known | — |
| The existing **hex / Swiss-cheese / box** | Hex ×1.155 sites per area (sim). Box is the heaviest vacuum body here | Already screened  | — |

**Heating is not set by body shape.** It scales with ion-electrode distance (about d⁻⁴), surface state and temperature. The capsule helps through stiffness, vacuum mass and area, not heating.

## GPU side — per shape

| Shape | Key numbers | Call | Named art |
|---|---|---|---|
| **Capsule tube** (flat die facets around a HOLLOW coolant core, no die bending) | Average hops, 4,096 tiles: **42.7 (flat mesh) / 37.3 (capsule ring, −12.6 %) / 32.0 (torus, −25 %)**. Cooling ceiling with two cooled faces: **2 / 4 / 8 W/mm²** vs 1 / 2 / 4 for one face (upper bound) → **3 / 6 / 13 layers** at 0.6 W/mm² per layer. Rack fill of capsules **0.756 / 0.806 / 0.831** vs boxes 1.0 | **ANTICIPATED** as a form (chips on a hollow cylinder with coolant inside). With the towers / TwinPath / HoldGate = **COMBINATION ONLY** | **Hynix US 2012/0127660 A1** (claim 1: chips on the outer circumference of a hollow cylindrical substrate; claim 11: cooling medium in the hollow); US 5,673,131 (cylindrical substrates with cooling gaps); US 7,180,736 (cylindrical housing, axial coolant channels); Microsoft Natick US 10,285,309 B2, US 10,524,395 B2, WO 2016/210035 A1 (12.2 m × 2.8 m capsule vessel, dry N2) |
| **Pill** (flat tablet package / unit) | Same hops as flat. Not vacuum-loaded, so flat faces are fine. Two-sided cooling lifts the ceiling to 2 / 4 / 8 W/mm² | **ANTICIPATED** (ordinary package; double-sided cooling is known) | — |
| **Hollow-filled** | **WINS.** Coolant core for steady load. PCM absorbs a 300 W burst for **50 / 67 / 83 s per 100 g** (paraffin 150–250 kJ/kg). Dielectric fluid for immersion | **ANTICIPATED** (each fill). Combination only | Intel US 6,260,613 (PCM burst absorber); US 12,313,347 (PCM rods in a heat sink); Corintis EP 4435852 A1 and US 2026/0247969 A1 (embedded microchannels); Microsoft US 10,285,309 B2 (dielectric fluid in a double hull) |
| **Hollow-empty** | Insulates; **worst for GPU heat** | Low-ranked; kept as a mode | — |
| **Solid** | Baseline | — | — |
| The existing **2D / fold-2/4 / cube / hypercube**  | 42.7 / — / 15.9 / 6.0 hops. A capsule tube is a cheap ring upgrade of the flat mesh; the cube and hypercube still have fewer hops | Already screened  | — |

## Pack / volume / weight effects
- **Qubit capsule:** saves 47–63 % of vacuum-wall mass vs a box of the same volume (0.5 mm practical minimum wall assumed), with near-zero wall flex.
- **Pill:** adds 2.8× the box's wall mass as a vacuum body.
- **GPU capsules in a rack:** they leave 17–24 % empty space. That is lost volume unless the gaps carry the coolant/reuse loops, in which case it is cooling volume rather than waste.

## Fill winners
- **GPU:** coolant (flowing) for steady load; PCM for bursts; dielectric fluid for immersion. Gel/paste only as interface material. Structural fill blocks cooling. Gas (N2) is weak. Vacuum is worst.
- **Qubit:** the trap volume stays **empty UHV**. In the jacket: cryogen/coolant for the cold option, vacuum for the warm option, PCM for room-temperature stability, structural fill for stiffness.
- **Gas, gel or paste near UHV: NO** (outgassing/leak risk).
- **The translucent mats:** no data. Only as UHV-rated windows, after a bench test.

## How the cooling + reuse pieces performed
- **Physics:** a reuse loop returns **2.36 / 4.8 / 8.49 %** of waste heat as power (Carnot at 45/60/80 °C × an assumed 30–50 % of Carnot). the self-feed result was 0.94 / 2.94 / 5.83 %. Everything else is useful only as heat (e.g. the B1 heat pump, desal, drying). **No over-unity.**
- **Combine** (hub_fair, two-way percentile among each new knob's partners):
  - Strongest repeat partners: **HSYSCOOL1 / HBIDICOOL1 / HIMMERS1** (the system-wide distributed cooling network, rows #104/#), **HWALLFD1** (rack power + cooling, row #12), **HCONRACK1** (container-as-rack, #153), **HHEXBOX1** (optimal-shape box, #152), **HLANE2**, **HGATE1**, **HFEEDDR1**.
  - The **cooling channels (HCOOLCHAN1)** ranked **85th** percentile for the qubit capsule/pill, **91st** for PCM fill and **94th** for mats/gel fills, but only **18th** for the GPU capsule/pill. The GPU low is a text-tag artifact: those knobs tag as compute/structure, not heat. The physics sim shows coolant cores are the GPU's biggest gain.
  - **HREUSEALL1** ranked 1st–62nd (lowest for the hollow-empty and hollow-filled knobs).
  - The older row **#257 "capsule degradation for jumps"** (HCAPDEGJ1) came up as a top partner (97th) for the hollow body. It is a different meaning of "capsule"; kept.
- **Caveat:** capsule and pill knobs share tags, so their combine scores are identical. The physics sims separate them.

## Tiers (C least → P best; all modes kept)
- **Qubit C:** box or pill, planar chip, warm UHV.
- **Qubit M:** capsule vacuum body, mid-plane hex chip, vacuum or PCM jacket.
- **Qubit P:** capsule with 3D-printed inner-wall electrodes and a cryogen jacket (bench test).
- **GPU C:** flat die, one cooled face.
- **GPU M:** pill or flat with two-sided cooling + PCM.
- **GPU P:** capsule tube with coolant core + immersion outside + ring/torus links (upper bound).

## Assumptions that need a bench test
- Capsule size (50 mm), safety factors, 0.5 mm minimum wall.
- Usable trap sites on curved walls (laser/optical access).
- Two-face cooling reaching 2× (die-through conduction).
- Facet-tube assembly and coolant seals.
- PCM burst size (300 W) and fill mass.
- Reuse fraction of Carnot.
- Translucent-mat UHV rating.
- Capsule rack-gap cooling flow.

## Calls summary
- **HOLDS as its own filing:** none.
- **COMBINATION ONLY:**
  - qubit capsule + the hex trap + jacket fill;
  - GPU capsule tube + the towers / TwinPath / HoldGate;
  - capsule rack with gap cooling + the reuse loops;
  - hollow-filled with the fills.
- **ANTICIPATED:**
  - capsule vacuum trap package;
  - pill package;
  - hollow-empty UHV;
  - chips on a hollow coolant cylinder (Hynix);
  - PCM and microchannel fills;
  - Natick capsule vessel.

## Open
- The bench tests above.
- counsel: whether the capsule/hollow forms go in as supporting matter.
- – words were never relayed to this logger. A placeholder entry was logged and no text was invented; append the exact words when supplied.
