# 06 — Manufacturing guide, spec sheet, risks, opinions (PRIVATE)
*Draft. Companies are named because public sources show they offer the capability. None has been contacted and nothing has been sent. Timelines are ESTIMATES unless a source is cited. Opinions are review/project-tooling's.*

## 1. Process flow (per tower; FIG. 1 numerals)
1. **Memory dies (104).** Standard DRAM wafers with *no data TSVs*, only power/ground TSVs (114), thinned to about 35 µm. Each die gets a photodetector/colour-drop area (120). → DRAM fab.
2. **Optical layer.** SiN waveguide/prism layers (204) on Si or glass. If EO is used, TFLN goes on the thick base/interposer die only (F mechanical), bonded at room temperature (surface-activated bonding). → silicon-photonics foundry; TFLN foundry.
3. **Base die (102).** Logic plus emitter/coupler array (106). The off-stack switch die (implementation option) is made separately. → logic foundry (N5–N3 class is sufficient, ESTIMATE).
4. **Top latch die (108).** Photodetector plus latch, ≤5 fF node or TIA (D). → logic + Ge-PD photonics process.
5. **Cooling layer(s) (110/116/404).** Si microchannel/pin-fin die with 10 µm power TSVs through fins; sealed glass/Si optical pillars (408); AR coatings. → MEMS/TSV fab.
6. **Known-good-die test** of every die, including an optical test at the photodetector, before stacking (H yield).
7. **Stacking.** Die-to-wafer Cu–Cu hybrid bonding at J ≤ 1e5 A/cm² power density (G). 8–16 high, 775 µm JEDEC height class.
8. **Package.** Towers placed beside or on the GPU via CoWoS-class 2.5D/3D; laser modules (ELSFP-class) are pluggable at the package edge, with fibre to couplers.
9. **Final test.** Link margin, spare-channel remap, burn-in, thermal cycling (JESD22-A104).

## 2. Who can make each part (public sources)
| Part | Candidates | Source / evidence |
|---|---|---|
| Hybrid-bond tools (D2W) | Applied Materials Kinex (with Besi) | https://www.appliedmaterials.com/us/en/product-library/kinex-integrated-die-to-wafer-hybrid-bonding-system.html ; partnership expanded 1 Oct 2026, including photonics |
| Hybrid-bonded stacking in volume | TSMC (SoIC; AMD 3D V-Cache) | Applied Kinex page / public AMD V-Cache coverage |
| DRAM die / HBM-class stacking | SK hynix (ordered a Kinex line, Mar 2026), Samsung, Micron | thelec.net/news/articleView.html?idxno=6246 ; bits-chips.com (SK hynix moves HBM hybrid bonding to HBM5; JEDEC 775 µm; 12-high in mass production, 16-high in qualification) |
| TFLN | HyperLight + UMC/Wavetek (6-inch in HVM, 8-inch pilot 2026); Jabil (modules) | https://www.umc.com/en/News/press_release/Content/corporate/20260312 |
| CW lasers 1311 nm | Lumentum UHP (350 mW at 50 °C, >20 % PCE; ELSFP 24 dBm/λ; 8-λ ELSFP ~12 W, 1H 2027); Coherent (UHP CW, CPO revenue Q4 2026) | https://www.lumentum.com/en/products/data-center/cw-lasers/uhp-lasers-cpo ; Lumentum ECOC 2026 release; supercomputing.news |
| Si/SiN photonics MPW, Ge PD | AIM Photonics, imec, Tower Semiconductor, GlobalFoundries Fotonix | General industry knowledge — **not re-verified this session; check before contacting** |
| Microfluidic cooling die | Research: Georgia Tech (Bakir), IBM; TSMC 14.6 W/mm² demo | Cited in CHECK file / §23.17 |
| Coolants (non-PFAS) | Water-glycol, synthetic esters, mineral oil | 3M PFAS exit end-2025 (3M PFAS stewardship page) |

## 3. Equipment / fab requirements (summary)
- Hybrid bonding: overlay ≲ 100–200 nm, class-1 cleanroom for the bond surfaces, CMP for Cu/dielectric planarity (ESTIMATE ranges, typical for D2W hybrid bonding).
- TSV: 5–10 µm Cu TSVs, keep-out zones per the Cu stress (≈165 MPa after anneal).
- Photonics: SiN/Si waveguides, Ge PD, AR coatings at 1311 nm; TFLN bonding below 150 °C.
- Test: wafer-level optical probe (photodetector) plus KGD electrical; thermal test vehicles.
- Package: CoWoS-class interposer, liquid cold plates, fibre attach for ELSFP.

