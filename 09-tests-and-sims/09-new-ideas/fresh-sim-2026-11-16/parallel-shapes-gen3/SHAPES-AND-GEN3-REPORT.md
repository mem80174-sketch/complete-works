# Best shapes for every part + Gen-3 / Gen-4 forward concept: the project chip work (PRIVATE)

CONFIDENTIAL. Prepared Mon 16 Nov 2026, about 9:55– (America/Los_Angeles), on the box only. **Nothing was filed, sent, uploaded, bought or downloaded.** Not legal, patent or investment advice. Every number is a **model estimate, not a lab measurement**. **(A)** marks an assumption. the ideas are the. Anything project-tooling added is an **implementation option**. **No drawings were started.**

the request (verbatim): *""*. The owner also asked for Gen-3 and newer generations, plus cut-down versions, *"."*

This job ran **alongside** the main fixed-seed job and wrote **only** inside `fresh-sim-2026-11-16/parallel-shapes-gen3/`. It used a private copy of the models (`code/prism-concept/`), with the sandbox pointed at that copy instead of `/tmp`. The main job's files were only read.

---

## What this means for you

- **The best tower shape is a long rectangle with a hole down the middle for coolant.** A 4:1 tower with a 20–30 % coolant core gave **+27 to +36 % package speed for Gen-1 today**, **+6.6 to +8.4 % for Gen-2 near-term** and **+2.7 to +3.4 % at the Gen-2 ceiling** (model). A plain long rectangle with no hole gives about **+8 to +18 % for Gen-1** and **+1 to +4 % for Gen-2**.
- **Correction to an old file.** The earlier study said rectangles win because they have more **edge for light lanes**. That turned out not to be the reason. Lane spacing is nowhere near its limit (99–337 µm actual vs 69.4 µm minimum), so extra edge adds **0 %**. All of the gain comes from **more side wall to cool**. Two separate methods agree on this. The edge benefit still matters as **claim protection**, in case someone uses fewer colours.
- **Arranging long towers like sun rays around the GPU fits far more towers right against it.** That means 24–36 towers touching the GPU instead of about 4–18, with as many or more sites in total. Today's 12-tower builds don't need this, but **Gen-3 does**, because it uses 16–24 towers around.
- **Oval cooling pins beat round ones.** In a real 2-D flow-and-heat simulation, oval (2:1) pins move about **26–39 % more heat for the same pumping power** than round pins, and teardrop pins about 11–19 %. Diamond and triangle pins are worst.
- **Some parts don't really care about shape.** These are the enclosure outline, the board, the rack, the honeycomb vs square tower grid, hexagonal dies, and the hot-spot grid pattern. Each gains under 1 %. They still go into the claims as alternates, so nobody can design around you by changing the shape.
- **A real risk turned up.** A 45° **glass** prism face only reflects light by itself (total internal reflection) with **air** behind it, and even then the margin is just 1.3°. With coolant, underfill or oxide behind it, it **does not reflect** unless it has a mirror coating. Silicon prisms reflect with 20–38° of margin. This needs a check before drawings.
- **Gen-3 (about 2031–2035, projection):** about **25,000–57,000 TB/s per package** at about 135–240 kW, roughly **26–34× a Vera Rubin NVL72 per kW** at rack level (estimate). **Gen-4 (2036+, projection):** about **90,000–118,000 TB/s per package**, roughly **38–44×**. These are **model projections outside the tested range, not proven sims**. They need about 7 new inventions or lab proofs (§T2.4).
- **Cut-down versions work and open more buyers.** An edge card gives 28 TB/s today (Gen-1) or 96 TB/s with near-term memory. A 2-tower partial build gives 25 TB/s. A small-device version with near-term memory gives **9.6 TB/s at 143 W**. A laptop version on **today's** memory does **not** fit 150 W in the model (the smallest tower is too big), so it needs a smaller tower design.

---

## How to read this

*In plain words: what was run, which random-number seeds were used, and how much to trust each number.*

| Job | File | Method | Seed(s) | Second method |
|---|---|---|---|---|
| T1 tower footprint shapes | `sims/t1_tower_shapes.py` | Unchanged ceiling-v4 tower model (private copy); shape changes edge-lane length and side-wall cooling | **3101**, repeat **3102** | `t6_side_cooling_check.py` (thermal only, no randomness) + seed repeat + "edge only / side only / no pitch limit" split |
| T2 geometry screens (arrangement, GPU outline, dies/wafer, shaft beams, latch detector, prism, delay line, channels, manifolds, vents) | `sims/t2_geometry_screens.py` | Geometry, optics and hydraulics formulas | MC **3401**, repeat **3402** | Analytic bounds, a second loss formula, a polynomial vs table check, and a header-loss sweep (each noted in its block) |
| T3 cooling pin shapes | `sims/t3_pinfin_lbm.py` | 2-D lattice-Boltzmann flow + heat (written for this job) | deterministic (3301 logged) | Grid refinement D=20 → 30 |
| T4 heat-spreader patterns | `sims/t4_spreader_planform.py`, `t4b_hotspot_layout.py` | 2-D finite volume | deterministic (3501 logged) | Grid refinement; 1-D estimate; hot spots vs the main job's 3-D model |
| T5 Gen-3 / Gen-4 / cut-down | `sims/t5_gen3_gen4.py`, `t5b_small_device.py` | ceiling-v4 model pushed past its tested range (A) | **3201**, repeat **3202**; **3203** | `t7_gen3_check.py` (memory-energy power floor) + seed repeat |

