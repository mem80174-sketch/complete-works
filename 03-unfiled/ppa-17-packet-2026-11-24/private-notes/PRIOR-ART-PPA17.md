# PPA-17 prior-art / prior-patent check (PRIVATE — do not upload)

 (America/Los_Angeles). Source: "Don't forget priors". Not legal advice. This is a first-pass screen, not a formal search or freedom-to-operate opinion. Searches used generic technical terms only. No claim text, no secrets and no product names went into any query. Engines: Google Patents, Justia / FreePatentsOnline / exa patent library, and public literature (web search). Counsel should run a formal search before any nonprovisional.

## Summary

Each building block is public on its own. That includes wavelength coding with detectors, electro-optic deflection ADCs, weighted optical DACs, photonic time-interleaved sampling, power over fibre, data-centre thermoelectric harvest, radiative cooling with phase-change storage, two-phase immersion, optical clock trees, constant-weight optical codes, ISA formal verification, regen braking, fuel cells and hypervisors. Novelty for PPA-17 has to rest on **the specific combinations and arrangements**. So the claims are drafted narrow: every independent claim combines several of the elements that no single reference shows together. Public pieces appear only as dependent options.

## References and overlap, element by element

| # | PPA-17 element | Closest public references found | Overlap | Claim-around strategy |
|---|---|---|---|---|
| 1 | Colour-coded instruction identifiers decoded by a dispersive element onto a detector row | US 6,151,428 (Caltech, all-optical wavelength-coded logic gates, nonlinear mixing in an SOA); US 12,469,550 B2 (photonic CAM, bit values as wavelength pairs, demux + photodetectors); US 2021/0336414 A1 (photonics processor architecture) | HIGH for "wavelength-coded data + demux + photodetectors" alone | Do not claim wavelength coding alone, and do not claim all-optical logic (6,151,428 uses nonlinear mixing; PPA-17 decides at detector thresholds). Independent claim 1 requires all of: an instruction identifier as a fixed-count k-of-M colour set; a count check at the detector row that re-requests on a wrong count; frequent identifiers sent on a shorter fetch path; and hold-until-change registers. |
| 2 | Constant-weight (k-of-M) codes so lost light is always detectable | Salehi, IEEE Trans. Commun. 37(8) 824 (1989), optical CDMA I/II; Chung, Salehi & Wei, IEEE Trans. Inf. Theory 35(3) 595 (1989), optical orthogonal codes | HIGH for constant-weight optical codes | Use only inside claim 1's combination (instruction identifiers + re-request + execution). Not claimed alone. |
| 3 | Hybrid: light fetch/decode/broadcast, electronic execute at detectors | Ayar Labs US 11,700,068 / US 12,457,045 (CMOS photonic + electronic WDM, glue logic); Lightmatter US 2022/0100973 A1 (hybrid analog-digital matrix processors) | MEDIUM | Claims recite the execution rules and the colour-coded decode, not "a photonic interconnect with logic". |
| 4 | Execution rules (split oversize into equal parts, grow, divide-by-zero returns zero, three-way compare-and-jump) | Saturating / defined-result arithmetic and three-way branch are public CPU concepts; already in the PPA-14 (64/205,094) [0045]–[0046] in a translator setting | MEDIUM, plus self-overlap | Dependent claims only, tied to the colour-decoded core. Counsel: check double patenting against PPA-14. |
| 5 | Multiple timed sources around the core with opaque/deflecting elements at predicted overlap points | Optical TDM and pulse interleaving (textbook); baffles and stops (public optics) | MEDIUM | Claim the predicted-overlap placement tied to the source slot schedule and the control layer re-timing, not baffles alone. |
| 6 | Equal-length radial clock spokes from a pulsed master; deskew at receivers | Optical H-tree clock distribution: IEEE JLT 13(7) (1995) board-level H-tree with substrate-mode holograms; MIT theses on active optical clock distribution; Miller, Proc. IEEE 88(6) 728 (2000) | HIGH for equal-path optical clocks | Dependent only: radial "sun gear" spokes plus hold-until-change deskew with learned per-spoke offsets. |
| 7 | Electro-optic prism/crystal deflection flash ADC | US 4,185,274 (Navy, EO beam deflection onto coded fibre/detector array, 1980); US 6,297,758 (Rockwell Collins, scanning EO ADC, phototarget array + priority encoder); US 6,714,149; US 7,233,261 (multi-bounce EO deflector ADC) | HIGH: EO deflection ADC is old | Never claim the deflection ADC alone. It appears only as one lane type in the converter-body combination (claim 21). |
| 8 | Time-interleaved photonic sampling with pulsed lasers and per-channel calibration | Valley, Opt. Express 15(5) 1955 (2007); Khilo et al., Opt. Express 20(4) 4454 (2012); arXiv 1604.01427; Opt. Express 24 24061 (2016) mismatch compensation | HIGH | Claimed only with the shared multi-lane housing that does SerDes + DAC + ADC lanes together, hold-until-change per lane, and control-layer calibration in both directions. |
| 9 | Photoconductive (ionizing) sample gate | Auston, Appl. Phys. Lett. 26(3) 101 (1975) | HIGH | Dependent lane option only. |
| 10 | Multi-source weighted optical DAC summed on a detector | US 7,889,107 (2011); US 5,039,988; US 8,009,995 (mode-locked weighted summing photonic DAC); US 4,542,367; US 11,221,541 | HIGH | Dependent lane option only, inside the converter body. |
| 11 | Honeycomb/multi-lane three-way converter body (catalytic-converter style), oxygen-sensor-style loop, light-off | Catalytic converter honeycomb substrates and closed-loop lambda control are public automotive practice (e.g., Bosch Automotive Handbook); multi-channel converters and background calibration are public | MEDIUM: analogy is public, the signal-converter arrangement was not found | Core of independent claim 21: one housing with plural parallel lanes of at least two lane types serving serialize/deserialize, digital-to-analog and analog-to-digital; per-lane hold elements; a feedback lane; heat recapture limited to the unused remainder. |
| 12 | Converter pair before/after a gate + reinstater (split into smaller colours, recombine) | WDM mux/demux (ITU-T G.694.1), inverse multiplexing | MEDIUM | Claim the placement around a heat- or rate-limited gate with the reinstater and per-piece energy reduction (claim 30 group). |
| 13 | Prism-split solar | Imenes & Mills, Sol. Energy Mater. Sol. Cells 84, 19 (2004) review; prismatic spectrum-splitting lens, Proc. SPIE 9937 (2016); single-element prismatic splitter, Opt. Express 20(9) 9004 (2012); diffractive splitting, AIP Adv. 6 095311 (2016) | VERY HIGH | Flagged. Kept only as a dependent option feeding the store and control layer. Expect it to be unpatentable alone. |
| 14 | Laser power over the cable into photovoltaic converters | US 7,813,646 (power over fibre with receiver feedback); WO 2014/027092 A2 (1550 nm laser power converter); J. Photon. Energy 13(1) 011001 (2023) PoF patent review | HIGH | Dependent: power and data sharing the same chambered cable (PPA-16) and the converter body's detector rows. |
| 15 | Thermoelectric harvest of compute waste heat | US 10,693,052 (ABB, data-centre TEG); US 9,059,372; US 12,675,086 (IBM, computer-managed TEG conduits); CN 108448944 A | HIGH | Claim the cascade: phase-change store between heat source and harvester, harvest timed to store state by the control layer, and a recapture cap at the unused remainder. TEG alone is not claimed. |
| 16 | Radiative cooling + phase-change (refreeze) store | US 2015/0338175 A1 (radiative cooling with solar reflection, PCM interface); CN 121894293 A | HIGH | Dependent: night refreeze of the package's ice/pykrete store under the control layer, tied to the compute package coolant loop. |
| 17 | Melt/boil/refreeze and boil-condense cooling | US 8,619,425 B2 (multi-fluid two-phase immersion); US 11,778,791; US 2022/0369493; US 12,534,657 B2; US 12,666,570 | HIGH | Dependent only. |
| 18 | Regen braking on the vehicles/carriers | Standard EV/hybrid practice (e.g., Ehsani et al., Modern Electric, Hybrid Electric and Fuel Cell Vehicles) | VERY HIGH | Dependent only, in the PPA-1 vehicle and carrier context, feeding the store. |
| 19 | Fuel cells / electrolysis instead of burning; catalytic body where burning stays | Larminie & Dicks, Fuel Cell Systems Explained; NIST thermochemistry | VERY HIGH | Dependent only. |
| 20 | Hypervisor, virtual cores, hybrid on the core under a control layer | Popek & Goldberg, CACM 17(7) 412 (1974); vCPU / SMT practice | HIGH | Dependent: the hypervisor on the colour-decoded core with endless virtual cores, contained and recycled by the control layer (the PPA-15 overlap noted). |
| 21 | Leave-on with backfill vs gate-off | Clock/power gating, race-to-idle (public) | MEDIUM | Dependent: control-layer choice per unit, with backfill work. |
| 22 | Formal proof of core rules (Lean) | SP1 Hypercube RV64 Lean verification vs Sail (2025); Coq SPARCv8 (SCP 2020); Sail ISA models (POPL 2019) | HIGH for "verify an ISA with a prover" | Dependent method only: proving the specific rules (three-way compare, defined divide-by-zero, split/rebuild, hold-until-change, count-check detection, recapture cap). |
| 23 | Light gathering at joints (tapers, graded index; light cannot be pulled by fields) | Public optics | HIGH | Dependent only. |

