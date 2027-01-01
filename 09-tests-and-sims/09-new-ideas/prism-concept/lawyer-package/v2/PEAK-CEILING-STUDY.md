# v2 — Peak-ceiling improvement study (PRIVATE)
*Draft for project and the attorney, not legal advice. Engineering estimates from simple models; ASSUMPTION = placeholder until measured. the conception (prism 0/1 split, more-common bit on the short path, bounces, flip, top latch, colour per layer, shaft-to-edge, latch-coordinated gating) is the. Everything below is an **implementation option** added by review/project-tooling.*

project asked (pt472u, verbatim): "%."

Script: `peak_ceiling.py` → `peak_ceiling_results.json`. It re-implements the lineup model without rewriting `prism_lineup.json`.

## 1. Are heat and power OK? — Yes at the tower level, with 4 caveats
- **OK:**
  - All 18 lineup models keep ≥15 % thermal margin beside the GPU (15.7–69.9 %) and 43.8–79.4 % on top over the cooling die (at average GPU heat).
  - Every optical link is feasible, with 6.3–10 dB of headroom.
  - Cu–Cu bond life is about 23 years at ≤1e5 A/cm².
  - Power wiring takes 6–17 % of the 121 mm² column. *(v1 quoted 5–14 % of a 141 mm² area. The thermal model's column is 121 mm², so the corrected figure is 6–17 %.)*
- **Caveat 1 — package total.** Package power runs from 3 kW (Gen-1 Value) to 17.7 kW (Gen-1 Best P). The towers are fine on their own; the hard limit is cooling the whole package and rack.
- **Caveat 2 — on-top hotspots.** Twelve on-top towers cover about 91 % of a 1,600 mm² GPU, so they can't all avoid GPU hotspots. They need the graded cooling die (≤3 mm²K/W over 14–20 W/mm² spots; new FIG. 9).
- **Caveat 3 — laser share.** Lasers are 46–55 % of Gen-2 package power. This is the biggest power lever.
- **Caveat 4 — DRAM energy.** Gen-1 heat is dominated by DRAM energy (2.72 pJ/bit), so faster lanes don't raise the Gen-1 ceiling. Only better cooling or lower energy per bit does.

## 2. Key physics insight (why some upgrades help and others don't)
- **Gen-1 is heat-bound.** TB/s ≈ cooling watts ÷ energy per bit. More colours, more rows or higher Gb/s don't add TB/s, but they *can cut power at the same TB/s*.
- **Gen-2 is lane-pitch-bound.** It runs at 29–70 % thermal margin, which is the real "room to spare". Packing more lanes (more colours per waveguide, two edge rows) turns that spare heat room into bandwidth.
- **PAM4 hurts in this design.** It needs about 4.8 dB more light (3×) for 2× bits, plus a TIA receiver. NRZ at 25 Gb/s is better unless a design is pinned by lanes.

## 3. Ranked improvements (gain × feasibility)
| Rank | Improvement | Category | Modelled gain | Feasibility / evidence |
|---|---|---|---|---|
| 1 | **Use Gen-2's spare heat room with more lanes**: 64 colours per waveguide at 100 GHz plus 2 edge rows | bits / speed | Gen-2 Middle 470 → 857 TB/s (1.8×); Best 941 → 2,654 TB/s (2.8×, but 31 kW) | QD comb 16 × 128 Gb/s at 100 GHz with < −20 dB crosstalk (Adv. Photonics Nexus 2026, doi 10.1117/1.apn.5.5.056006). The crosstalk penalty at 64 colours is not yet simulated (RISK) |
| 2 | **Cut optical loss 3 dB** (AR coats, sealed pillars, better couplers) | power | Laser optical power −50 % (−21 % per dB) | Standard practice; needs measurement |
| 3 | **Higher-efficiency lasers** (25 % WPE vs 15 %) | power | Laser electrical −40 % | Lumentum UHP >20 % PCE (source in v1) |
| 4 | **Best mix (P6)**: 64 colours × 2 rows, NRZ 25 Gb/s, −3 dB loss, 25 % WPE, cavity every 2 dies on Best | all | Gen-2 Value 314 → 384 TB/s at 4.2 kW (was 6.1). Middle 470 → 883 TB/s at 8.1 kW (was 8.4). Best → 4,032 TB/s at 32.9 kW, or **≈1,380 TB/s at the same 12 kW** (stack energy 1.44 → 0.98 pJ/bit). Gen-1: about the same TB/s (0 to −8 %) at about −20–22 % package power; Gen-1 Best 581 → 845 TB/s | Mix of near-term and research parts |
| 5 | **Interlayer cooling every 2 dies** (C3+) | heat | Gen-1 Best 581 → 830–845 TB/s (+43–45 %) | Research. Adds about 0.8 mm of stack height |
| 6 | **Graded cooling die** over GPU hotspots (FIG. 9) | heat | On-top towers survive 14.6–20 W/mm² spots (≤3 mm²K/W) | Research (TSMC 14.6 W/mm² demo) |
| 7 | **Backside power delivery** | power / bits | Frees 6–17 % of the column for lanes or memory | Industry roadmap |
| 8 | **Low-temperature hybrid bonding** (≤150 °C) | build | TFLN film stress 600 → about 270 MPa (ΔT 100 K) | Applied/Besi Kinex; Si/LN fractures above 150 °C (v1 sources) |
| 9 | **Glass-core substrate / glass optical pillars** | build | Glass/water Fresnel loss 0.01 dB vs 0.99 dB for Si | Glass interposers are gaining attention per IDTechEx 2026 |
| 10 | **Polarization multiplexing** in the prism path (2 lanes per beam) | bits | Up to 2× lanes per beam, about 1–2 dB penalty (ESTIMATE) | Free-space prism suits it. New claimable idea (see claims file) |
| 11 | **Deeper stacks using the link headroom** | capacity | 6.3 dB ÷ 0.2 dB per layer ≈ +31 layers of optical reach | Limited by height (775 µm JEDEC class) and heat, not optics |
| 12 | **Tower shape** | bits / heat | Round has 11 % *less* edge (39.0 vs 44.0 mm), hex 7 % less, 2:1 rectangle +6 %, 4:1 rectangle +25 % more edge (and 25 % more cooled outer wall) | **Correction, 17 Nov 2026 (project directed this wording fix):** Rectangles are better because the longer outer wall carries more heat to the side coolant (4:1 rectangle: 25 % more cooled wall). The longer edge also gives more lane room, but in the current models lane room is not the limit (pitch 99–337 µm vs 69.4 µm minimum; edge length has ~0 % effect on TB/s). Round only helps corner stress. The +25 % edge figure remains true geometry; it is not what drives the result. See `parallel-shapes-gen3/MERGE-NOTES.md` M1 and `fresh-sim-2026-11-16/results/shape_sidecheck.json`. |
| 13 | **Tapered shaft** | bits | Saves under 0.5 % of die area (shaft is only 0.2–0.7 % of the die) | Not worth it |
| 14 | **Wafer-to-wafer stacking** | build | Bad without known-good die: 0.9^16 ≈ 19 % yield at 90 % raw die yield vs 85–97 % with die-to-wafer + KGD | Stay die-to-wafer |


**Correction note, 17 Nov 2026, (America/Los_Angeles).** project directed a wording fix on rank 12. An earlier draft said rectangles win "for edge lanes." A later fixed-seed check (`shape_sidecheck.py`) showed that in the current models the gain of the 4:1 rectangle is from **side-wall cooling**, not from extra light-lane edge. The geometry numbers in the "Modelled gain" column were left unchanged. Backup:. Logged in `fresh-sim-2026-11-16/CORRECTIONS-LOG.md` row 16.

## 4. Laser / light-source options (honest)
| Source | Verdict | Why |
|---|---|---|
| External laser source module (ELSFP, off-package) | **Baseline, keep** | Serviceable; heat kept away from the stack; 8-colour version in 1H 2027 (Lumentum) |
| **QD comb laser** (one chip, 8–23 colours) | **Best upgrade** | 8 × 256 G at 200 GHz (OFC 2026, doi 10.1364/ofc.2026.m1b.2); 16 × 128 G at 100 GHz; 23 lines × 212 G (Opt. Express 2026, doi 10.1364/oe.604457). It replaces many single-colour chips. **But the module count is driven by optical watts (about 61 W per Gen-2 tower), not by the number of colours.** A comb cuts part count and alignment; only lower loss, better efficiency and gating cut the watts |
| DFB / III-V bonded on silicon | Good for Gen-2+ | On-die sources remove fibres, but put laser heat into the stack (bad for the thermal margin). Better on the base die only |
| VCSEL | Niche | Mature at 850 nm, but **silicon is opaque below about 1.1 µm**, so 850 nm light only works through glass or air shafts. 1310 nm VCSELs are low power |
| MicroLED, LED ("pure light", incoherent) | Interesting for short reach | Avicena ships 3–3.5 Gb/s per lane, about 80 fJ/bit TX, about 1 Tb/s kits (avicena.tech). Lanes are 5× slower than ours, the visible light is absorbed by Si, and the broad spectrum ruins colour-per-layer. Avicena's WO2025207532A1 covers microLED 3D-stacked optoelectronic ICs (a freedom-to-operate flag) |
| Gas lasers (HeNe, CO₂) | **No** | HeNe gives about mW at roughly 0.1 % efficiency from a tube with a kV supply. CO₂ (10.6 µm) is large and can't be modulated at GHz, and its detectors need cooling. Neither fits on a chip |
| Thermal / heat-driven light (hot filament, thermal emitter) | **No** | Thermal time constants are µs–ms, a million times too slow for 18 Gb/s. Broadband and very inefficient at 1310 nm |
| Waste heat to light | **No** | Thermodynamically poor. Heat is better reused as warm water (see §5) |

## 5. Using the room to spare
- **Link headroom (6.3–6.8 dB for C/P, about 10 dB for M) does not burn power today.** The model already sets each lane's laser to what it needs; the headroom is unused ceiling below the 17 dBm per-lane limit. Turning it down saves **0 %**. Real power savings come from cutting loss (−21 % laser power per dB) or improving the receiver.
- **Best uses of the headroom:**
  - Keep about 3 dB as an aging and temperature guard.
  - Spend the rest on one of:
    - one bright source line feeding up to 4 lanes (fewer emitters and fibres);
    - NRZ 25 Gb/s (+0.7 dB);
    - more layers;
    - higher yield (accept weaker dies or lasers).

  PAM4 fits (4.8 dB) but is the worst trade (§2).
- **Thermal headroom (Gen-2: 29–70 %):**
  - Turn it into lanes (rank 1), or
  - run warmer coolant. The lineup already allows up to 69 °C coolant on Gen-2 Best P, which enables chiller-free cooling and the heat reuse from §23.18.
- **"Charging the top piece" (photovoltaic harvesting):**
  - About 1.74 W of light arrives at a Gen-2 tower top. Converted at 40 % (ASSUMPTION), that is 0.7 W, about 8 % of the top die's 8.4 W load.
  - The signal light **already** powers the latch swing (the receiverless photocurrent charges the node).
  - Sending extra light to power the top is about 10 % efficient (25 % laser × 40 % PV), roughly 10× worse than copper.
  - **Verdict:** not worth it for power. The one useful version is using photocurrent to *hold* latch state while the laser is gated dark. That retention power is tiny, and it is a claimable detail.

## 6. New peak ceilings (Private line; P0 = current lineup, P1 = more lanes, P6 = best mix)

| Peak study (Private) | Package | Bits/tower | Gb/s | TB/s per tower | Package TB/s | × 8×HBM4E | Package kW incl. laser | Laser share | Stack pJ/bit (excl. GPU) | Thermal margin |
|---|---|---|---|---|---|---|---|---|---|---|
| Gen-1 Value Private | P0 baseline (lineup rules) | 4,608 | 18 | 10.4 | 83 | 2.6 | 3.7 | 23 % | 4.12 | 16.9 % |
| Gen-1 Value Private | P1 +64 colours/waveguide (QD comb 100 GHz) & 2 edge rows | 4,608 | 18 | 10.4 | 83 | 2.6 | 3.7 | 23 % | 4.1 | 16.9 % |
| Gen-1 Value Private | P6 BEST MIX: 64 col x2 rows, NRZ 25, -3 dB loss, 25 % WPE, C3+ on Best | 3,072 | 25 | 9.6 | 77 | 2.4 | 2.9 | 7 % | 3.13 | 23.7 % |
| Gen-1 Middle Private | P0 baseline (lineup rules) | 7,168 | 18 | 16.1 | 193 | 6.0 | 7.3 | 26 % | 4.05 | 15.7 % |
| Gen-1 Middle Private | P1 +64 colours/waveguide (QD comb 100 GHz) & 2 edge rows | 7,168 | 18 | 16.1 | 193 | 6.0 | 7.4 | 27 % | 4.13 | 15.7 % |
| Gen-1 Middle Private | P6 BEST MIX: 64 col x2 rows, NRZ 25, -3 dB loss, 25 % WPE, C3+ on Best | 5,120 | 25 | 16.0 | 192 | 6.0 | 5.8 | 9 % | 3.14 | 17.1 % |
| Gen-1 Best Private | P0 baseline (lineup rules) | 10,752 | 18 | 24.2 | 581 | 18.1 | 17.6 | 20 % | 3.58 | 18.1 % |
| Gen-1 Best Private | P1 +64 colours/waveguide (QD comb 100 GHz) & 2 edge rows | 10,752 | 18 | 24.2 | 581 | 18.1 | 17.9 | 21 % | 3.64 | 18.0 % |
| Gen-1 Best Private | P6 BEST MIX: 64 col x2 rows, NRZ 25, -3 dB loss, 25 % WPE, C3+ on Best | 11,264 | 25 | 35.2 | 845 | 26.4 | 22.2 | 10 % | 3.14 | 18.7 % |
| Gen-2 Value Private | P0 baseline (lineup rules) | 17,408 | 18 | 39.2 | 314 | 9.8 | 6.1 | 53 % | 1.97 | 28.9 % |
| Gen-2 Value Private | P1 +64 colours/waveguide (QD comb 100 GHz) & 2 edge rows | 20,480 | 18 | 46.1 | 369 | 11.5 | 7.0 | 54 % | 1.97 | 16.3 % |
| Gen-2 Value Private | P6 BEST MIX: 64 col x2 rows, NRZ 25, -3 dB loss, 25 % WPE, C3+ on Best | 15,360 | 25 | 48.0 | 384 | 12.0 | 4.2 | 24 % | 0.99 | 16.0 % |
| Gen-2 Middle Private | P0 baseline (lineup rules) | 17,408 | 18 | 39.2 | 470 | 14.7 | 8.4 | 55 % | 1.93 | 53.8 % |
| Gen-2 Middle Private | P1 +64 colours/waveguide (QD comb 100 GHz) & 2 edge rows | 31,744 | 18 | 71.4 | 857 | 26.8 | 14.2 | 59 % | 1.9 | 15.8 % |
| Gen-2 Middle Private | P6 BEST MIX: 64 col x2 rows, NRZ 25, -3 dB loss, 25 % WPE, C3+ on Best | 23,552 | 25 | 73.6 | 883 | 27.6 | 8.1 | 28 % | 0.98 | 16.5 % |
| Gen-2 Best Private | P0 baseline (lineup rules) | 17,408 | 18 | 39.2 | 941 | 29.4 | 12.0 | 47 % | 1.44 | 69.9 % |
| Gen-2 Best Private | P1 +64 colours/waveguide (QD comb 100 GHz) & 2 edge rows | 48,640 | 18 | 109.4 | 2,626 | 82.1 | 30.9 | 50 % | 1.41 | 16.2 % |
| Gen-2 Best Private | P6 BEST MIX: 64 col x2 rows, NRZ 25, -3 dB loss, 25 % WPE, C3+ on Best | 53,760 | 25 | 168.0 | 4,032 | 126.0 | 32.9 | 32 % | 0.98 | 15.2 % |

Reading the table:
- Gen-1 ceilings come from cooling (C3+), not lanes.
- Gen-2 ceilings with P1/P6 are **power-limited at package level**: the 29–33 kW Best packages are beyond any known package cooling.
- The **realistic peak is the same-power column**: Gen-2 Best at about 12 kW gives about 1,380 TB/s (≈43× eight HBM4E stacks).
- 64-colour crosstalk, 25 Gb/s latch capacitance (≤3.6 fF at −10 dBm) and C3+ height (>775 µm) are the new risks to check.