## 4. Spec sheet per lineup model (from prism_lineup.json; computed estimates, not measured)
| Model | Bits/tower | Gb/s/lane | TB/s/tower | Cooling | Top+Around | Pkg TB/s | × 8×HBM4E | Thermal margin beside / on-top % | Tower W | Edge pitch µm | Worst-lane launch dBm (limit 17) | Pkg kW no laser / +laser / gated 50% | Max coolant °C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gen-1 Value Commercial | 3,584 | 16 | 7.2 | C1 | 0+8 | 57 | 1.8 | 42.4 / – | 160 | 392.9 | 10.3 | 2.3 / 3.0 / 2.7 | 54.5 |
| Gen-1 Value Military | 4,096 | 17 | 8.7 | C1 | 0+8 | 70 | 2.2 | 30.2 / – | 194 | 285.7 | 6.9 | 2.6 / 3.3 / 3.1 | 48.0 |
| Gen-1 Value Private | 4,608 | 18 | 10.4 | C1 | 0+8 | 83 | 2.6 | 16.9 / – | 231 | 305.6 | 10.2 | 2.9 / 3.7 / 3.4 | 41.0 |
| Gen-1 Middle Commercial | 6,144 | 16 | 12.3 | C2 | 0+12 | 148 | 4.6 | 35.6 / – | 274 | 229.2 | 10.4 | 4.4 / 6.0 / 5.4 | 50.9 |
| Gen-1 Middle Military | 6,656 | 17 | 14.1 | C2 | 0+12 | 170 | 5.3 | 25.9 / – | 316 | 176.0 | 7.0 | 4.9 / 6.7 / 6.1 | 45.8 |
| Gen-1 Middle Private | 7,168 | 18 | 16.1 | C2 | 0+12 | 194 | 6.0 | 15.7 / – | 359 | 196.4 | 10.5 | 5.4 / 7.3 / 6.6 | 40.4 |
| Gen-1 Best Commercial | 9,728 | 16 | 19.5 | C3 | 4+12 | 311 | 9.7 | 34.0 / 54.7 | 435 | 144.7 | 10.4 | 8.1 / 10.2 / 9.5 | 50.0 |
| Gen-1 Best Military | 10,240 | 17 | 21.8 | C3 | 8+12 | 435 | 13.6 | 26.2 / 49.4 | 486 | 114.6 | 7.0 | 10.9 / 13.8 / 12.7 | 45.9 |
| Gen-1 Best Private | 10,752 | 18 | 24.2 | C3 | 12+12 | 581 | 18.1 | 18.1 / 43.8 | 539 | 131.0 | 10.5 | 14.2 / 17.7 / 16.5 | 41.6 |
| Gen-2 Value Commercial | 16,384 | 16 | 32.8 | C1 | 0+8 | 262 | 8.2 | 39.8 / – | 168 | 85.9 | 10.6 | 2.6 / 5.7 / 4.6 | 53.1 |
| Gen-2 Value Military | 16,896 | 17 | 35.9 | C1 | 0+8 | 287 | 9.0 | 34.5 / – | 183 | 69.4 | 6.9 | 2.8 / 5.9 / 4.8 | 50.3 |
| Gen-2 Value Private | 17,408 | 18 | 39.2 | C1 | 0+8 | 313 | 9.8 | 29.0 / – | 198 | 80.9 | 10.5 | 2.9 / 6.1 / 5.0 | 47.4 |
| Gen-2 Middle Commercial | 16,384 | 16 | 32.8 | C1 | 0+12 | 393 | 12.3 | 39.9 / – | 168 | 85.9 | 10.5 | 3.4 / 7.9 / 6.3 | 53.2 |
| Gen-2 Middle Military | 16,896 | 17 | 35.9 | C1 | 0+12 | 431 | 13.5 | 34.5 / – | 183 | 69.4 | 6.9 | 3.6 / 8.2 / 6.6 | 50.3 |
| Gen-2 Middle Private | 17,408 | 18 | 39.2 | C2 | 0+12 | 470 | 14.7 | 53.7 / – | 199 | 80.9 | 10.7 | 3.8 / 8.6 / 6.9 | 60.5 |
| Gen-2 Best Commercial | 16,384 | 16 | 32.8 | C2 | 4+12 | 524 | 16.4 | 60.8 / 75.4 | 168 | 85.9 | 10.5 | 4.1 / 7.7 / 6.4 | 64.3 |
| Gen-2 Best Military | 16,896 | 17 | 35.9 | C2 | 8+12 | 718 | 22.4 | 57.2 / 73.1 | 183 | 69.4 | 7.0 | 5.2 / 10.0 / 8.2 | 62.4 |
| Gen-2 Best Private | 17,408 | 18 | 39.2 | C3 | 12+12 | 940 | 29.4 | 69.9 / 79.4 | 199 | 80.9 | 10.6 | 6.3 / 12.2 / 10.1 | 69.0 |