**Seed noise found (T1):** Gen-1 is counted in 512-bit steps, and one step is **9.1 %**. Seeds 3101 and 3102 disagreed by one step on **1 of 45** Gen-1 rows (hex). On Gen-2 they differed by **≤0.6 % (near)** and **≤0.7 % (ceiling)**. **So any Gen-2 shape gain under about 1 % is within noise.** The main job is fixing the shared random stream; these seeds are independent of it.

Main-job inputs that were read only: `FRESH-SIM-REPORT.md`, `results/shapes/*.json`, `results/ceramic/gen3_projection.json`, `IDEA-PRISM-OPTICAL-STACK.md`, `lawyer-package/v2/PEAK-CEILING-STUDY.md`, `lawyer-package/v3/01-CLAIMS-v3.md`. Copies of the main job's shape and Gen-3 results sit in `results/from-main-job/` for comparison.

---

# TASK 1: Best shapes for every part

## Summary table (winner per part)

*In plain words: one line per part, with what won, what came second, how much it helps, and whether to keep it.*

"Keep?" means it beats the current design by ≥1 % **or** broadens or protects the claims.

| Part | Winner | Runner-up | Gain vs current (model) | Main trade-off | Keep? |
|---|---|---|---|---|---|
| **Memory tower footprint** | **Hollow 4:1 rectangle, 20–30 % coolant core** | Long rectangle 6:1–8:1 (no hole) | Gen-1 today **+27 / +36 %**; Gen-2 near **+6.6 / +8.4 %**; Gen-2 ceiling **+2.7 / +3.4 %** TB/s. 8:1: +18 % / +3.6 % / +1.7 % | +25–43 % footprint; through-die hole and sealed core are **new processes**; dies/wafer −3 % (4:1) / −6.5 % (8:1) | **Yes** (≥1 %, and a strong new embodiment) |
| Tower **arrangement** around the GPU | **"Sunburst": long towers pointing at the GPU** (4:1 for T3, 3:1 for T4) | Round towers on a hex lattice (closest centres) | First-ring sites **24 (T3) / 32–36 (T4)** vs ~4–18 for square/hex grids; total sites the same or more (84 vs 79; 122 vs 118) | Each long tower's far end sits ~22 mm away, so I/O goes at the GPU end | **Yes** (enables Gen-3's 16–24 towers around; blocks workarounds) |
| Honeycomb (hex) tower grid | Not better | — | Sites −4 % (T3) / +2 % (T4) vs square; first ring 3–4 | Hex dies need plasma or laser dicing | Claim as alternate only |
| **Prism / turning element** | **Silicon (or lithium-niobate) prism with 45° TIR face; or glass with mirror-coated faces in a two-reflection, tilt-proof turn** | 54.74° etched silicon faces (free from wet etch, but turn 109.5° not 90°) | Avoids **0.4 dB (0.5° tilt) to 1.6 dB (1° tilt)** loss per turn = about 9–31 % less laser power for that turn | Coated faces add a process step; double reflection is bigger | **Yes**, and **check the glass-in-coolant risk** |
| TwinPath short/long **delay path** | Spiral (waveguide) or zig-zag bounce (free space, the "bounce") | Serpentine fold | Area is tiny either way (≤0.2 mm² on chip); 0 % TB/s | Loss and tolerance matter more than area | Claim all shapes; no TB/s gain |
| **Light shaft** beam layout | **Hexagonal (triangular) beam lattice** | Square lattice | **+15.3 to +19.1 % more beams** in the same shaft, or −13.4 % shaft area | None significant | **Yes** (claims; frees area). 0 % TB/s today, since the shaft doesn't limit the model |
| HoldGate **latch** detector outline | **Round** (octagon nearly equal, 0.4 % bigger) | Hexagon (+1 %) | 5.9 % less detector area than square, about **+3 % lane-rate headroom** if the detector is half the latch capacitance (A) | Round cells tile less well; octagon is the practical pick | **Yes** (margin + claims) |
| **GPU/CPU die outline** | Two dies side by side or a 2:1 die (more edge for towers) | Reticle shape 26×33 (+0.7 %) | **+6 to +8 % GPU edge length** for towers to touch | Single dies are capped by the reticle (26×33 mm) | Yes, as a package option + claims |
| GPU **hot-spot layout** | **Spread hot spots as far apart as possible** | Line | **−4.2 to −4.5 °C** peak vs clustered (two methods agree); square vs hex grid differs by <0.5 °C | Floor-planning freedom | **Yes** (a real °C gain); lattice shape: claim only |
| Base **power wiring** | Mesh with rays out from under the GPU (reasoning) | Square mesh | < 1 % (not simulated) | Routing-tool support | Claim only |
| Base / interposer **endpoint lattice** | **Hexagonal lattice** | Square | +15.5 % endpoints per area at the same pitch; **+3.6 %** delivered TB/s in the 30 µm / 50 % case; **0 %** at today's best (20 µm / 50 %) | Can exceed the 1.0 W/mm² endpoint heat limit (see note) | **Yes** (claims; saves 13.4 % endpoint area) |
| **Heat spreader** pattern | **Diamond veins radiating from the hot spots (8-arm star)** | Diamond islands under the hot spots + 4 veins | **−1.9 °C (−9 %)** peak vs plain copper; only about **0.2 °C (~1 %)** better than mixing the same diamond in evenly | Diamond cost; patterned inserts | Small gain; keep as a claim embodiment. The **material** is what matters |
| **Cooling pins** | **Oval 2:1 (long axis along the flow)** | Teardrop | **+26 % (Re 60) / +39 % (Re 150)** heat at the same pumping power vs round (see T3) | Pins must face the flow direction (no cross-flow) | **Yes** (≥1 %) |
| Cooling **channel cross-section** | **Tall narrow rectangles (4:1–8:1)** | 2:1 rectangle | Several times more heat transfer per footprint (laminar, known result) | More pumping, more clogging risk, deep etch | Yes (already common practice; claim ranges) |
| Cooling **channel network** | **H-tree / fractal (equal paths), or fed from the centre** | Reverse-return (Z) | Flow imbalance **1.00 (H-tree) / 1.06–1.16 (centre-fed)** vs **1.6–2.2 (U-type)** across 8–16 branches | The tree takes more volume | **Yes** (evens out the hottest chip) |
| **Vents** (the vented case) | **Hex honeycomb**: 6.4 mm cell for air, 3.2 mm cell where EMI shielding matters | Square wire mesh | Lowest loss (K 0.2 vs 4.4 for 50 % perforated plate); 3.2 mm cell gives **~108 dB** waveguide shielding (rule of thumb) | Depth (12.7 mm) | Yes, as an enclosure embodiment. Rack power gain < 1 % (main job: enclosure total 1–1.8 %) |
| **Enclosure** outline | Rounded (bellmouth) air entries | Square-edged box | Entry loss 0.5 → ~0.04 dynamic heads, about 1 Pa at 2 m/s: **negligible** | — | Claim only |
| **Board** | Standard rectangle (OAM/OCP) with sunburst placement and power fed from underneath | Round or hex board for small devices | **< 1 %** from the outline itself | Standards fix the outline | Claim only |
| **Tray** | Centre-fed or H-tree cold-plate manifold | Reverse-return | Same imbalance numbers as the channel network | — | Yes (evens out temperatures) |
| **Rack / airflow** | Front-to-back with hot-aisle containment (air); reverse-return or centre-fed liquid headers | Chimney (bottom-to-top) | Chimney draft is only ~1.5 Pa for a 2 m rack at a 20 K rise: **negligible** vs fans | — | Claim only |

