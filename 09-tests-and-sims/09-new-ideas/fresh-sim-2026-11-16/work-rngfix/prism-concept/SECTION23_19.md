# 23.19 Package lineup: Value / Middle / Best-in-slot × Commercial < Military < Private (engineering estimate)

**the request (16 Nov 2026, verbatim):** " 🙏 😀"

*Built on the inventions (0/1 short/long prism split, top latching storage, per-layer colour, hybrid shaft-to-edge route, laser gating). The tower counts, cooling stacks, materials, laser parts and the level definitions are **implementation options**, not the conception. Patch-only text; PDF and earlier files not edited. Script `prism_lineup.py` (reuses `verification/maxw.py` link + heat model, `verification/gating.py`, `prism_materials.py`). Data `prism_lineup.json`. Chart `fig21-lineup.png`. Private; nothing uploaded or shared. Military is kept general and belongs in the separate application.*

## Level definitions
- **Value ("fastest for cheapest")** — buildable soonest, parts that ship today: C1 cooling, 8 towers around (B200-class package), none on top, standard lasers (15 % wall-plug), the gating on.
- **Middle** — near-term: up to C2 cooling (microchannels etched in the top die), 12 towers around (TSMC 5.5-reticle CoWoS, in production), none on top.
- **Best-in-slot** — research: up to C3 cooling (adds interlayer cavities), 12 around **plus towers on top** over a thin microfluidic cooling die (§23.17): C 4, M 8, P 12 on top; future lasers at 25 % wall-plug (ASSUMPTION).
- **Width rule:** Private = widest width that keeps ≥15 % DRAM margin, a feasible optical link and an edge pitch no tighter than the tightest already in the headline family (69.4 µm); Military = P − 512 bits; Commercial = P − 1,024 bits. Rates stay C 16 / M 17 / P 18 Gb/s. **Private always gets its level's best cooling**; C and M get the cheapest cooling on that level that still keeps ≥15 %.
- Cooling key: C1 = S3 + liquid-metal TIM + graphite/diamond side foil (shipping parts); C2 = S3 + microchannels in top die + side foil; C3 = C2 + interlayer pin-fin cavities + filled bonds.

## Gen-1 (today's DRAM, 2.72 pJ/bit; GPU 1,000 W)
| Level | Line | Bits @ Gb/s | Cooling | Towers top+around | TB/s | × 8×HBM4E | Margin beside / on top | Pkg W no laser | Laser W | Pkg W with laser | Gated 10 % / 50 % | Max coolant °C | Build | Cost tier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Value | Commercial | 3,584 @ 16 | C1 | 0+8 | 57.4 | 1.8× | 42.4 % / — | 2,305 | 666 | 2,970 | 2,488 / 2,731 | 54.5 | today | low (lowest in level) |
| Value | Military | 4,096 @ 17 | C1 | 0+8 | 69.6 | 2.2× | 30.2 % / — | 2,582 | 753 | 3,334 | 2,789 / 3,064 | 48.0 | today | low |
| Value | Private | 4,608 @ 18 | C1 | 0+8 | 83.0 | 2.6× | 16.9 % / — | 2,881 | 845 | 3,726 | 3,113 / 3,422 | 41.0 | today | low (highest in level) |
| Middle | Commercial | 6,144 @ 16 | C2 | 0+12 | 147.5 | 4.6× | 35.6 % / — | 4,353 | 1,687 | 6,040 | 4,817 / 5,434 | 50.9 | near-term | medium (lowest in level) |
| Middle | Military | 6,656 @ 17 | C2 | 0+12 | 169.7 | 5.3× | 25.9 % / — | 4,856 | 1,878 | 6,734 | 5,372 / 6,059 | 45.8 | near-term | medium |
| Middle | Private | 7,168 @ 18 | C2 | 0+12 | 193.6 | 6.0× | 15.7 % / — | 5,390 | 1,955 | 7,344 | 5,927 / 6,642 | 40.4 | near-term | medium (highest in level) |
| Best | Commercial | 9,728 @ 16 | C3 | 4+12 | 311.4 | 9.7× | 34.0 % / 54.7 % | 8,078 | 2,146 | 10,224 | 8,669 / 9,453 | 50.0 | research | high (lowest in level) |
| Best | Military | 10,240 @ 17 | C3 | 8+12 | 435.2 | 13.6× | 26.2 % / 49.4 % | 10,886 | 2,880 | 13,766 | 11,678 / 12,731 | 45.9 | research | high |
| Best | Private | 10,752 @ 18 | C3 | 12+12 | 580.6 | 18.1× | 18.1 % / 43.8 % | 14,169 | 3,571 | 17,740 | 15,151 / 16,457 | 41.6 | research | high (highest in level) |

