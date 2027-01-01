# — the 5 picked battery choices, applied to everything both ways

**Inventor:** the project (sole). **Run:** Fri Nov 27, 2026, ~11:10–. **Nothing filed, sent, paid or published.**

On, project **picked** all 5 sealed battery choices, **SC--1..5**. They are now **the** (source tag `adopted-by-pick `, PICK keys `PICK--SC1..SC5`), each with the extras. Every either/or stays as a selectable mode.

Tiers: C = least, M = middle, P = best. Numbers are worst / mid / best. **ASSUMED** means an assumption that needs a bench test.

Note: holds a **parent summary** of, not verbatim, because the verbatim text was not relayed.

## Per-pick and per-extra headlines

| Pick + the extra | Result (worst / mid / best) | Call (free screen, not a paid FTO) |
|---|---|---|
| **1. Dual-use chamber** (hex H2 tubes and cells on one PPA-16 wall and coolant) | see link modes | **Anticipated** as "battery + H2 in one housing": GM US 11,728,496 B2; US 10,150,357 B2; US 10,787,203. **Combination-only** with the PPA-16 shared wall, hex packing and shared coolant. |
| 1+ extra: interlock / link / adjacent / gap-empty / gap-filled | Cell→wall rise at 1,000 W/m² (ASSUMED flux): bonded/interlocked **0.005 K**; linked TIM **0.07 K**; adjacent dry **0.09–0.5 K**; filled flowing coolant **0.33 K**; filled gel **0.5 K**; filled barrier **3.3 K**; empty air gap **38 K** | Each mode is **anticipated** on its own: interlocking submerged modules US 2017/0279172 A1; interlocking housings US 2009/0148754 A1; runaway-barrier gaps Tesla US 8,541,126 B2. **Combination-only:** all modes kept selectable on the H2 + cell shared wall. |
| **2. Capped pocket buffer** (≤0.2%, LIC + energy cells, auto-off) | net ×0.984 / 1.079 / 1.124  | Obviousness risk (claim 69 call stands). |
| 2+ extra: golf-ball **dimples** | Cooling performance factor **1.03 / 1.40 / 1.88** (Ligrani anchors; averages ASSUMED). Area +11% only. Drag cut only for bluff parts near Re ~10⁵. | **Anticipated:** dimpled battery cell cooler US 8,835,038 B2; aspherical dimples US 2006/0099073 A1; low-drag/high-heat dimples WO 2004/083651 A1. |
| **3. Hold-until-change reads** (colour-lane shift only; claim 71 + HoldGate) | reads saved **50 / 80 / 95%** (change rate ASSUMED) | **Claim 71 may hold** (call stands). Report-on-change alone is anticipated: US 11,570,685; IBM US 6,460,005. |
| 3+ extra: **traffic light** hold / pause / go | Amber lead **5 / 10 / 50 s** (5 K band, 1 / 0.5 / 0.1 K/s rise ASSUMED); hysteresis cuts chatter to **1.0 / 0.61 / 0.14** of no-band | **Anticipated:** 3-level BMS alarms CN118244126A, CN111391668A, KR101442188B1. **Combination-only:** the colour-lane optical read giving the green/amber/red classes and driving HoldGate lanes. |
| **4. One pack per super unit** | mass saved **3.4 / 6.5 / 10.1%** (overhead 10/15/20%, N 4/8/16 ASSUMED; housing ∝ surface N^⅔) | **Anticipated** as a unitary structural pack: Tesla US 11,962,030 B2. **Combination-only:** one pack per GPU super unit. |
| 4+ extra: all-one-unit across rack / stacks / container-wall / flooded-gel, same link modes | all four forms fit | Immersion and flooded packs are anticipated: US 2017/0279172 A1; US 11,626,636 B2. Pack-as-wall/floor: Tesla US 11,962,030 B2. **Combination-only** in the container/wall-building and rack forms. |
| **5. Folded pack** (GPU-block fold + heat × layers) | footprint **0.5 / 0.25 / 0.125** (2/4/8 layers) | **Anticipated:** Eetrex US 10,644,274 B2 (folding cell holder); US 2025/0192299 A1 (folded enclosure); foldable cells US 12,046,708 B2, US 11,289,730 B2, US 10,720,615 B2. |
| 5+ extra: folded + non + sections / all / hybrids | Battery heat **0.0015 / 0.003 / 0.006 W/mm²** vs the 1 W/mm² limit, so it is **never heat-limited**. Hybrid (half folded ×4) footprint **0.625** | Same art. **Combination-only:** hybrid sections that share the GPU fold. |

**Holds:** no new claim holds on its own. **Claim 71** (colour-lane reads + HoldGate) may still hold, as in. Everything else is **combination-only** with the pieces, or **anticipated**.

