# RESULTS- — Tall oil fins: all shapes at tall height (the idea /)

Workdir: `09-new-ideas/run-tall-oil-pins-/`
Pacific time: Sunday, November 29, 2026 (run started ; this file written after the – steering).
Nothing was filed, sent, or edited in claims, drafts, or the answers log.
Checksums at start: protected 54/54, packets 132/132. End checksums in `CHECKSUMS-END-.txt`.

**Model-only / ASSUMED.** Pump classes C / M / P = 2 / 10 / 50 kPa over a 0.1 m flow length (ASSUMED). Flux is W per m² of footprint at 20 K (base to inlet liquid). Same registered model as (`deep_thin_liquid_fin_sweep_` in STEP4-SIM-LIBRARY). No new sim was registered (`needs_sim=0`). Compact-fin and pin multipliers are ASSUMED. Bench test still required. C ≤ M ≤ P held on the retabulation (1,488 / 1,488 oil-Al no-hole design groups).

## 0. Words-first (rule)

The words master was grepped before this report was written. Named items: oil / elliptical / pins / taller / thicker / fins; and, for the cross-check below, Syldrun, Cuda, HoldGate, latch, wall, air cooling.

**The idea (verbatim):**

-: “”
-: “”

**What those words do and do not say.** the owner is reacting to earlier test writeups: taller helped the tall oil set more than thicker walls did, and the tables “like” elliptical pins. The owner asks to make the tall oil designs like those pins, and then says elliptical is a guess — tests decide the best shape. No shape is pre-selected as the only mode. No pin diameter, wall thickness, or claim draft is given.

**Other “oil” mentions in are a different topic** (replacing petroleum fuel / oil-change service vehicles, e.g.  and the fuel-alt messages around the “replace oil” thread). Those are not cooling-oil fin words and are not used as a source here.

**Earlier fin-shape words that are the, but are not this idea:** (heatsinks “rectangular stretched vertical, or hexagons…” — air / heatsink side, already used in the air-cooling run). Liquid pin / wavy / louver / gyroid families in the sweep were a picked option (SC--4), not a later instruction to drop the other shapes.

## 1. Plain answer

**Yes — the tall oil designs already used elliptical pins, and the tests already picked them as best** at tall height, for C, M, and P, when every shape was left in as a mode.

The / sweeps already ran all ten shapes at heights 60 / 80 / 100 / 150 / 200 / 300 mm. This run did not invent a new model. It **re-tabulated the same registered model** so every shape is shown at tall height against elliptical pins, per (no pre-selecting). ’s published CSV did not fully cross wall thickness at every tall height (practical singles at H = 300 mm often listed only one wall), and ’s published 3g height table was wavy-only at a fixed 0.2 mm wall, which is why the thickness-vs-height pin table is spelled out here.

All ten shapes stay modes. Nothing was dropped.

## 2. All shapes at tall oil (H = 300 mm, Al, mineral-oil class, no holes)

Practical floor: wall and gap both at least 0.2 mm (ASSUMED fabrication floor used in  3b). “Any” also allows 0.1 mm gap/wall (grid edge; fabrication / filtration flag).

### Practical (t, gap ≥ 0.2 mm) — tests pick the rank

