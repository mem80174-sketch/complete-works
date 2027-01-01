# — the 8 open items from the GPU + qubit run, plus HelioMesh v2 and Water v2.1 prep

Owner: the project (sole inventor). Every idea here is the and source-tagged (and earlier). optional ideas appear only as sealed numbered choices (sealed/SEALED-.md).
**Nothing was filed, paid, sent or ordered.** This is a free screen, not a paid FTO or a legal opinion. counsel decides all filing questions.

- Run date: Fri Nov 27, 2026, ~10:30–.
- Checksums: start 54/54 + 132/132 (scratch/verify-start-.log); end, see the end log.
- Combine: 2,042 items; 4,167,722 pairs scored both ways; 0 skipped; 327/327 rows; 2,638 messages audited; 153 new knobs (17 new this run); **needs_sim 0**.
- Tests: 124/124 pass (5 new). Registry: 519 sims (6 new).

## Headline per item

| # | Item | Call | Key number (worst / mid / best) |
|---|---|---|---|
| 1 | Memory towers search | **Tower placements already FILED** (PPA-FS-A claim 7; PPA-17 ¶0038). **Colour-per-layer stack + light shaft = ANTICIPATED** (US 9,449,653). The rest is **combination-only** with TwinPath/HoldGate. | Layers one light shaft can reach: 6 / 30 / 100 (assumed loss budget). Mid needs 60 colours, more than the 32-colour comb, so mid needs 2 shafts or fewer colours per layer. |
| 2 | HoldGate predicts power/cooling | **Generic predictive VR and cooling = ANTICIPATED** (US 11,204,766; US 11,275,644 B2; US 10,162,396; US 2026/0020192). Using the hold-until-change latch state as the predictor = **combination-only, narrow** (dependent claim). Not in the filed text (GPU-v5 group F only). | Core dynamic power saved: 0 / 5.9 / 11.6 % (the 0/3/6 % guardband cut). The latch lead time covers the regulator loop **only in the best case**. It **never** covers pumps or coolant, which need seconds, so cooling should use the job queue. |
| 3 | Trap surfaces grown from the materials (CVD reading) | **OPEN / combination-only. Needs a physical test.** Low-PDOS electrodes are already claimed (US 2024/0242959 A1). A graphene coating made heating ~100× worse (Nano Lett. 14, 5712, 2014). | Heating (quanta/s, lower is better): 7022 / 58 / 0.33 (public anchors). The CVD materials have **no measured value**. |
| 4 | Paid-FTO SCOPE prep | **Prep done** (FTO-SCOPE-PREP-.md). **Not ordered.** Teed up for counsel. | — |
| 5 | CUDA compatibility | **Legal/business options, not a patent item.** See the options below. | — |
| 6 | Real GPU block (Cube / Rubik / folding) | **All three forms are known art; the room is combination-only** (block + the towers + TwinPath + HoldGate). Rubik-style rotation works only as a **logical remap**. | Average hops for 4,096 tiles: 2D 42.7 / 3D cube 15.9 / hypercube 6.0. A 4-layer fold needs ≥2.4 W/mm² cooling; an 8-layer fold fails all three cooling limits. |
| 7 | 2D trap-stage fab partners | **Research only; no contact made.** | Sandia Q2F; Infineon (Villach); MIT Lincoln Laboratory (collaborator, not a foundry). |
| 8 | All trap modalities + licence/sale options | **Checked first:** had the modality comparison but **no** licence/sale layer. **Added only that layer.** | 1 best / 7 extra licensable / 9 total; topological = watch only. 13 answer groups mapped to best + extra options (26). |
| + | HelioMesh v2 / Water v2.1 | **Candidate lists for counsel.** **Combination-only.** Limited by the v1 public disclosures. | See below. |

## Parts previously described incorrectly (included)