## Which option won (all modes kept selectable)

- **Interlock vs adjacent vs gap:**
  - **Cooling winner:** interlocked / bonded shared wall (0.005 K), then linked TIM (0.07 K), then adjacent (0.09–0.5 K). The empty air gap is worst (38 K).
  - **Safety winner:** a *filled* gap. Use a runaway barrier where isolation matters, or flowing coolant where heat must leave. An *empty* gap isolates well but cools badly.
  - **Best overall (hybrid):** interlock cell-to-cell inside a group; a filled gap (barrier or coolant) between groups and between cells and H2 tubes; plus a sealed, vented H2 compartment (as in GM and Honda practice).
- **Dimples:**
  - **YES** in coolant channels and cold plates, and in the GPU coolant core (turbulent liquid).
  - **MAYBE** on bluff external parts in airflow near Re ~10⁵.
  - **NO** for buffer energy density, on UHV / ion-trap surfaces (more area means more outgassing), and in laminar microchannels below Re ~2,000 (outside the tested range).
  - Smooth stays as a mode (HDIMPLEOFF1).
- **Traffic light:** **YES.** The amber stage gives 5–50 s of lead, versus nanoseconds from the latch alone. That fixes the finding that the HoldGate lead was too short for cooling. Hysteresis stops chatter. Two-state stays as a mode (HTRAFFICOFF1). It also fits GPU HoldGate lanes, qubit ion shuttling (stop / hold / go) and rack power/cooling.
- **One unit:** **YES** across all four forms, saving 3–10% of pack mass. Keep an **n+1** module option, because one pack is a single point of failure.
- **Fold:** for batteries, folded, non-folded and hybrid are all thermally fine. The limits are **mechanical / hinge interconnect** (bench test). For **GPU logic**, the limits still apply: fold-2 is OK, fold-4 needs the best cooling, fold-8 fails. **Hybrid** is the best overall mode: hot or high-power sections stay flat on the cold plate and the rest folds.

## Both ways: GPU, qubit, families (two-way pair scores; percentile among each knob's partners)

- **Pick 1 + interlock:**
  - best GPU partner HGPUCUBE1 (2.85–3.10, 92nd–97th percentile);
  - best qubit partner HQUBITSELFFEED1 / HQUBITWARM1 (60th–72nd);
  - families HSPILL1/2, HPOCKRACK, HNFSHORT1.
- **Gap-filled:** strongest on the qubit side, HTRAPMK1 (98th).
- **Dimples:**
  - GPU HGPUSUPERPATH1 (80th);
  - qubit HTRAPMK1 (98th), but **the sim says NO on UHV surfaces**. The pair score reflects shared heat/material tags, not physics, so the sim governs.
- **Traffic light:** GPU HGPUSUPERPATH1 (85th); qubit HQUBITWARM1 (77th); families HCOHOUS1, HCANTRAP1.
- **One unit / one pack:**
  - GPU HGPUCUBE1 / HGPUSWCMB1 (75th–78th);
  - qubit HTRAPMK1 / HQUBITBUILD1 (80th–88th);
  - families INV275, INV124, PICK236.
- **Pack-wall:** qubit HQUBITWARM1 (99.7th).
- **Folded pack:** GPU HGPUCUBE1 (98.5th); qubit HQUBITWARM1 (84th). The qubit-side fold is limited by **optical access** (sim).
- **Tag artifact (stated honestly):** HPACKRACK1 scores the same as HPICKSC4, and HFOLDNON1 the same as HPACKSTACK1, because they share tags. The pair scorer cannot tell them apart; the sims do.

## Checks

- Checksums: START 54/54 protected + 132/132 packets; END in scratch/verify-end-.log.
- needs_sim = **0** (536 registry sims, 0 errors, 222 knobs, 0 unserved, picks PICK--SC1..5 served).
- Tests **140/140** pass.
- Combine: 2,111 items, 4,454,210 pairs, 0 skipped, 327/327 rows, 2,642 messages.
- New sims (kept): pick1_link_modes_, pick2_buffer_dimples_, pick3_traffic_light_, pick4_one_pack_, pick5_fold_mix_, picks_everywhere_.

## Open (bench / counsel)

- **Bench tests:**
  - real contact conductance of the shared PPA-16 wall;
  - flowing-coolant h in the gap;
  - averaged Nu and friction ratios for the dimple depth (Ligrani gives local values only);
  - change rate and rise rate for the amber band;
  - pack overhead fraction;
  - fold-hinge resistance and cycle life;
  - H2 leak isolation test next to cells.
- **Counsel (counsel, Dec 7):** inventorship and conception wording for choices adopted by pick (added to COUNSEL-DEC7-QUESTIONS.md).
- A paid FTO is still needed. This was a free screen.