| Rank | C (2 kPa) | q (W/m²) | M (10 kPa) | q (W/m²) | P (50 kPa) | q (W/m²) |
|---:|---|---:|---|---:|---|---:|
| 1 | **pin elliptical** t=0.3 gap=0.2 | **494,704** | **pin elliptical** t=0.3 gap=0.2 | **702,173** | **pin elliptical** t=0.3 gap=0.2 | **932,653** |
| 2 | plain plate t=0.2 gap=0.3 | 381,601 | wavy plate t=0.2 gap=0.2 | 605,449 | offset-strip t=0.2 gap=0.2 | 864,503 |
| 3 | pin hex t=0.3 gap=0.2 | 378,845 | plain plate t=0.2 gap=0.2 | 602,913 | louvered t=0.2 gap=0.2 | 858,657 |
| 4 | wavy plate t=0.2 gap=0.3 | 372,517 | pin hex t=0.3 gap=0.2 | 586,640 | pin hex t=0.3 gap=0.2 | 811,537 |
| 5 | pin round t=0.3 gap=0.2 | 368,980 | louvered t=0.2 gap=0.2 | 577,590 | wavy plate t=0.2 gap=0.2 | 792,128 |
| 6 | louvered t=0.2 gap=0.3 | 345,328 | pin round t=0.3 gap=0.2 | 564,016 | pin round t=0.3 gap=0.2 | 777,248 |
| 7 | offset-strip t=0.3 gap=0.5 | 324,337 | offset-strip t=0.2 gap=0.3 | 548,364 | plain plate t=0.2 gap=0.2 | 702,465 |
| 8 | open-cell foam (solid frac 0.12) gap=0.5 | 302,671 | open-cell foam 0.12 gap=0.3 | 516,432 | open-cell foam 0.12 gap=0.3 | 661,408 |
| 9 | hex honeycomb t=0.2 gap=0.5 | 294,003 | gyroid t=0.2 gap=0.6 | 432,772 | gyroid t=0.2 gap=0.6 | 576,752 |
| 10 | gyroid t=0.3 gap=1.2 | 246,585 | hex honeycomb t=0.2 gap=0.3 | 429,515 | hex honeycomb t=0.2 gap=0.2 | 565,691 |

Elliptical pins vs the next-best practical shape at H = 300 mm: C **x1.30**, M **x1.16**, P **x1.08**. Mid, pins are about 16% above wavy plates (702,173 vs 605,449). These mid practical numbers match 3b and (702,173).

### Any (including 0.1 mm) — mid / best still pin elliptical at H = 300 mm

Matches 3a: oil Al pin elliptical H 300 mm, wall 0.2 mm, gap 0.1 mm → mid **843,640** / best **1,242,966**. At C the practical and “any” winners are the same (494,704 at t=0.3 gap=0.2), because 0.1 mm gap is not the C-class optimum in this model.

Mid winner at **every** height in this retabulation (60 through 300 mm), practical and any: **pin elliptical**. C / M / P winners at H = 100 mm and H = 300 mm, practical and any: **pin elliptical**.

 already reported that oil plate-hybrids trail single elliptical pins (about 27.57% at mid Al 100 mm). Hybrids were not dropped; they are not the oil winner.

## 3. “Thicker wasn’t better, only taller”

**Mostly yes, with one small caveat at tall practical pins.** All numbers below are oil, Al, mid (10 kPa), model-only.

**The published 3g table the owner is likely looking at** was wavy plates at a **fixed** wall 0.2 mm and (for the height column) a **fixed** gap 0.3 mm, not a pin table:

- Height 60 / 80 / 100 / 150 / 200 / 300 mm: **372,280 / 409,954 / 435,184 / 472,305 / 492,509 / 513,907** W/m²
- 300/100 = **x1.181**. Gap at 100 mm high, 0.2 mm wall: 0.1 mm collapses (65,930); best gap **0.3 mm**.

So for that wavy table, going taller helps oil; tightening the gap below ~0.3 mm does not.

**Pin elliptical, practical (gap ≥ 0.2 mm), best gap at each thickness:**

| H (mm) | t=0.2 mm | t=0.3 mm | t=0.5 mm | t=1.0 mm | best t |
|---:|---:|---:|---:|---:|---|
| 100 | **602,629** (gap 0.2) | 600,101 | 544,610 | 445,722 | 0.2 |
| 300 | 693,964 (gap 0.2) | **702,173** (gap 0.2) | 653,559 | 516,634 | 0.3 |

- Thick walls (0.5–1.0 mm) are **worse** at both heights.
- Going from 100 mm to 300 mm at the practical best pin: **602,629 → 702,173 (x1.165)**. That height gain is larger than the small wall bump at 300 mm (0.2 → 0.3 mm: 693,964 → 702,173, about **+1.2%**).
- Caveat: at tall practical pins the model’s best wall is **0.3 mm, not 0.2 mm**. “Thicker isn’t better” is true for going thick; it is not true that the thinnest allowed wall always wins at 300 mm.
- If 0.1 mm gaps are allowed, mid tall pins prefer **t=0.2 mm, gap=0.1 mm (843,640)** over thicker walls.

**Wavy plates, mid, best gap:** at H = 100 mm best wall is 0.2 mm (435,184); at H = 300 mm a 0.1 mm wall scores 634,831 and a 0.2 mm wall 605,449; 0.5–1.0 mm walls lose. Height still helps oil more than dielectric or water did in 3g (those 300/100 ratios were about x1.018 / x1.015).

