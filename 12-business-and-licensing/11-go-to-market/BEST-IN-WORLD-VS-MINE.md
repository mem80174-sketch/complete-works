# Best-in-world public figures vs the internal marks

**As of:**, America/Los_Angeles.

**Inventor and owner:** 100% the project. review is not a co-inventor.

**What this is:** a side-by-side *category alignment* reference. For each performance family used in the step-4 headlines, it lists current public best-in-class figures in their own standard units, next to the official internal marks from the public leftover / pass-bar set. A labeled what-if TB/s floor estimator sits at the end. Nothing in this file has been filed, paid, posted, or sent. **Not legal, tax, or investment advice. Not a product claim.**

**What this is not:** a ranking, a winner, a measured close, a headline move, a dollar valuation, or a filing. Trade-secret recipes, nuclear details, sealed-card contents, and claim text are not in this file. The marks here are only the public headline numbers already on the official leftover record.

Folder: `12-business-and-licensing/11-go-to-market` (mode 700; this file mode 600).

Official leftover source used for the marks: the on-record public-literature standing wrap of – (`STEP4---PUBLIC-LIT-AND-PORTFOLIO-STANDING.md` and `STEP4--PUBLIC-LIT-COMPARISON.json`), which states the same official numbers used below. Headlines are unchanged by this file.

---

## THE CAVEAT — read this first, and again under every table

the official marks live on an **internal normalized leftover / pass-bar scale**. They are *the units*.

Public literature lives in **real units**: TB/s, pJ/bit, GB/s/mm, ns, cm²-°C/W, PFLOPS.

**There is no defensible on-record mapping** that converts 1.167, 1.198, 1.258, 1.875, 4.888, 5.000, 18.476, or 21.238 into a pJ/bit, a TB/s, a GB/s/mm, a nanosecond, or a watt-per-degree figure. This file therefore **never** says "the design would be ~X today's-best" in public units, and it **does not name a winner**.

The two columns can be lined up by *category* (path, energy, memory/store, throughput, thermal). They **cannot** be compared as numbers until a real bench measurement exists in standard units.

The TB/s estimator in Section 7 is a **what-if floor under an explicit assumed baseline**. It is **not** a measurement, **not** a mapping established as fact, and **not** a ranking.

---

## 1) The official internal marks (public headlines only)

These are the official leftover / pass-bar headlines on the record. They are **not** TB/s, **not** pJ/bit, and **not** world rankings. Internal ratios below are *the result versus the pass bar only*.

| Category family | Official internal mark | the pass bar (same scale) | Internal ratio (same scale only) | Status on the record |
|---|---|---|---|---|
| Path cap (tightest leftover; also CARD1 worst) | **1.167** | **1.198** | 1.167 / 1.198 ≈ **0.974** | Open. Binding on the overall tough-case result. |
| Store-feed / store-door feed | **1.198** (generous **1.258**) | This *is* the leftover | n/a | Open. Second-tightest. Not a ratio to 2.8. |
| Energy / inner door | **1.875** | **2.8** | 1.875 / 2.8 ≈ **0.670** | Open. This is the door's own gap. It is **not** the binding overall cap. **2.8 is the energy-door pass bar, not a public store-feed maximum.** |
| Overall / CARD1 mid | **4.888** | **5.000** | 4.888 / 5.000 ≈ **0.978** | Open. Just under the mid bar. |
| Overall / CARD1 best | **18.476** | **21.238** | 18.476 / 21.238 ≈ **0.870** | Open. Further under the best bar. |

**On the remembered "22 and 16 and 5":** the official registry bars are **21.238** (best) and **5.000** (mid). The official best-case *result* is **18.476**. There is **no** official leftover or pass-bar of 22, and **no** official leftover or pass-bar of 16, on this public headline set. The 21.238 internal bar is also **not** NVIDIA's published 22 TB/s Rubin HBM4 figure; those are different units on different scales. Do not conflate them.

**Memory hold / store behavior:** there is no separate official public-headline *numerical* leftover for "hold" on this set, beyond the store-feed leftovers **1.198 / 1.258**. This file does not invent one.

**Thermal conductance:** there is no official public-headline leftover in W/°C, cm²-°C/W, or W/m·K on this set. This file does not invent one.

---

## 2) Path / interconnect capacity

Public figures are in their native units. The marks for this family are path cap **1.167** and store-feed **1.198 / 1.258**, in internal units.

**These two columns cannot be directly compared without bench data.**

