# Drawings key — reference numerals (DRAFT for attorney / patent draftsperson)
Files: `drawings/FIG1.png … FIG7.png`, combined `drawings/DRAWINGS-FIG1-7.pdf`, generator `drawings/make_drawings.py`.
Schematic black-and-white line art, not to scale. A professional draftsperson should redraw to 37 CFR 1.84 before filing (margins, line weight, lettering ≥ 0.32 cm; the FIG. 7 table may be better placed in the specification as a table).

| FIG. | Shows | Numerals |
|---|---|---|
| 1 | Tower cross-section | 100 tower (whole); 102 base die; 104 memory (DRAM) layer; 106 light source / emitter array at base, firing upward; 108 top latching storage die (hold-until-changed, deskew); 110 top cooling layer; 112 optical shaft (free-space or guided vertical channel); 114 electrical power/ground TSV pillars (power and ground stay electrical); 116 lower / intercept cooling layer; 118 upward optical data beam; 120 per-layer optical tap / colour drop (hybrid shaft-to-edge route); 122 side heat spreader (graphite/diamond foil) |
| 2 | Prism / optical path | 202 source layer; 204 angled prism (0/1 splitter; passive SiN or electro-optic TFLN); 206 input beam; 208 shorter path (assigned to the more-frequent bit value); 210 longer folded path (other value); 212 bounce/fold reflectors; 214 top detector + latch; 216 path-assignment / flip-flag controller |
| 3 | Package top view | 302 package substrate/interposer; 304 processor (GPU/accelerator) die; 306 towers placed around the processor; 308 towers placed on top of the processor; 310 intercept cooling layer footprint under on-top towers |
| 4 | Cooling layer cutaway | 402 processor die; 404 intercept cooling layer; 406 pin-fin / microchannel array; 408 sealed optical pillar passing through the coolant cavity (light never enters the fluid); 410 coolant flow; 412 tower base; 414 vertical optical/electrical axis through pillar |
| 5 | Gating block diagram + timing | 502 comb / CW laser source; 504 optical gate (SOA or EO modulator); 506 top latch; 508 transition detector (gate opens only when the next bit differs from the latched bit) |
| 6 | Method flowchart | 602 receive bits; 604 determine more-frequent value; 606 set flip flag / assignment; 608 gate light on change only; 610 route short vs folded path; 612 detect, latch, hold, deskew; 614 activity-driven cooling adjustment |
| 7 | Lineup table (embodiments) | 18 computed models (Gen-1/Gen-2 × Value/Middle/Best × Commercial/Military/Private) |

Numerals used in CLAIMS-DRAFT.md follow this table.