Practical mid 300/100 by shape (all kept as modes): foam x1.501, offset-strip x1.490, gyroid x1.444, plain plate x1.398, wavy x1.391, … **pin elliptical x1.165**. Pins gain less from extra height because they are already strongest at 100 mm; they still win at 300 mm on absolute flux.

Raw table: `scratch/OIL-AL-ALL-SHAPES-HEIGHT-THICKNESS-.csv` (4,464 rows).

## 4. Coverage in filings and the unfiled PN-3 draft

**Filed 18 provisionals — elliptical-pin oil block is new matter.**

- PPA-17 names oils / dielectric coolants / water as liquids, metal-foam cold plates, dimpled / vortex-generator cold plates, two-phase immersion as a topic, and (in PPA-17 [0018]) HoldGate as hold-until-change storage. It does **not** name elliptical pins, a tall oil pin field, or a shape-per-liquid mode table. Adding that wording to PPA-17 would be new matter. (PPA-17 source-trace also records that the **upload was kept free of the words Syldrun and CUDA**.)
- PPA-20A names pin fins / graded pin fins over a processor in a cooling layer. That is not a mineral-oil elliptical-pin block and not a C/M/P mode table.
- already flagged the fin-sweep shape family (including elliptical pins) as new matter for all 18 filed packets. This recheck agrees.

**Unfiled PN-3 draft (not filed):** already describes a standard block whose fin shape is chosen from a family by liquid and pump class, with **all shapes kept as modes**, and a model default “for a mineral-oil class liquid, an elliptical pin” (draft claim 3; ASSUMED, bench tests required). Draft claim 2 lists louvered, wavy, offset-strip, plain plate, round pin, **elliptical pin**, hex, gyroid, foam. Practical gap/wall “about 0.2 mm or more.” So / instruction (use pins on tall oil if tests pick them; keep every shape as a mode) is already how that unfiled draft is written. This run does not edit that draft.

## 5. Prior-art screen (free, claim-by-claim gist; not a legal opinion)

Elliptical pins in liquid cold plates, and oil-side radiators with elliptical tubes, are public. “Use elliptical pins in oil” as a bare idea is crowded. A later claim, if any, would have to sit in a combination the art does not already have (for example the unfiled PN-3 mode table keyed by **liquid class and pump class**, with all shapes remaining modes). Counsel decides. No keeper for the pin shape itself.

| Id | Link | Gist vs this idea |
|---|---|---|
| US 11,988,467 B2 (grant 21 May 2024); application US 2024/0060729 A1 | https://patents.google.com/patent/US11988467B2/en ; https://patents.justia.com/patent/20240060729 | Liquid-cooling plate with **ellipse-shaped and rhombus-shaped pin-fins**, integrally formed, adjacent spacing **0.3–1.5 mm**; ellipses over a relatively **low-temperature** region, rhombuses over a high-temperature region; major axis / diagonal parallel to flow. Closest pin-shape art. Our practical mid oil gap (0.2 mm) is **tighter than claim 1’s 0.3 mm floor**; that is a model edge, not a clearance, and 0.3 mm is already in their range. Does not recite a mineral-oil default or a C/M/P mode table. |
| US 12,120,845 B2 | https://patents.justia.com/patent/12120845 | Liquid-cooling plate with unequal-height pin-fins. Dependent claim permits cross-sections **round, ellipse, rhombus, rectangle, drop, or wing**. Ellipse pins in a liquid plate are again public. |
| US 6,173,758 B1 | https://patents.google.com/patent/US6173758B1/en | Mixed **circular + elliptical** pin-fin heat sink; elliptical pins downstream to streamline turbulence / cut pressure drop. Older pin-shape art (typically air, but the ellipse-pin teaching is public). |
| US 12,477,695 B2 | https://patents.google.com/patent/US12477695B2/en | **Two-phase immersion**, skived fins, thickness 0.1–0.35 mm, **height 5–10 mm**, gap 0.1–0.35 mm, Cu. Immersion + thin tall-ish fins are public, but the claimed height (5–10 mm) is far below the 60–300 mm oil sweep. Not elliptical pins. |
| US 2023/0025921 A1 | https://patents.google.com/patent/US20230025921A1/en | Intel-style **metal-foam** cold plate (foam in the cavity; open-cell Cu/Al, etc.). Anticipates foam modes, not elliptical oil pins. |
| US 5,727,618 | https://patents.google.com/patent/US5727618A/en | Modular microchannel exchanger; manifold apertures alternating **supply and return**. Relevant to the holed supply-return wall mode, not to pin shape. |
| US 11,071,234 B2 | https://patents.google.com/patent/US11071234B2/en | Helical, tapered elliptical pin fins, additive-manufactured, **airflow** mixing. Ellipse pins public; not an oil block. |
| EP 3 028 286 B1 ; DE 3330898 A1 | https://patents.google.com/patent/EP3028286B1/en | Transformer-oil **radiators**: oil flows **inside** elliptical (finned) tubes, air outside. Different architecture than a pin-fin oil cold plate. |
| EP 4481806 A1 | https://patents.google.com/patent/EP4481806A1/en | Pin fins with non-uniform cross-section (Denso). Further pin-shape publication. |