## Self-overlap with the filed apps (double-patenting watch)

- FS-A 64/205,038: HoldGate, TwinPath, prism converter, reverse prism, wavelength split (claim 12), and FIG. 1–56 package (FIG. 43 states the core was then an open or licensed core).
- PPA-14 64/205,094: instruction rules [0045]–[0046], colour matcher [0034], clock-and-gear [0032].
- PPA-15 64/205,101: endless cores, observers, containment.
- FS-F 64/205,084: control layer; virtual cores boost converters [S02].
- FS-C 64/205,061: rifling, split ports, branching. FS-E 64/205,075: function-placed materials, semi core stack, ionizing (claim 27). PPA-16 64/205,358: super cable carrying SerDes/DAC/ADC (claim 33), rack links.

## Bottom line

A PPA-17 is still worth filing as a priority marker for the combinations (independent claims 1, 14, 21, 30, 36 and 45 of the PPA-17 draft). The single elements above are expected to be refused if claimed alone, so the claims never do that. Prism-split solar, regen braking, fuel cells, two-phase immersion and PoF are disclosed for completeness and kept as dependents.

## How the PPA-17 claims were narrowed (claim map, 50 optional claims)

| Independent | What it requires together | Priors it is drafted around | Public pieces kept as dependents only |
|---|---|---|---|
| 1 (core apparatus) | k-of-M colour identifier + dispersive element and detector row with thresholds + count check that re-requests + shorter/longer fetch paths by frequency + electronic execution at the detectors + hold-until-change registers | US 6,151,428 and US 12,469,550 (wavelength logic, no k-of-M count check, no execution at detectors); Salehi 1989 (codes for links, not instruction fetch); Ayar Labs / Lightmatter (optical I/O or analog matrix, not instruction decode) | prism material (2), opcode ordering (3), split/grow (4), divide-by-zero = 0 (5), 3-way compare (6), timed sources (7–8), H-tree-style clock (9), broadcast (10), package (11), hypervisor (12), leave-on vs gate-off (13) |
| 14 (core method) | same combination as steps | same | divide-by-zero (15), 3-way (16), split (17), timed sources (18), machine proof check (19, public tool), translator (20) |
| 21 (converter body) | ADC, DAC and SerDes lanes in ONE packed housing + EO-steering ADC lane with timed pulse sampling and hold-until-change + weighted-source DAC lane + output monitor + controller correcting timing and amounts | US 4,185,274 / 6,297,758 / 6,714,149 / 7,233,261 (EO deflection ADC alone); Valley 2007 / Khilo 2012 (photonic sampling alone); US 7,889,107 etc. (optical DAC alone); catalytic honeycomb (automotive, not signal) | honeycomb (22), LiNbO3 (23), photoconductive gate (24, Auston 1975), level labels (25), warm-up and capped recapture (26), volleys (27), larger converter (28), GRIN/lens joints (29) |
| 30 (converter pair) | splitting converter BEFORE a heat- or rate-limited gate + reinstater AFTER + controller setting the piece count from the measured gate condition | WDM mux/demux and inverse multiplexing (no gate-condition control) | prism pair (31), multiples (32), 3R reinstater (33), in converter body (34), in chambered cable (35) |
| 36 (energy arrangement) | computing heat source + phase-change store + thermoelectric harvester + controller timing harvest to store state + ledger capping recapture at the unused remainder | US 10,693,052 / 9,059,372 / 12,675,086 (data-centre TEG, no store-timed harvest or ledger); US 2015/0338175, CN 121894293 (radiative + PCM, no TEG/ledger) | radiative night refreeze (37), boil/condense (38), laser power over cable (39, PoF prior art), prism-split solar (40, VERY HIGH overlap), regen braking (41, public), fuel cell / electrolyser / catalytic body (42, public), superconductor placement (43), ice (44) |
| 45 (control method) | per-route sensors + learned operating points + scheduling + per-route recapture cap + rejecting any closed chain that gains energy, in a system with the light-decoded core and multi-lane converter | Generic DCIM/BMS energy management (no per-route cap or closed-loop-gain rejection tied to this core and converter) | routes list (46), oxygen-sensor-style lane correction (47), machine proof check (48), leave-on (49), hypervisor (50) |