---

## T1. Tower / die footprint (the big one)

*In plain words: we tried 45 tower outlines in the same tower model the main job uses, and checked them two ways.*

Same 121 mm² of silicon per die in every case. Package TB/s, seed 3101 (`results/TABLES.md` has all 45 rows with the 3102 repeat):

| Shape | Footprint mm² | Gen-1 today | Gen-2 near | Gen-2 ceiling |
|---|---|---|---|---|
| Square (current) | 121 | 101.4 | 6,412.8 | 14,401.5 |
| Round | 121 | −9.1 % | −0.6 % | −0.7 % |
| Hexagon | 121 | 0 % (seed 3102: −9.1 %) | −0.6 % | −0.7 % |
| Rect 4:1 | 121 | +9.1 % | +1.2 % | +0.3 % |
| Rect 8:1 | 121 | +18.1 % | +3.6 % | +1.7 % |
| Stadium / rounded 4:1 (corner-stress options) | 121 | 0 % | +1.2 % | +0.3 % |
| Hollow square, 20 % coolant core | 151 | +18.1 % | +3.6 % | +1.7 % |
| Hollow square, 20 % **light** core (shaft in the hole) | 151 | 0 % | +0.6 % | +0.3 % |
| **Hollow 4:1 rect, 20 % coolant core** | 151 | **+27.2 %** | **+6.6 %** | **+2.7 %** |
| **Hollow 4:1 rect, 30 % coolant core** | 173 | **+36.3 %** | **+8.4 %** | **+3.4 %** |
| Hollow 4:1 rect, 20 %, half light / half coolant | 151 | +18.1 % | +4.8 % | +1.7 % |
| Rect 8:1, edge only (no extra cooling) | 121 | **0 %** | **0 %** | **0 %** |
| Rect 8:1, side cooling only (no extra edge) | 121 | +18.1 % | +3.6 % | +1.7 % |
| No lane-pitch limit at all (square) | 121 | 0 % | 0 % | 0 % |