Literature (not a patent, still public): e.g. “Thermal performance of an elliptical pin fin heat sink,” IEEE (https://ieeexplore.ieee.org/document/288998) — elliptical pin heat sinks are a known study topic.

## 6. Queue

Added to `FULL-RUN-QUEUE-.md` as **Q5** (the idea /). Leftovers for the full run: bench test of tall oil pins vs the other nine shapes at C/M/P and 100–300 mm; fabrication of 0.2–0.3 mm pins at 300 mm height; counsel on US 11,988,467 / 12,120,845 vs any PN-3 combination claim; do not drop other shape modes. Full run still waits for the explicit go (allows a full run if one is needed first — this pre-check did **not** start one, because the existing model already answers the shape question).

## 7. Words-first recheck of earlier P09 and air-cooling findings  — missed items

The words master was grepped for Syldrun (99 hits), Cuda (41), HoldGate (14), latch (19+; some early latch messages sit in a Part-B format the first splitter missed, including / / / /, which were then pulled by a direct search), wall, and air-cooling phrases. Details of the Syldrun correction are in `run-p09-check-/ADDENDUM-.md`. Short list of what earlier writeups missed or compressed:

**P09 (RESULTS-.md) — the large miss:**

- Section 5 described Syldrun mainly as an unfiled **AI containment / owner-kill** system. That is one side of the files, but it is **not the definition**. The words: that replaces CUDA**, with a **pure side plus a CUDA side** and tier unlocks (#0933, #0944, #0965, #0966); **other sides** include “efficiency speed learning **safety** and the rest”; “best Cuda **not just** best protection”; “Syldrun is Cuda and safety”. The earlier P09 section left the CUDA-replacement main point out. That is the same class of miss the owner already flagged at and again at.
- “Control layer for CUDA and safety” in the PPA-17 source-trace (note on) is a **paraphrase**, not the sentence.: “.” The two words “control layer” were not found in the verbatim messages; they appear in filed PPA-17 and in relay notes marked “not the words”.
- Smaller P09 omissions (latch / HoldGate themselves were mostly sourced correctly): #0811 requested “?” — the *name* HoldGate was not introduced in that message as the coinage; “.”

**Air cooling (RESULTS-.md) — mostly sourced; small gaps:**

- The four methods the owner pointed at (window/door flow;  breathable mats;  tiny pinholes;  /  air+liquid+gel, and  stretched vertical / hex heatsinks) **are** in that report, with tests and filing notes.
- Not treated there as part of the air-method set: nose / hairs as “filters or conduits or measuring” (the owner also tied this to Syldrun / CUDA or safety); #0926 ionization / electrolysis “”; ’s broader “” and “gel, paste” around non-moving electronics (is listed in that report’s source line, but the vacuum / fan / encase branch was not scored as its own air method). (“”) is the lead-in to and was not quoted.

**Tall oil:** no earlier tall-oil result to correct except the risk of reading “they like elliptical pins” as if the tall oil set had been plates. The published best-oil designs were already elliptical pins; the “thicker / taller” table the owner saw (3g) was the wavy sensitivity table, not the pin winner table. This file separates those two.

No filings were changed.
