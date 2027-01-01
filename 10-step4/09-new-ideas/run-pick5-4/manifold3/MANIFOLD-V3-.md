# MANIFOLD v3 — finer header grid and worst-channel objective 

**PRIVATE. Model result, ASSUMED inputs (pump classes C 2 / M 10 / P 50 kPa, loss coefficients, header geometry). Not measured. Bench test B11 decides.** Sat Nov 28, 2026 (Pacific time). Chosen: pick 5 yes .

## What was run

- Same 792 modes as v2 (3 liquids x 2 base metals x 3 tiers x 4 fin heights x 11 fin shapes, plus the perforated-wall hybrid). Block 0.10 m x 0.10 m, 20 K difference.
- **Finer header grid:** flat header widths 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 7, 8, 9, 10, 20, 40, 80 mm (v2 had 1, 2, 3, 4, 5, 10, 20, 40, 80). Tree branch widths 2 to 6 mm in 0.5 mm steps; trunk 2, 3, 4, 5, 6, 10 mm; 2, 4 or 8 branches; U and Z arrangements.
- **Two objectives:** (a) mean heat flux across the five sampled channel positions (as v2); (b) **worst-channel heat flux** (the minimum across the five positions), so the design is picked on its weakest channel.
- Widths below 2 mm were not re-run (the nearest art, US 7,353,859, covers 0.5 to 2 mm).

## Results (model)

| Item | Value |
|---|---|
| Modes | 792 |
| Mean objective: v3 vs v2 optimum (at least 2 mm headers) | ratio min 1.000, median 1.0004, max 1.069; 316 modes improve by more than 0.1 % |
| Worst-channel objective: worst-channel flux vs v2 optimum | median ratio 1.0008, max 1.069 (best gain about 6.9 %) |
| Worst-channel pick vs mean pick (worst-channel flux) | changes the best header in 86 of 792 modes, max gain about 2.1 % |
| Cost of the worst-channel pick in mean flux | at most about 0.4 % |
| Channel spread (worst / mean) | median 0.9967 (mean pick) and 0.9971 (worst pick): under 1 % |
| Best width wider than 2 mm and up to 6 mm (worst objective) | 80 % of modes; up to 10 mm 96 %; 2 mm to under 5 mm 50 % |
| Median best width by tier (worst objective) | C 5.0, M 4.5, P 4.5 mm |
| Tree manifold wins | 0 of 792 (flat always best at 0.10 m block width) |
| Best header 20 mm or wider | 26 modes (all perforated-wall hybrid modes) |

## Honest reading

1. The finer grid finds a slightly better header than v2 in about 40 % of modes, but the gain is small (median about 0.04 %, best about 6.9 %). The big v2 finding stands: headers thinner than 5 mm are best in about half of the modes.
2. The worst-channel objective rarely changes the answer (about 11 % of modes, best about 2 %), because channel spread is under 1 % in the model. It is a safe choice and costs almost nothing.
3. The tree manifold did not win at the 0.10 m block. The v2 wider-block tree sweep (up to 1.0 m) is not repeated here; it is unchanged.
4. Effect on PN-3: the thin-header claim is widened from "wider than 2 mm and under 5 mm" to **"wider than 2 mm and not wider than 6 mm"** (dependent: about 3 mm to about 5 mm), covering about 80 % of best designs instead of about 50 %. It stays clear of US 7,353,859 (0.5 to 2 mm). optional; needs the OK (decision list item 3).
5. All of this is model output on ASSUMED inputs; no bench measurement exists. B11 on the bench checklist is the test.

![width](chart-width.png)

![gain](chart-gain.png)

![tier](chart-tier.png)

Files: manifold3-modes.json (per-mode best designs), manifold3-rows.json, manifold3-stats.json.