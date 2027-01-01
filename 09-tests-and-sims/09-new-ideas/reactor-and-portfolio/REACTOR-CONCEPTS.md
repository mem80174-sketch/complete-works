# Reactor concepts: the methods applied to advanced-reactor subsystems (PRIVATE)

CONFIDENTIAL — the project. 16 Nov 2026 (PT). Not filed, published, sent or paid for. Not legal or nuclear-safety advice. Concept level only, built from public sources. **No weapons, enrichment, fuel-fabrication, reprocessing or core-physics details are included, and none should ever be added.**

the request (pt475u): *"."*
The "designs the owner sent" are two DOE @GovNuclear posts (items 13 and 21): a PWR two-loop cooling explainer, and an infographic of advanced reactor types (micro, SMR, large; molten salt, liquid metal, heat pipe, gas-cooled). They are DOE explainers, not designs, so this applies the methods to those **reactor classes**.

**Whose idea is what.** the methods are the: hold-until-change latch, latch-coordinated gating, activity-driven (predictive) cooling, interlayer/microchannel cooling, sealed light pillar, prism/optical paths, comb-laser shelf, Wellspring, Cold-Core/Warmcrete, Swiftforge and the materials findings. Each reactor application below is an **implementation option added by review** to accept or reject.

## 0. Bottom line

- **An individual cannot realistically patent-and-license a "better reactor."** Vendors (NuScale, X-energy, Kairos, Westinghouse, TerraPower and others) own their designs and pay for NRC licensing. The licensable pieces are **components and subsystems**: sensing, data links, heat exchangers, controls on the non-safety side, heat reuse and site integration.
- **The best fits for the methods:** (1) radiation-tolerant distributed fibre sensing with hold-until-change telemetry; (2) look-ahead (predictive) control of balance-of-plant cooling and power export to a co-located data centre (Wellspring); (3) ice or thermal storage to buffer data-centre cooling peaks against a flat-running reactor (Cold-Core). Microchannel heat exchangers already exist (Heatric PCHE), so that idea is prior art.
- **Recommendation: park reactor work until the chip provisional is filed.** Then put the best 2–3 items in **one separate provisional ($65 micro)**, *not* in the chip application. Atomic-energy applications are routed to DOE (37 CFR 1.14(d); MPEP 2104.01), and keeping them separate stops that review from touching the chip.

## 1. Regulatory and export-control realities (read first)

