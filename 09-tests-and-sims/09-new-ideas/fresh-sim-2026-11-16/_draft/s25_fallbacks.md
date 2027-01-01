## 25. Fallbacks if a demo fails (project, 11:31 PM)

**In plain words:** for every part that a lab demo could fail on, here is at least one backup version that works a different way, with its cost in speed or power. If a demo fails, you swap in the backup and still have a working product. Each backup is also listed as a claim alternate, so a competitor can't take the backup route around the claims.

*the idea (11:31 PM, 16 Nov 2026, logged in the decisions log). Specific fallbacks and values are implementation options. Inventorship is for counsel.*

**Where the numbers come from:**
- **Model runs:** `sims/fallback_screen.py` → `results/fallback_screen.json`. These rerun the RNG-fixed model with the fallback's setting.
- **base-v6 variants:** the RNG-fixed `base-v6/results/variants/*.json` files (base, TwinPath, latch placement, standard base).
- **Earlier sections:** §17, §20, §21 and §24.
- "Not modelled" means the model has no setting for it. In those rows, the backup is listed for claims and lab planning only.

| # | Part that could fail in a demo (LAB-PROOF-LIST items) | Design | Backup 1 (different mechanism) | Backup 2 / 3 | What the backup costs (simulated unless noted) |
|---|---|---|---|---|---|
| F1 | **Prism turn by total internal reflection (TIR)** (§22 TIR flag) | TIR face | **Mirror-coated face** (gold or dielectric stack) | **Silicon / LN face** (TIR works with any backing); **2-reflection turn**; **grating-coupler turn** | Mirror 0.02–0.09 dB per turn (~0.1 %); Si/LN/2-reflection 0 dB; grating turns (2 × 1.5 dB, A): Gen-2 ceiling 13,516.8 TB/s (−5.8 %), wall power +16 % |
| F2 | **Prism split / TwinPath (bit picks the path)**, lane + tile | 14,754.3 delivered (Gen-2 Best T4) | TwinPath on lanes only: 11,643.1 (−21 %) | Tiles only: 7,594.0 (−49 %). **No TwinPath (standard base, same towers): 7,817.0 (−47 %)** | Even with no TwinPath the product still works, at about half the speed |
| F3 | **HoldGate latch speed** (latch capacitance, items 8–10, 46) | 32 Gb/s lanes | **Slower latch 25 Gb/s: 14,515.2 (+1.1 %, see note)** | 18 Gb/s: 10,976.3 (−23.5 %). **Electronic latch** (CMOS flip-flop after the photodiode, not modelled) | Note: at Gen-2 ceiling the 25 Gb/s latch is slightly *faster* in total (more bits fit). The climb skipped it because +1.1 % is under its 2 % rule. **This is a good backup** |
| F4 | **Latch-driven laser gating** (item 44) | Gated laser | **Ungated (always-on) laser with an electronic latch** | Latch-only retrofit on standard links | Link energy +21–29 % (base-v6 link model: today 0.267 vs 0.22 pJ/b; ceiling 0.207 vs 0.16) |
| F5 | **Latch placement** | Receive end | Both ends: 11,643.1 (−21 %) | Hub tile | All placements pass interference checks (§12) |
| F6 | **Comb laser** (item 4) | On-package comb | **Discrete DFB laser array** (laser efficiency 0.20, A): same 14,352.4 TB/s, wall power +11.4 % | **Laser shelf off-package** (+1.5 dB): 14,057.5 (−2.1 %), power +5.8 %. **LED**: Gen-2 near 960 TB/s (−85 %, §17.2), edge parts only | Gen-1 today: no TB/s change for any light source except LED (−18 %) |
| F7 | **Ring filters drifting with heat** (items 1–3) | Athermal rings, 64 colours | **Fewer colours (32): 4,915.2 (−66 %)**. Gen-2 near: 3,840.0 (−40 %) | **Heater-tuned rings** or a **grating demux (AWG / echelle)** instead of rings (not modelled) | Biggest single risk to the Gen-2 ceiling number. Lab-test athermal rings early |
| F8 | **Two-phase in-stack cooling (C5)** | C5 | **Single-phase microfluidic (C4): 6,389.8 (−55 %)** | Simpler cavities (C3+): 4,866.0 (−66 %). Ultrasonic-assisted boiling (§20) as a different way to reach two-phase | Gen-2 near already uses C4, so it is unaffected. **Lab-prove C5 before quoting the Gen-2 ceiling** |
| F9 | **Hollow coolant-core tower** (needs invention, §22) | Hollow 30 % core: 14,942.2 | **4:1 rectangle, side-wall cooled: 14,499.8 (−3.0 %)** | Square: 14,352.4 (−3.9 %) | Buildable now |
| F10 | **Tall stacks / towers on top of the GPU** (intercept layer) | 12 around + on top | **Towers around the GPU only: 7,176.2 (−50 %)**. Gen-2 near: 3,187.2 | More, shorter towers: 16-site build 14,311.6 derated (13.9×, §17.1). Stack height itself is not a model setting | |
| F11 | **Oval cooling pins** (§24) | Oval, 0° | Round pins (model baseline) | Straight microchannels | 0 % vs model (the model never assumed oval pins) |
| F12 | **Glass-core base B2** (items 22–23, 29, 45, 60) | 14,754.3 | **Silicon interposer B1: 9,727.4 (−34 %)** | Bridge base B0opt: 9,162.1 (−38 %). Ceramic AlN base (§16): rugged/space only | |
| F13 | **20 µm endpoints** (item 48) | 15,286.3 (12-site) | **30 µm endpoints: 14,754.2 (−3.5 %)** | Hex lattice at 30 µm (M3, +3.6 % back) | |
| F14 | **Coupler alignment / die shift** (items 22–28) | Couplers on the Si bridge + CTE-matched fibre block (fix) | **Expanded-beam (lens) coupling** (20 µm beam spreads only ±0.8°, §24) | Adiabatic / evanescent couplers (not modelled) | |
| F15 | **Fast package valves** (items 53–59) | 0.2 s valves | **Piezo valves** (0.005 s, §20: +0.12–0.16 points) | **No vents, pump speed only**: loses the 1–1.8 % rack power saving (§9) | Fail-open valves also fall back to this |
| F16 | **Hub-tile feed-forward power control** (items 5–7, 13–14) | Hub tile | **Local sensing at the receive end** | Both ends | Included in the system check (items 6–7) |
| F17 | **Ge photodiode / latch ageing** (item 46) | Ge on Si | Bonded InGaAs detectors (not modelled) | Spare lanes (rugged M line: +20 % lanes) | |
| F18 | **Optical CPU die-to-die** (items 49–51) | Optical | **Electrical die-to-die (UCIe-class), DDR5 kept** | — | CPU power saving falls from ~11 % to the 9–13 % no-tower band (§6). It still works |
| F19 | **Space variable-emissivity radiator** (§21) | Signal-switched ε | **Fixed panels sized for peak heat** | Deployable louvers | Radiator area +23 % (training) / +16 % (inference) |
| F20 | **Gen-3 new cooling (C6a/C6b)** | C6 | **Keep Gen-2's C5 cooling** | — | Gen-3 low 21,647.4 TB/s (−14 % vs 25,088.0); Gen-3 mid 29,669.8 (−28 % vs 41,322.2), square towers (`results/gen3_c5_fallback.json`) |

