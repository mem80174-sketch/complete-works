# PN-3 liquid-cooling fin-block hybrid sweep (/  /)

PRIVATE. (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent, paid, or contacted in this run. No claims, drafts, drawings, or filed files were edited. This is a model-only sweep. **All heat-flux numbers are MODEL results with ASSUMED pump classes (C = 2 kPa, M = 10 kPa, P = 50 kPa), the same as /.** They are not bench tests. Enhancement j/f multipliers are ASSUMED and labelled. Junction loss K = 0.25 and wrap turn loss K = 1.2 are ASSUMED. No legal advice.

The words used here (already logged by the parent; this run did not append the words master): (double-layered fins; larger more efficient design; height/length if wrapped); (hybrid plain / wavy / louvered / offset-strip plates; oil for the biggest stuff; other hybrids for smaller; dimples, grooves, or rifling; size, height, and shapes);; (".").

## 1. What was run

- 305,184 ranked designs in `FIN-HYBRID-SWEEP-.csv` (70 MB). 301 combo types × 11 fluids × Al/Cu × C/M/P × heights 60/100/150/300 mm × flow lengths 0.1/0.3/0.6/1.0 m (wrap uses its own lengths). Practical wall and gap ≥ 0.2 mm. dT = 20 K, footprint heat flux.
- Modes kept (none dropped): single shapes including the hex honeycomb and hex pins as comparison rows; all ordered 2- and 3-zone series; all ordered 2-zone side-by-side at 50/50 and 30/70 and 3-zone equal; double-layer (separator or open; one-sided or two-sided; same or different pitch); dimple / groove / rifling at worst / mid / best ASSUMED multipliers; 2- and 3-pass wrap; fuel-as-coolant modes .
- Reused `_liq_q73` / `_best76` from the sim library. New physics (series NTU march, parallel split, stepped-fin double-layer, wrap turns, enhancement multipliers, fuel properties) is in `step4/sims_.py` and registered below.
- A first open-double-layer model double-counted the base area and was **corrected** before these numbers. Same-shape, same-pitch, one-sided open double-layer now matches a single fin of the same height to 0.17%. Do not use any earlier uncorrected "plus 70%" open-double figures.

## 2. Plain-language list (the answers requested for)

### Best series / parallel plate hybrids per fluid (mid, Al, 100 mm, 0.1 m)

These are the hybrids of plain, wavy, louvered, and offset-strip requested for, versus the best **single plate** and versus the best **single of any shape** (pins, foam, hex included).

| Fluid | Best hybrid | q, W/m² | vs best plate | vs best any single |
|---|---|---:|---:|---:|
| water | series louvered then offset-strip | 1,934,114 | offset-strip 1,928,248, **+0.30%** | same, +0.30% |
| dielectric | series louvered then offset-strip | 586,526 | louvered 586,088, **+0.07%** | elliptical pins 630,972, **−7.04%** |
| mineral oil | series plain then wavy then louvered | 436,489 | wavy 435,184, **+0.30%** | elliptical pins 602,629, **−27.57%** |
| diesel (ULSD) | series plain then wavy | 626,728 | plain 622,192, **+0.73%** | elliptical pins 736,032, **−14.85%** |
| e-diesel (drop-in) | series plain then wavy | 626,724 | plain 622,188, **+0.73%** | elliptical pins 732,896, **−14.49%** |
| JP-10-class | series plain then wavy | 565,537 | wavy 561,898, **+0.65%** | elliptical pins 656,749, **−13.89%** |
| methanol | series louvered then offset-strip | 1,081,338 | offset-strip 1,075,069, **+0.58%** | same, +0.58% |
| HVO | series plain then wavy then louvered | 657,044 | wavy 656,704, **+0.05%** | elliptical pins 750,603, **−12.46%** |
| JP-8 / F-34 | series plain then wavy then louvered | 639,043 | wavy 638,504, **+0.08%** | elliptical pins 733,814, **−12.91%** |
| B100 | series plain then wavy | 606,096 | plain 609,519, **−0.56%** | elliptical pins 722,499, **−16.11%** |
| LOHC DBT (40 °C) | parallel wavy+plain 30/70 | 362,587 | plain 367,584, **−1.36%** | elliptical pins 528,783, **−31.43%** |

**Worst / mid / best hybrid-vs-plate gain, mid tier, Al, 100 mm, 0.1 m:** among the three core fluids, **+0.07% / +0.30% / +0.30%**. Among all 11 fluids, **−1.36% / +0.30% / +0.73%**. At other tiers the same picture holds (gains stay within about −1.8% to +0.9%). The combos can be slightly better than a single plate in water, oil, diesel-class and methanol, but the model gain is small, and in oil and diesel-class **elliptical pins still win** among one-sided singles.

### Double-layer (never tested before this run)

- One-sided, **open** (no separator), **same pitch and shape:** matches a single fin (~0.17% low). That is the check that the corrected model is honest.
- One-sided, open, **different pitch** (upper gap 1.5×, ASSUMED no extra expansion loss at the step): **+10.08%** vs best plate in water (2,122,688 W/m², offset-strip over plain); **+16.87%** vs best plate in oil (508,597 W/m²) — still **below** oil's elliptical pins at 602,629 W/m². Other diesel-class fluids are in the +16 to +18% vs-plate band, with the same "still behind pins" result. **Bench test needed**; the model does not add a step-expansion pressure loss.
- One-sided **with a separator:** **worse**, about **−6% to −13%** vs the best plate (water −9.14%). Heat has to conduct through the lower fins, and the half-height channels cost pressure.
- **Two-sided / wrapped faces:** **+58% to +78%** on a **per-footprint** basis (water +77.7% to 3,425,732 W/m²) because there are two heated faces. On a **per-heated-area** basis it is **worse** than a one-sided plate (water **−11.2%** per face). Use this only when both faces are actually hot.

### Dimples, grooves, rifling (ASSUMED multipliers; not bench-tested)

Headline mid multipliers, water, Al, mid, 100 mm, 0.1 m, gain vs the same unenhanced shape:

| | plain | wavy | louvered | offset-strip | round pin | elliptical pin |
|---|---:|---:|---:|---:|---:|---:|
| dimples mid | +14.56% | +10.95% | +6.80% | −0.94% | +3.72% | +10.49% |
| grooves mid | +9.87% | +7.94% | +5.66% | +1.22% | +3.32% | +4.01% |
| rifling mid | +18.61% | +13.12% | +6.99% | −3.98% | +3.91% | +11.98% |

Plain fins benefit most. Offset-strip already has a high heat-transfer and friction multiplier; adding rifling can **hurt** at the mid multipliers. Worst and best multiplier modes are in the CSV as selectable options. **None of this is a bench result.**

### Oil-for-large versus others-for-small

**Not supported as "oil beats the others on large units."** Oil (and other viscous fluids) **do** gain more from taller fins: mid Al, L = 0.1 m, best any-single 300 mm / 100 mm is **1.165** in oil (pins), **1.139** in water, **1.080** in dielectric. That matches the direction of the earlier same-shape finding (about 18% in oil). But absolute flux still favors water (and methanol, with a severe fire flag) at every size in this model. Mid Al, one-sided:

- Oil "large" (H 300 mm, L 0.6 m, elliptical pins): **268,286 W/m²**.
- Water "small" (H 100 mm, L 0.1 m, series louvered then offset-strip): **1,934,114 W/m²**, so oil-large / water-small = **0.139** on flux.
- Water "large" is still **1,032,501 W/m²**, about **3.8×** oil-large.
- Total watts on an assumed 0.16 m² large footprint vs a 0.01 m² small one is a different question (oil-large total / water-small total ≈ **2.22×**) only because the large plate has 16× the area, not because oil is a better coolant.

If water is not allowed (electrics, etc.), the model pick for a large unit among the remaining fluids is a **tall elliptical-pin block** in a thinner diesel-class liquid or dielectric, not mineral oil and not a plate hybrid. Every fuel-as-coolant mode has a flash flag (below).

### Height, length, wrap, copper, hex, tiers

- Longer flow length cuts footprint flux sharply (water, mid Al, H 100 mm: 1,934,114 at 0.1 m, 1,145,552 at 0.3 m, 763,665 at 0.6 m, 527,687 at 1.0 m; ratio 1.0 m / 0.1 m = **0.273**).
- Wrap-around (2 or 3 passes) is within about **0.05%** of a straight path of the same total length; the ASSUMED turn loss is small in this model.
- Copper / aluminum, mid, 0.1 m, 100 mm: water **1.30×**, dielectric **1.30×**, oil **1.26×**.
- The hex honeycomb and hex pins were kept as comparison rows and still trail the winners (water mid: honeycomb 1,228,804, hex pins 1,467,742, vs offset-strip 1,928,248 and the 1,934,114 hybrid).
- **C ≤ M ≤ P held in all 101,728 comparable groups; 0 exceptions.**

### Fuels and diesels as extra coolant modes 

Eight liquid fuel modes were swept alongside water, dielectric, and mineral oil. Properties and sources are in `FUEL-COOLANT-PROPERTIES-.md`. Real values were used only where sourced; assumed values are flagged. Sealed military fuel (`S-E-MILITARY-FUEL-POWER-FILE-READY-SEALED`) is **named only** and was not modeled. Gases, cryogens, powders, hydrides, and batteries are catalogued as modes but were not swept as ambient pumped liquids.

Mid Al, 100 mm, 0.1 m, best one-sided (usually elliptical pins, except water and methanol where plates/hybrids win), as a fraction of water's 1,934,114 W/m²: methanol **0.56** (flash ~11 °C, **high fire risk**), HVO **0.39**, diesel **0.38**, e-diesel **0.38**, JP-8 **0.38**, B100 **0.37**, JP-10-class **0.34**, dielectric **0.33**, mineral oil **0.31**, LOHC DBT at 40 °C **0.27** (flash 219 °C, the safest of the fuels as a heat-transfer liquid, but thick). **Pumping a fuel as a coolant is a fire-protection question, not just a heat-transfer one. This run does not recommend it.**

## 3. Deep prior-art screen and own-work check

See `screen/DEEP-SCREEN-.md`. Short verdicts (not legal advice; counsel to confirm status, families, and expiry):

- Series/parallel **plate-type zone hybrids** are close in spirit to public mixed-fin art: US 2024/0060729 A1 / US 11,988,467 B2 (rhombus + ellipse pins by hot/cool region, Amulaire); US 2026/0052645 A1 (wavy fins with pitch and wavelength varying along the flow, Amulaire; published 19 Feb 2026; USPTO status text on Google Patents also shows abandoned 19 Aug 2026 — counsel must confirm; the publication remains). Hybrid *plate* zones in series are not the same claims, but uniqueness should not be hung on "more than one fin shape" alone. Model performance gains are small.
- **Double-layer** one-sided stacks sit near US 6,457,515 B1 (two-layered microchannel heat sink) and other stacked-channel art. Two-sided wrapping is an older jacket idea. The different-pitch open step is the more interesting model result and needs a bench test and a careful claim read.
- **Rifling / dimples / grooves:** public on tubes and in some cold plates. the filed PPA-17 (filed 23 Nov 2026) already describes dimpled surfaces that break up the coolant boundary layer, and claims a swirl element over a dimpled surface. That is flagged for counsel as **the earlier disclosure** (US 1-year grace may matter; this run does not decide legal effect). Cable "rifling-like prism features" in PPA-FS-C / PPA-20B are a different thing.
- Named patents US 12,477,695 B2, US 2023/0025921 A1, US 10,314,201 B2, US 5,727,618 A were re-read (claims below). **None lists the project as inventor** on the face of the documents this run opened. That does not by itself prove on record no earlier public disclosure or offer. See the own-work section of the screen.

## 4. What is still untested

- Any bench test of the ASSUMED dimple / groove / rifling multipliers, or of the different-pitch open double-layer (expansion loss not modeled).
- Manifold and header losses (header width was a prior card; not re-swept here).
- Two-phase or boiling; immersion vs pumped single-phase.
- Compatibility of each fuel with aluminum or copper, seals, and listed fire equipment.
- HVO thermal conductivity (assumed equal to diesel); JP-10-class cp and density are interpolated from sourced endpoints; methanol expansion coefficient was not pinned to a single table.
- 3-D wrap corners, two-sided spreading, and fouling.

## 5. Checks

- Start checksums: protected **54/54**, packets **132/132** (`CHECKSUMS-START-.txt`). End checksums recorded in `CHECKSUMS-END-.txt`. Protected files were backed up at the start. The words master was not appended to. Filed packets were not edited.
- New sims registered in STEP4-SIM-LIBRARY; needs_sim kept at 0. Charts: `chart-best-Wm2-by-fluid-.png`, `chart-height-length-.png`, `chart-hybrid-gain-.png`.
- Nothing in this file is a filing recommendation or legal advice.
