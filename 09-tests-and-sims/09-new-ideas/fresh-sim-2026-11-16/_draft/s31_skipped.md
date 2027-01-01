## 31. Every previously skipped option, now included as a variant or embodiment (project, 12:51 AM: "I choose them all")

**In plain words:** every option we ever skipped, marked "not tested" or left "partial" is now listed as one of your versions. Each row says where it fits (place / climate), where it can be made (US-only / allies / global), what it does to cost and build speed, who would buy it, and the geopolitics.
- Options that lose are kept anyway as **embodiments with an honest note**, so they can sit in the patent and catch a competitor's workaround.
- Numbers come from the fixed-seed models where a model exists. Otherwise the row says "not modelled".

**Sources swept:**
- `OPTIONS-COVERAGE-CHECKLIST.md`: all NT and "NT → missed" rows, plus §12 "still not covered"
- `MISSED-ITEMS-AUDIT.md`: all PARTIAL / NOT DONE design items
- `prism-concept/base-v6/BASE-v6.md`: the non-preferred choices
- `CONCEPT-PRISM-OPTICAL-STACK.md` FIG. 4 and §10–§19 alternates
- this report's §17 / §25

**Key to the table:**
- **Place:** S space, D desert, Tr tropical, Te temperate, Ar arctic, UW underwater, UG underground, All
- **Make:** US = US-only possible; Al = needs allies; Gl = global commodity

