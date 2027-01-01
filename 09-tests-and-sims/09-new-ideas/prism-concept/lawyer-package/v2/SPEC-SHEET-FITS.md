# v2 — Spec sheet: fits, sizes, diameters (PRIVATE; estimates)
Sources:
- Column area 121 mm² (11 × 11 mm) is from verification/thermal2.py A_MM2.
- Lane pitch = 44 mm perimeter ÷ waveguides (32 colours each), from prism_lineup.
- CoWoS sizes: TSMC 5.5× reticle interposer (≈4,720 mm², 100 × 100 mm substrate) is in volume production in 2026; 9.5× (≈7,885 mm², 120 × 150 mm substrate) in 2027; 14× (≈12,020 mm²) in 2028. Sources: tsmc.com 3DFabric HPC page; Tom's Hardware, TSMC NA Technology Symposium 2026; Vardaman IEEE BUSS 2025 slides.
- JEDEC 775 µm stack height: bits-chips.com (v1).

**Fixed assumptions (ASSUMPTION unless noted):**
- DRAM die 35 µm; base die 50 µm; top latch die 50 µm; top microchannel die 300 µm (C2/C3); interlayer cavity 120 µm each (C3: 3 cavities).
- Cooling/intercept die 300 µm with pin fins (power TSVs 10 µm Ø at 40 µm pitch run through the fins).
- Power TSVs 5–10 µm Ø at 4× pitch. Tower keep-out 0.5 mm per side (12 mm site pitch). GPU 1,600 mm².
- Free-space beam: 1,311 nm in Si (n 3.5) over 700 µm → optimum waist 9.1 µm, 12.9 µm at the end, beam pitch 3w ≈ 39 µm (Gaussian optics).
- Prism facet ≈ 2–3× beam ≈ 25–40 µm.

| Model | Towers (top+around) | Tower footprint | Stack height µm (est.) | ≤775 µm? | Optical beams (32 colours each) | Shaft Ø mm (beam pitch 39 µm) | Edge lane pitch µm | Cooling | GPU covered by on-top towers |
|---|---|---|---|---|---|---|---|---|---|
| Gen-1 Value Commercial | 0+8 | 11.0×11.0 mm (+0.5 mm keep-out) | 660 | yes | 112 | 0.46 (0.1 % of die) | 392.9 | C1 | 0 % |
| Gen-1 Value Military | 0+8 | 11.0×11.0 mm (+0.5 mm keep-out) | 660 | yes | 154 | 0.54 (0.2 % of die) | 285.7 | C1 | 0 % |
| Gen-1 Value Private | 0+8 | 11.0×11.0 mm (+0.5 mm keep-out) | 660 | yes | 144 | 0.52 (0.2 % of die) | 305.6 | C1 | 0 % |
| Gen-1 Middle Commercial | 0+12 | 11.0×11.0 mm (+0.5 mm keep-out) | 960 | no | 192 | 0.61 (0.2 % of die) | 229.2 | C2 | 0 % |
| Gen-1 Middle Military | 0+12 | 11.0×11.0 mm (+0.5 mm keep-out) | 960 | no | 250 | 0.69 (0.3 % of die) | 176.0 | C2 | 0 % |
| Gen-1 Middle Private | 0+12 | 11.0×11.0 mm (+0.5 mm keep-out) | 960 | no | 224 | 0.65 (0.3 % of die) | 196.4 | C2 | 0 % |
| Gen-1 Best Commercial | 4+12 | 11.0×11.0 mm (+0.5 mm keep-out) | 1320 | no | 304 | 0.76 (0.4 % of die) | 144.7 | C3 | 30 % |
| Gen-1 Best Military | 8+12 | 11.0×11.0 mm (+0.5 mm keep-out) | 1320 | no | 384 | 0.86 (0.5 % of die) | 114.6 | C3 | 60 % |
| Gen-1 Best Private | 12+12 | 11.0×11.0 mm (+0.5 mm keep-out) | 1320 | no | 336 | 0.8 (0.4 % of die) | 131.0 | C3 | 91 % |
| Gen-2 Value Commercial | 0+8 | 11.0×11.0 mm (+0.5 mm keep-out) | 660 | yes | 512 | 0.99 (0.6 % of die) | 85.9 | C1 | 0 % |
| Gen-2 Value Military | 0+8 | 11.0×11.0 mm (+0.5 mm keep-out) | 660 | yes | 634 | 1.1 (0.8 % of die) | 69.4 | C1 | 0 % |
| Gen-2 Value Private | 0+8 | 11.0×11.0 mm (+0.5 mm keep-out) | 660 | yes | 544 | 1.02 (0.7 % of die) | 80.9 | C1 | 0 % |
| Gen-2 Middle Commercial | 0+12 | 11.0×11.0 mm (+0.5 mm keep-out) | 660 | yes | 512 | 0.99 (0.6 % of die) | 85.9 | C1 | 0 % |
| Gen-2 Middle Military | 0+12 | 11.0×11.0 mm (+0.5 mm keep-out) | 660 | yes | 634 | 1.1 (0.8 % of die) | 69.4 | C1 | 0 % |
| Gen-2 Middle Private | 0+12 | 11.0×11.0 mm (+0.5 mm keep-out) | 960 | no | 544 | 1.02 (0.7 % of die) | 80.9 | C2 | 0 % |
| Gen-2 Best Commercial | 4+12 | 11.0×11.0 mm (+0.5 mm keep-out) | 960 | no | 512 | 0.99 (0.6 % of die) | 85.9 | C2 | 30 % |
| Gen-2 Best Military | 8+12 | 11.0×11.0 mm (+0.5 mm keep-out) | 960 | no | 634 | 1.1 (0.8 % of die) | 69.4 | C2 | 60 % |
| Gen-2 Best Private | 12+12 | 11.0×11.0 mm (+0.5 mm keep-out) | 1320 | no | 544 | 1.02 (0.7 % of die) | 80.9 | C3 | 91 % |

**Package fit:**
- 12 towers around the GPU take 12 × 144 mm² + GPU 1,600 mm² ≈ 3,330 mm². That **fits the 5.5× CoWoS-L interposer (4,720 mm²)** with about 1,390 mm² left for I/O dies and laser/fibre couplers.
- On-top towers (12 × 121 = 1,452 mm²) sit over the GPU and add no area, but they cover about 91 % of it (hence FIG. 9).
- Gen-2 P6 uses the same footprint. A 9.5× interposer would allow about 24 around-towers (estimate).

**Height:**
- Value and Middle (C1/C2 with a top die) are about 660–960 µm. Value fits the 775 µm class.
- C2/C3 exceed 775 µm (C3 about 1,320 µm; C3+ about 1.8 mm). That is fine for a custom tower, but z-height must match the GPU + cooling die under the lid, so counsel should claim heights as ranges (e.g. 0.5–2.5 mm).