**Second-method check (thermal only, no random numbers; `results/t6_side_check.json`).** This looks at the tower's allowed heat as side-wall cooling scales with perimeter:

| Shape | C1 cooling (Gen-1 today) | C4 (Gen-2 near) | C5 (Gen-2 ceiling) |
|---|---|---|---|
| Rect 4:1 | +7.9 % | +1.7 % | +0.8 % |
| Rect 8:1 | +18.6 % | +4.0 % | +1.8 % |
| Hollow 4:1, 20 % coolant | +32.2 % | +6.9 % | +3.1 % |
| Hollow 4:1, 30 % coolant | +41.3 % | +8.9 % | +4.0 % |
| No side wall at all | −31.4 % | −6.8 % | −3.1 % |

These match the full model within one 512-bit step. **Conclusion:** the gain is side-wall cooling, and it shrinks as the in-stack cooling gets better (C1 → C5), because side walls then carry a smaller share of the heat.

**Assumptions to know:**
- Side-wall cooling scales with cooled wall length (A).
- A coolant core is treated as no better per mm than the foil wrap (A, conservative; direct liquid would likely be better).
- Silicon per die stays at 121 mm², so hollow towers have bigger footprints.
- Package sites are not the limit (T3 has 76–92 sites; 12–24 are used).

**Manufacturability:**
- Rect 4:1 is 5.5 × 22 mm, which fits the reticle and costs −3.2 % dies/wafer.
- Rect 8:1 is 3.9 × 31 mm. It fits the 33 mm reticle side but costs −6.5 % dies/wafer, with more warp and handling risk (A).
- The hollow core needs a through-die opening (deep etch / plasma dicing) and a sealed coolant passage through bonded dies. **Neither is a standard HBM process today (invention + lab proof).**

**Claims impact:** current D6 covers **only rectangles 1:1–4:1**. A competitor using 6:1–8:1 or a hollow tower would be outside D6. See the suggested wording in §Claims.

## T1-b. Arrangement around the GPU

*In plain words: how many towers can sit right against the GPU, for each layout.*

From `results/t2_geometry.json` G1. This is our own placement code, separate from the main job's P1. The definitions differ slightly: we keep a 1 mm gap from the GPU keep-out band, so the square-grid total is 79 here vs the main job's 92.

| Package | Square grid | Hex honeycomb | Round on hex | **Sunburst 4:1** | **Sunburst 3:1** | Sunburst 8:1 |
|---|---|---|---|---|---|---|
| T3 (1,600 mm² GPU) sites / touching GPU | 79 / 0 | 76 / 3 | 80 / 4 | **84 / 24** | 80 / 20 | 80 / 32 |
| T4 (3,200 mm² GPU) sites / touching GPU | 118 / 0 | 120 / 4 | 107 / 6 | 120 / 36 | **122 / 32** | 114 / 48 |

Second method (analytic bounds): sunburst ring ≤ 25 (T3, 4:1) / 36 (T4, 4:1); square ring ≤ 18 / 23. Both agree with the counts.

What it means: today's models use 12 towers around, and a hand-placed square ring already fits 12–18. **The win shows up at Gen-3 (16–24 around) and for short base hops** (the I/O end of each radial tower touches the GPU).

## T1-c. Optics: prism, delay path, shaft, latch

*In plain words: shapes for the light parts. One real risk was found.*

- **Prism faces (G6).** Total internal reflection at a 45° face needs (outside index / prism index) < sin 45°.
  - **Fused-silica glass at 1310 nm:** margin is only **1.3°** with air behind it, and there is **no TIR** with coolant (n 1.33), underfill (1.50) or oxide (1.447) behind it.
  - **Silicon:** margin 19.7–28.4° at 45°, in every surround.
  - **Lithium niobate:** 0.7–17° depending on the surround.
  - Implementation option: use silicon/LN prism faces, or put a metal/dielectric mirror on glass faces.