| Public item | Public best-in-class figure (native units) | Kind | Source and date | The internal mark (the units) | Compare? |
|---|---|---|---|---|---|
| UCIe Advanced Package link, 3 nm, CoWoS | **0.29 pJ/bit**; 5.27 Tb/s/mm shoreline (arithmetic 658.75 GB/s/mm) at 16 Gb/s/pin; 3.5 ns FDI-to-FDI | **Measured** silicon | IEEE JSSC, published Feb 11, 2026, doi:10.1109/jssc.2026.3651425 | Path leftover **1.167**; store-feed **1.198 / 1.258** | **No.** No defensible mapping. |
| UCIe Standard Package link, 3 nm, organic | **0.52 pJ/bit**; 0.448 Tb/s/mm (arithmetic 56 GB/s/mm) at 16 Gb/s/pin; 4.0 ns FDI-to-FDI; measured at 5, 15, and 25 mm | **Measured** silicon | Same JSSC, Feb 11, 2026 | Same marks | **No.** |
| UCIe-compliant 3 nm interface | **0.6 pJ/bit**; 10.5 Tb/s/mm at 32 Gb/s (arithmetic 1312.5 GB/s/mm) | **Measured** silicon | Lin et al., TSMC/AMD, 2025, TSMC research page | Same marks | **No.** |
| UCIe-S / UCIe-A / UCIe-3D consortium KPIs | UCIe-S: 28–224 GB/s/mm, 0.5 pJ/bit, <25 mm; UCIe-A: 165–1317 GB/s/mm, 0.25 pJ/bit, <2 mm; UCIe-3D: 4,000–300,000 GB/s/mm² and 0.01–0.05 pJ/bit targets | **Targets**, not measured chips | Wu, UCIe Consortium, *A Deep Dive Into UCIe-3D*, Dec 4, 2024 | Same marks | **No.** Targets are not measured chips. |
| NVIDIA NVLink-C2C | **900 GB/s**; **1.3 pJ/bit** in the WMED 2023 production-class write-up (5 nm, off-package channel described as ~120 mm); earlier 28 nm on-package prototype ~0.5 pJ/bit over 4.5 mm | **Measured** / published production-class | Wei et al., ISSCC 2023; Wilson et al., WMED 2023 | Same marks | **No.** |
| NVIDIA NVLink 5 (Blackwell / Blackwell Ultra) | **1.8 TB/s** bidirectional per GPU (18 links × 100 GB/s) | Vendor specification | NVIDIA, *Inside NVIDIA Blackwell Ultra*, Aug 22, 2025 (updated Sep 24, 2025) | Same marks | **No.** |
| NVIDIA NVLink 6 (Rubin GPU) | **3.6 TB/s** per GPU (sixth-generation NVLink); HGX Rubin NVL8 NVLink Switch bandwidth **24 TB/s** | Vendor specification | NVIDIA HGX Platform page, retrieved Nov 22, 2026 | Same marks | **No.** |
| AMD Instinct MI455X scale-up | **3.6 TB/s** bidirectional UALoE per GPU (36 links); Infinity Fabric **256 GB/s** bidirectional on-package | Vendor specification | AMD CDNA architecture page (CDNA 5 / MI400 series), retrieved Nov 22, 2026 | Same marks | **No.** |
| NVIDIA Spectrum-X Ethernet Photonics (CPO switch) | Aggregate **409.6 Tb/s** (SN6800: 512 × 800 Gb/s, or 2,048 × 200 Gb/s); SN6810: 102.4 Tb/s (128 × 800 Gb/s). Official power claim: **5×** better efficiency vs pluggables, stated as **5 W per port (CPO) vs 25 W per port (pluggable)**. The Jan 6, 2026 technical blog frames the reduction as per a **1.6 Tb/s** port. Arithmetic only, *if* 5 W and 1.6 Tb/s are used together: 5 / 1.6e12 ≈ **3.13 pJ/bit**. That pJ/bit is **not** an official NVIDIA figure. | Vendor specification / official FAQ; pJ/bit is labeled arithmetic | NVIDIA silicon-photonics product page, retrieved Nov 22, 2026; NVIDIA Technical Blog, Jan 6, 2026, and Aug 18, 2025 | Same marks | **No.** |
| Broadcom Tomahawk 6 – Davisson (CPO switch) | **102.4 Tb/s** optically enabled switching; 16 × 6.4 Tb/s optical engines; 200 Gbps per link. Official energy claim is **relative only**: 70% lower optical-interconnect power than traditional pluggables (more than 3.5× lower). **No official absolute pJ/bit or switch-watt figure** in the product announcement. | Vendor announcement (sampling / early access as of the Oct 8, 2025 release) | Broadcom product release, Oct 8, 2025 | Same marks | **No.** |
| Ayar Labs TeraPHY optical I/O | SC24 demo (2024): **4 Tbps** bidirectional, **<5 pJ/bit** (stated with 10 W), latency lower than 10 ns. Later product / Hot Chips 2025: **8 Tbps** bidirectional (8.192 Tbps at Hot Chips); 10 ns per chiplet excluding fiber; reach mm to km. The **<5 pJ/bit** figure is **not** assigned here to the 8 Tbps product. | 2024 demo measured-as-presented; 2025 vendor / conference disclosure | Ayar Labs SC24 page, Nov 2024; Ayar Labs TeraPHY page and Mar 31, 2025 news; Stojanovic, Hot Chips 2025 | Same marks | **No.** |