### 31.1 Optical core alternates
| # | Option | Source | Result (fixed seeds) | Place | Make | Cost / build speed | Buyer angle | Geopolitics | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **LED / incoherent base source** (D03 / D28) | MISSED D03 / D28; §17.2 | Gen-1 today 82.9 TB/s (−18 %) at 8 colours / 5 %; Gen-2 near 960 (−85 %) | All; best for small edge / consumer parts | US (microLED makers), Al, Gl | Cheaper emitters; same packaging speed | Low-cost edge, consumer, "no laser" safety | Low (GaN LEDs need Ga: import risk) | Embodiment; **also blocks the competitor microLED workaround** (checklist) |
| 2 | **Prism in the layer** (D10) | §17.3 | Gen-2 ceiling 13,860.9 (−3.4 %) | All | US / Al | Simplest stack (no shaft) | Mid-range | — | Embodiment |
| 3 | **Prism in the shaft only** | §17.3 | +1.0 to +3.8 % **only if** columns fit (they don't per concept §17.8) | All | US / Al | — | — | — | Embodiment, unproven fit |
| 4 | **Prism at the edge only** | §17.3 | −1.4 % | Hot sites (edges sit next to coolant) | US / Al | Easier inspection | Rugged | — | Embodiment |
| 5 | **Hybrid shaft→edge** (preferred) | concept §17 | 14,352.4 reference (RNG-fixed) | All | — | — | — | — | Preferred |
| 6 | **Many parallel channels vs one fast serialized beam** (FIG. 4 throughput options) | concept §9 / FIG. 4 | Model uses parallel lanes at 18–32 Gb/s; fully serialized single beam not modelled (limited by latch speed, F3: 25 Gb/s +1.1 %) | All | US / Al | Serial: fewer optics, harder timing | Serial for small parts | — | Both kept |
| 7 | **0/1 gap closed by the flip** vs **by bounces on the short path** (FIG. 4 gap options) | concept §10 | Skew 19.4 ps = 0.349 UI (both) | All | — | Flip: logic; bounce: optics | — | — | Both kept (claims A2, A3) |
| 8 | **Latch cell structures:** optical latch / photonic SRAM / photoswitchable material / phase-change cell | IDEA log engineering notes | Not modelled (the model uses an electronic hold-until-changed latch at the detector) | Phase-change: S / Ar (holds without power); photoswitchable: lab only | PCM (GST) US / Al; photonic SRAM US | PCM slow writes (A) | Non-volatile option for space | — | Embodiments named in the spec; claim the "hold until changed" use, not a cell circuit (IDEA log advice) |
| 9 | **More latches per path** (project, 12:51 AM) | new | Not modelled directly. Two latches per lane (both ends) cost −21 % at Gen-2 Best T4 (14,754.3 → 11,643.1), because each latch adds ~0.005 pJ/b to the endpoint layer at its 1.0 W/mm² limit. **More latches at the endpoint would cost at least as much**; extra latches *inside the tower* (re-timing for tall Gen-3 stacks) avoid the endpoint limit (A) | S / military (redundancy); Gen-3 tall towers | US | Small area | Rugged / space: stuck-lane read-back, spares | — | Embodiment: "one or more latches per path; at the receiver, the transmitter and / or inside the tower" |
| 10 | **Two-way / bidirectional latch** (both ends of each lane; read-back) | base-v6 choice 3b; project 12:51 AM | 11,643.1 (−21 %) at Gen-2 Best T4; up to −23 % on other cells | M line, S | US | Same build | Military / space: stuck-lane detection + spare remap (BASE-v6 rugged line) | — | Embodiment; preferred for the rugged line |
| 10b | **Bidirectional lanes** (one lane carries both directions, time-shared) | new reading of "two way" | **Not modelled**: the model treats lanes as one-way | All | US | Fewer lanes for mixed read / write (A) | — | — | Embodiment; needs a model pass |
| 11 | **TwinPath in lanes only / tiles only / none** | base-v6 choice 2 | lane 11,643.1 (−21 %); tile 7,594.0 (−49 %); none 7,817 (−47 %) | All | — | — | Retrofit / licensing tiers | — | Embodiments (F2) |
| 12 | **Latch at the receiving end only** (no hub) | base-v6 | 14,754.3 (equal to the hub) | All | US | Simpler | Cheapest tier | — | Kept (cheapest tier) |

### 31.2 Base, board, package and builds
| # | Option | Source | Result | Place | Make | Cost / speed | Buyer | Geopolitics | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| 13 | **16-site max build** (D46) | §17.1 | 14,311.6 derated, 96.88 kW, 13.9× | Sites with spare power | as tier | More towers | "Most per package" | — | Listed separately |
| 14 | **12-site rack-best build** (D46) | §17.1 | 14,827.7 derated, 83.54 kW, **16.8×** | All | as tier | — | "Most per rack / kW" | — | Listed separately; preferred |
| 15 | **c / m / p × best / mid / cheapest** (D35) | §18 | Spread table §18.1 (36 rows) | All | §18.4 | 18 / 21 / 30 months | Per buyer | §18.4 | Done |
| 16 | **Copper to absorb, store and relay heat between towers** (D25) | MISSED D25 | Spreader sims (§23.17 concept). Tower-to-tower relay not modelled as a network | Hot sites, bursty loads | US (Cu) | Cheap | — | Cu: low risk | Embodiment; G7 claim gap |
| 17 | **Big silicon base (B1)** | project 6:18 PM (claim breadth) | 9,727.4 (−34 %); yield 13 % (A) | — | Al (TSMC) | Costly | — | Taiwan | Claim breadth only |
| 18 | **Bridge base B0opt** | base-v6 | 9,162.1 at 12 sites; 11.5× | All | US (Intel EMIB) | Cheapest, 2028-05 | Cost-cap | US-capable | Cost-cap tier |
| 19 | **Glass-ceramic / photo-structurable glass core** | checklist NT | Between glass and LTCC (reasoned) | S / M | US (Corning, A) | — | — | — | Claim wording "glass, glass-ceramic or ceramic core" |
| 20 | **Panel-level vs wafer-level** | checklist NT | Inside the glass cost multiplier | — | US (Absolics GA) / Al | Panel: cheaper at volume | — | — | Process embodiment (§26) |
| 21 | **Metal-core (IMS) substrate** | checklist NT | Can't carry µm wiring or optics | Laser / board only | Gl | Cheap | — | — | Board / laser embodiment only |
| 22 | **Glass-core boards / Megtron laminates** | checklist NT | ≤1 % (inside the I²R term) | All | Al (Japan) / US glass | — | — | Japan laminates | Embodiment |
| 23 | **Ceramic inserts in the board under the GPU** | checklist "NT → missed" | Not modelled | Rugged / hot | US (CoorsTek) / Al | — | Rugged | — | Embodiment |
| 24 | **Wafer-scale integration** (towers on a wafer-scale engine) | checklist NT | New product class; not modelled | Data centre | Al (TSMC) | — | Wafer-scale buyers (licensing) | Taiwan | Embodiment / licensing field |
| 25 | **3-D logic-on-logic / backside power** | checklist NT | Changes GPU watts only; not the method | All | Al | — | — | — | Compatible-with embodiment |
| 26 | **Sintered silver; Cu-Mo / Cu-W composites** | checklist NT | Same class as tested AuSn / AlSiC | Rugged | US / Al | — | — | Mo / W: China share (A) | Range language |
| 27 | **GaN vs SiC power stages** | checklist NT | GaN needs imported Ga; SiC US-made | All | SiC US | — | US-only line | Ga export controls | SiC for US-only; GaN for allies / global |
| 28 | **Polymer waveguides** | checklist "NT → missed" | Not modelled (~0.05–0.1 dB/cm, A) | Ceramic-base builds | US / Al | Cheap | — | — | Embodiment (light on an opaque base) |
| 29 | **TEC temperature hold for lasers / latches** (latch-signal pre-cool) | checklist "NT → missed" | Not modelled | D / S / hot loops (§28) | US (AlN TEC base) | Adds power | Rugged | — | Embodiment, tied to the latch signal |

### 31.3 Cooling alternates (checklist NT)
| # | Option | Result | Place | Make | Notes | Verdict |
|---|---|---|---|---|---|---|
| 30 | Single-phase immersion (dielectric) | Lower h than cold plates above 1 W/mm² (reasoned) | Te / Ar, edge sites | US / Gl | Easy retrofit for low-power tiers | Embodiment (T1 / T2 tiers) |
| 31 | Two-phase immersion (HFO / fluoroketone) | Not modelled | — | Al | PFAS phase-out; fluid supply risk; **conflicts with claim C6 (non-fluorinated)** | Embodiment with a PFAS note |
| 32 | Liquid-metal loops | Not modelled | S (no gravity sensitivity, A) | US (Ga alloys need Ga: import) | Niche; Ga risk | Embodiment |
| 33 | Rear-door heat exchanger | Room level, not the method | Te retrofit | Gl | Sells into existing halls | Compatible-with embodiment |

### 31.4 Still-not-covered technologies (checklist §12)
Quantum-dot lasers on Si, plasmonic modulators, cryogenic optics, optical computing in the tower, photonic wire bonds and 2-D-material spreaders (hBN):
- **None was modelled.** None looked likely to gain ≥1 % by 2030.
- **Each goes into claim-range language.**
- QD lasers also appear in §28.1 as heat-tolerant lasers.
- Cryogenic optics fit space or quantum buyers only.

### 31.5 Process items from MISSED-ITEMS-AUDIT that are not design options
These are tracked, not variants:
- D31: concept PDF rebuild waits for the OK
- D42: final recheck
- D51: all-US option (now §18.4)
- TFLN claim wording (G-list)
- PEAK-CEILING wording

**Marketing and buyer map:**

| Buyer | Lines |
|---|---|
| Hyperscale | Best-in-slot 12-site, global / allies |
| Government / defence | US-only secret line, rugged M with two-way latches |
| Space | Hot loop + latch radiator + non-volatile PCM latch option |
| Edge / consumer | LED-source, single-phase immersion, cut-downs |
| Licensing | TwinPath / latch IP into wafer-scale, CPO and HBM makers |

**Geopolitics, in short:**
- Ga, Ge and rare earths push toward SiC and the abundant variants.
- Taiwan concentration pushes toward Intel EMIB and Amkor AZ (§26).
- PFAS rules push away from two-phase fluorinated fluids.