- **Tilt.** A single 45° mirror doubles any tilt error. A **two-reflection (pentaprism-type) turn holds 90°** no matter the tilt. Coupling loss for a 5 µm mode in glass: **0.1 / 0.4 / 1.6 dB at 0.25 / 0.5 / 1.0° tilt** with a single mirror vs ~0 with a double. In silicon the loss per degree is 2.4× higher (1° → 2.34 dB), which makes the tilt-proof turn more valuable there.
- **TwinPath delay (G7).** One bit of extra path is 2.23 mm in a silicon waveguide at 32 Gb/s, or 6.46 mm in glass. Areas are 0.003–0.2 mm², tiny next to a 121 mm² die. In free space, a zig-zag bounce at 30° covers that in 3.2 mm of lateral length. Shape choice here is about loss and tolerance, not area.
- **Shaft beam lattice (G4).** A hex lattice fits **+15.3–19.1 % more beams** (enumeration) vs the analytic +15.5 %.
- **Latch detector (G5)**, area for 95 % capture of a Gaussian spot:
  - round 4.70 w0², octagon 4.72, hexagon 4.74, square 4.99 (+6.2 %);
  - analytic round 4.71: matches;
  - seed 3402 repeat within 0.5 %.

## T1-d. Cooling: pins, channels, networks, spreader, hot spots

*In plain words: which cooling shapes move the most heat for the least pumping.*

**Pins (T3, 2-D lattice-Boltzmann flow + heat, every pin the same cross-section area, Pr = 1 (A), in-line row at 4-diameter pitch).** Numbers are relative to a round pin. "Merit" means heat moved at the **same pumping power** (heat ÷ pressure-drop^⅓):

| Pin shape | Re 60: heat / pressure drop / **merit** | Re 150: heat / pressure drop / **merit** | Grid check D=30 (Re 60) merit |
|---|---|---|---|
| Round (reference) | 1.00 / 1.00 / **1.00** | 1.00 / 1.00 / **1.00** | 1.00 |
| **Oval 2:1, long axis along the flow** | 1.08 / 0.63 / **1.26** | 1.05 / 0.43 / **1.39** | **1.27** (converged) |
| Teardrop (round nose, tapered tail) | 1.04 / 0.71 / **1.17** | 0.95 / 0.62 / **1.11** | 1.19 |
| Square, flat face to the flow | 0.99 / 1.01 / 0.99 | 0.91 / 1.01 / 0.91 | — |
| Hexagon (flat or corner to the flow) | ~1.00 / 1.13 / 0.96 | 0.98–1.03 / 1.30–1.34 / 0.90–0.93 | — |
| Diamond (square corner to the flow) | 1.01 / 1.57 / 0.87 | 1.16 / 2.46 / 0.86 | — |
| Triangle, flat face to the flow | 0.93 / 2.24 / 0.71 | 1.12 / 3.80 / 0.72 | — |

**Winner:** oval, **+26 to +39 %** heat at equal pumping. **Runner-up:** teardrop, +11 to +19 %. Diamond and triangle pins move a little more heat, but only at 1.6–3.8× the pressure drop. The second method (grid refinement) moved the oval merit by only 0.3 % and the teardrop's by 2 %.

**Channels (G8):** Shah & London laminar values. The polynomial check matches the table to <0.1 %. Tall narrow rectangles win per footprint, which is a long-known result. At equal pumping they pass less flow, so the coolant warms more.

**Networks (G9).** Flow imbalance max/min across branches, with header loss 0.3× branch loss (A):

| Branches | U-type | Reverse-return (Z) | Centre-fed | H-tree |
|---|---|---|---|---|
| 8 | 1.59 | 1.23 | 1.06 | 1.00 |
| 16 | 2.23 | 1.55 | 1.16 | 1.00 |

Second method (header ratio 0.1 / 1.0): U 1.21–4.76, Z 1.08–2.56, centre-fed 1.02–1.50. The ranking is the same in every case.

This model counts friction only. Real Z-type headers can lose some of their edge from momentum effects (A).

**Spreader (T4).** 30 × 30 mm copper, 20 × 20 mm die with 4 hot spots, 15 % diamond:
- plain Cu: 20.76 °C rise;
- uniform Cu-diamond: 19.09;
- **8-arm star: 18.78 (refined grid 18.86)**;
- islands + veins: 18.99 (19.08);
- H-tree: 19.45; cross: 19.62; leaf-vein: 19.71; honeycomb and rings: 20.03.

The 1-D lower bound is 10.2 °C (plate average), consistent. Note that the coarse grid gave the star 17.5 % diamond vs 16.0 % on the refined grid, so compare the refined numbers.

**Hot spots.**
- 2-D model: clustered 25.25 °C vs spread 8 mm 20.76 (**−4.5 °C**); hex-lattice-type 21.23–22.38.
- Main job's 3-D model: 65.94 vs 61.71 (**−4.2 °C**); hex 61.84.
- The two methods agree. Spreading is what counts; the lattice shape doesn't.

## T1-e. Base, enclosure, board, tray, rack