| 51 (own power unit + plug-in source, merged) | per-segment local stores in the multi-chamber light-and-energy cable feeding that segment's emitters, plug-in to an outside source, controller charge/release on dips, ledger cap on recapture | US 8,384,244 (Microsoft rack UPS); US 9,141,164 (Dell rack BBU); US 2017/0047772 (Schneider distributed UPS); OCP Open Rack v2/V3 BBU; US 9,660,463 and US 12,738,762 (power strip / adaptor with battery); US 2017/0123476 (DIMM backup battery); US 2020/0031238 (EV backup) | capacitor for pulsed sources (52), superunit cells (53), latch hold (54), control/stop on own store (55), harvest charging (56), dependent on 36 (57) |

Nothing is claimed standing alone, and no single public element above is an independent claim.

## Added: own power unit + plug-in source (idea), merged into PPA-17

- **Overlap:** VERY HIGH for a battery in a rack, a power strip, an adaptor, a DIMM or a vehicle. Those are public bases, as project said the owner.
- **Claim-around:** independent claim 51 requires per-segment stores inside the multi-chamber light-and-energy cable feeding that segment's emitters, plus controller charge and release, plus the ledger cap. Superunit cells, latch hold, control/stop and harvest charging are dependents 52–56; claim 57 depends on claim 36.
- **Expected outcome:** narrow if allowed. Counsel may drop it at the nonprovisional stage.
- All searches used generic terms only.