| The point | Honest correction |
|---|---|
| Magnets don't work for traps (earlier worry) | **They DO work.** Penning traps use a magnet plus static voltages. ETH Zurich ran a chip-scale Penning micro-trap in 2024 (Nature, doi 10.1038/s41586-024-07111-x, 3 T superconducting magnet, 2D transport). NIST runs Penning crystals at 4.46 T. Permanent-magnet (Halbach) 3 T designs are proposed. |
| "Add pressure" | **Raising pressure hurts.** Only better vacuum helps (gas collisions knock ions out). The sim from stands: 27.6 / 2,760 / 42,300 s between collisions. |
| "Flip the electrons on/off" | This is a known method: **electron shelving**, the standard readout. It is not new, but it fits the design. |
| "TwinLight" | The record says **TwinPath** (#8). Both names are kept. |
| Superconductors make "lots of heat" | Superconductors have **no resistive heat**. The cost is the cryocooler: 7,400 / 1,217 / 450 W of wall power per W removed at the cold stage . |
| A9 radiator is real | It is real, but passive radiation in space only gets down to ~35–40 K. That makes it a pre-stage, not mK. |
| Self-feed from heat/reuse | It covers only 0.94 / 2.94 / 5.83 % of the load. It helps a little but cannot run the system. |
| Radio for short routes | 60 GHz is in the broad microwave band. Keep it as an option, not the main short route. |

## Item 6 — the GPU block, using the seeds

- **Movie *Cube* (1997):**
  - In the film, rooms shift on a fixed cycle, the room numbers encode coordinates, and the exit opens when a room returns to alignment.
  - Chip analogue: tiles stay put, and the *connections* step through a fixed cycle of matchings (rotor-style), so every tile reaches every other tile once per cycle.
  - Sim: 15 matchings, mean wait 7 slots ≈ 70 ns at an assumed 10 ns slot.
  - Closest art: RotorNet (UCSD, SIGCOMM 2017; PCT published as WO 2019/014263).
  - Physically moving chiplets: **no patent found**. It is also impractical at GHz speeds (MEMS takes µs–ms).
- **Sequels:**
  - *Cube 2: Hypercube* shifts instantly through a tesseract. That is not physical as shown.
  - The **hypercube network** is real and old (Connection Machine era; US 4,805,091).
  - It gives the lowest hop count (6.0) but needs many long links, which is where TwinPath optical links fit.
  - *Cube Zero*: same concept with observers. It maps to a monitoring/control layer (the standing control knob), with no new hardware.
- **Rubik (the "rubix"):**
  - Purdue's "Unsolving the Rubik's Cube" (WACI) proposes mechanically rotated layers with optical tile links. Also JP2010108204A (rotationally symmetric stacked unit chips) and IBM US 9,268,738 (3D permute unit).
  - Honest: rotate layers **logically** (switch remap, ~ns), not mechanically (ms). Twisted-torus wiring (US 11,516,087 B2) is close.
- **Folding blocks:**
  - Folded-stack packaging is old art (Fairchild US 5,776,797; Intel US 7,358,444, US 6,924,551, US 7,563,645; EP 1665379).
  - Folding into L layers scales global wire length by 1/√L (0.71 / 0.50 / 0.35 for 2/4/8 layers) and multiplies heat per mm² by L.
  - With the cooling limits (1 / 2 / 4 W/mm²): 2 layers is OK with the microchannels; 4 layers needs the best cooling; 8 layers fails.
- **Honest best block (selectable):**
  - A 3D cube of tiles at 2–4 layers, built on the towers;
  - TwinPath optical links for the long and hypercube-style jumps;
  - Cube-style fixed-cycle link schedules plus Rubik-style logical layer remaps;
  - HoldGate holding unchanged lanes.
  - All options stay selectable: 2D, fold-2, fold-4, cube, hypercube links, and rotor schedule on/off.

## Item 5 — CUDA-compatibility options (for counsel; none chosen)
1. **The native stack** (PPA-14, 64/205,094). Lowest legal risk; the work is porting.
2. **Source-level compatible compiler** (SCALE-style: compiles CUDA source for other hardware). Moderate risk.
3. **HIP/hipify-style source translation tools.** Used publicly by AMD.
4. **Binary/PTX translation** (ZLUDA-style). **High risk.** The CUDA EULA (§1.2(8), since CUDA 11.5) bans reverse-engineering SDK output to run on non-NVIDIA platforms. ZLUDA's AMD-funded code was taken down in Aug 2024 at AMD's request. EU interoperability law may limit how far this can be enforced; that is a counsel question.
5. **Licence deal with NVIDIA.** Possible in principle, with no public precedent for a rival GPU.
6. **Open standards** (SYCL, OpenCL, Triton, OpenXLA) as the main path, with CUDA code ported by tools.

## Item 7 — 2D trap-stage fab options (research only)

| Option | What | Fit |
|---|---|---|
| Sandia Quantum Foundry (Q2F) | Custom surface-electrode traps and packaging | Best first stop for a prototype run. |
| Infineon (Villach; 6–12-inch lines) | Industrial trap production (Gen.3 bonded traps) | Volume later. They hold their own electrode IP (US 2024/0242959 A1), so a licence question may come up. |
| MIT Lincoln Laboratory | Research collaborator | Not a commercial foundry. |
| Others (university cleanrooms, MEMS foundries) | Not checked this run | Still open. |

## Item 8 — all modalities with best + licence/sale options

| Modality | Role | Licence / sale route |
|---|---|---|
| Trapped ion, Paul RF | **Best first try** | Sell or demo first. |
| Trapped ion, Penning micro-trap | Extra | Licence a magnet + trap package. |
| Superconducting helpers for ion traps (RF resonator, SC magnet, SNSPD readout) | Extra | Licence. Art: Honeywell US 11,239,814; Nb trap chips (EPJ QT 2024); US 12,512,231. |
| Superconducting transmon | Extra | Licence cryo packaging and control only. |
| Neutral atom | Extra | Licence optics/delivery (TwinPath-type). |
| Photonic | Extra | Licence sources and routing (PsiQuantum US 11,747,570 is dense art). |
| Spin in Si | Extra | Licence control. |
| NV diamond (room temperature) | Extra | Sell as a sensor or edge device (Quantum Brilliance art). |
| Topological (Majorana) | **Watch only** | None until proven (Microsoft claim disputed). |

The GPU answers Q1–Q10 and qubit answers Q11–Q18 now each have a best pick plus at least one licence/sale route. The map is in sim option_map_license_; the GPU-v5 §5 versions are reused, not invented. All other options remain selectable.

## HelioMesh v2 and Water v2.1 — candidates for counsel (honest)

The hope: "."

- **Honest read:**
  - **Maybe, and only for the new parts.** v1 of each is public: HelioMesh chats of Aug 18, 2026 and a public X reply of Sep 26, 2026; Water X posts of Aug 20, 2026.
  - In the US, the disclosures give a 1-year grace (~Aug 18 / Aug 20, 2027). That protects against the posts, not against anything someone else filed or published independently.
  - Outside the US, v1 content is likely barred.
  - Being "much better" is not enough by itself. Only **unshared, distinct** specifics can be claimed, and only as **combinations**.
- **HelioMesh v2 candidates** (unfiled; already counsel-gated):
  - reflector chain with one conversion;
  - beam-time scheduling with the long-term store on the ground (desal/ASR water);
  - hybrid receivers;
  - haven/rescue spider modes.
  - Nearest art: US 3,781,647; US 9,276,148 B2; US 4,408,206; US 7,997,532; US 4,305,555; US 7,077,361 B1; NASA RD1 heliostat swarm.
  - Numbers: v2 sunlight-to-grid 11 / 18 / 27 %; $/kWh 0.16 / 0.037 / 0.010 (stretch assumptions).
- **Water v2.1 candidates** (unfiled; counsel-gated):
  - drag-array power;
  - intakes inside the #316 pile belt;
  - spider build/maintain;
  - low-lift buyers first plus brackish routing;
  - the picks #130 / #131 / #132 / #135.
  - Nearest art: US 2023/0090737 A1; WO 2010/124170 A2.
  - Numbers: mid $4,178/AF; 4.35 kWh/m³; capex $70.5B; net −8.86 / −2.16 / +1.43 $B/yr (a utility-return project at mid).

## What remains open
- Physical tests: tower pass-through loss per layer; HoldGate latch lead time vs regulator loop; CVD/the-material trap surfaces; Penning magnet package.
- The paid FTO itself, if counsel and the owner say go.
- CUDA route choice (counsel).
- Fab outreach (only with the go).
- Battery seed from (still queued).
- counsel decisions on HelioMesh v2 / Water v2.1 candidates.
- Sequel concepts beyond the hypercube (Cube Zero = control layer only).