*In plain words: the outer layers mostly don't care about shape. Here is where they do.*

- **Base wiring / cell layout (physics reasoning, not simulated):**
  - Power and ground in the base work best as a **mesh with straps running out like rays from under the GPU**, so current takes the shortest path to the hot centre. A plain square mesh is the runner-up. A hexagonal mesh has 3 directions instead of 2, so it spreads current about evenly in all directions. The resistance gain is small (A, roughly a few %) and routing tools handle it poorly.
  - Optical endpoint cells: hexagonal lattice (above).
  - Signal escape from each tower: put the I/O on the tower end nearest the GPU (sunburst).
  - **Gain:** under 1 % TB/s in these models (base power is a small share; main job's base-v6). **Keep as claim alternates.**

- **Endpoint lattice note:** the main job's P7 rows showed a hex lattice delivering *less* (7,643 TB/s) at 25–35 % endpoint area. That is **not** a flaw of the lattice. With 15.5 % more endpoints, endpoint heat reached **1.03 W/mm², above the model's 1.0 W/mm² limit** (`base_v6.py` `EP_FLUX_MAX`), so the model dropped the around-traffic. At 50 % area (0.96 W/mm²) hex delivers the full 15,286 vs square 14,754 (+3.6 %). **Use hex to save endpoint area, or pair it with slightly lower endpoint energy.**
- **Dies per wafer (G3, 121 mm²):**
  - square 506 (formula check 502), hex 507 (+0.2 %);
  - 2:1 502, 4:1 490 (−3.2 %), 8:1 473 (−6.5 %).
  - Same area means the same defect yield (A).
- **Vents (G10):** Idelchik and Borda formulas agree within ~15 %. A hex-staggered hole pattern can reach 90.7 % open area vs 78.5 % for a square pattern.
- **Enclosure, board, rack:** standards (OAM/OCP, 19"/21" racks) fix the outlines. Physics checks give < 1 % (bellmouth inlet ~1 Pa saved; chimney draft ~1.5 Pa). **Shape doesn't help here beyond claim coverage.**

---

# TASK 2: Gen-3 and Gen-4 forward concept (PROJECTIONS, NOT PROVEN SIMS)

## T2.1 What the projection is

*In plain words: we pushed the model's dials to plausible 2031–2040 values to see the range. The model was never validated out there.*

The ceiling-v4 tower model was run with knobs **past its allowed ranges** (every one is an **(A)**):
- cooling levels C6a/C6b/C7 (diamond or AlN-composite interlayer cavities with embedded two-phase cooling: cavity 25/20/15 and top 5.5/4.5/3.5 mm²K/W);
- lane rate 40–64 Gb/s;
- 128–256 colours;
- 4–6 edge rows;
- laser efficiency 35–45 %;
- extra loss cut 4.5–5 dB;
- memory energy 0.45–0.25 pJ/bit;
- 16–24 towers around + 12–24 on top;
- thermal margin 7–5 %.

GPU watts were held at Gen-2 (1.2 kW, A).

## T2.2 Ranges

*In plain words: the low-to-high spread for each generation, with the best tower shape.*

Seed 3201, repeat 3202 within ±0.6 %:

| Concept | Years | Package TB/s | Package kW | TB/s per pkg kW | Rack estimate × VR NVL72 per kW* |
|---|---|---|---|---|---|
| Gen-2 ceiling (today's top, reference) | — | 14,352 – 14,795 | 98 – 101 | 144 – 146 | ~20.6× (main job: 20.4×) |
| **Gen-3 low / mid / high** | ~2031–2035 | **25,160 – 57,216** | 134 – 240 | 187 – 239 | **~26× – ~34×** |
| **Gen-4 low / high** | ~2036+ | **89,729 – 117,965** | 334 – 383 | 268 – 309 | **~38× – ~44×** |

*Rack estimate = package TB/s per kW × 0.868, the Gen-2 ceiling rack/package ratio from the fresh report (A). The yardstick is Vera Rubin NVL72 at 6.17 TB/s per kW.

**Best shape in Gen-3/4:** the hollow 4:1 coolant-core tower adds only **+1.9 to +2.3 % (Gen-3)** and **+1.5 to +1.6 % (Gen-4)**. The square tower is within 1 % on TB/s per kW. That fits T1: the better the in-stack cooling, the less shape matters. Shape at Gen-3/4 is mostly about **arrangement** (sunburst, needed for 16–24 towers around) and **claims**.

**Second-method check (`results/t7_gen3_check.json`).** Memory energy × bits moved + GPU makes up **62–69 %** of the model's package power in every case. The rest is latch, clock, transmitters and lasers, so the power figures hang together.

**Warning.** Heat per tower is **29–46 W/mm² of footprint** (Gen-2 ceiling is already 24). That is far beyond anything shown in a lab today. **These ranges are only as good as the cooling assumptions C6/C7.**

## T2.3 What each knob is worth (main job's one-at-a-time run, read only)

*In plain words: which future invention gives the most speed.*

Starting from Gen-2 ceiling (14,352 TB/s):
- memory energy 0.57 → 0.35 pJ/bit: **+36 %**;
- better interlayer cooling (C6b): **+36 %**;
- 24 towers around: **+50 %** (needs the sunburst arrangement);
- thinner margin 5 %: **+6 %**;
- 50 Gb/s lanes alone: −1 % (heat-bound);
- 256 colours alone or 5 rows alone: 0 % (heat-bound).

**So for Gen-3, cooling and memory energy matter far more than faster lanes or more colours.**

## T2.4 Inventions and lab proofs Gen-3/4 need

*In plain words: what must be invented and proven, and where the parts come from.*

| # | Needed | Lab proof | US vs foreign supply (A unless noted) |
|---|---|---|---|
| 1 | Interlayer cavity + two-phase cooling at ≤20–25 mm²K/W (C6), ≤15 (C7), diamond/AlN walls | Heater-die stack thermal test vehicle | CVD diamond: US growers exist (A, names not re-checked this run); AlN ceramics mainly Japan/Germany/China with some US (A) |
| 2 | Memory arrays at 0.25–0.45 pJ/bit | DRAM/array test chip | HBM-class DRAM: Korea; US not before ~2029 (main job, `us_supply.json`) |
| 3 | HoldGate latch at 40–64 Gb/s (about 2.2–1.4 fF by the model's rate × C rule) | Latch test chip | US foundries OK (TSMC AZ / Intel AZ per main job) |
| 4 | 192–256-colour comb + demux | Comb + AWG bench demo | InP lasers: Coherent TX (US) per main job; indium 100 % imported (USGS, per main job) |
| 5 | 35–45 % efficient lasers | Laser bench | Same as 4 |
| 6 | Hollow / coolant-core towers (through-die opening, sealed passage) | Bonded-stack coupon with leak test | Process can be done in the US (deep etch); no supplier lock-in (A) |
| 7 | 16–24 radial towers + short base hops; 1.0+ W/mm² endpoint layer | Package mock-up + endpoint thermal test | ABF substrate has no US source (main job); glass-core option |

## T2.5 Cut-down versions (more buyers)

*In plain words: smaller, cheaper versions for edge, workstations and small devices.*

Today's Gen-1 knobs unless noted; caps and GPU watts are (A). Seeds 3201/3202 agree; small device seed 3203.

| Version | Towers | Package TB/s | Package W | Note |
|---|---|---|---|---|
| Edge card (GPU 350 W, 1.2 kW cap), Gen-1 | 4 | 27.6 | 1,130 | Buildable sooner |
| Edge card, Gen-2-near memory | 4 | 96.0 | 1,156 | 3.5× the Gen-1 edge card |
| Workstation / budget (GPU 600 W, 2 kW cap) | 4 | 46.1 | 1,890 | |
| Partial build: 2 towers on a Gen-1 GPU | 2 | 25.3 (4:1 towers: 27.6) | 1,710–1,770 | Upgrade path, sell towers in pairs |
| Half Gen-2-near package (6 towers, 2.5 kW cap) | 6 | 153.6 | 2,500 | |
| Small device, Gen-2-near memory (GPU 60 W, 150 W cap) | 1 | **9.6** | 143 | Far above any laptop memory today |
| Small device, Gen-2-near memory (GPU 100 W, 300 W cap) | 1 | 24.0 | 301 | |
| **Laptop on today's Gen-1 memory (150 W cap)** | 1 | **does not fit** | — | **Needs a smaller tower (fewer dies, < 2,048 bits): a new design task** |

Comparing these package-level TB/s per kW figures with the NVL72 *rack* number is **not** like-for-like, so no × figure is given for cut-downs.

---

## Claims: suggested wording (for counsel; project-tooling drafts, project decides)

*In plain words: wording that keeps every shape inside your claims so changing the shape doesn't get around them.*

1. **Replace D6** ("rectangular footprint with aspect ratio 1:1–4:1") with:
[Chat quote omitted]
2. **New D6a (hollow tower):**
[Chat quote omitted]
3. **New D6b:**
[Chat quote omitted]
4. **New E6 (arrangement):**
[Chat quote omitted]
5. **New D11 (shaft):**
[Chat quote omitted]
6. **New A-group dependent (turning element):**
[Chat quote omitted]
7. **New B-group dependent (latch):**
[Chat quote omitted]
8. **New C-group dependents (cooling):**
   - > pin fins of elliptical, teardrop, round, hexagonal, diamond or square cross-section, the elliptical or teardrop pins aligned with the coolant flow;
   - > coolant channels of rectangular cross-section with height-to-width ratio 1:1–20:1;
   - > a coolant distribution network branching in a tree with substantially equal path lengths to each cooled region, or fed from its centre;
   - > high-conductivity inserts in the heat spreader arranged radially from processor hot-spot regions.
9. **New E-group dependent (base):**
[Chat quote omitted]
10. **Enclosure (under the latch-signal group, per the main job):**
[Chat quote omitted]
11. **Gen-3/Gen-4 coverage:** make ranges wide enough to read on the projections:
    - lane rate 10–100 Gb/s;
    - 1–512 colours;
    - 1–8 edge rows;
    - 1–64 towers per package;
    - interlayer coolant cavities "after every 1 to 4 dies";
    - base or interlayer of "silicon, glass, ceramic (including aluminium nitride and LTCC) or diamond".

    Keep the D1 bit range open-ended above (e.g. "at least 2,048 bits"), since Gen-3/4 reach 180,000–307,000 bits per tower.

## Risks and things that don't help

*In plain words: where these numbers could be wrong, and what not to spend time on.*

- **Glass prism faces in coolant or underfill don't reflect on their own** (above). **Check the design's prism material and surround before drawings.**
- **Side-cooling scaling is an assumption.** If the side wall turns out not to cool as well as modelled, the long or hollow tower gain shrinks toward 0. A lab coupon is needed.
- **The hollow core is a new process** (through-die opening + sealed passage). Its yield and cost are unknown.
- **Gen-1 numbers move in 9.1 % steps.** Treat Gen-1 shape gains as about ±9 %.
- **Gen-2 gains under ~1 % are within seed noise.**
- **Gen-3/4 are extrapolations** with 29–46 W/mm² per tower footprint. Treat them as roadmap ranges for buyers, not specs.
- **Pin-fin results are 2-D at Pr = 1** (water is Pr 4–7). Rankings usually hold, but absolute gains will differ, and a 3-D check is needed.
- **No help (beyond claims):** enclosure, board and rack outlines; honeycomb vs square tower grid; hex dies; hot-spot grid shape; delay-path shape (area); the 54.74° etched face (prior art exists for silicon V-groove mirrors, A).
- **Prior art (A, not searched this run):** manifold/embedded microchannels, oval and teardrop pin fins, honeycomb EMI vents, pentaprism-type turning and fractal coolant networks are all known in general. Value comes from **combining them with the methods** (TwinPath, HoldGate, latch-driven gating and cooling).

## Glossary

*In plain words: the terms used above.*

- **Aspect ratio:** length ÷ width (4:1 = four times longer than wide).
- **Coolant core / hollow tower:** a hole down the middle of the memory stack for coolant to flow through.
- **Sunburst:** long towers placed like sun rays, with one end touching the GPU.
- **First ring:** towers right against the GPU.
- **TIR (total internal reflection):** light bouncing off a face by itself, with no mirror coating, which only works above a certain angle.
- **Pentaprism-type turn:** two mirror faces that always turn light 90° even if the part is tilted.
- **Pin fins:** small posts in a cooling channel that the coolant flows around.
- **Re (Reynolds number):** how fast and "pushy" the flow is.
- **Manifold:** the pipe that splits coolant among many plates.
- **H-tree:** a branching layout where every branch is equally long.
- **Seed:** the starting number for random draws, fixed so a run repeats exactly.
- **Projection:** a number from pushing the model beyond what has been tested, not a proven result.
- **(A):** assumption.

## Files (all inside `fresh-sim-2026-11-16/parallel-shapes-gen3/`)

*In plain words: where everything lives.*

- `SHAPES-AND-GEN3-REPORT.md`: this report.
- `MERGE-NOTES.md`: exactly what to merge into the main models, and how.
- `sims/`:
  - `common.py` (loader + per-sim seeds)
  - `t1_tower_shapes.py`
  - `t2_geometry_screens.py`
  - `t3_pinfin_lbm.py`
  - `t4_spreader_planform.py`
  - `t4b_hotspot_layout.py`
  - `t5_gen3_gen4.py`
  - `t5b_small_device.py`
  - `t6_side_cooling_check.py`
  - `t7_gen3_check.py`
  - `tables.py`
- `results/`:
  - `t1_tower_shapes.json`
  - `t2_geometry.json`
  - `t3_pinfin.json`
  - `t4_spreader.json`
  - `t4b_hotspots.json`
  - `t5_gen3_gen4.json`
  - `t5b_small_device.json`
  - `t6_side_check.json`
  - `t7_gen3_check.json`
  - `TABLES.md`
  - `from-main-job/` (read-only copies for comparison)
- `logs/`: run logs.
- `code/prism-concept/`: private model copy (sandbox repointed to this folder).
- `code/fresh-sims/`: copies of the main job's shape/Gen-3 scripts, for reference.
- Snapshot: `<date-time>.tgz`.