**Honest read of the public field:** measured short-reach electrical die-to-die already sits in the **0.29–0.6 pJ/bit** class at high shoreline density. Shipping / specified GPU scale-up links are **1.8 TB/s** (NVLink 5) to **3.6 TB/s** (NVLink 6 and AMD UALoE). Co-packaged *switch* bandwidth is in the **102.4–409.6 Tb/s** aggregate class, at a higher energy class than short electrical D2D; NVIDIA's official CPO power comparison is 5 W vs 25 W per port (5×). Optical chiplet I/O is in the **8 Tbps** product class with longer reach.

**Mapping to leftover 1.167 or 1.198 / 1.258: none that is defensible.** This section does not claim the path or store-feed is better, equal, or just under these public figures. Leftovers stay open. needs_measurement.

---

## 3) Energy-per-operation / energy door

Public figures are pJ/bit or pJ/access, or relative % vs a prior generation. The official mark for this family is energy / inner door **1.875 vs pass bar 2.8**, in internal units.

**These two columns cannot be directly compared without bench data.** **2.8 is the energy-door pass bar. It is not a public HBM or pJ/bit maximum.**

| Public item | Public best-in-class figure (native units) | Kind | Source and date | The internal mark (the units) | Compare? |
|---|---|---|---|---|---|
| Measured short-reach electrical D2D energy | **0.29 pJ/bit** (UCIe Advanced Package, 3 nm, CoWoS); **0.52 pJ/bit** (UCIe Standard Package); **0.6 pJ/bit** (UCIe-compliant 3 nm at 32 Gb/s) | **Measured** | IEEE JSSC, Feb 11, 2026; Lin et al., TSMC/AMD, 2025 | Energy door **1.875 vs 2.8** | **No.** No defensible mapping. |
| Off-package coherent link energy | **1.3 pJ/bit** (NVLink-C2C, WMED 2023 production-class write-up) | **Measured** / published production-class | Wilson et al., WMED 2023; Wei et al., ISSCC 2023 | Same mark | **No.** |
| Optical I/O demo energy | **<5 pJ/bit** at 4 Tbps bidirectional (Ayar Labs SC24 demo, stated with 10 W). Not treated here as the 8 Tbps product energy. | Demo, as presented | Ayar Labs, Nov 2024 | Same mark | **No.** |
| NVIDIA CPO vs pluggable (switch port) | Official: **5 W vs 25 W per port** (5×). Arithmetic pJ/bit of ~3.13, *if* 5 W is taken with a 1.6 Tb/s port, is **not** an official NVIDIA pJ/bit. Broadcom CPO: **70% lower** optical-interconnect power vs pluggables; no official absolute pJ/bit. | Vendor official relative / watt-per-port claims | NVIDIA silicon-photonics FAQ, retrieved Nov 22, 2026; Broadcom, Oct 8, 2025 | Same mark | **No.** |
| HBM3 / HBM3E stack energy (vendor slide, stated 8-high) | Samsung / JEDEC forum slide: **2.6 pJ/bit** (HBM3) and **3.9 pJ/bit** (HBM3E) at **@8H**. These are **May 15, 2024 vendor-slide figures** at a stated configuration, not a 2026 measured HBM4 product number. This file does **not** adopt a later HBM4 absolute pJ/bit from that same 2024 roadmap slide, because 2026 official HBM4 product announcements do not publish a new absolute stack pJ/bit. | Vendor slide, stated config | Sangmin Lee, Samsung, JEDEC Server/Cloud/Edge Forum, May 15, 2024 | Same mark | **No.** Different boundary and date than 2026 product claims. |
| HBM3 interface / host PHY only | **0.29 pJ/bit** (HBM3 interface, ISSCC 2023); **0.5 pJ/bit** (HBM3 host PHY, VLSID 2025) | **Measured**, but **PHY / interface boundary only**, not complete stack-access energy, and not an HBM4 stack figure | Chae et al., ISSCC 2023; Mehta et al., VLSID 2025 | Same mark | **No.** Do not treat as full store-door energy. |
| HBM4 / HBM4E official energy (2025–2026 product announcements) | Samsung HBM4: **up to 40% greater power efficiency** vs their HBM3E (relative only; **no official absolute pJ/bit** in the Feb 12, 2026 shipment announcement or the current product page). SK hynix HBM4: power efficiency improved by **more than 40%** (Sep 12, 2025). SK hynix HBM4E samples: power efficiency **up more than 20%** from previous models (Jun 18, 2026). Business reporting of Samsung HBM4E also cites a **16%** energy-efficiency improvement vs the predecessor (June 2026 coverage of GTC / Computex disclosures). | Vendor official *relative* claims | Samsung Newsroom, Feb 12, 2026, and product page retrieved Nov 22, 2026; SK hynix Newsroom, Sep 12, 2025 and Jun 18, 2026 | Same mark | **No.** Relative % is not a stack pJ/bit, and not a mapping to 1.875 or 2.8. |
| 3 nm dual-rail SRAM macro | **3.89 pJ/access** (not converted here to pJ/bit; access width is not used to invent a bit-energy figure); 35.5 Mbit/mm² | **Measured** macro | Aoyagi et al., IEEE JSSC, Jan 2025 (also VLSI 2025) | Same mark | **No.** |