### 25.1 Take-aways
- **Three demos matter most, because their backups cost the most:**
  - athermal ring filters (F7, −66 %)
  - two-phase in-stack cooling (F8, −55 %)
  - towers on top of the GPU (F10, −50 %)
  
  Test these first.
- **Cheap backups:**
  - mirror / silicon prism faces
  - DFB laser array
  - 4:1 rectangle towers
  - 30 µm endpoints
  - 25 Gb/s latch (which is actually a hair faster)
- **Even the worst case still works:** standard base, no TwinPath, single-phase cooling.

### 25.2 Claim alternates to carry (draft for counsel)
Each design element above should be claimed broadly enough to cover its backups. Examples:
- "a reflective turning element (total internal reflection, metal or dielectric mirror, or diffraction grating)"
- "a hold-until-change latch (optical, opto-electronic or electronic)"
- "a light source (frequency comb, laser array, external laser shelf, or LED)"
- "wavelength separation by ring, grating or interferometer filters"
- "in-stack cooling (single-phase, two-phase, or acoustically assisted), via side walls, a core channel or both"
- "a base of glass, silicon, organic with bridges, or ceramic"
- "towers beside and/or above the processor"
- "flow control by valves, louvers, pumps, or any combination"

Each backup is listed in `OPTIONS-COVERAGE-CHECKLIST.md` §18.

### 25.x Merged from parallel-env-angles (MERGE-NOTES M5/M6)
- **F1 (prism turn):**
  - LN faces only with underfill n ≤ 1.50 or a face angle ≥ 50° (at 47° with underfill 1.45–1.60 the loss reaches 7.5 dB).
  - Silicon faces are the robust choice; mirror-coat any glass face; consider the 2-reflection tilt-proof turn.
  - With the merged loss map, the prism-turn gain is **+8.3 % at Gen-1 today and +1.4 % at the Gen-2 ceiling**. This replaces any larger first-pass figure.
- **F19 (radiator):** add (2) mechanical louvres, the spacecraft standard, as a further fallback to emissivity switching. Ceramic high-ε coat (ε ≈ 0.92, A) cuts the end-of-life margin from +40 % to ~15 %.
- **Sound / vibration:**
  - vibration-induced misalignment fallback: bond parts into one stack (rigid body), or use the latch-error-steered piezo / MEMS micro-aligner (new tie to the latch)
  - other mechanism fallbacks: parallel report §1
- **Nature shapes (§24b):** leaf-vein cross-loops keep clogged zones alive. This is a reliability fallback for the cooling manifold, paired with latch-predicted valves.
- **Sourcing (M6):** there is no reliable US-only LN supply (Japan / China: Shin-Etsu, Sumitomo Metal Mining). That is another reason to prefer Si faces in US-only builds. Per-item US-only / allies / global notes are in parallel report §1–§5 "Sourcing".