## additions: spark sources (claims 61–67) and own power from the pieces (58–60)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 61 | US 10,234,248 (piezo harvest stored, then triggers ignition); US 8,438,831; NASA piezo igniter; US 8,552,617 / US 8,519,595 / US 10,170,678 (pyroelectric harvest) | HIGH | trigger from light carried in the system / recaptured heat via thermal actuator / pocket-trigger release, plus use plus the consumed-material ledger, in a computing system |
| 62 | US 2006/0037572 (laser spark, prism, photodetector array); US 5,127,728; US 7,485,869 | HIGH | uses the same dispersive element and detector row as the light-decoded core |
| 63–67 | as above, plus catalytic-converter and reformer burners (public) | MEDIUM–HIGH | dependents on the combination |
| 58 | UPS / BBU art (US 8,384,244; OCP BBU) releases on outage | MEDIUM | pocket-trigger release modes |
| 59 | DIMM / rack backup | MEDIUM | power cubes nested in chamber walls in a honeycomb, charged from the cross-feed loop |
| 60 | none specific | LOW–MEDIUM | stripped section keeps no store on the path |

No thermally actuated ferrocerium igniter was found in the generic screen. Counsel should search deeper. Generic terms only were used.

##: batteries (claims 68–74)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 69 | US 2023/0361414 (honeycomb structural pack with coolant); US 2011/0244298; US 11,721,864; US 12,062,488 (battery plus supercapacitor, coolant); CFRP supercapacitor housing application | HIGH | honeycomb inside the cable/superunit chamber walls plus pocket-trigger buffer modes plus per-chemistry scheduling |
| 70–71 | US 2025/0085214 (IR fibre spectroscopy in cells); OSTI 1531970; US 2023/0307726 | HIGH (single cell) | one shared dispersive element and detector row reads many cells by colour lane (the core) |
| 72–74, 68 | thermal management and chemistry selection (public) | MEDIUM–HIGH | capped recapture hold; dependents |

