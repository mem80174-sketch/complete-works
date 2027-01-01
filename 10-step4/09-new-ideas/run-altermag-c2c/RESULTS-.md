# RESULTS: altermagnetism on all the stuff + chip-to-chip / one whole unit (full private step-4 run)

CONFIDENTIAL. the project, sole inventor. Private work notes. Not filed, not sent, not paid, not published. Not a legal opinion. Sims are pointers, not proof: every figure is model-only and needs bench.

Run started (America/Los_Angeles). The words – logged verbatim first, with a backup made beforehand.

## 0. The ask (verbatim)

-: "?"
-: "."

## 1. How much combining you already did (plain answer)
**You did combine a lot, but at the board, rack and package level, not as one single chip.**

What you already combined (on record; the  coverage check finds #265 / #266 in PPA-16, the superlink in PPA-18, #249 in PPA-FS-E, #153 in PPA-FS-G and #170 / #173 in PPA-19. Filing status of #11 itself was not re-checked in this run):

- **#11 base / interposer / package board** that the HBM and GPU sit on: "[logB-4142]" (13 Nov, IDEA log). You asked "?" (#0487), then "Yes all 4 including rack" (#0491).
- **#265 SUPERUNIT**: . Plus .
- **#266 RACKLINK**: ; .
- **#286 H-tree superlink** (–), **#249 straight-through to the rack** , **#153 container-as-rack** (Nov 21), and **#170–#173 hex / capsule HBM stacks with cooling channels** (from : "").
- **Your CPU core** #36 ("I did a cpu already I thought...", Nov 17) and #214 (that core in SerDes/DAC/ADC).

What you only partly combined:

- **A whole GPU of your own** is staged work, not a finished design (SEED-A run). You asked .
- **One single unit on the rack** was asked and simmed, but not designed:. Also:. The sim said it saves 88.9 / 93.5 / 97.8 % of the inter-chip data-movement energy. That is not total power, and it is model-only. The plain "one package with CPU + GPU + HBM" idea itself screened as **anticipated** (public AMD MI300A), so your edge there is your path, tower and cooling mix (combination-only).

What you have not combined:

- **HBM + GPU + CPU + cores merged into one die or one 3D-bonded stack.** No such design exists in your record, and no FLOPS figure exists.
- **Qubits inside the same unit.** They need vacuum or cold, so you kept a separate warm + cold rack (SEED-B, B7).

## 2. New public input (verified this run, marked PUBLIC)

- **Altermagnetism (PUBLIC):** the X post (Nov 30, 2026) points to the SLAC-led paper "Chiral altermagnon in MnTe", *Science* 394:541, published **Oct 29, 2026** (doi 10.1126/science.adv3196; arXiv 2501.17380). The team used left- and right-circular polarized X-rays (CD-RIXS) at ESRF ID32. Public properties: zero net magnetization, no stray field, spin-split bands, and THz-range spin dynamics. In MnTe the magnon sits near 32–35 meV, which works out to 8.46 THz, and T_N is about 307–310 K. The paper shows a material property, **not a device**.
- **Altermagnet families (PUBLIC):** see section 5. RuO2 is contested.
- **nvdriver / consumer GPU PCIe P2P (PUBLIC, prior art only, not installed):** github.com/QuixiAI/nvdriver. It is software that unlocks direct links between separate cards. It does not make one whole unit.

## 3. Where altermagnetism helps (every family, worst / mid / best; all model-only, needs bench)
| Family | Knob | Sim | Worst / mid / best | Unit | Verdict |
|---|---|---|---|---|---|
| Memory / stores / HBM-type towers (#7, #9, #26, #86, #126, towers) | HAMMEM1 | `am_bit_crosstalk_` | 1.0 / 1.0 / 1.46 | x bit density, AM vs FM, in-plane (stray field only) | PARTIAL: at today's ~20 nm bits the array is litho-limited, so "no stray field" gives ~1.0x; only at ~10 nm bits with a tight crosstalk budget does it reach ~1.4-1.5x (and ~1.5x on stacked layers). The bigger practical win is dropping the field-cancelling reference stack and placing memory right next to sensors/qubits/logic. |
| ↳ | | `am_write_time_` | 1.0 / 1.67 / 4.0 | x faster write, system level (AM vs FM SOT-MRAM) | PARTIAL: the material itself is ~30-290x faster in these cases, but the wires and drivers set the real write time, so system gain is ~1-4x. The short paths / straight-through / RACKLINK pieces are what unlock the upper end. |
| ↳ | | `am_read_margin_` | 0.005 / 0.2 / 1.0 | read margin vs FM MRAM (1.0 = same) | WEAK SPOT: pure-AM readout today is 0.005-0.2x of FM MRAM. HYBRID mode (AM reference/pin layer, FM free layer) keeps full read margin and still removes the reference-layer stray field. Pure AM read waits on bench data. |
| Logic / idle hold (#125 idle-on, #33 clock) | HAMLOGIC1 | `am_nonvolatile_idle_` | 0.25 / 3.6 / 14.25 | % chip power saved (power-off idle with AM state hold) | PASS as a mode: small at worst (~0.25%), real at best (~14%). Syldrun picks per block: idle-on backfill (#125) when there is useful work, AM power-off hold when there is not. |
| Syldrun hardware control / event recorder S5 (–) | HAMSYL1 | `am_field_robust_` | 10.0 / 167.0 / 2000.0 | x higher external field before state is disturbed (AM vs FM) | PASS (pointer): a magnet held to the case cannot wipe or flip an AM record the way it can disturb FM MRAM; useful for the air-gapped endless event recorder and field-heavy placements. Not proof against other attacks (heat above T_N, current, radiation): defence-in-depth stays. |
| ↳ | | `am_syldrun_learn_` | 0.559 / 0.728 / 0.895 | right-mode / right-placement rate after 12 passes | PASS as a pointer: the curve flattens by pass ~8-12; company oversight caps what it may change. |
| Sensors (energy door, #287 H-energy accounting, motors, MHD, spiders) | HAMSENSE1 | `am_field_robust_` | 10.0 / 167.0 / 2000.0 | x higher external field before state is disturbed (AM vs FM) | PASS (pointer): a magnet held to the case cannot wipe or flip an AM record the way it can disturb FM MRAM; useful for the air-gapped endless event recorder and field-heavy placements. Not proof against other attacks (heat above T_N, current, radiation): defence-in-depth stays. |
| Interconnect: altermagnet THz link inside #266 RACKLINK | HAMLINK1 | `am_thz_link_` | 12.6 / 3.6 / 1.0 | pJ/bit wall-plug (the optical link: 0.19-0.27 pJ/bit) | FAIL today vs the optical links (~5x-70x worse per bit even with generous assumptions). Keep as P-only research mode / sensing, needs_bench; electrically driven AM THz oscillators are not shown yet. |
| Quantum / qubit (SEED-B trapped ion #341) | HAMQUBIT1 | `am_stray_qubit_` | 56.5 / 0.209 / 5.65e-08 | nT at the qubit from a FM memory array (AM is ~1,000x less) | SMALL: even a 1-Gbit FM array 1 mm away gives only ~tens of nT; random arrays give far less. AM helps only field-sensitive qubits at very close placement; for the trapped-ion clock qubits (SEED-B) it is a minor placement plus. Bulk magnetic parts (nickel plating, connectors) matter more. |
| Energy converters / recapture (#119 rule) | HAMCONV1 | `am_ane_harvest_` | 2.5e-07 / 2.5e-05 / 0.00063 | power factor vs thermoelectric (1.0 = same) | FAIL for power (1e-7 to 6e-4 of a thermoelectric). KEPT (recapture rule): as a self-powered heat-flux SENSOR feeding Syldrun cooling timing; trickle routed to the stores, losses counted, never over-unity. |
| Magnets, motors, maglev, MHD, shields (#23, #24, #25, #161, #172, #244–#246) | HAMMOTOR1 / HAMSHIELD1 | `am_motor_shield_` | 0.0 / 0.0 / 0.0 | fraction of a NdFeB/ferrite motor or mu-metal shield replaced by AM | FAIL as magnets or shields: keep the #23 magnets, #24 shielding, #161 maglev, #172 mag-slide, #244-#246 timed magnets on their current materials. AM role there is only the non-polluting SENSOR / memory placed inside them. |
| Materials (public altermagnet families) | HAMMAT1 | `am_material_temp_` | 0.681 / 0.701 / 0.76 | CrSb order fraction (mean-field) at 105 C / 85 C / 25 C | PASS for CrSb on hot packages (keeps ~0.68-0.70 of its order at 85-105 C, 0.76 at 25 C). FAIL for MnTe on any hot chip: T_N 307 K is ~34 C, so MnTe is a cooled-side / cryo / qubit-side material only (the freezer/ice-store cooling would have to hold it below ~230 K for half its order). Mn5Si3 switching is shown only at 180 K. KV2Se2O and RuO2: needs_bench; RuO2 is contested and ranks last. |
| CUDA W2 memory waits (sim only, ON HOLD) | HAMCUDA1 | `am_cache_capacity_W2_` | 1.011 / 1.062 / 1.176 | x speed on memory-wait-bound steps (W2, sim only) | SMALL-TO-MODERATE: 1.01-1.18x. Any dense on-package memory gives the same effect; AM is one route, not a unique one. |

**Plain read:** altermagnetism helps most in **(1) Syldrun's tamper-resistant record and state**, **(2) field-robust sensors**, **(3) a hybrid hold layer in your stores**, and **(4) a power-off idle mode**. It does **not** help motors, maglev, MHD, shields, power harvesting, or chip-to-chip links today. Its wins are mostly placement and robustness, not raw speed.

## 4. Chip-to-chip and the one whole unit vs your current design
| Question | Result (worst / mid / best) | What it means |
|---|---|---|
| Decode speed if chip-to-chip messages stay inside one unit (W1, sim only, CUDA on hold) | **1.042 / 1.166 / 1.502** x decode tokens/s from keeping chip-to-chip messages inside one unit (W1, sim only) | PASS as a pointer: ~1.04x / 1.17x / 1.50x on decode, on top of path D already counted. This is the biggest chip-to-chip lever in this run, and it comes from the one-whole unit, not from altermagnets. |
| Data-movement energy, one superunit (registered  sim, reused) | **88.9 / 93.5 / 97.8** % | inter-chip share only, not total power |
| One single die vs chiplets in one package | **33.1 / 3.32 / 1.86** x silicon cost per good unit, one die vs chiplets in one package | FAIL for one single die (over the reticle, and DRAM cannot share a logic die); PASS for one PACKAGE / 3D stack with known-good chiplets. Wafer-scale with spare tiles is the P-only extreme (public route). |
| Cooling needed at the package skin | **12500 / 6250 / 3500** W/m²K | PASS only with direct liquid / two-phase / the distributed channels (#104, #171 cooling-channels-first, #154 housings, #146 flood/seal). Air and plain immersion FAIL at one-whole power. Stacked memory on logic adds layer resistance: the interleaved channels are required for the P stack. |
| Altermagnet THz link vs your optical links | **12.6 / 3.6 / 1.0** pJ/bit | FAIL today vs the optical links (~5x-70x worse per bit even with generous assumptions). Keep as P-only research mode / sensing, needs_bench; electrically driven AM THz oscillators are not shown yet. |

**Result vs your current design:** your SUPERUNIT / RACKLINK / H-tree already get most of the energy win. The new lever is **latency**: keeping more GPU-to-GPU messages inside one package gives about 1.04x / 1.17x / 1.50x decode in the model, on top of path D. The "one whole thing" has to be **one package or one 3D stack, not one die**. A single die would be over the reticle limit, DRAM cannot share a logic die, and a monolithic die costs 1.9–33x more per good unit. Altermagnets add a stray-field-free nonvolatile layer that can sit right on the logic. That is a P-tier extra, not the main chip-to-chip gain.

**Modes (C < M < P; lesser versions kept):**

- **C:** board-level SUPERUNIT (#265) with RACKLINK short optical/radio links (#266), as filed.
- **M:** one package. Your #11 base / interposer, with your CPU-core chiplet (#36/#214), GPU chiplets, and towers/HBM next to them. Your path, tower, and cooling mix is the edge, because plain one-package is public art. Optional M extra: a hybrid altermagnet-pinned hold layer.
- **P:** 3D memory-on-logic stack with your interleaved cooling channels (#171) between layers, TwinPath/HoldGate optical global routes, an altermagnet nonvolatile layer (CrSb-class, needs bench), and Syldrun mode control. Wafer-scale with spare tiles is the P-only extreme.
- **Placement:** altermagnet layer on the hot logic side only if CrSb-class. MnTe only on the cooled side or next to the qubit rack. Qubits stay in their own warm + cold rack.
- **Specs the sims allow:** chiplets about 1–2 cm² each; cooling h of 3,500 to 12,500 W/m²K (direct liquid, two-phase, or your channels); altermagnet layer T_N at least about 2x operating temperature. **No FLOPS, TB/s, or capacity figure is given, because there is no block design yet.**

## 5. New material candidates (public families only; needs bench)
| Material | Kind | T_N (K) | Status | Order fraction at 85 °C chip | at 4 K | Source |
|---|---|---|---|---|---|---|
| alpha-MnTe | semiconductor, g-wave | 307 | confirmed candidate (chiral altermagnon, Science 2026) | 0.0 | 0.993 | Science 394:541; JKPS 2026 |
| CrSb | metal, g-wave | 705 | benchmark altermagnet (ARPES) | 0.701 | 0.997 | JKPS 2026; PMC11621956 |
| Mn5Si3 (thin film) | metal film, spin-splitting AFM | not verified here | electrical 180-deg switching shown at 180 K (below room temp) | needs_bench (no verified T_N used) | needs_bench (no verified T_N used) | Sci. Adv. adn0479 |
| KV2Se2O | quasi-2D metal, d-wave | not verified here | reported room-temperature candidate; TMR figures are calc only | needs_bench (no verified T_N used) | needs_bench (no verified T_N used) | arXiv 2604.14817, 2512.20072 |
| RuO2 | rutile metal, d-wave (proposed) | not verified here | CONTESTED: muSR says nonmagnetic bulk and 11 nm films; strained ultrathin films may differ | needs_bench (no verified T_N used) | needs_bench (no verified T_N used) | npj Spintronics 2024; Nano Convergence 2026 |

Rank for your use: **CrSb first** (hot chips, hot space side, nuclear instruments), **MnTe** for the cooled side and next to qubits, **Mn5Si3** cryo only, **KV2Se2O** once its T_N is verified, and **RuO2 last** (contested). New combos with your own mats (the diamond, liquid metal, layered making) are needs_bench and get no invented properties. Recipes, if any, stay trade secret (sealed).

## 6. Other honest corrections

- MnTe's T_N of about 307 K is about 34 °C, so **MnTe loses its order on any hot GPU**.
- "No stray field" barely helps density at today's ~20 nm bits (1.0x). It only reaches about 1.46x at 10 nm bits with a tight budget.
- Altermagnet material dynamics are about 30–290x faster than FM in these cases, but **wires and drivers cap the real write at 1–4x**.
- Pure altermagnet readout is the weak spot today (0.005–0.2x of FM MRAM read margin). Hybrid mode fixes it.
- Stray fields at a trapped-ion qubit from a memory array are already tiny (at most about 56 nT at 1 mm, fully aligned), so the altermagnet gain there is small.
- Recapture: Nernst harvesting is 1e-7 to 6e-4 of a thermoelectric. It is kept as a sensor or trickle only, losses count, and it is never over-unity.
- KV2Se2O TMR figures (4.6e7 %, 1e12 %) are ideal DFT calculations and are **not** used as device values.

## 7. Combine

- Items: **2652**. That covers all 377 inventions-master rows, §2 materials, the MS register, all registered knobs and picks, HSYLCTL1, trade-secret and nuclear pointers, 99 post-master words items (–, which includes the S1–S9 security words), 17 new knobs, and 5 PUBLIC items.
- Pairs: **7,030,452**, all scored both ways, **0 skipped**. Every item was scored against every new knob (2652/2652).
- Hub-fair scorer (fix) applied: top-10 concentration **0.156** (old scorer 0.392); the top hub is INV317 at 0.265 of top-10 lists, under the 40% flag.
- Tag-scorer partners are pointers only. The meaning-based family map for every row is in INCLUSION-MATRIX.md (appendix A).

## 8. Sensitive tracks
Trade secrets, nuclear (small-unit only) and military/defensive were run **sealed**, conceptual and defensive only, in `sealed/SENSITIVE-TRACKS--SEALED.md`. No weapon designs and no invented numbers.

## 9. Still open / needs bench

1. CrSb film readout at 25 / 85 / 105 °C.
2. A field-robustness bench (magnet vs FM MRAM).
3. Hybrid altermagnet-pinned MTJ read margin.
4. A one-whole-unit thermal mock-up.
5. KV2Se2O T_N verification.
6. Radiation tolerance of altermagnets (unknown).
7. Prior-art phase: MI300A / NVLink-C2C / UCIe / hybrid bonding, altermagnet MTJ patents, nvdriver.
8. A real GPU block design before any FLOPS figure.
CUDA W-list stays on hold. Only sims were run.

optional suggestions are only in `sealed/OPTIONAL-IMPLEMENTATIONS--SEALED.md` (10 numbered choices). No cards are needed: there is no real decision blocking this run.

## ERRATA (appended , after /; original text above left unchanged)
- Section 1 said "A whole GPU of your own is staged work, not a finished design", and the reply said the GPU was "only partly designed". That understated it. the whole GPU concept (HGPUOWN1, numeral 4958) and the GPU-v5 partial (HGPUIMPROVE1, numeral 4866) were in PN-8E1 (JX-PPA-034, 64/209,409, filed Nov 30 PT). Only the detailed block design was missing.
- That block design now exists (model-only): run-gpu-block-/RESULTS-.md. It covers T1–T4 x C/M/P units, MAC/unit/cycle, clocks and peaks, plus the package vs 3D vs hybrid answer (hybrid wins). Section 4 and section 9 item 8 ("No FLOPS... no block design yet") are superseded by that file.
