# v2 — Deeper prior-art pass (16 Nov 2026), PRIVATE
*Draft for attorney review, not legal advice. This is a web search of Google Patents pages, freepatentsonline, exa, ACM and DOI abstracts. It is **not** a professional search. Typical published price for a professional patentability search plus attorney opinion is about $1,000–$3,000; search-only reports run about $500–$1,500; complex or international searches up to about $3,000–$5,000 (LeanLaw, Axenfeld Law Group, casrai.org guides, 2026). project would need to approve any spend.*

## Full texts / abstracts read this pass
| Ref | What it actually is | Overlap with project | Risk |
|---|---|---|---|
| **WO2025207532A1** (AvicenaTech; Kalman, Pezeshki et al.; PCT/US2025/021176, filed 24 Mar 2025, published 2 Oct 2025, pending, EP designated) — full text read | MicroLEDs and photodetectors on an optoelectronic IC, with a D2D interface chip stacked on it; TSVs to the substrate | Optical chip-to-chip interconnect in a 3D stack; microLED sources | **Low for the core claims; medium for any microLED / incoherent-source embodiment** (FTO flag if a licensee uses microLEDs) |
| **Werner et al., MEMSYS 2019** "3D photonics as enabling technology for deep 3D DRAM stacking" — abstract and intro read (ACM PDF) | Vertical Si-photonic interconnects 1–2 µm in diameter; DRAM sub-stacks keep TSVs inside, with optics linking sub-stacks to a memory interface on the processor; WDM | Optical vertical data in DRAM stacks, WDM, on top of the processor | **Medium for broad "optical DRAM stack on processor" claims.** No value-dependent paths, frequent-short assignment, holding latch or gating |
| **US8068743B2** (Siepmann; expired 2023) — description read | Optical timing compensator: optical switches divert pulses into shorter "advancing" or longer "retarding" side paths to fix timing | The *only* hit for "switch light between a shorter and longer path". The switching is by timing/control state, **not by data-bit value**, and nothing assigns the more frequent value to the shorter path | **Low–medium.** An examiner may cite it for "selectable unequal optical paths" (expired, so no FTO risk) |
| **US4497068** (1985, expired) | Optical link transmits **only data transitions** (two pulse widths); receiver flip-flop rebuilds the data | Close to "emit only on change + latch holds" | **Medium–high for gating claims alone.** Keep gating tied to the unequal-path split and the latch-deskew combination |
| **US4160877** (expired) + Huffman (1952) | Shorter codes for more frequent data | Supports an *obviousness* argument for "frequent value → shorter path" by analogy | **Medium.** Argue: a physical optical path-length assignment in a die stack that reduces delay and energy is a different field and gives a different result. Counsel should prepare evidence of unexpected results (skew within one UI, receiverless latch) |
| **Intel US20220196915A1 / US12135460B2** | Stackable photonics die: optical interconnect at the bottom, XPU stacked on top | Optical die placement in stacks | Low (placement only) |
| **US11041999B2** | Stacked photonic and electronic dies with vertical couplers and splitters | Vertical optical coupling | Low |
| **US20060177173, US20090103855** | 3D stacks with inter-die optical interconnect | Background | Low |
| OSTI "optical data latch"; US9478942B2 (transistor-laser memory) | All-optical or opto-electronic latches | Latch alone | Low |

## Updated risk summary for the core combination
| Claim element | Closest art | Risk alone | Risk in combination |
|---|---|---|---|
| Optical inter-die data, colour per layer | Samsung US9449653B2, IBM US9748218B1, Werner 2019 | High | — |
| Selectable short/long optical path | US8068743B2 | Medium | Low |
| More-frequent value → shorter path | Huffman / US4160877 (analogy) | Medium (obviousness) | Low–medium |
| Holding latch with deskew | Bell Labs US4236256A, US4497068 | Medium | Low |
| Transition-only gating | US4497068, EcoLaser, Broadcom | Medium–high | Low–medium |
| Cooling layer, light through coolant | IBM, Microsoft US20250284075A1, EP4823313, Bakir | High | Medium (sealed pillar + activity-driven helps) |
| **All of: value-dependent unequal paths + frequent-short + holding/deskew latch in a die stack** | **None found** | — | **Low (still needs a professional search)** |

## Improvement ideas checked
- **QD comb lasers:** heavily published (OFC 2026, APN 2026, Opt. Express 2026, ISSCC 2024), so don't claim the comb itself. Only claim it in combination ("comb source whose lines map one-to-one to stack layers").
- **MicroLED sources:** Avicena (WO2025207532A1) is pending, so treat microLEDs as an alternative in the specification only.
- **Polarization-based path selector, photocurrent-held latch during gating, lane-count adaptation to thermal headroom:** no direct hits in this pass, so they are candidates in claims-suggestions-v2.md.