**Honest read of the public field:** the lowest *measured short-reach electrical* energies on this table are in the **0.29–0.6 pJ/bit** class (D2D / PHY). Full HBM *stack* energy is published either as a 2024 vendor-slide pJ/bit at a stated 8-high config (2.6 / 3.9) or, for 2026 HBM4/HBM4E products, only as a **relative %** vs the prior generation. SRAM is published per access, not as a converted pJ/bit here.

**Mapping to 1.875 vs 2.8: none that is defensible.** The door leftover stays open and is not the binding overall cap. needs_measurement.

---

## 4) Memory hold / store behavior (and on-package memory bandwidth)

Public figures are TB/s or GB/s per stack or per GPU, plus capacity. The official numerical marks in this family are store-feed leftovers **1.198 / 1.258** only. There is no separate official "hold" number on the public headline set.

**These two columns cannot be directly compared without bench data.**

| Public item | Public best-in-class figure (native units) | Kind | Source and date | The internal mark (the units) | Compare? |
|---|---|---|---|---|---|
| Samsung HBM3 (commercial generation, still on the official product page) | **819 GB/s (0.819 TB/s)** per stack; up to 6.4 Gb/s per pin; 16 GB / 24 GB | Vendor official product specification | Samsung Semiconductor HBM product page, retrieved Nov 22, 2026 | Store-feed **1.198 / 1.258**. No separate official "hold" leftover. | **No.** |
| Samsung HBM3E | **1,180 GB/s (1.18 TB/s)** per stack; up to 9.2 Gb/s per pin; 24 GB / 36 GB | Vendor official product specification | Same Samsung page, retrieved Nov 22, 2026 | Same marks | **No.** |
| Samsung HBM4, commercial shipment / mass production | **3.3 TB/s (3,300 GB/s)** per stack maximum; typical 11.7 Gbps, up to 13 Gbps; 12-Hi 24–36 GB, up to 48 GB (16-Hi); stated 2.7× vs their HBM3E | Vendor official announcement and current product page | Samsung Newsroom, Feb 12, 2026; product page retrieved Nov 22, 2026 | Same marks | **No.** |
| SK hynix HBM4 | Development complete / mass production prepared (Sep 12, 2025): over **10 Gbps** per pin, bandwidth doubled vs prior generation via **2,048 I/O** | Vendor official announcement | SK hynix Newsroom, Sep 12, 2025 | Same marks | **No.** |
| Samsung HBM4E (next-gen, official product page) | Up to **64 GB** and **4 TB/s** in a single **16-high** stack; up to **16.0 Gbps** per pin; more than 20% faster than HBM4. 12-high 48 GB samples were also reported in 2026 coverage at 14 Gbps / 3.6 TB/s (stable) and 16 Gbps / 4.0 TB/s (max). | Vendor official product page (16-Hi / 4 TB/s); 12-Hi sample points from 2026 reporting | Samsung HBM product page, retrieved Nov 22, 2026; contemporaneous June–Oct 2026 industry reporting of Computex / SEDEX sample specs | Same marks | **No.** Sample-generation vs commercial HBM4 should not be mixed into one "the" number. |
| SK hynix HBM4E samples | 12-layer samples shipped Jun 18, 2026: **16 Gbps** per pin; Computex 2026 sample reporting: **4.0 TB/s** and 48 GB in a 12-high stack; power efficiency up more than 20%; heat resistance improved 17% vs their HBM4 | Vendor official sample announcement plus contemporaneous Computex reporting | SK hynix Newsroom, Jun 18, 2026; June 2026 Computex coverage | Same marks | **No.** |
| NVIDIA Blackwell Ultra / B300 on-package HBM | **8 TB/s** HBM3e per GPU; **288 GB** (eight 12-Hi stacks on the technical blog's configuration) | Vendor specification; shipping HGX B300 / B200 are listed as shipping on the HGX page | NVIDIA, *Inside NVIDIA Blackwell Ultra*, Aug 22, 2025 (updated Sep 24, 2025); NVIDIA HGX page, retrieved Nov 22, 2026 | Same marks | **No.** |
| NVIDIA Rubin GPU / HGX Rubin NVL8 on-package HBM4 | Official per-GPU: **288 GB HBM4**, **22 TB/s**. Official 8-GPU board: **2 TB HBM4**, **130 TB/s**. Both figures are on the same NVIDIA HGX page. **8 × 22 TB/s does not equal 130 TB/s**; this file does not invent a reconciliation and reports both as vendor-stated. | Vendor specification | NVIDIA HGX Platform page, retrieved Nov 22, 2026 | Same marks | **No.** And 22 TB/s is **not** the 21.238 internal bar. |
| AMD Instinct MI350 series | **288 GB HBM3E**, up to **8 TB/s** per GPU | Vendor specification | AMD Instinct MI350X platform brief and AMD CDNA page, retrieved Nov 22, 2026 | Same marks | **No.** |
| AMD Instinct MI455X (CDNA 5 / MI400 series) | **432 GB HBM4** in **12 stacks**, up to **23.3 TB/s** per GPU; Helios 72-GPU pod stated as **31 TB** shared HBM4 | Vendor specification | AMD CDNA architecture page, retrieved Nov 22, 2026 (footnote dates MI455X peak-performance calculations to June 2026) | Same marks | **No.** |
| IBM Telum II on-die cache | **352 GB/s** L2 ring; 36 MB L2 per instance; 360 MB virtual L3 | Conference / vendor disclosure (ISSCC 2025) | IBM Research, Feb 16, 2025 | Same marks | **No.** A cache-ring bandwidth, not a store-feed mapping. |

**Honest read of the public field:** commercial HBM4 already sits at **3.3 TB/s per stack**. Next-generation HBM4E is being sampled / specified at up to **4.0 TB/s per stack**. Leading AI-accelerator *packages* are specified at **8 TB/s** (current HBM3E class: Blackwell Ultra, MI350) and **22–23.3 TB/s** (HBM4-class: NVIDIA Rubin 22 TB/s vendor figure; AMD MI455X 23.3 TB/s vendor figure).

**Mapping to leftover 1.198 / 1.258: none that is defensible.** A larger store still adds buffer, not throughput, as already logged. Leftovers stay open. needs_measurement.

---

## 5) Overall throughput / utilization (accelerator compute + package)

Public figures are package-level compute and the matching memory / interconnect bandwidths already cited above. The official marks for this family are CARD1 mid **4.888 vs 5.000** and CARD1 best **18.476 vs 21.238**, in internal units.

**These two columns cannot be directly compared without bench data.** Do not read 21.238 as 22 TB/s, or 18.476 as 16, or 5.000 as a public teraflop or terabyte figure.

| Public item | Public best-in-class figure (native units) | Kind | Source and date | The internal mark (the units) | Compare? |
|---|---|---|---|---|---|
| NVIDIA Rubin GPU (individual) | Sparse **50 PFLOPS** NVFP4 inference; dense **35 PFLOPS** NVFP4 training; **288 GB HBM4**, **22 TB/s**; NVLink **3.6 TB/s** | Vendor specification (sparse/dense labeled by NVIDIA) | NVIDIA HGX Platform page, retrieved Nov 22, 2026 | CARD1 mid **4.888 vs 5.000**; CARD1 best **18.476 vs 21.238** | **No.** No defensible mapping. |
| NVIDIA HGX Rubin NVL8 / Vera Rubin NVL8 | 8 GPUs: **400 PFLOPS** NVFP4 inference (sparse); **270 PFLOPS** NVFP4 training (dense); **2 TB HBM4**, **130 TB/s**; NVLink Switch **24 TB/s**; networking bandwidth **1.8 TB/s** (bidirectional, per NVIDIA footnote) | Vendor specification | Same NVIDIA HGX page, retrieved Nov 22, 2026 | Same marks | **No.** |
| NVIDIA HGX B300 (Blackwell Ultra, listed as shipping) | 8 GPUs: up to **144 PFLOPS** FP4 (sparse) / **108 PFLOPS** (dense); total memory **2.1 TB**; NVLink GPU-to-GPU **1.8 TB/s**; total NVLink **14.4 TB/s**; up to **8 TB/s** HBM3e per GPU | Vendor specification; "shipping now" on the same page | Same NVIDIA HGX page; Blackwell Ultra blog, Aug 22, 2025 | Same marks | **No.** |
| AMD Instinct MI455X / Helios direction | **432 GB** and **23.3 TB/s** HBM4 per GPU; **3.6 TB/s** bidirectional UALoE per GPU; 72-GPU Helios pod **31 TB** shared HBM4 | Vendor specification | AMD CDNA page, retrieved Nov 22, 2026 | Same marks | **No.** |
| AMD Instinct MI350 / MI355X | **288 GB HBM3E**, **8 TB/s** per GPU; 8-GPU platform **2.3 TB** and **8 TB/s** per GPU peak theoretical (platform brief) | Vendor specification | AMD MI350X platform brief; AMD CDNA page | Same marks | **No.** |

Public "utilization" is not a single world-record percentage. Cluster utilization depends on the workload, the fabric, and the software. This file does not invent a "best utilization %" and does not map one onto CARD1.

**Mapping to 4.888 / 5.000 or 18.476 / 21.238: none that is defensible.** CARD1 mid and best stay open. needs_measurement.

---

## 6) Thermal interface (supporting public field; no official leftover of the in these units)

Public figures are thermal conductivity (W/m·K) and interface thermal resistance (cm²-°C/W). **there is no official public-headline leftover in these units.** The prior standing read already logged cooling as direction only, with no leftover close.

**There is nothing of the in W/°C or cm²-°C/W to put next to these numbers. This is the public field only. Not a comparison, and not a winner.**

| Public item | Public figure (native units) | Kind | Source and date |
|---|---|---|---|
| Indium Heat-Spring, 99.99% In, 0.004 in, at 100 psi | Thermal conductivity **86 W/m·K**; thermal resistance **0.0514 cm²-°C/W** | Vendor datasheet (ASTM D5470 method cited in the brochure) | Indium Corporation TIMs brochure, Form 99342 A4 R4, PDF posted Aug 2025 (copyright line on the brochure: 2023); retrieved Nov 22, 2026 |
| Indium Heat-Spring, 52In/48Sn, 0.004 in, at 100 psi | Thermal conductivity **40 W/m·K**; thermal resistance **0.0390 cm²-°C/W** | Vendor datasheet | Same brochure |
| Gallium-based liquid-metal TIM (commercial class, as commonly cited by the same vendor family) | High bulk conductivity in the roughly **30–80 W/m·K** class for Ga alloys; interfacial resistance can be lower than a dry foil, but needs containment. This file does not mint a single unofficial "the" liquid-metal pJ or W/°C number. | Vendor class description | Indium Corporation TIMs brochure and liquid-metal materials pages, 2025 PDFs, retrieved Nov 22, 2026 |
| Research interface (not a commercial TIM SKU) | A 2025 materials-interface paper reported a treated Ga/Cu interface thermal resistance as low as **0.0126 °C·cm²/W**. That is a **research** result, not a shipping product specification. | Measured research | Zhang et al., *Advanced Materials Interfaces*, 2025 |

Interface resistance, not bulk conductivity alone, is what a package actually feels. Published commercial metal-TIM resistance in the table above is in the **~0.04–0.05 cm²-°C/W** class under the vendor's 100 psi / stated-thickness conditions. Converting that to a single "W/°C" requires a stated area and pressure, which this file does not invent.

---

## 7) What-if TB/s floor estimator — explicit assumption, not a measurement

### Label (read before the numbers)

This section is a **WHAT-IF SCENARIO**. It is **not** a bench result, **not** a close, **not** a headline, and **not** a defensible unit mapping established as fact.

**The explicit assumption (not a fact):** *if* one unit on the internal normalized scale were equal to a conservative, lower-end *published real-device* baseline of *B* TB/s, then

> **implied floor TB/s = (the official internal mark) × *B***

would be the arithmetic product under that assumption only.

If the assumption is wrong — and **nothing on the record currently justifies it** — these TB/s numbers are meaningless. They are shown so the owner can see a *labeled floor under a stated baseline*, not so anyone can say "the design has X TB/s" or "the design is ahead of / behind the world."

**This is a FLOOR construction, not a ceiling:**

- The baselines below are **lower-end published real devices**, not the current package-level peaks (not NVIDIA Rubin 22 TB/s, not AMD 23.3 TB/s, not HBM4 3.3 TB/s, not HBM4E 4.0 TB/s). Using those high-end figures would inflate the product and make a "floor" look like a boast. They are deliberately not used as *B*.
- The product is therefore a **conservative implied floor under the assumption**, not a best-case or a measured ceiling.
- Energy-door marks (**1.875 vs 2.8**) are **not** multiplied into TB/s here. 2.8 is the energy-door pass bar, not a public HBM maximum, and this estimator will not revive that confusion.

**Do not rank these products against Section 2–5.** Even if a what-if floor is placed on the same page as Rubin 22 TB/s or HBM4 3.3 TB/s, that is still not a comparison in shared units, because the multiplier is an unproven assumption.

### Baselines used (conservative, sourced)

| Baseline ID | *B* (TB/s) | Why this is a lower-end / floor baseline | Source and date |
|---|---|---|---|
| **B_path** — prior-generation shipping GPU-GPU link | **0.900 TB/s** (900 GB/s bidirectional) | NVIDIA NVLink 4 / Hopper, and the same 900 GB/s figure for NVLink-C2C. This is a real, published, widely deployed link class, and it is well below NVLink 5 (1.8 TB/s) and NVLink 6 / UALoE (3.6 TB/s). | NVIDIA, *Inside NVIDIA Blackwell Ultra*, Aug 22, 2025, Table 1 (Hopper NVLink = 900 GB/s); Wei et al., ISSCC 2023 (NVLink-C2C 900 GB/s) |
| **B_mem** — prior-generation commercial HBM stack | **0.819 TB/s** (819 GB/s per stack) | Samsung official HBM3 product specification. Real commercial stack, still published. Well below Samsung HBM3E (1.18 TB/s), HBM4 (3.3 TB/s), and HBM4E (up to 4.0 TB/s), and well below package totals of 8–23.3 TB/s. | Samsung Semiconductor HBM product page, retrieved Nov 22, 2026 (HBM3: up to 6.4 Gbps, up to 819 GB/s) |
| **B_low** — even older published stack, sensitivity only | **0.461 TB/s** (461 GB/s) | Samsung HBM2E figure from a May 15, 2024 JEDEC forum slide (HBM2E 461 GB/s). Older than HBM3, included only to show that a still-lower published real-device baseline produces a still-lower floor. Not the primary baseline. | Sangmin Lee, Samsung, JEDEC Server/Cloud/Edge Forum, May 15, 2024 |

Primary floors use **B_path = 0.900** for path-cap marks and **B_mem = 0.819** for store-feed and overall / CARD1 marks (the more conservative of the two primary baselines, and the matching memory-class device). The HBM2E **0.461** column is an even-lower published sensitivity, not a second claim.

### Implied floor table (arithmetic only)

Formula: **implied floor TB/s = official mark × stated baseline**. Values rounded to three decimal places.

| The official mark (internal units) | What the mark is | Primary baseline *B* | Implied FLOOR TB/s (what-if) | Even-lower sensitivity, *B* = 0.461 TB/s (HBM2E, 2024 slide) |
|---|---|---|---|---|
| **1.167** | Path cap / CARD1 worst *result* | 0.900 TB/s (Hopper NVLink / NVLink-C2C) | **1.050 TB/s** | 0.538 TB/s |
| **1.198** | Path cap / CARD1 worst *pass bar*, and store-feed leftover (today) | Path bar at 0.900; store-feed at 0.819 (HBM3) | Path bar: **1.078 TB/s**. Store-feed: **0.981 TB/s** | 0.552 TB/s |
| **1.258** | Store-feed leftover (generous) | 0.819 TB/s (HBM3) | **1.030 TB/s** | 0.580 TB/s |
| **4.888** | CARD1 mid *result* | 0.819 TB/s (HBM3) | **4.003 TB/s** | 2.253 TB/s |
| **5.000** | CARD1 mid *pass bar* | 0.819 TB/s (HBM3) | **4.095 TB/s** | 2.305 TB/s |
| **18.476** | CARD1 best *result* | 0.819 TB/s (HBM3) | **15.132 TB/s** | 8.517 TB/s |
| **21.238** | CARD1 best *pass bar* | 0.819 TB/s (HBM3) | **17.394 TB/s** | 9.791 TB/s |

Worked primary arithmetic (so the products can be checked):

- 1.167 × 0.900 = 1.0503 → **1.050 TB/s**
- 1.198 × 0.900 = 1.0782 → **1.078 TB/s**
- 1.198 × 0.819 = 0.981162 → **0.981 TB/s**
- 1.258 × 0.819 = 1.030302 → **1.030 TB/s**
- 4.888 × 0.819 = 4.003272 → **4.003 TB/s**
- 5.000 × 0.819 = 4.095 → **4.095 TB/s**
- 18.476 × 0.819 = 15.131844 → **15.132 TB/s**
- 21.238 × 0.819 = 17.393922 → **17.394 TB/s**

If someone instead applied the 0.900 TB/s path baseline to the CARD1 mid/best marks, the products would be 4.399, 4.500, 16.628, and 19.114 TB/s. Those are still what-if floors under a stated assumption, still not measurements, and still not used as a ceiling. The table's primary overall floors stay on the lower HBM3 baseline so the overall figures remain a floor.

### What this estimator does *not* say

- It does **not** say the path is 1.050 TB/s, or that the best case is 15.132 TB/s, as a measured or promised result.
- It does **not** say the owner is behind, equal to, or ahead of HBM4, Rubin, MI455X, or anyone else.
- It does **not** convert 21.238 into NVIDIA's 22 TB/s, or 5.000 into a public mid-bar in real units.
- It does **not** close CARD1, CARD2, or any leftover.
- Changing the assumed baseline changes every product. That dependence is the point of the label.

---

## 8) How to read this, in one page

1. **Category alignment only.** The public field in each family is strong and numerically specific in standard units. The official marks are real *on the scale*, and several sit just under the bars (worst ≈ 0.974, mid ≈ 0.978 of those bars; best ≈ 0.870; energy door ≈ 0.670). That is not a world ranking.

2. **No defensible mapping, no winner.** Lining the columns up does not make the units the same. This file does not fabricate one.

3. **The TB/s floors in Section 7 are a labeled what-if.** They use conservative lower-end published devices (HBM3 0.819 TB/s per stack; Hopper NVLink / NVLink-C2C 0.900 TB/s) so the products read as a floor under that assumption, not a ceiling and not a measurement. Primary what-if floors: path result **1.050 TB/s**, store-feed **0.981 / 1.030 TB/s**, CARD1 mid result **4.003 TB/s**, CARD1 best result **15.132 TB/s**.

4. **The only thing that can actually rank the owner against the field** is a real bench measurement in standard units (TB/s, pJ/bit, and the rest), on hardware, with a stated measurement boundary. That step still waits on a build-and-test path. Until then, "ahead of the world" is not knowable, in either direction.

CARD1, CARD2, and the official leftovers cited here stay open. No invented ev. Nothing filed. Nothing paid. No recipes. No nuclear details. No claim text.

Inventorship 100% the project. review is not a co-inventor.

---

## 9) Source list (public)

- Wu, UCIe Consortium, *A Deep Dive Into UCIe-3D*, Dec 4, 2024, https://www.uciexpress.org/_files/ugd/0c1418_0c0512d5ceb342ab9499f4fbfd25feb0.pdf
- IEEE JSSC, Feb 11, 2026, *A 0.29 pJ/b 5.27 Tb/s/mm UCIe Advanced Package Link… in 3 nm FinFET*, doi:10.1109/jssc.2026.3651425
- Lin et al., TSMC/AMD, 2025, *A 32Gb/s 10.5Tb/s/mm 0.6pJ/b UCIe-Compliant Low-Latency Interface in 3nm*, https://research.tsmc.com/page/logic/13.html
- Wei et al., ISSCC 2023, NVLink-C2C, doi:10.1109/isscc42615.2023.10067395; Wilson et al., WMED 2023, doi:10.1109/wmed58543.2023.10097442
- NVIDIA, *Inside NVIDIA Blackwell Ultra*, Aug 22, 2025 (updated Sep 24, 2025), https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era/
- NVIDIA HGX Platform, retrieved Nov 22, 2026, https://www.nvidia.com/en-us/data-center/hgx/
- NVIDIA silicon photonics / CPO, retrieved Nov 22, 2026, https://www.nvidia.com/en-us/networking/products/silicon-photonics/
- NVIDIA Technical Blog, *Scaling Power-Efficient AI Factories with NVIDIA Spectrum-X Ethernet Photonics*, Jan 6, 2026, https://developer.nvidia.com/blog/scaling-power-efficient-ai-factories-with-nvidia-spectrum-x-ethernet-photonics/
- NVIDIA Technical Blog, *Scaling AI Factories with Co-Packaged Optics…*, Aug 18, 2025, https://developer.nvidia.com/blog/scaling-ai-factories-with-co-packaged-optics-for-better-power-efficiency/
- Broadcom, *Tomahawk 6 – Davisson* product release, Oct 8, 2025, https://www.broadcom.com/company/news/product-releases/63626
- Ayar Labs SC24, Nov 2024, https://ayarlabs.com/sc-2024/; TeraPHY, https://ayarlabs.com/teraphy/
- Samsung Semiconductor HBM product page, retrieved Nov 22, 2026, https://semiconductor.samsung.com/dram/hbm/
- Samsung Newsroom, *Samsung Ships Industry-First Commercial HBM4…*, Feb 12, 2026, https://news.samsungsemiconductor.com/global/samsung-ships-industry-first-commercial-hbm4-with-ultimate-performance-for-ai-computing/
- SK hynix Newsroom, HBM4 development complete, Sep 12, 2025, https://news.skhynix.com/en/sk-hynix-completes-worlds-first-hbm4-development-and-readies-mass-production/
- SK hynix Newsroom, HBM4E 12-layer samples, Jun 18, 2026, https://news.skhynix.com/en/sk-hynix-ships-samples-of-12-layer-next-gen-hbm4e-2/
- Sangmin Lee, Samsung, *Diversifying Memory Solutions for AI Applications*, JEDEC Server/Cloud/Edge Forum, May 15, 2024, https://www.jedec.org/sites/default/files/Sam_Lee_Server_FINAL_2024.pdf
- AMD CDNA architecture (incl. CDNA 5 / MI455X), retrieved Nov 22, 2026, https://www.amd.com/en/technologies/cdna.html
- AMD Instinct MI350X platform brochure, https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/product-briefs/amd-instinct-mi350x-platform-brochure.pdf
- Aoyagi et al., IEEE JSSC, Jan 2025, 3 nm dual-rail SRAM, 3.89 pJ/access, doi:10.1109/jssc.2025.3639747
- IBM Research, Telum II, Feb 16, 2025 (ISSCC 2025), https://research.ibm.com/publications/ibm-telum-ii-next-generation-55ghz-microprocessor-with-on-die-data-processing-unit-and-improved-ai-accelerator
- Indium Corporation, Thermal Interface Materials brochure, Form 99342 A4 R4, https://www.indium.com/wp-content/uploads/2025/08/TIMs-Brochure-99342-A4-R4.pdf
- Chae et al., ISSCC 2023, and Mehta et al., VLSID 2025, as discussed for HBM3 PHY-only energy; this file follows the earlier standing caution that those are interface-boundary figures, not a full HBM4 stack pJ/bit

On-record internal marks: – public-literature standing wrap, as of, America/Los_Angeles.
