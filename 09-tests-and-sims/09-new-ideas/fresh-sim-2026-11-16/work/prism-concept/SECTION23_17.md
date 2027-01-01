# 23.17 Materials and shapes for tower heat (engineering estimate)

**the question (16 Nov 2026, verbatim):** ""

*Everything below except the question is an **implementation option**, not the conception. Patch-only text for a later PDF update; the PDF and the earlier files were not edited. Script: `prism_materials.py`. Results: `prism_materials_results.json`. Chart: `fig19-materials.png`. Private; not uploaded or shared.*

## 1. What each of the categories can do (sources opened 16 Nov 2026)

| Category | Real material / shape | Key number (source) | What it does in the tower | Verdict |
|---|---|---|---|---|
| Metal | Copper, nanotwinned Cu (low-temp Cu–Cu bonds), silver, aluminium | nt-Cu bonds at 150–250 °C, near-bulk resistivity (Sci. Rep. 5, 9734, https://www.nature.com/articles/srep09734) | Thermal pillars/TSVs and bonds between dies | Already in S3; little extra gain (interfaces are not the bottleneck: L3 = +3 %) |
| Liquid metal | Gallium alloys ([REDACTED media A]) as the top TIM | 16.5 W/mK (https://en.wikipedia.org/wiki/[REDACTED media A]); shipped in PS5 (https://www.tweaktown.com/news/75545/) | Replaces grease/pad on the top path | **Buildable today**, +16 % alone |
| Foil | Pyrolytic graphite sheet; CVD diamond; cubic BAs | PGS 1,950 W/mK in-plane but only 10–20 W/mK through (Panasonic, https://industrial.panasonic.com/ww/faq/faq0103); diamond TM200 >2,000 W/mK (https://e6cvd.com/us/application/thermal/tm200-10-0x10-0x0-5mm-pl-1.html); BAs 1,000–1,300 W/mK (Science, https://www.science.org/doi/10.1126/science.aat5522) | Side-wall wrap that carries heat sideways/up to the plate; diamond already in S3 top spreader; BAs is lab-only | Side foil **buildable today** (+53 % alone, edge contact assumed) |
| Dust / fillers | BN, AlN, diamond powder in underfill/mould | BN-filled MUF ~4 W/mK; SK hynix advanced MR-MUF 1.6× heat dissipation (https://news.skhynix.com/en/rulebreaker-revolutions-mr-muf-unlocks-hbm-heat-control/) | Helps bump-bonded stacks; prism is hybrid-bonded, so only the edge fill benefits | Small gain for prism |
| Water / liquid | Microchannels etched in the top die; interlayer pin-fin cavities; a cooling die under the tower | TSMC: >2.6 kW, 4.8 W/mm² at 63 K rise (~13 mm²K/W) (https://doi.org/10.23919/vlsicircuits52068.2021.9492489; https://www.tomshardware.com/news/tsmc-exploring-on-chip-semiconductor-integrated-watercooling); TSMC IMC-Si 2 kW, 3.2 W/mm², 40 °C water, <10 W pump (https://doi.org/10.1109/ectc51529.2024.00164); Microsoft: up to 3× cold plates, −65 % max rise (https://news.microsoft.com/source/features/innovation/microfluidics-liquid-cooling-ai-chips/); IBM interlayer: 390 W from 1 cm² 3-tier stack at 54.7 K (https://research.ibm.com/publications/heat-removal-performance-scaling-of-interlayer-cooled-chip-stacks) | Biggest lever of all: brings water to the silicon | Top-die channels: **demonstrated, near-term**; interlayer: **research** |
| Gas | Helium fill; vacuum/low pressure | He 0.15 vs air 0.026 W/mK (helium HDDs, https://www.researchgate.net/publication/225162945) | Only helps where there are gas gaps; hybrid-bonded stack has none | Negligible in-stack; vacuum = insulator |
| Insulation / sand | Silica aerogel; air gap; "sand" = fused-silica filler | Aerogel sheet 0.020 W/mK (Panasonic NASBIS, https://industrial.panasonic.com/cdbs/www-data/pdf/AYA0000/AYA0000C62.pdf); refined silica sand is already the filler in mould compound | Shields DRAM from GPU or laser heat | Alone it **hurts** on-top (see §3); useful only together with a cooling path |
| Phase-change | Low-melt metal alloy pockets; paraffin | On-chip metal-PCM heat sinks extended a 0.6 s sprint 55 % and cut peak 16 °C (Penn/Michigan, https://acg.cis.upenn.edu/papers/semitherm14_pcm.pdf) | Soaks up short bursts, not steady heat | ~4 J per tower ≈ 0.08 s at 50 W over the limit: helps only sub-second spikes |
| Shapes | Pin fins (IBM: in-line circular pins best), egg-shaped micropillars (TSMC), leaf/vein branching channels (Microsoft/Corintis), thermal vias, vapor chamber | Sources above | Shape sets the 13–60 mm²K/W range used in the model | Shape matters as much as material |
| Radiation | — | σ(358⁴−313⁴) on the 141 mm² top = **0.055 W** even for a perfect black body | vs 164–430 W ceilings | **Negligible** (<0.04 %) at chip temperatures |
| Mud / dirt | — | Low conductivity, and ions/moisture corrode chips | — | Not usable in a chip |

## 2. Model (extends §23.16, same 1-D ladder; ASSUMPTIONS flagged in the script)
- Same column (121 mm²), 40 °C coolant, 85 °C DRAM limit; S3/S5 reproduced exactly (164.4 / 200.9 W).
- ASSUMPTIONS: grease TIM 15 → liquid metal 4 mm²K/W; side foil ≈ 2 W/K total (range 1–3); top-die channels 13 mm²K/W (range 13–30); interlayer cavity 60 mm²K/W each incl. coolant heating (range 25–100), every 4 dies, 150 µm, 30 % silicon pins; GPU junction limit 105 °C; metal PCM ≈ 300 J/cm³ in a 100 µm pocket layer.
- Cross-check: interlayer option gives 431 W per tower; IBM's measured demo scaled to the same area and 45 K is ≈ 388 W. Consistent.

**Per-tower ceiling beside the GPU (W at 85 °C DRAM)**

| Option | Ceiling | vs S3 |
|---|---|---|
| S3 (current) | 164 | — |
| L1 liquid-metal TIM | 190 | +16 % |
| L2 graphite/diamond side foil | 252 | +53 % |
| L3 filled bond / pillars | 169 | +3 % |
| L4 channels etched in top die | 342 (215–342) | +108 % |
| L5 interlayer cavities every 4 dies | 431 (322–782) | +162 % |
| **C1 today: S3 + L1 + L2** | **278** | +69 % |
| **C2 near-term: S3 + L4 + L2** | **425** | +159 % |
| **C3 future: L4 + L5 + L3 + L2** | **658** | +300 % |

DRAM margin at full load (in-stack heat vs ceiling): Gen-1 P-Premium 17 % (C1) / 46 % (C2) / 65 % (C3); Gen-2 P-Premium 30 % / 55 % / 71 %. C1 alone matches the P1 lever set of §23.14 (277 W) using only parts that ship today.

## 3. On top of the GPU
- No cooling layer (as §23.16): 0 W/mm² for P-Premium. **Still infeasible.**
- Insulator only (100 µm aerogel or air gap): **worse** — DRAM rises 106 K at 0.75 W/mm², because the tower loses its bottom path and the GPU sits at its limit.
- **A thin microfluidic "intercept" cooling die between GPU and tower** (TSMC/IBM/Bakir-style): tolerated GPU flux rises to **2.4 W/mm²** (S3 tower) and **3.0–4.7 W/mm²** (C2 tower), i.e. **3–6× the 0.75 W/mm² GB200 average**. At 0.75 W/mm², DRAM rises 16–23 K and the GPU 16–22 K. **So on-top becomes feasible in this model — but only with the intercept die.**
- Package if it works (Sec 23.16 optimistic fit of 12 top sites, P-Premium):

| Mix | TB/s | × 8×HBM4E | On-package W (no laser) | Laser W | Water at 10 K rise |
|---|---|---|---|---|---|
| Gen-1, 0 top + 8 around | 83 | 2.6× | 2,848 | 838 | 4.1 L/min |
| Gen-1, 4 top + 8 around | 124 | 3.9× | 3,772 | 1,258 | 5.4 L/min |
| Gen-1, 12 top + 8 around | 207 | 6.5× | 5,620 | 2,096 | 8.1 L/min |
| Gen-2, 4 top + 8 around | 470 | 14.7× | 3,583 | 4,847 | 5.1 L/min |
| Gen-2, 12 top + 8 around | 783 | 24.5× | 5,172 | 8,078 | 7.4 L/min |

Power, not heat removal, becomes the limit (rack power, laser supply).

## 4. Prior art for combinations (quick check; not a legal opinion)
| Combination | Closest art (opened) | Risk |
|---|---|---|
| Cooling layer between processor and memory stacked on it | Bakir, tier-specific microfluidic cooling of 3D ICs (https://doi.org/10.1109/tcpmt.2013.2281605; https://bakirlab.gatech.edu/archives/2785); IBM interlayer (above); Micron US11915997B2; Microsoft US12219734B2 / US20230422435A1 (https://patents.google.com/patent/US20230422435A1/en) | **High** — broadly known |
| Optical data between layers so the gap can carry coolant | IBM US9748218B1, Emma (https://exa.ai/library/legal/patent/46ccdp0fftj): data exclusively optical, metal only power/ground, coolant in the gap | **High** — directly on point |
| Coolant channels that are also the light guides | Microsoft US20250284075A1 (final rejection mailed 5 Nov 2026, still prior art) (https://www.patents-review.com/a/20250284075-fluidic-channels-configured-photonic-waveguides-cooling.html) | **High** |
| PCM pockets in a chip stack | AMD US9331053B2 (https://patents.google.com/patent/US9331053B2/en) | **High** |
| Thermal isolation logic vs memory | Micron US11152333B2 (https://exa.ai/library/legal/patent/njy51bc56gd); Bakir air gap + thermal bridge (TCPMT 2014, doi 10.1109/tcpmt.2014.2364742, abstract not opened — fetch timed out) | **High** |
| **Narrow angles that may still be claimable (dependent claims):** (a) coolant/PCM control driven by the laser-gating / top-latch activity signal (predictive, not temperature-driven — IBM notes a 1.6 ms stack time constant needs predictive control; US 2026/0276921 claim 16 uses temperature); (b) per-layer-colour prism shaft crossing an interlayer cavity through a sealed transparent pillar, with the short/long split paths kept out of the fluid; (c) tower-on-GPU with intercept die where the tower's base switch die is moved off-stack (S3) so the intercept die carries only power | Nothing found for (a)–(c) as combinations; "not found" ≠ "does not exist" | **Medium**; value is as fallbacks tied to the elements, not stand-alone |

## 5. Limits (honest)
- 1-D model: uniform flux, no hotspots (GPU hotspots reach 14–20 W/mm² per TSMC), no coolant heating along a channel except the lumped penalty, no pressure drop, pump, leak or clog model.
- Intercept die and interlayer cavities need sealed fluid ports, TSVs through pin fins (demonstrated by Bakir) and a light path across the gap; water absorption at the laser wavelength is not checked here (unverified; counsel/engineer to check, dielectric coolant may be needed).
- Side-foil gain depends on an edge contact resistance that is assumed, not measured.
- PCM numbers are order-of-magnitude.

## 6. Source status
- **Opened in full or abstract this turn:** Microsoft feature (it also describes "cylindrical pins between the stacked chips" for 3D, another prior-art point for interlayer cooling), TSMC VLSI 2021 and ECTC 2024 abstracts, IBM ITherm 2010 and Zurich pages, Science BAs (Kang 2018), Penn/Michigan PCM paper, Bakir lab page (Thadesar & Bakir, IMAPS DPC 2013, doi 10.4071/2013DPC-wp36: title and citation only), US20230422435A1, US9331053B2, US9748218B1, US11152333B2, US20250284075A1.
- **Seen only through search-result excerpts (open before filing):** Panasonic PGS and NASBIS sheets, Element Six TM200, [REDACTED media A], PS5 liquid-metal TIM, SK hynix MR-MUF, helium HDD paper, nanotwinned Cu paper, Bakir TCPMT 2013/2014 (DOI pages returned 403 or timed out).