## Gen-2 (2035 roadmap DRAM; GPU 1,200 W ASSUMPTION)
| Level | Line | Bits @ Gb/s | Cooling | Towers top+around | TB/s | × 8×HBM4E | Margin beside / on top | Pkg W no laser | Laser W | Pkg W with laser | Gated 10 % / 50 % | Max coolant °C | Build | Cost tier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Value | Commercial | 16,384 @ 16 | C1 | 0+8 | 262.2 | 8.2× | 39.8 % / — | 2,650 | 3,058 | 5,709 | 3,492 / 4,610 | 53.1 | today | low (lowest in level) |
| Value | Military | 16,896 @ 17 | C1 | 0+8 | 287.2 | 9.0× | 34.5 % / — | 2,779 | 3,106 | 5,885 | 3,634 / 4,769 | 50.3 | today | low |
| Value | Private | 17,408 @ 18 | C1 | 0+8 | 313.4 | 9.8× | 29.0 % / — | 2,914 | 3,190 | 6,104 | 3,791 / 4,957 | 47.4 | today | low (highest in level) |
| Middle | Commercial | 16,384 @ 16 | C1 | 0+12 | 393.2 | 12.3× | 39.9 % / — | 3,374 | 4,548 | 7,922 | 4,626 / 6,288 | 53.2 | near-term | medium (lowest in level) |
| Middle | Military | 16,896 @ 17 | C1 | 0+12 | 430.8 | 13.5× | 34.5 % / — | 3,569 | 4,672 | 8,240 | 4,854 / 6,562 | 50.3 | near-term | medium |
| Middle | Private | 17,408 @ 18 | C2 | 0+12 | 470.0 | 14.7× | 53.7 % / — | 3,772 | 4,837 | 8,609 | 5,102 / 6,870 | 60.5 | near-term | medium (highest in level) |
| Best | Commercial | 16,384 @ 16 | C2 | 4+12 | 524.3 | 16.4× | 60.8 % / 75.4 % | 4,099 | 3,616 | 7,715 | 5,094 / 6,416 | 64.3 | research | high (lowest in level) |
| Best | Military | 16,896 @ 17 | C2 | 8+12 | 718.0 | 22.4× | 57.2 % / 73.1 % | 5,156 | 4,814 | 9,970 | 6,480 / 8,240 | 62.4 | research | high |
| Best | Private | 17,408 @ 18 | C3 | 12+12 | 940.1 | 29.4× | 69.9 % / 79.4 % | 6,348 | 5,873 | 12,221 | 7,964 / 10,110 | 69.0 | research | high (highest in level) |

"Build" for Gen-2 refers to the cooling and package parts only; Gen-2 itself depends on the 2035 DRAM roadmap.

Gen-2 widths are capped by the edge-pitch rule, not heat: Military's 20 % spare lanes make its pitch the tightest (69.4 µm), so Gen-2 bits stay at the headline Premium widths (C 16,384 / M 16,896 / P 17,408). Levels differ by tower count, cooling and laser, not bits.


## Checks (all PASS)
- C < M < P on bits and package TB/s at every level, both generations; Value < Middle < Best for every line.
- Every model ≥15 % DRAM margin beside the GPU, and ≥15 % on top over the cooling die (no hotspots modelled); every optical link feasible at the 6.0 dB budget; every edge pitch ≥ 69.4 µm.
- `prism_check.py`: PASS (24-model headline family unchanged) with the 3 known PDF warnings.

## Key tradeoffs
- **Value already beats the competition** (Gen-1 P 83 TB/s = 2.6× 8×HBM4E) using only shipping parts. **It also runs Gen-1 P-Premium (4,608 bits) on C1 instead of the research-tier P1 cooling** the headline family needed.
- **Middle** roughly doubles to triples TB/s (12 sites, wider towers) at about 2× the power.
- **Best** gives the most TB/s and the most TB/s per kW (Gen-1 P 35 vs Value 24 TB/s per kW gated at 50 %; Gen-2 93 vs 63), because the GPU's fixed power is shared over more towers. But package power reaches about 9–18 kW with lasers, beyond today's rack/package power delivery; it needs the research cooling die and is high-cost/high-risk.
- Gating (project) saves most on Gen-2, where lasers are about half the package power.
- Higher cooling tiers also allow warmer coolant (up to ~69 °C in Gen-2 Best P), which helps the §23.18 heat-reuse/chiller-free options.
- Cost tiers are relative only (low/medium/high), driven by package size, tower count and cooling tier. No dollar figures, because none are sourced.

## Limits
- 1-D thermal model, uniform flux, no hotspots; on-top margins assume the §23.17 cooling die (13 mm²K/W) works as modelled.
- Package power figures exceed shipping package budgets in Middle and Best; power delivery is not modelled.
- Gen-2 GPU power, 25 % laser wall-plug, cooling-die and side-foil numbers are ASSUMPTIONS.
- Gated figures use the §23.15 bursty-traffic model; random traffic saves ~0–2 %.
- Military rows are general (rate, spares as already in §23.14-M); no further detail.