Laser modules (ELSFP-class at about 2 W optical each, ESTIMATE): Gen-1 needs about 6–19 per tower; **Gen-2 needs about 28–31 per tower**, i.e. about 730 for a 24-tower Gen-2 Best Private package. That count is a supply and cost problem (see risks).

## 5. Risks (ranked)
| # | Risk | Severity | Mitigation |
|---|---|---|---|
| 1 | **Laser count / supply for Gen-2** (~30 modules per tower) | High | Gating (−24–51 % power), higher-power combs, on-die III-V sources, a second source (Coherent) |
| 2 | **Receiverless latch capacitance** must be ≤5 fF at −10 dBm | High | TIA option claimed; raise RX power with the 6+ dB headroom |
| 3 | **Hybrid bonding 16-high schedule.** SK hynix moved HBM hybrid bonding to HBM5 | High (timing) | Start at 8–12 high (Gen-1); TSMC SoIC route |
| 4 | **On-top towers over hotspots** (14–20 W/mm²) | High | Graded cooling die ≤3 mm²K/W over hotspots, or place towers over low-flux areas |
| 5 | **TFLN CTE** (≈600 MPa at a 250 °C bond; 200 µm warp on a thin die) | Medium | TFLN only on a thick die; room-temperature bonding; SiN passive prism default |
| 6 | **Light crossing coolant** (Fresnel 1 dB/face; water 0.7 dB at 1550 nm) | Medium | Sealed pillar; O-band; AR coatings |
| 7 | Power delivery 180–490 A per tower | Medium | 5–14 % footprint TSVs; J ≤ 1e5 A/cm²; backside power |
| 8 | Cu–Cu thermal-cycling data missing | Medium | Coupon tests |
| 9 | SOA gate transients | Medium | Gate ≥1 window early; EO gate alternative |
| 10 | "PRISM" name clash | Low (legal) | Trademark search; codename only |

## 6. Timelines (ESTIMATES unless sourced)
- Provisional filing: days to weeks after the OK.
- Bench proof of concept (prism split + FPGA latch): 2–4 months.
- Photonics MPW test chips: 6–12 months (typical MPW cycle; ESTIMATE).
- 4–8 high thermal/optical test vehicle with a partner: 12–24 months.
- Gen-1 product with a licensee: 3–5 years. Gen-2: 5–8 years, gated by 16-high hybrid bonding (HBM5-era per bits-chips) and laser supply (8-λ ELSFP 1H 2027 per Lumentum).

## 7. Opinions and recommendations (review/project-tooling)
1. **File the provisional first, fast.** It is cheap ($65 micro-entity, if eligible) and locks the 12–13 Nov 2026 conception into a priority date. Then show partners only under NDA, and only after filing.
2. **Lead with Gen-1 Middle (C2, 0+12).** It is the best balance of "buildable soon" and "6× HBM4E-class bandwidth". Gen-1 Best/Gen-2 are the vision for licensees' roadmaps.
3. **Most total money: non-exclusive, field-of-use licences, not a sale.** Separate fields (HBM/DRAM makers; GPU/accelerator makers; photonics/CPO vendors; packaging/OSAT; defense via the separate application). Each field pays an upfront fee plus a running royalty per stack. Many licensees beat one buyer, and one exclusive buyer can shelve the invention. Consider **one exclusive proof-of-concept partner limited in time and field** (e.g. 18–24 months, one field) that funds prototypes in exchange for a royalty discount. A sale only makes sense if an offer exceeds the discounted value of several licences (counsel / licensing broker to value).
4. **Keep continuations alive** to target competitors' actual designs when they ship. Most of the value of an early patent comes from continuations.
5. **Build evidence:** each measured result (prism skew, latch capacitance, thermal vehicle) raises licensing value and gives CIP matter.
6. **Avoid overclaiming:** the independent claims rest on the 0/1 unequal-path + frequent-short + latch combination; cooling and gating are layered fallbacks, not the core.