| Rule | What it means for project | Source |
|---|---|---|
| **AEA §151(a)–(b)** (42 U.S.C. 2181) | No patent for inventions useful *solely* in atomic weapons. None of this is that. | uscode.house.gov 42 USC 2181 |
| **AEA §151(c)–(d)** | Anyone who makes an invention useful in "production or utilization of special nuclear material or atomic energy" must report it to DOE within **180 days**, *unless* it is in a US patent application filed in that time. The USPTO passes such applications to DOE. **Practical rule: if a reactor-specific idea is kept, file a provisional within 180 days of conceiving it (~mid-May 2027 for today's ideas), or have counsel file the DOE report.** | 42 USC 2181(c)–(d); MPEP 2104.01 |
| **Invention Secrecy Act** (35 U.S.C. 181) | All atomic-energy applications are referred to DOE for review. A secrecy order is unlikely for civilian sensing or heat-exchanger concepts, but possible, and it bars publication and foreign filing. | FAS "Administration of the Invention Secrecy Act"; `07-export-control/itar-ear-note.md` |
| **10 CFR Part 810** (DOE) | Covers sharing technology for "components within or attached directly to the reactor vessel, the equipment that controls the level of power in the core, and … primary coolant" with foreign persons or countries. Appendix A countries are generally authorized, with reporting. Others need specific authorization. **So: no reactor technical details to foreign nationals, foreign companies or foreign filings without counsel.** Balance-of-plant items (data-centre heat reuse, ice stores) are mostly outside 810.2(b)(5). | ecfr.gov 10 CFR 810.2, 810.7; energy.gov Part 810 FAQ |
| **NRC licensing** | Reactors are licensed under 10 CFR 50/52, or the new optional, technology-inclusive **Part 53** (final rule published 30 Mar 2026, effective 29 Apr 2026). The *vendor or owner* licenses the plant, not a component inventor. | federalregister.gov 2026-06048 |
| **Safety-related parts** | Fibre links in safety systems must be qualified to **IEEE 1682-2023** (endorsed by NRC RG 1.257) and show no common-cause failure. Digital equipment follows IEEE 7-4.3.2. Suppliers need 10 CFR 50 App. B quality programmes. **An individual licenses the idea; a qualified supplier builds it.** | NRC ML25052A253 (RG 1.257); Federal Register 2025-15227 |

**Safest licensable zone:** non-safety monitoring, balance-of-plant heat exchange, data-centre and heat-reuse integration, and factory or modular construction methods. Anything that controls core power or touches primary coolant falls in Part 810 scope and needs the strongest legal care.

## 2. Reactor classes from the DOE posts (public anchors)

| Class | Public anchor | Where heat leaves |
|---|---|---|
| SMR PWR (two-loop) | NuScale module: 250 MWt, 77 MWe, factory built (nuscalepower.com) | Steam generator → turbine → condenser at about 35 °C (est.) |
| Microreactor / heat pipe | Westinghouse eVinci: 15 MWt core, 5 MWe, 8+ year fuel cycle, transportable (westinghousenuclear.com; IAEA ARIS) | Sealed heat pipes → heat exchanger → power cycle. No primary pumps (DOE) |
| Gas-cooled (HTGR) | X-energy Xe-100: 80 MWe units, Amazon project 4 × 80 MW (x-energy.com). Outlet up to 950 °C, hundreds of parallel channels (ORNL 2023) | Helium → steam generator or IHX |
| Molten salt | Kairos (fluoride-salt-cooled), Google up to 500 MW by 2035 (blog.google). Low pressure, high temperature (DOE) | Salt → IHX → power or process heat |
| Liquid metal | Sodium/lead fast reactors (DOE fact sheet) | Not developed here; core physics is excluded |

## 3. Concepts (implementation options using the methods)

Status key: **Known** = prior art found. **Candidate** = no reference found in this quick look; needs the final search. Every candidate needs counsel and a professional search.

### R1. Hold-until-change fibre sensing network ("latch telemetry"), all classes
- **The method:** the top latch holds a value until it changes, and gating keeps the light off while it holds.
- **Option:** distributed fibre temperature/strain sensing (OFDR or FBG) with per-segment hold-until-change reporting, and gated interrogation (laser on only for scan windows or after a trigger).
- **Sanity calc** (`sanity_calcs.py`, estimates): 10,000 sensing points × 16 bit × 100 Hz = 16 Mb/s raw; at 5 % change rate, 0.8 Mb/s. **Bandwidth is not the real value.** The value is (a) event time-stamps at the latch, (b) less laser and interrogator duty, and (c) a clean "changed" flag for operators and alarms.
- **Physics watch-out:** fused-silica fibres compact about 2 % under neutrons, which causes drift. Ge-doped fibres are unsuitable in-core above about 1e19 n/cm². F-doped core and cladding with Type II gratings survived about 3e21 n/cm². Sapphire fibre handles up to 1,600 °C at moderate fluence, but its attenuation gets severe at 600–700 °C and high dose (INL/ORNL ASI 2024–25; OSTI 2377427). **Gating matters here:** continuous light can partly anneal radiation darkening (photobleaching, a known effect), so gated light can make darkening worse. The gating duty would need tuning per fibre type. *Implementation option:* a "bleach window" between holds.
- **Status:** distributed fibre sensing in reactors is **Known** (ORNL, INL). Report-by-exception or deadband telemetry is **Known** in SCADA. The **combination** — latch-held optical segments plus gating tied to the latch plus a bleach window — is a **Candidate**.
- **Buyers:** Luna/OFS-type fibre-sensing firms, reactor I&C suppliers, national-lab tech-transfer partners.

### R2. Hot-channel mapping for gas-cooled cores (fibre outlet sensing → less conservatism)
- ORNL showed one fibre resolving individual channel outlet temperatures that a mixed thermocouple misses. It notes that today's conservatism in peak fuel temperature "ultimately limits the total power output" (ORNL, Applied Thermal Engineering 2023).
- **Option:** R1 telemetry on outlet plenum fibres, feeding a **predictive** (look-ahead) flow or power-margin estimator, the activity-driven cooling idea. This is monitoring only; any use in power control is a vendor/NRC matter.
- **Sanity calc (estimate):** if better measurement let a vendor justify a 1–3 % uprate on one 80 MWe unit, that is **$0.38–1.15 M per year** per unit (8,000 h/yr and $60/MWh assumed). That is the **basis for any licence fee**. A licensor might get a slice of that, not all of it.
- **Status:** fibre outlet sensing is **Known** (ORNL). The predictive margin use with latch telemetry is a **Candidate** but weak.

### R3. Heat-pipe health monitoring (microreactors)
- Heat-pipe reactors have no pumps; heat leaves by sealed heat pipes (DOE). A failed pipe is the main thing to watch.
- **Option:** one distributed fibre wound across condenser ends, where a cold pipe shows as a cold spot. R1 latch flags the change. A **sealed light pillar** carries the fibre through the shield or vessel boundary. Hermetic fibre feedthroughs and sapphire windows are **Known**, so only the specific pillar-with-coolant-crossing arrangement could be claimed.
- **Status:** a **Candidate** combination; it needs a search of LANL/INL heat-pipe test reports (KRUSTY and others).

### R4. Microchannel heat exchangers (all classes): mostly prior art
- The interlayer/microchannel cooling maps to **printed-circuit heat exchangers**: etched microchannels, diffusion-bonded, up to 950 °C, already proposed as HTGR IHX (Parker Heatric white paper; Nucl. Eng. Des. 2009/2014 PCHE studies). **Known.**
- **Narrow option:** a PCHE with embedded fibre channels between plates, using R1 telemetry for per-layer fouling or leak detection. This is a **Candidate**, but narrow. Buyers: Heatric (Parker), Vacuum Process Engineering, Alfa Laval-type firms.

### R5. Reactor-backed data centre: predictive cooling + heat reuse + ice buffer (Wellspring + Cold-Core + rack recipe)
This is the **strongest commercial fit**, because Big Tech is buying SMR power for data centres: Google–Kairos up to 500 MW, and Amazon–X-energy targeting more than 5 GW by 2039 (blog.google; x-energy.com).
- **Look-ahead control:** the chip's latch/gating activity signal (ceiling-v4 candidates A–D) pre-ramps chillers, CDUs and power export *before* load arrives, so the reactor can run flat while the campus absorbs swings. This links to NP-4 Wellspring's curtailable export tie.
- **Heat reuse, honest numbers** (`sanity_calcs.py`, estimates):
  - A NuScale module rejects about 173 MWt (250 − 77).
  - Condenser heat at about 35 °C is too cold for absorption chillers. Pulling 10 MWt at 90 °C costs about 1.0 MWe of turbine output and makes about 7 MW of cooling at COP 0.7. An electric chiller would use about 1.4 MWe for the same cooling. **The net gain is small, about 0.4 MWe per 10 MWt, and sensitive to assumptions.**
  - Better: run the chips on **warm 45 °C direct liquid cooling** (ceiling-v4), so the data centre needs almost no chillers. Use reactor low-grade heat for district heat, desalination preheat or zeolite adsorption chillers (the materials finding; they run on lower-temperature heat).
- **Ice buffer (Cold-Core):** 10 MW of cooling for 6 h needs about **650 t of ice (about 700 m³)** of latent store (334 kJ/kg). The reactor makes ice at night or at low load, and the campus melts it at peak. **Non-safety only**; it must never be credited as a reactor ultimate heat sink.
- **Status:** SMR + data-centre co-location is **Known** generally. Predictive control from memory-activity signals, plus the ice buffer, plus a curtailable tie, is a **Candidate** and best claimed inside the NP-4 Wellspring family or the chip's group F, not as a "reactor" patent. This keeps it out of Part 810 scope and simplifies DOE referral.

### R6. Optical (prism/comb) data links for plant I&C
- **Option:** one rack comb-laser shelf (the CombShelf) feeding many wavelength channels over a few fibres through containment penetrations. This means fewer copper penetrations and galvanic isolation, using the latch to hold the last valid value if a link drops.
- **Reality:** safety-system fibre must pass IEEE 1682-2023 / RG 1.257 with no common-cause failure. A shared comb laser is a **single point of common-cause failure**, so it suits **non-safety** plant networks only, or needs redundant independent shelves.
- **Status:** WDM fibre I&C is **Known**. The latch-hold-on-link-loss detail is a weak **Candidate**.

### R7. Modular construction (Swiftforge + Warmcrete)
- **Option:** a Swiftforge-style shared precast yard and gas/utility island serving a **multi-module SMR park**, with shared turbine-hall and data-centre shells.
- **Reality:** NRC safety-related concrete follows ACI 349 and App. B QA. Warmcrete foam would suit non-safety buildings only. Factory modular SMRs are **Known** (NuScale).
- **Status:** low patent value. Better as a **consulting or know-how** pitch than a patent.

### Materials notes (from the materials study, adapted)
- **Aerogel** (the down/feather substitute): good for insulating fibre runs and electronics near hot piping. **Known** material.
- **Hexagonal boron nitride** (the nacre-inspired heat spreader): **do not use near the core.** Natural boron contains B‑10, a strong neutron absorber, so it would act as a poison and activate. This is useful only far from neutrons.
- **Obsidian/silica:** fused silica is already the fibre material. It has radiation drift, as above.

## 4. What is realistically patentable or licensable by project

| Item | Patent odds (opinion) | Licence path | Notes |
|---|---|---|---|
| R5 reactor-backed DC control + ice buffer | **Best** | Inside NP-4 / chip group F; license to hyperscalers, SMR developers, DC builders | Mostly outside Part 810 |
| R1 latch fibre telemetry + bleach window | Moderate | Fibre-sensing firms, lab CRADA partner | Needs radiation data from a lab partner |
| R3 heat-pipe health fibre + pillar | Moderate–low | Microreactor vendors | Part 810 relevant (attached to vessel) |
| R2 hot-channel predictive margin | Low | HTGR vendors | Vendor owns the safety case |
| R4 PCHE with embedded fibre | Low | Heatric-type makers | Narrow |
| R6 comb-shelf plant links | Low | Non-safety networks | Common-cause failure issue |
| R7 modular park | Very low | Know-how / consulting | |
| A whole "better reactor" | **Not realistic** for an individual | — | NRC and vendor cost runs to hundreds of millions (not sourced here) |

## 5. Next steps (only when project says go)
1. Finish the chip first.
2. Pick 2–3 items (suggest R5, R1, R3). Fold R5 into the NP-4 / chip group-F text. Put R1+R3 in **one separate reactor provisional** within 180 days (AEA §151(c)).
3. Counsel: confirm the DOE referral, Part 810 and foreign-filing licence handling.
4. Later outreach: a DOE GAIN voucher or lab CRADA could fund radiation tests (not checked here). No contact without the OK.

## Sources (opened 16 Nov 2026)
- 42 U.S.C. 2181: https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title42-section2181 ; MPEP 2104.01: https://www.bitlaw.com/source/mpep/2104-01.html
- Invention Secrecy Act administration (FAS): https://sgp.fas.org/othergov/invention/admin.html
- 10 CFR 810.2 / 810.7: https://www.ecfr.gov/current/title-10/chapter-III/part-810/section-810.2 ; DOE Part 810 FAQ: https://www.energy.gov/nnsa/articles/part-810-frequently-asked-questions
- NRC Part 53 final rule: https://www.federalregister.gov/documents/2026/03/30/2026-06048/risk-informed-technology-inclusive-regulatory-framework-for-advanced-reactors
- NRC RG 1.257 (fibre qualification, IEEE 1682-2023): https://www.nrc.gov/docs/ML2505/ML25052A253.pdf
- INL/ORNL fibre radiation effects: https://asi.inl.gov/content/uploads/47/2025/05/Analysis-of-Extreme-Radiation-Dose-Effects-on-Fiber-Optic-Sensors.pdf ; https://nrds.inl.gov/dataset/2024_nsuf_annual_program_review (Petrie & Burger 2024) ; OSTI 2377427 sapphire DTS: https://www.osti.gov/biblio/2377427
- ORNL gas-cooled outlet DTS (2023): https://www.ornl.gov/publication/toward-local-core-outlet-temperature-monitoring-gas-cooled-nuclear-reactors-using
- Heatric PCHE for next-gen reactors: https://www.parker.com/content/dam/Parker-com/Literature/heatric-division/whitepapers/Heat-Exchangers-for-the-next-generation-of-nuclear-reactors.pdf
- NuScale module: https://www.nuscalepower.com/products/nuscale-power-module ; eVinci: https://westinghousenuclear.com/innovation/evinci-microreactor/
- DOE microreactor and advanced reactor pages: https://www.energy.gov/ne/articles/what-nuclear-microreactor ; https://www.energy.gov/ne/advanced-reactor-technologies
- Google–Kairos: https://blog.google/company-news/outreach-and-initiatives/sustainability/google-kairos-power-nuclear-energy-agreement/ ; Amazon–X-energy: https://x-energy.com/news/amazon-invests-in-x-energy-to-support-advanced-small-modular-nuclear-reactors-and-expand-carbon-free-power/
- Calculations: `sanity_calcs.py` → `sanity_results.json` (all non-sourced inputs marked EST)