## /: latches and levers (claims 75–84)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 75 | US 3,852,697 and US 2,456,153 (bimetal snap discs); US 8,203,775 (MEMS bistable optical switch); US 6,968,100 (latching waveguide shuttle); US 5,017,954 (bimetal shutter with a spring element) | HIGH | zero-hold latch moved by recaptured heat, light or flow, performing the functions (pocket release, spark strike, core light gate, reversal, bypass) with a ledger |
| 78 | polarization switches (public) | HIGH | in the core's light path |
| 79–80 | none found for a snap latch striking a spark source or releasing pocket-trigger stores | not found | combination |
| 84 | EP 2953259 (piezo fin in ducts); US 12,103,434; US 10,184,493; US 2026/0096054; US 9,422,944 | HIGH | exhaust-only placement charging the local stores |
| 76–77, 81–83 | laminated bimetals, ideal diodes, optical isolators, thermal diodes, flexures (public) | HIGH | dependents |

##: suction, hard-vacuum and ion zones (claims 85–94)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 85 | US 12,660,119 and US 2023/0010514 (ionic wind cooling); US 6,614,962 and US 18/205,332 (suction through ducts); US 5,950,543 (evacuated tubes) | HIGH alone | at least two zone types in one computing cable or unit, valves, zone-map controller, ledger |
| 88–90 | none found for pocket-trigger reservoir bursts through zero-hold latches, or Paschen and hydrogen zone rules in a computing cable | not found | combination |
| 91 | US 2002/0195951 (MnO₂ collectors); US 6,897,617 | HIGH | uses the converter body as the catalyst |
| 86–87, 92–94 | vacuum insulation, multi-point suction (public) | MEDIUM–HIGH | dependents on the cable, pack and recapture |

##: foams (claims 95–102)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 95, 98 | US 6,397,450; US 2023/0025921; WO 2020/168012 (metal-foam cooling) | HIGH | foams placed by zone in the cables and units, with the ~1 atm rule for liquid foams |
| 96, 102 | US 9,962,723; US 10,537,905 (foaming pumps with air, liquid and mesh) | HIGH | on-demand foam for sealing, cleaning or fire suppression around the battery pack |
| 97, 99–101 | vacuum insulation panels with foam cores, aerogel diffusers (public) | HIGH | dependents tied to the zones |

## –: pockets, vortex, space cooling (claims 103–114)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 103–107 | US 7,992,625 and US 7,578,337 (dimples, pins, vortices); US 11,495,908 (phase-change-filled cavity) | HIGH for dimples; not found for filled half-sphere pocket arrays on rack and cable faces used as buffers, insulation and cell seats | the pocket states, placement and pocket-trigger release |
| 108–111 | US 2005/0011635; US 2025/0224185 (swirl cold plates); vortex tubes, shedding meters and cyclones (public) | HIGH | combination with the zones, piezo flap self-powered meter, capped recapture |
| 112–114 | regenerative, transpiration and heat-shield art (public) | HIGH | dependents on the zones, foams and pockets |

##: structures and accelerator principles (claims 115–124)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 115, 118 | CN104064478B (Cu/AlN with Cu pillars); BAs spreader literature | HIGH (AlN + Cu pillars is public; the old the-only label is corrected) | graded spreader with BAs skin at hot spots inside the units |
| 116 | US 11,092,486; US 12,007,276; US 11,193,829; US 11,867,556 (metasurface spectrometers) | HIGH | a metasurface in place of the core's dispersive element |
| 117, 119 | phase-change/metal-foam and graded-foam literature | HIGH | tied to the pockets and transpiration walls |
| 120–123 | resonant cavities, quadrupole focusing, bunch compression, SRF (public) | HIGH | low-power use at pocket triggers, in ion zones, with burst timing |
| 124 | ion implantation (public) | HIGH | applied to the structures |

##: bait and deception layer (claims 125–132)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 125, 128, 130 | US 10,623,442; US 9,954,878; WO 2017/120076; US 10,873,601; US 2025/0254196 | HIGH | baits across the hardware units, with the isolate/stamp/expose flow; defensive only |
| 126, 132 | none found for decoy light lanes or prism-memory regions in an optical core, or decoy energy pockets | not found | the core and pockets |
| 127, 129, 131 | allow-lists and quarantine (public) | HIGH | tied to the marked list, enclosure and cable chambers |

##: passive ventilation (claims 133–138)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 133–138 | natural ventilation, stack effect, passive dampers, thermosiphons (public building and data-centre art) | HIGH | self-moving latch vents (75), suction-assisted stack (85), swirl outlet (108), pocket and foam linings (103, 95) |

