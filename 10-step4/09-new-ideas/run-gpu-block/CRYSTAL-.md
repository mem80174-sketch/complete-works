# CRYSTAL-: the "crystal" single unit, built around the max GPU (–, full super-combine)

CONFIDENTIAL. the project, sole inventor. Private work notes. Not filed, not sent, not paid, not published. Not a legal opinion or a full prior-art search. First-order sims, model-only, needs bench. Ranges are worst / mid / best. Written (America/Los_Angeles).

## The words (verbatim; logged to the words master after backups)


## Plain answers
1. **Does the reverse prism / splitting the light do anything?** Yes, but not mainly for heat. Splitting into colors (WDM) puts more channels on each path and gives every channel a color tag, so **identification gets better** (2 / 12 / 64 IDs with LEDs, 8 / 32 / 256 with a laser comb, counting colors × positions × time slots). **Heat:** a passive prism or grating color splitter removes only the ring-heater share of a public WDM link, which is **8–11 % of link energy** (0.4–0.6 of 4.96–5.56 pJ/b). The lasers, modulators, receivers and clocks still make most of the heat. **Refocus points:** passive refocus (lens or reverse prism) is free but only gathers spread. An active **boost** point costs 2.05–2.7 pJ/b on a 200 Gb/s bundle (0.26–0.34 on 1.6 Tb/s), so boost only on long runs, never inside the unit. Over 1 mm of SiN the loss is 0.03–0.08 dB, so short hops need no boost.
2. **Inside the stack, light still loses.** Hybrid-bond copper is 0.015–0.05 pJ/b, below even a microLED transmitter alone (0.08–0.2 pJ/b). The prisms go at the **edges and long hops** ("proper placements"), and copper plus HoldGate hold goes on vertical hops.
3. **Best shape:** **hex** for the stack body and small chiplets. Its worst-case center-to-edge reach is 0.620 vs 0.707 for a square of the same area (−12 %), it tiles 100 %, and it gives +2 % dies per wafer at 25 mm² with plasma dicing. **Hex-capsule** (hex column with domed two-face coolant caps) is best for P. **Capsule** alone is kept as a lesser option: it tiles only 89 % and its reach is 0.748. Big reticle dies stay rectangular: hex gives −3 % at 800 mm².
4. **Surfaces:** in water or dielectric, **wavy / louvered / offset-strip plates** win (the registered fin run). In oil, **elliptical pins** win. Inside the channels, **dimples** are the default (better heat per pumping power). **Pimples** (protrusions) raise heat transfer more but cost much more pressure, so use them only at hot spots. **Both** (a dimple plus a small secondary pimple) is best in the hottest layers. Same-temperature power headroom is 1.03 / 1.17 / 1.36×.
5. **Pin diodes:** PIN photodiodes, one per color at each reverse-prism catch point, plus monitor PIN diodes that lock colors without heaters. Alternative reading, also kept: pin fins (elliptical pins in oil zones).
6. **Single unit?** **Yes, as one sealed unit, modular inside:** the max GPU core plus HBM towers, CPU, converters, base, rack pads and wrap in one module. **No, as one monolithic bonded stack** at P-max power. Bonding all ~107 dies as one stack gives unit yield 0.21 / 0.50 / 0.87, against 0.76 / 0.89 / 0.98 with pre-tested sub-stacks. Current is 2,800 A at 1.8 kW and ~40,000 A at 25 kW.
7. **"We might just have it already now"?** **Mostly yes, in pieces, in the words:**
   - the reverse prism (#19 / HREVPRISM1,  Nov 22) and the prism-converter pair (#96,  Nov 21)
   - the prism stack (#7) and the CPU core (#36 / #214)
   - the base (#11) and the superunit with hex or capsule chambers (#265)
   - RACKLINK (#266), the H-tree (#286), and rack feet/pads plus the wrap (K1/K2)
   - the fin shapes , dimples (/), and the max GPU (–)

   **What is new in –:** the GPU stack body itself as a crystal (hex / hex-capsule), dimple/pimple surfaces in the interlayer channels, PIN-diode catch points, and all of it written as **one unit** with the rack pads and wrap as its base or skin. As far as these files show, no packet yet describes it as one unit.
8. **Vs IMPROVE- numbers:** the core GPU is unchanged, so **TF/W and PF for C and M are the same**, and the Rubin answer is the same (mid case beats Rubin just at ~1.8 kW). For P, the better surfaces add +1.2 / 0 / 0 PF on T3 and +1.7 / 0 / 0 PF on T4 when run harder. The power-delivery caps bind before cooling does, so they are the wall now.

## The words found (deep search, quoted with dates)


## (a) Light: prism, reverse prism, both vs the TwinPath/HoldGate and copper
| Mode | pJ/bit | W at Rubin-class scale-up I/O (3.6 TB/s) | Source |
|---|---|---|---|
| Copper hybrid bond (in stack) | 0.05 / 0.03 / 0.015 | 1.4 / 0.9 / 0.4 | Nature Electronics 2024 |
| Copper 2.5D UCIe | 0.6 / 0.25 / 0.25 | 17.3 / 7.2 / 7.2 | TSMC 2025; UCIe-A |
| Ring WDM silicon photonics | 5.56 / 5.26 / 4.96 | 160 / 152 / 143 | Ayar Labs TeraPHY 2021 |
| **Passive prism WDM (the #96/#19, no ring heaters)** | 4.96 / 4.76 / 4.56 | 143 / 137 / 131 | the above minus the 0.4–0.6 tuning share |
| microLED parallel | <1 (link); Tx 0.08–0.2 | ≤28.8 | Avicena 2025 |
| The TwinPath/HoldGate light | 0.27 / 0.23 / 0.19 | 7.8 / 6.6 / 5.5 | registered, model-only |

- **Placements (the "both"):** colors split **out** at the sending edge (prism) and caught **in** at the receiving edge (reverse prism, with PIN photodiodes). Passive refocus lenses sit along long runs, with active boost only at metres and beyond. Light is not used inside the stack.
- **Best clear material per tier:** C = glass / fused-silica block (cheapest; no loss figure opened, so needs bench). M = silicon nitride (0.3–0.8 dB/cm; dn/dT 7–10× below silicon; an athermal SiN echelle demux has been shown stable from 20 to 80 °C). P = SiN plus hybrid-bonded Ge PIN photodiodes per color, with microLEDs where only coarse colors are needed (LED light is broad, so it allows only a few colors).
- **System I/O gain, if the baseline were ring-WDM optics:** passive prism saves 11.5–17.3 W (0.64–0.96 % of 1.8 kW). The TwinPath route would save ~135–154 W, but that rests on the registered model figure, and Rubin's own NVLink energy per bit is not public. So **none of this is added to TF/W**.

## (b) The crystal unit
### Shapes (same area = 1)
| Shape | Perimeter (shoreline / side cooling) | Max reach | Mean reach | Plane tiling | Verdict |
|---|---|---|---|---|---|
| Square | 4.000 | 0.707 | 0.383 | 100 % | lesser (big dies) |
| **Hex** | 3.722 | **0.620** | **0.377** | 100 % | **best body for C/M** |
| Capsule (2:1) | 3.848 | 0.748 | 0.410 | 89.3 % | lesser (tube/immersion PK7) |
| **Hex-capsule** | 3.722 | 0.620 | 0.377 | 100 % (5–10 % dome volume, ASSUMED) | **best for P** (domed two-face coolant caps) |

Wafer count, 300 mm (square with saw streets vs hex with plasma dicing at 10–15 µm streets): 25 mm² 2,545 → 2,593–2,597 (+2 %); 100 mm² +0.6 %; 800 mm² −3 % (conservative). Same area gives the same defect yield. The hex power gain from shorter H-tree wires is <0.12 %, so hex is picked for reach, timing and tiling, not watts.

### Surfaces
| Surface | Thermal performance factor (Nu ratio / friction ratio^1/3) | Use |
|---|---|---|
| Dimples | 1.08 / 1.40 / 4.61 | default in channels |
| Pimples (protrusions) | 0.82 / 1.12 / 2.04 | hot spots only, where pressure budget allows |
| Both (dimple + small pimple) | 1.64 / 1.71 / 1.78 | hottest P layers |
| Plates: flat / wavy / louvered / offset strip | registered: plate family best in water and dielectric; elliptical pin best in oil | per fluid |

Sources: Oyewola 2020 (teardrop ducts); Appl. Sci. 2019 9:2900; ASME J. Heat Transfer 2016 (dimple + secondary protrusion). Same-temperature power headroom (convection 40–60 % of thermal resistance, ASSUMED): **1.03 / 1.17 / 1.36×**.

### P run harder with the crystal surfaces (vs IMPROVE-)
| Size | Before PF (worst/mid/best) | Crystal PF | Note |
|---|---|---|---|
| T1 | 4.0 / 6.5 / 10.5 | same | power cap binds |
| T2 | 12.9 / 22.1 / 42.3 | same | power cap binds |
| T3 | 44.7 / 68.8 / 110.6 | **45.9** / 68.8 / 110.6 | 8 kW cap |
| T4 | 67.1 / 127.0 / 169.4 | **68.8** / 127.0 / 169.4 | 12/25 kW caps, 2.4 GHz |

The surfaces' real value is the same power at a lower temperature (less leakage, already counted in the cold lever, not added twice) and lower pump power. To get more PF, raise the power-delivery caps first.

## Single unit: what goes in, and is it achievable?
**Inside the one unit (the max GPU stays the core):**
- the IMPROVE- GPU block (unchanged)
- HBM plus memory towers (already counted, no double credit)
- the CPU core (#36/#214; board hop removed, credited 0 because no figure was opened)
- the bit / prism converter pair at the optical gate (#92/#96/#216)
- power converters in the base (#11)
- superunit (#265) plus RACKLINK (#266)
- the H-tree (#286) from the hex center
- prism stack (#7) and reverse prism (#19) at the edges
- cooling: #171, two-phase, HIMMERS1, double-layer fins, dimples/pimples
- rack feet/pads (K1) underneath and a flexible wrap (K2) around it
- Syldrun (#107)
- CrSb idle-hold and recorder
- all improve-pass levers

**Blockers to a true monolithic single unit:**
1. **Power delivery:** I = P / V gives 2,769 A at 1.8 kW, 5,538 A at 3.6 kW, 18,462 A at 12 kW and 40,323 A at 25 kW. That needs converters in the base and many power layers (bench).
2. **Yield:** at a per-bond yield of 0.9855–0.9987 (from the registered 8-layer 0.89–0.99), bonding all 107 dies gives 0.21 / 0.50 / 0.87. Pre-tested sub-stacks bonded as 19 units give 0.76 / 0.89 / 0.98.
3. **DRAM heat:** memory tolerates less heat than logic, so the HBM needs its own cooling layer (public EP4823313 places a cooling die between).
4. **Light inside the stack:** it loses to bonds, so prisms go at the edges only.
5. **Size:** 9.5-reticle (~8,151 mm², 2027) per package. Bigger means wafer-scale (Cerebras 46,225 mm²), which is P-max only.
6. **Serviceability:** nothing swaps once bonded, so keep a socketed or modular lesser mode.
7. **Rack pads and wrap** are mechanical: they belong in the module base or skin, not in the silicon.

**Verdict:** achievable as **one sealed unit, one SKU, modular inside**. Not achievable as one monolithic bonded block at P-max power with today's yields and current delivery.

## Best per tier (top); lesser kept
| Tier | Shape | Surface | Prism mode | Base / wrap |
|---|---|---|---|---|
| Step 0 GPU-v5 partial | vendor package | the fins / cold plate | prism at off-package I/O only | rack pads |
| **C crystal-lite** | rectangular or hex chiplets, 2.5D | flat or wavy plate, dimpled, one face | reverse prism only at off-package I/O (glass) | pads + wrap |
| **M crystal** | **hex** hybrid stack, CPU + converters in base | wavy/louvered plates (water), dimpled channels, two face | **both** at the package edge (SiN), PIN PD catch points | pads + flexible wrap, H-tree from center |
| **P crystal** | **hex-capsule**, 4–8 layers | dimples + small pimples in the hottest layers; elliptical pins in oil zones | both, plus colors on long hops | full superunit base (#265/#266) + wrap |
| **P-crystal-hard / P-max** | hex-capsule cubes / wafer-scale hex tiles | same, two-phase | same | superunit + rack, H-tree superlink |

Lesser options kept: capsule body, square body, flat surfaces, pimple-only, active-boost optics, monolithic bonding (as a research mode), and light inside the stack (as a research mode only). Build chain: step 0 GPU-v5 → C → M → P → P-hard → **P-crystal (single unit)** → P-crystal-hard → P-max.

## Prior-art notes (no claim text used in any search)
WDM and color splitting by prism, grating, AWG or echelle demux are long public. Other public art:
- Ayar Labs ring WDM, and Avicena microLED arrays
- Lightmatter optically interfaced stacked memory (US11367711B2)
- TSMC prisms in the package RDL (US12210188B2), and Intel through-substrate optical vias (US12313890B2)
- EP4823313 (HBM + optical chiplet + cooling die)
- dimple / protrusion channels (turbine cooling literature)
- plasma-diced hex dies
- interlayer microfluidic pin-fin cooling, hybrid bonding / SoIC, CoWoS-L, and Cerebras wafer scale

Possible room is only in **the specific combination**: a hex or hex-capsule GPU-HBM-CPU-converter stack with passive reverse-prism color catch at edge placements, PIN catch points, dimple/pimple interlayer channels, and the rack-pad base plus wrap as one unit. That is for counsel; it is not proven new.

## Sealed
My own choices are logged as OI-13 to OI-17 in `sealed/OPTIONAL-IMPLEMENTATIONS--SEALED.md`: LED color count, convection share, die counts and saw street, hex-capsule dome, per-tier material picks, and boost bundle sizes. No new sensitive item; the existing sensitive file is unchanged.

## Sources
Ayar Labs/CW-WDM 1 Tbps paper (4.96–5.56 pJ/b, tuning 0.4–0.6 pJ/b); TeraPHY page (16 λ/port); Avicena (Mar/Sep/Nov 2025: <1 pJ/b link, 200 and 80 fJ/b Tx); UGent III-V/Si SOA (540 mW/27 dB, 410 mW/24.7 dB); IPCON 2019 (456 mW/17 dB); SiN loss (SPIE 2018, JLT 2019); SiN dn/dT (Photonica); Nature Electronics 2024 UCIe-3D; dimple/protrusion papers above; plasma dicing (IMAPS, EEJournal); EP4823313; earlier anchors in RESULTS- and IMPROVE-.

Code: `step4/sims_crystal_.py` → `step4/SIM-CRYSTAL-.json`; 9/9 tests pass. Nothing filed, sent or paid. Filed packets untouched.

---

# Part 2: full super-combine run (–)

**The words (verbatim, logged after backups):**
- ****: 
- ****: "?"
- ****: "Yea go full run super combine everything"
- No was relayed to this run (id gap noted, nothing invented).

**Earlier words of the that this builds on:** ; ; "hollow body maybe filled" (Nov 27); ; ; ; ; ; ; .

## Combine
- 2,682 items (every words-master message and inventions-master row from the  ingest, plus 16 GPU/improve knobs and 14 new crystal / shape / water-cube knobs). **7,190,442 ordered pairs scored both ways, 0 skipped.**
- Scorer: hub-fair. Top-10 concentration is 0.16 (largest single hub share 0.178, under the 0.40 flag). 6,347,002 low or zero pairs were cycled back and kept as options; none were dropped.
- Top partners of HCRYSTAL1: HRACKPADBASE1; INV-347; INV347; WORDS-; HSINGLEUNIT1; HGPUSUPERUNIT1
- Top partners of HWATERCUBE1: HFILLGEL1; HNONSTICK1; HNSFLUID1; HNOMOVE1; PNSFLUID1; PNOMOVE1
- Top partners of HSHAPEALL1: HGROOVERIFLE1; HSOLIDBODY1; HHOLLOWEMPTY1; HHOLLOWFILL1; HHEXSHAPE1; HHOLLOW1
- Top partners of HREVPRISMWDM1: CC-PRISMPAIR; HPRISMBOTH1; INV096; HTSUPOL1; CC-OVERLAP; PICK-SC6
- Top partners of HSINGLEUNIT1: HGPUPKGCMP1; PUB-CONPRINT; INV325; INV326; HGPUUNIT1; HPILLG1
- **The combine confirms "we might have it already":** the crystal knob pairs first with the existing items, including:
  - INV347 dimples and diodes, HGPUSUPERUNIT1, and chip-to-chip "one whole thing"
  - HFILLGEL1, HNSFLUID1 (row #189 non-stick fluids), HSOLIDBODY1, HHOLLOWFILL1 and HHEXSHAPE1
  - CC-PRISMPAIR and INV096 (prism pair)

## Shape study (every shape and surface in the catalog)
Combinations tested: 156 fin × texture × fluid, × 8 bodies × 4 hollow levels × 7 layouts = **34,944**, plus 8 duct shapes and 9 water-cube placements.

### Body: solid vs hollow (area = 1; edge/core-cooled max distance to a cooled wall, relative to a solid square)
| Body | Solid | Hollow 5 % | Hollow 10 % | Hollow 15 % | Usable area (solid → 15 %) |
|---|---|---|---|---|---|
| square | 1.001 | 0.482 | 0.435 | 0.405 | 1.0 → 0.85 |
| rectangle_2to1 | 0.709 | 0.587 | 0.538 | 0.501 | 1.0 → 0.85 |
| triangle | 0.874 | 0.501 | 0.467 | 0.438 | 1.0 → 0.85 |
| rhombus_60 | 0.93 | 0.535 | 0.501 | 0.472 | 1.0 → 0.85 |
| hex | 1.075 | 0.459 | 0.411 | 0.373 | 1.0 → 0.85 |
| circle | 1.13 | 0.439 | 0.387 | 0.347 | 0.907 → 0.771 |
| capsule_2to1 | 0.751 | 0.623 | 0.57 | 0.531 | 0.893 → 0.759 |
| hex_capsule | 1.072 | 0.459 | 0.411 | 0.373 | 1.0 → 0.85 |

Reading: a **hollow coolant core is the biggest single shape lever** for a stack cooled from its edges and core. A 5 % core cuts the hex body's farthest point from coolant by 57 % (1.075 → 0.459) for 5 % of area. Solid, the long thin shapes (2:1 rectangle, capsule) are nearest the edges; with a core, hex and circle gain most. Interlayer-cooled stacks already have coolant in every layer, so there the body shape is about reach, tiling and wafer use, not heat. **Conflict:** the hollow core sits where the H-tree root would be, so the root becomes a ring around the core (sealed OI-18).

### Ducts: tubes vs channels vs tunnels (laminar, fully developed; Shah & London 1978)
| Duct | Nu (H1) | f·Re (Darcy) | Heat per pumping (Nu/(fRe)^⅓) | How it is made |
|---|---|---|---|---|
| parallel plates (slot/tunnel) | 8.235 | 96.0 | 1.798 | interlayer gap between bonded dies |
| rect 8:1 | 6.49 | 82.3 | 1.492 | DRIE silicon (very deep, aspect-limited) |
| rect 4:1 | 5.331 | 72.9 | 1.276 | DRIE silicon (deep) |
| round tube | 4.364 | 64.0 | 1.091 | metal/glass tubes, cable chambers; not DRIE silicon |
| rect 2:1 | 4.123 | 62.2 | 1.041 | DRIE silicon |
| hex duct | 4.002 | 60.2 | 1.021 | metal additive; silicon only approx |
| square channel | 3.608 | 56.9 | 0.938 | DRIE silicon, buried as tunnel by bonding |
| triangle (equilateral) | 3.111 | 53.3 | 0.827 | KOH-etch V-groove (approx) |

**Tunnels (slot gaps between bonded dies) win (1.80), then deep 8:1 channels (1.49); round tubes (1.09) are best for feed lines and cable chambers.** Square and triangle channels are kept as lesser options.

### Layouts
| Layout | Path per coolant parcel (straight = 1) | Even temperatures? |
|---|---|---|
| straight parallel | 1.0 | yes |
| wavy path (same span) | 1.11 | yes — sinusoid amplitude 0.25 pitch: arc/span = 1.11 (computed) |
| serpentine single | 8.0 | no — 8 passes (ASSUMED) |
| spiral / nautilus | 5.498 | no — 6 turns into centre (ASSUMED); one long hot path |
| tree / vein manifold (k=2) | 0.5 | yes — feed L/4 + local L/4 |
| H-tree manifold (k=3) | 0.25 | yes — equal-length branches (the #286 pattern), local L/8 |
| web / string mesh | 0.6 | partly — multiple parallel paths; needs bench |

**The H-tree pattern (#286) used as a coolant manifold is best (0.25), then tree/vein (0.50).** Spiral/nautilus and serpentine are kept as lesser options: they make one long, hot path.

### Fins / structures × textures × fluid (the registered  fin run; texture multipliers ASSUMED there; pimple and both scaled from public ratios)
- **Water, metal plate (any tier):** louvered + both 2.15 MW/m² (metal only); wavy + both 2.11 MW/m²; pin-ellip + both 2.07 MW/m²; louvered + grooves+dimples 2.06 MW/m² (metal only); louvered + rifling 2.05 MW/m² (metal only)
- **Water, inside silicon (M/P interlayer):** wavy + both 2.11 MW/m²; pin-ellip + both 2.07 MW/m²; wavy + grooves+dimples 2.01 MW/m²; plain + both 1.97 MW/m²; wavy + dimples 1.96 MW/m²
- **Dielectric (immersion / two-phase):** pin-ellip + both 0.69 MW/m²; pin-ellip + dimples 0.66 MW/m²; pin-ellip + grooves 0.66 MW/m²
- **Oil (tall structures only):** pin-ellip + none 0.60 MW/m²; pin-ellip + grooves 0.60 MW/m²; pin-ellip + pimples 0.60 MW/m²
- **Double layer** (registered): two-sided gives +78 % total in water (+75 % dielectric, +68 % oil), but −11 % per face. Open one-sided gives +10 %.
- **Grooves and rifling:** rifling is the top texture on plain/wavy water fins (+18.6 / +13.1 % mid) but **hurts** offset-strip (−4 %) and everything in oil. Rifling is a 3D helix, so it fits metal tubes and feed lines, not silicon. Grooves are etchable in silicon. Public: grooved/rifled tubes give Nu ×1.1–3.6 and friction ×1.2–3.3; at equal pumping power, 1.0–1.3 (1.77 in transition).
- **Gyroid / honeycomb / foam:** lowest in the registered run (gyroid 1.24 vs plain 1.56 MW/m² in water). Public: gyroid h is +31–140 % over pin fins but PEC is 0.87–0.98, so they stay lesser options. Solid TPMS beats sheet (hollow-wall) TPMS (Sci. Rep. 2025): **solid lattice beats hollow lattice; a hollow body core beats a solid body.**

## Water cube (slightly gelled) and non-stick water
- **As the main heat path: FAILS.** Gel conducts 0.27–0.70 W/mK. A 10 mm gel slab over the 8,147 mm² unit at 1.8 kW would need ΔT 3,150–8,190 K. A hydrogel evaporative sink handles 0.027 W/mm² (public 27 kW/m²), which is 37–296× short of 1–8 W/mm². Evaporating away 1.8 kW uses ~2,871 g of water per hour.
- **As a burst buffer: PASS.** At ΔT 20 K, 1 / 10 / 100 cm³ of gel water stores 84 / 836 / 8,360 J, which rides a +180 W (10 %) burst for 0.5 / 4.6 / 46.4 s. Public hydrogel chip tests show −5 to −7.2 °C and ~15 K swing cut (passive).
- **As a prism medium: PARTIAL.** Water absorbs 0.0012 dB/cm at 450 nm (blue LED: fine), 5.407 dB/cm at 1310 nm and 46.7 dB/cm at 1550 nm (lasers: fails). Hale & Querry 1973.
- **Non-stick water (slip walls): PASS for feed lines.** Public: pressure drop −10 to −30 % (>40 % with posts/ridges). Heat transfer at the wall falls, but heat at equal pumping power rises up to +30 %. Use in tubes, H-tree trunks and feeds, not on hot walls (dimples go there). Risk: the trapped air layer can collapse under pressure.

| Part | Water-cube / non-stick use | Status |
|---|---|---|
| cooling - main loop | NO gel; flowing water ("Water is best period") | gel FAILS (k 0.27-0.70) |
| cooling - burst buffer | gel cube in the hex-capsule dome caps / base pocket; Syldrun times refill | PASS (seconds of burst; table) |
| cooling - backup / edge | hydrogel evaporative pad on edge parts and T1 edge units | PASS low power only (27 kW/m2 = 0.027 W/mm2) |
| feed tubes / H-tree trunks | non-stick (slip) walls | PASS pump power -10..-30% |
| prism medium | gel/water block only for blue-LED colour split; SiN/glass for lasers | PARTIAL |
| base (#11) | no gel in the structural base; gel pocket as buffer only | PARTIAL |
| flexible wrap (K2) + rack pads/feet (K1) | gel-filled flexible wrap and pads: damping + small thermal buffer | PASS mechanical (no damping figure opened - bench) |
| hollow core ("hollow body maybe filled") | flowing coolant, not static gel | static gel core FAILS for heat; OK as reserve |
| standalone piece | sealed gel water cube module: buffer/backup sink that clips onto the unit or rack | PASS as accessory |

**Answer to "integrate into one of the parts?":** yes, into **four**: the burst buffer in the hex-capsule dome caps / base pocket; the gel-filled flexible wrap and rack pads; an edge/backup evaporative pad (low-power parts and T1); and the blue-LED prism block. Also as a **standalone clip-on module**. Non-stick walls go in every feed tube and trunk. Not as the main coolant, not as static core filler, not in the structural base.

## Full specs: every item in the single unit (best pick, options kept, placement)
| # | Item (the source) | Best pick | Placement | Spec (model-only) | Lesser options kept |
|---|---|---|---|---|---|
| 1 | Max GPU core (–) | IMPROVE- M (hybrid) / P (stack) block | center of the crystal | T4-M 1.8 kW: 11.7 / 19.1 / 41.6 PF FP8, 6.48 / 10.63 / 23.14 TF/W; T4-P 3.6 kW: 23.4 / 38.6 / 84.7 PF | C 2.5D, GPU-v5 partial, P-hard, P-max |
| 2 | Body shape  | P: hex-capsule, hollow 5 % core; M: hex, solid or 5 % core; C: rectangular or hex chiplets | whole stack | hollow 5 %: max distance to coolant −57 % for −5 % area; hex reach −12 % vs square; +2 % dies at 25 mm² | capsule, square, triangle, rhombus, circle, 10–15 % cores |
| 3 | Ducts  | slot tunnels between layers + deep 8:1 channels; round tubes for feeds | interlayer / base / feeds | Nu/(fRe)^⅓ 1.80 / 1.49 / 1.09 | square, triangle, hex duct |
| 4 | Coolant layout (#286,  tree/vein) | H-tree manifold k=3 (ring root around the hollow core) | every layer + caps | path 0.25 vs straight 1.0 | tree/vein 0.5, web 0.6, straight, wavy path; spiral/serpentine |
| 5 | Fins / plates  | water: louvered + dimple/pimple both (metal faces); wavy + both / elliptical pin + both (in silicon) | two faces + interlayer | 2.15 / 2.11 / 2.07 MW/m² mid (registered model) | offset-strip, plain, round/hex pins, honeycomb, foam, gyroid; double-layer two-sided +78 % total |
| 6 | Textures  | dimples default; pimples at hot spots; both in hottest P layers; grooves in silicon; rifling in metal feed tubes | channel walls | TPF dimples 1.08 / 1.40 / 4.61; pimples 0.82 / 1.12 / 2.04; both 1.64–1.78; same-temp headroom 1.03 / 1.17 / 1.36× | pimple-only, grooves+dimples |
| 7 | Non-stick water  | slip walls in feed tubes and H-tree trunks | feeds only | pump power −10 to −30 % | none on hot walls |
| 8 | Water cube, gelled  | 10–100 cm³ burst buffer in dome caps / base pocket + gel wrap/pads + clip-on module | caps, wrap, pads, edge | 4.6–46 s of +10 % burst at ΔT 20 K | evaporative edge pad (T1/low power); blue-LED prism block |
| 9 | Prism / reverse prism / both (#7, #19, #96) | both: color split out (prism) + catch in (reverse prism), passive, no ring heaters | package edge + long hops (beyond 7.5–11 mm); never inside the stack | tuning heat −8 to −11 % of link; IDs 8 / 32 / 256 (laser comb) | LED coarse colors; active boost only at metres+ |
| 10 | Clear medium (glass/crystal/quartz) | C glass / fused silica; M/P silicon nitride | edge optics block | SiN 0.3–0.8 dB/cm; dn/dT 7–10× below Si | gel/water (blue only) |
| 11 | Prism spacer  | light-interference spacer around each prism | edge optics block | needs bench (no figure) | — |
| 12 | PIN diodes (diodes) | Ge PIN photodiode per color at each catch point + monitor PINs for heater-free locking | reverse-prism outputs | Ge PD 18 GHz class (public) | pin-fin reading: elliptical pins in oil zones |
| 13 | HBM + memory towers (#8/#9) | towers over/beside the GPU with their own cooling layer | in-stack + beside | already counted in PK6 / towers (no double credit) | HBM-only, towers-only |
| 14 | CPU core (#36 / #214) | on-unit CPU chiplet in the base | base, next to the GPU | board hop removed; credited 0 (no figure) | separate CPU board |
| 15 | Converters (#92, #96, #216) | bit / prism converter pair at the optical gate; power converters in the base | edge gate + base | 2,769 A at 1.8 kW; 40,323 A at 25 kW to deliver | external VRMs |
| 16 | Base (#11) + superunit (#265) + RACKLINK (#266) | crystal base = rack board piece; short light/radio links to the rack | bottom | — | socketed module |
| 17 | Rack feet/pads (K1) + wrap (K2) (/) | gel-filled flexible pads under the base + flexible wrap around the unit, test-best fin shape per fluid | base underside + skin | damping/buffer: needs bench | plain, padded, wrapped feet |
| 18 | H-tree superlink (#286) | equal-length tree from the unit center (ring around the core) | base + rack | — | straight buses |
| 19 | Cooling extras (#171, two-phase, HIMMERS1, freezer/cold /#1178, ice stores above) | water main loop; two-phase dielectric at P-hard; ice/cold store above the unit | loop + rack | cold lever 2.5 / 5 / 7.5 % (improve pass) | oil for tall parts; gel immersion (fails as main) |
| 20 | Syldrun (#107, HSYLCTL1) | times bursts, buffer refills, pumps, colors/IDs, routing | everywhere | raises utilization only (no invented %) | — |
| 21 | Altermagnet CrSb idle-hold + recorder  | all layers | logic + memory layers | avg power −0.25 / 3.6 / 14.25 % | off |
| 22 | Improve-pass levers (format, wide-and-slow, HoldGate, guardband, cold) | all on | core | inside the core numbers | each selectable |

## Single unit: final answer
- **Achievable as one sealed unit (one SKU), modular inside.** Every item above has a place. Pre-tested sub-stacks keep unit yield at 0.76 / 0.89 / 0.98, against 0.21 / 0.50 / 0.87 if all ~107 dies are bonded as one stack.
- **Remaining blockers:** current delivery (2,800–40,000 A), DRAM heat (its own cooling layer), the 9.5-reticle size limit (bigger means wafer-scale, P-max only), no field swaps once bonded, and light losing inside the stack.
- **"We might just have it already now": yes in pieces.** Almost every part already exists in the words and rows (dated above), and already asked for . New in –: the crystal body (hex-capsule, hollow core), the duct/layout/texture placements, PIN catch points, the gel water cube placements, non-stick feeds, and writing it all as **one unit**. As far as these files show, no packet yet describes it as one unit.
- **Numbers vs IMPROVE-:** the core TF/W and PF are unchanged, so the Rubin answer is unchanged (mid case just ahead at ~1.8 kW). For P run harder: T3 +1.2 PF and T4 +1.7 PF in the worst case; otherwise the power caps bind first. Gains outside the FLOPS headline: pump power −10 to −30 % (non-stick feeds), −75 % coolant path (H-tree manifold vs straight), same-temperature headroom 1.03–1.36×, burst riding (gel buffer), and I/O tuning heat −8 to −11 %.

## Prior art added for Part 2
Already public, not the:
- duct Nu tables (Shah & London) and manifold microchannels
- superhydrophobic slip channels (Ou & Rothstein) and hydrogel evaporative chip cooling (Cell Rep. Phys. Sci. 2023; Adv. Sci. 2024)
- grooved/rifled microfin tubes, TPMS/gyroid heat sinks, and dimple/protrusion channels

**the earlier filed disclosure:** PPA-17 (filed Nov 23, 2026) already describes dimpled surfaces and a swirl element over them (flagged in RESULTS-). Counsel decides how that interacts with any new filing.

## Part 2 sources
Shah & London 1978 (laminar duct tables); Hale & Querry 1973 (water absorption); PolyU hydrogel review 2024 (k 0.27–0.70); PMC12401836 (0.484 W/mK); Cell Rep. Phys. Sci. 2023 moisture thermal battery; PMC11672180 Co-hydrogel; Chem. Eng. Technol. 2009 hydrophobic microchannels (−10–30 %); Rothstein Annu. Rev. Fluid Mech. 2010; Appl. Therm. Eng. 2015 SH microchannels; microfin tube papers (NYCU; JEHT 2024; JEHT 2009; IMECE 1995); IEEE SEFET 2025 and Energy Convers. Manag. 2024 gyroid; Sci. Rep. 2025 solid vs sheet TPMS; the registered run-fin-hybrids-.

Code: `step4/sims_shapes_.py` (6/6 tests), `step4/sims_watercube_.py` (5/5), `step4/combine_.py`, and `step4/sims_crystal_.py` (9/9). Nothing filed, sent or paid.

## Confirmed  
"." -> other rack piece = K2 wrapped rack / rack in general, kept alongside the pads. Flag cleared.