##: nose-like inlets (claims 139–144)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 139–143 | electronic noses (sensor arrays), artificial cilia, fibrous filters, fluidic warming (public) | HIGH | combined in one inlet, with purge from the suction/pressure zones and light sensors, at the cable/zone/stack/battery inlets |
| 144 | thermal-aware job scheduling and data-centre sensing (public) | MED–HIGH | ties the nose, pocket, vent and battery readings to the bait layer and placement |

##: through-material power links (claims 145–150)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 145–150 | resonant magnetic coupling (Kurs et al., Science 317, 2007; WiTricity patents), Qi inductive charging (WPC), capacitive power transfer, rectennas, laser power beaming, ultrasonic through-metal-wall power | HIGH | short-gap links placed in and around the multi-chamber cable segments, rack boards, pockets and zones, with receivers feeding segment-local stores and pulse buffers under power caps and heat recovery |

##: unified cell (claims 151–155)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 151, 155 | US 12,679,564 (tileable compute and support tiles with local power, storage and cooling); US 7,511,959 (scalable computing pods); WO 2026/112151 (modular data-centre units with storage and cooling) | HIGH | one tile carrying the core lane, converter lane, chamber store, latch, zone, foam, pockets, swirl, nose inlet, power link and bait, folded back by scaling rules |
| 152 | US 12,575,040 (stackable hexagonal modules with cooling paths) | HIGH | hex tile carrying the element set |
| 153, 154 | scaling laws (textbook) | HIGH as rules | rules used to pick cell size per placement and to keep link coupling |

Full prior-art pass for all additions since: sections (materials/accelerator), (bait, 125–132), (ventilation, 133–138), (nose, 139–144), (wave power, 145–150) and (unified cell, 151–155) are all present in this file. Counsel should run a professional search before conversion.

##: energy compression and polarity (claims 156–160)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 156 | pulsed power (Marx generators, magnetic pulse compression), SMES, bipolar pulsing | HIGH | stores in the cable chamber segments and capsules, with polarity reversal through the diodes and flaps |
| 157 | gas-insulated (pressurized/SF6) equipment, Paschen | HIGH | fill in the chambers |
| 158 | superconducting lines | HIGH | in the cable |
| 159 | chirped pulse amplification/compression (Strickland and Mourou, 2018 Nobel) | HIGH | in the light lanes |
| 160 | — | not found | in the unified cell |

## –: breathable skins (claims 161–165) and making methods (10.26, no claims)

| Item | Closest art | Overlap | The difference |
|---|---|---|---|
| 161–165 | evaporative cooling; ePTFE breathable membranes; hydrogel evaporative cooling of batteries and electronics (research literature); breathable battery vents | HIGH | sweating skin with self-moving bimetal/SMA pores (75), condensate reuse, pocket reservoirs (103) on the units, cables and packs |
| 10.26 | additive manufacturing, lamination, printed coils, membrane coating | HIGH | the step order building the element set into one cell, with self-test by its own sensors; no claims per |

## additions (10.21 echo sensing; 10.26 making ideas)
- Echo ranging (radar, sonar, time-domain and spectral reflectometry): public, HIGH. Disclosure only, no claims.
- Fusing and welding of sections, laser cutting, obsidian blades, molding, self-replicating tooling: public, HIGH. Disclosure only.

##: data and power over waves, relays, hotspots, backhaul (claims 166–170)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 166, 170 | SWIPT (Varshney 2008; Grover & Sahai 2010) | HIGH | split feeds the segment-local stores; control layer sets the split within exposure caps |
| 167 | distributed antenna systems, small cells, mesh relays | HIGH | relays inside the chambered cable segments and unified cells |
| 168 | power over fiber, power-line communication, building entrance facilities, cellular and satellite backhaul | HIGH | one entry into the multi-chamber cable light lanes |
| 169 | RF energy harvesting (Powercast-type) | HIGH | powers the nose arrays and baits |

##: eye-like sensing (claims 171–175)

| Claim | Closest art | Overlap | The difference |
|---|---|---|---|
| 171 | artificial compound eyes (Song et al., Nature 497, 2013), polarization and multispectral cameras, uncooled IR, foveated imaging, irises, camera-window wipers and washers, machine-vision inspection | HIGH | combination placed on the light lanes, core, inlets and making line |
| 172 | back reflectors in photodetectors and solar cells | HIGH | behind the light-decoded core photodetectors |
| 173–175 | — | MED | latch iris and eyelid (75), tear film from breathable skin (161), test before tiling (151) |
