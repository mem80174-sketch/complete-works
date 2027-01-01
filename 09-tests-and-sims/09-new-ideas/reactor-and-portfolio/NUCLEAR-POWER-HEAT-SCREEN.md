# Nuclear power and heat as a site-level addition to the methods (PRIVATE)

CONFIDENTIAL — the project. Written 17 Nov 2026, about 2:32– (America/Los_Angeles) on the box only. **Nothing was filed, sent, uploaded, published or paid for.** Not legal, patent, tax, investment, or nuclear-safety advice. This is a **site / system-level screen only**, in this folder, per the D40 split and the 2:35 AM direction to keep nuclear separate.

**No weapons, enrichment, fuel-fabrication, reprocessing, core-physics, primary-coolant, or control-of-core details are included, and none should ever be added.** This file stays in `reactor-and-portfolio/`. Chip, claim and draft files may carry a **one-line pointer** only.

---

## Whose idea is what (read first)

**the direction (verbatim, 17 Nov 2026):**
[Chat quote omitted]

**the direction (verbatim, 17 Nov 2026):**
[Chat quote omitted]

Logged as the in `../IDEA-PRISM-OPTICAL-STACK.md`.

**What is the:**
- The idea of adding nuclear (fission or fusion, "whatever") as a **heat or power source** for the systems, as an addition to **the** methods (latch-predicted load and cooling, heat stores / ice or PCM buffers, running-hot loops, space radiator stack, site integration).
- Those methods themselves, already described in the chip work and in `REACTOR-CONCEPTS.md` (16 Nov 2026).

**What is not presented as the:** the specific reactor *types*, vendor classes, and loop hook-ups listed below. Those are **implementation options (review), pending the selection**. They are written as questions that can be choose, drop, or replace. They are not the inventions unless one is later selected and adopted.

---

## 0. Bottom line

- The earlier reactor and factory work is **intact**. It was never lost. Reactor material lives here: `REACTOR-CONCEPTS.md` (16 Nov 2026). Factory strategy lives in the chip report, `fresh-sim-2026-11-16/FRESH-SIM-REPORT.md` **§26** (packaging steps, latch-BIST yield, Intel NM / Amkor AZ / TSMC as the fast route, a new US plant as a ~4-year / ~$2 B-class option). This screen does not repeat or move the factory work.
- Nuclear can help **the systems at the site**, mainly as **firm electrical power** and, in some cases, as **useful heat**. It does not raise the 16.8× Vera Rubin rack figure. It is a plant / campus choice, not a chip speed-up.
- Best near-term fit among the options below, if required one: an Earth campus that buys or sits next to **firm nuclear electricity**, with **the** latch-predicted load, warm liquid loop, and ice / PCM buffer taking the swings so the plant can run flat. That idea was already the strongest commercial fit in `REACTOR-CONCEPTS.md` §R5 (Wellspring + Cold-Core). This screen does not invent a new reactor.
- Space: a fission surface-power unit can run a **small** node through the lunar night; the 960 m²/MW radiator figure still applies to **chip-loop heat rejection** and is not replaced by the power source. Radioisotope heaters / RTGs can keep a small package warm; they are not a MW-class power plant.
- Fusion is a **far-future concept only** (labeled). No date, and no TB/s or × figures.
- **Do not add nuclear wording to any claim or draft file.** Whether a later filing should say only a generic "power source may include nuclear" line, or something reactor-specific, is a **counsel question**. Reactor-specific ideas, if kept, belong in a **separate** filing in this portfolio, and trigger the AEA 180-day / DOE and Part 810 flags already written in `REACTOR-CONCEPTS.md` §1.

---

## 1. Scope and legal flags (unchanged)

Copied in short form from `REACTOR-CONCEPTS.md` §1, still current:

| Flag | Practical meaning |
|---|---|
| **AEA §151(c)–(d)** (42 U.S.C. 2181) | An invention useful in the production or use of special nuclear material or atomic energy must be reported to DOE within **180 days**, unless it is in a US patent application filed in that time. |
| **10 CFR Part 810** | Sharing technology for items in or attached to the reactor vessel, equipment that controls core power, or primary coolant with foreign persons or countries is restricted. Balance-of-plant items (campus heat reuse, stores, data-centre ties) are mostly outside that scope, but counsel should confirm. |
| **Invention Secrecy Act** (35 U.S.C. 181) | Atomic-energy applications are referred to DOE. A secrecy order is unlikely for civilian site-integration concepts, but possible. |
| **NRC licensing** | The vendor or plant owner licenses the reactor, not a component or campus-integration inventor. |
| **D40 / 2:35 AM split** | Keep reactor material in its own filing and in this folder. Do not fold it into the chip application. |

This screen stays on the **balance-of-plant / campus** side: electricity in, useful heat in or out, stores, the loops, radiators, and availability. No core design.

---

## 2. Questions for project (implementation options — review, pending the selection)

Please choose, drop, or replace any of these. None of the type names or hook-ups below are claimed as the.

**Earth campus — power**

1. Do you want an Earth campus that takes **firm electricity** from a **NuScale-class SMR** (public anchor: about 77 MWe per module, multi-module plant; NRC design certification / standard design approval exists; first US commercial plant not yet built)? Grid PPA or an adjacent plant are both plant-owner decisions, not yours to license as a reactor.
2. Do you want a smaller or remote site fed by an **eVinci-class microreactor** (public anchor: about 5 MWe from a 15 MWt class unit, factory-built, targeted commercial deployment around 2029; not yet a licensed operating plant)?
3. Do you want **electricity plus higher-temperature process heat** from an **Xe-100-class** high-temperature gas-cooled module (public anchor: about 80 MWe / 200 MWt per module, steam about 565 °C in vendor materials; Amazon / Energy Northwest and Amazon / AEP projects aimed at the 2030s)?

**Earth campus — heat and the loop**

4. Do you want **rejected plant heat** fed into **your** heat / power loop, ice or PCM buffers, and running-hot towers? Honest limit already in `REACTOR-CONCEPTS.md`: ordinary PWR-class condenser heat is about **35 °C**, too cold to help much. A better pairing is **your warm ~45 °C liquid loop** so the hall needs almost no chiller, plus your stores to take peaks, while the plant runs flat. Higher-temperature process heat (option 3) is a different hook-up if you want it.

**Space**

5. For a space or surface node, do you want **fission surface power in the NASA FSP ~40 kWe class** as the site's electrical supply (government and contractor concept studies; not a flown power station)?
6. For a **very small** node, do you want a **Kilopower-class** 1–10 kWe unit (KRUSTY ground demonstration of the 1 kWe class, NASA / DOE, 2018)?
7. For keep-warm and tiny always-on power, do you want **flight-qualified radioisotope heater / RTG units** already used on NASA missions (public MMRTG class: about **110 We** and about **2 kWth** per unit at the start of life)?

**Far future**

8. Do you want **fusion** kept only as a **labeled far-future concept** (no date, no invented TB/s or ×), as a possible later firm-power source once a plant exists — and not as a near-term campus pick?

If you pick none of 1–3, the default is: your halls still take ordinary grid or on-site gas / solar / geothermal, and your methods (stores, predictive load, warm loop, radiators) stay as they are.

---

## 3. How this would attach to *the* methods (if the owner selects an option)

These attachments use methods that are already the. They do not depend on inventing a reactor.

- **Latch-predicted load and cooling** pre-ramps CDUs, pumps and (if used) export / import before a burst, so a flat-running plant is not asked to chase chip spikes.
- **Ice / PCM / electrical buffers** (Cold-Core style, already screened) absorb hours-scale swings. They must never be credited as a reactor's ultimate heat sink.
- **Running-hot towers** at a ~45–60 °C loop (the 85 °C memory limit still rules) cut or remove chillers and can send low-grade heat to district use where a buyer exists.
- **Space radiator** with sunshade / OSR: the already-modelled **960 m²/MW at 45 °C (−40 % vs a plain panel)** is the chip-loop reject area. A nuclear power source does **not** replace that area. It only powers the node. Arithmetic on that figure is below.

Nothing in this list changes the commercial **16.8×** rack result.

---

## 4. Case-by-case verdicts

Confidence on cost and date figures is **public-source, not a model of the chips**. Ranges are wide because no US commercial SMR is operating yet.

### 4.1 Earth — NuScale-class SMR as campus / adjacent power

| | |
|---|---|
| **What it could do for the owner** | Firm electricity for a multi-MW to hundreds-of-MW campus. One 77 MWe module is in the same size class as tens of the 1 MW racks. The stores and predictive load are the useful addition. |
| **Cost / availability (public)** | FOAK costs on the cancelled Idaho Carbon Free Power Project rose to about **$20,139/kW** and the project was cancelled in 2023 (widely reported; later reviews cite that figure). Vendor / earlier targets around **$5,100/kW** nth-of-a-kind are **unproven**. EIA AEO2026 "advanced nuclear" LCOE for plants entering service in 2031: about **$110.87/MWh** before tax credit, **$87.81/MWh** with credit (2025 dollars). Capacity factor assumed ~90 %. First US commercial module is not on the grid; 2030s is the realistic window for data-centre PPAs, not the 2028–29 first chip hardware. |
| **Area** | A typical large US nuclear site is about **1–1.3 square miles per 1,000 MWe** (DOE / NEI public figures, ~0.8 acre/MW). An SMR campus should be smaller per MW than a solar field, but exact VOYGR site area is a vendor / license matter, not modelled here. |
| **Verdict** | **KEEP** as a *site power option that can be choose*, not as a chip product and not as the reactor. Too late and too dear to be the plan for 2028–29 first hardware; useful for later halls if a plant or PPA exists. |

### 4.2 Earth — eVinci-class microreactor

| | |
|---|---|
| **What it could do for the owner** | About **5 MWe** class, factory-built, small site (vendor materials: on the order of **< 2–3 acres**). Could serve a small or remote hall (a handful of 1 MW racks), or a rugged / defence site, if and when a unit is licensed and shipped. Targeted commercial window around **2029** (IAEA ARIS / vendor timeline); still a first-of-a-kind. |
| **Cost** | Public figures conflict and are not a completed plant: vendor "project value" talk in 2026 materials on the order of **$0.2–0.5 B per unit** sold (about **$40,000–100,000/kW** if taken at 5 MWe — treat as a wide, unverified band). Do not treat a lower "$25–30 million" press figure as a proven overnight cost. |
| **Verdict** | **KEEP** as a *small-site / remote option that can be choose*. Not a fit for a 100 MW campus. Cost is too uncertain to headline. |

### 4.3 Earth — Xe-100-class electricity + process heat

| | |
|---|---|
| **What it could do for the owner** | About **80 MWe / 200 MWt** per module; vendor steam around **565 °C**, which is far hotter than the chip loop needs. Could supply electricity and, if required it, a separate high-temperature process-heat stream (not required for the chips). Amazon-linked US projects (Washington Cascade; Indiana exploration) are aimed at the **2030s**, first 320 MWe blocks, option to 960 MWe. Vendor materials cite **~95 %** design availability. |
| **Cost** | No completed US plant; treat cost as in the same "FOAK nuclear, high and uncertain" band as other SMRs until a published EPC number exists. |
| **Verdict** | **KEEP** as a *power + optional process-heat option that can be choose*. The high-temperature hook-up is only useful if the owner actually wants process heat; the chips prefer the warm ~45 °C loop either way. |

### 4.4 Earth — rejected plant heat into the loop, stores, and running-hot towers

| | |
|---|---|
| **What it could do for the owner** | Already screened in `REACTOR-CONCEPTS.md` §R5: condenser-grade heat at ~35 °C is a weak chiller source; **the warm loop** is the better move; ice buffer (~650 t of ice for 10 MW cooling over 6 h, estimate already on file) lets the plant stay flat. |
| **Verdict** | **KEEP** the *pairing of the loop and stores with a flat plant*. **Do not** sell "reactor waste heat makes the chips faster" — it does not raise 16.8×. **DROP** any plan that depends on pulling a lot of useful cooling from ~35 °C condenser heat. |

### 4.5 Space — NASA FSP ~40 kWe class

| | |
|---|---|
| **What it could do for the owner** | About **40 kWe** net in NASA concept studies (2023 Phase 1; government reference design). That can power a **small** space or surface node (the edge card is about 1.1 kW; a 40 kWe bus is tens of those, **not** a 1 MW hall). |
| **Radiator (the 960 m²/MW)** | The power source does not remove chip-loop radiators. Arithmetic only, on the already-modelled 960 m²/MW at 45 °C: **40 kWe of IT ≈ 0.040 MW × 960 = 38 m²** of the chip-loop radiator, plus whatever reject area the power unit needs for *its own* conversion (not modelled here, not the figure). Idle / night survival is a different problem (see heaters). |
| **Verdict** | **KEEP** as a *small-node space power option that can be choose*. **DROP** as a way to run a MW-class orbital hall unless a much larger surface-power unit exists. |

### 4.6 Space — Kilopower-class 1–10 kWe

| | |
|---|---|
| **What it could do for the owner** | Public class: **1–10 kWe**, KRUSTY demonstrated the **1 kWe** class (NASA / DOE, 2018). Enough for a very small node (the 143 W small device, or a few edge-class cards), not a rack. |
| **Radiator** | Same rule: 1 kWe of IT ≈ **0.96 m²** of the 960 m²/MW chip-loop area (arithmetic only). |
| **Verdict** | **KEEP** as a *tiny-node space option that can be choose*. **DROP** for anything at tray or rack scale. |

### 4.7 Space — RTG / radioisotope heaters (keep-warm)

| | |
|---|---|
| **What it could do for the owner** | Flight-qualified units already used on NASA missions. Public MMRTG class: about **110 We** and about **2 kWth** per unit at the start of life (NASA fact sheet). Useful as **keep-warm** and tiny always-on power through a long night; **not** a compute power plant (you'd need thousands of units to reach a MW, which is not a real plan). |
| **Radiator** | Does **not** cut the 960 m²/MW figure when the package is computing (you are rejecting heat, not adding it). At idle in the cold, about 2 kWth of unit waste heat can offset heaters on a small package. No new chip TB/s. |
| **Verdict** | **KEEP** as a *keep-warm / tiny-power option that can be choose* for small space hardware. **DROP** as a hall power source. |

### 4.8 Fusion — far-future concept only

| | |
|---|---|
| **What it could do for the owner** | If a commercial fusion plant ever exists, it would be another **firm electricity** source for the same campus hook-up as option 1 (the stores and predictive load still do the swing-absorption). There is **no** operable commercial fusion plant to cost, site, or date for the 2028–36 hardware plan. |
| **Verdict** | **KEEP** as a **labeled far-future concept only**. **DROP** as a near-term or dated site pick. **No TB/s, kW, or × figures** are given, and none should be invented. |

---

## 5. Comparison vs gas, solar + battery, and geothermal (public sources)

Figures are **public levelized or capital costs**, not a model of the racks. They answer "what does a MW of firm or energy-equivalent campus power cost and how much land and uptime does it take?", not "what does the package cost."

| Source (Earth campus electricity) | Indicative cost | Typical availability / capacity factor | Land (order of magnitude) | When it can actually show up | Notes |
|---|---|---|---|---|---|
| **Combined-cycle gas** | EIA AEO2026, 2031 online, 2025 $: **$77.46/MWh** at the modelled ~40 % CF case; about **$55.51/MWh** in the high-CF (~87 %) side case. Lazard 2026 unsubsidized CC: about **$51–129/MWh**. | High when permitted to run as firm (80–90 % class is normal for CC). | Small plant site; fuel is off-site. | Already available; often the default new firm power today. | Fastest firm option. Not carbon-free. |
| **Solar PV + battery** | EIA AEO2026 solar PV **$58.33/MWh** (2025 $, 2031; ~27 % CF in that table). Battery LCOS **$152.61/MWh** with tax credit ($190.45 before). Lazard 2026 solar-plus-storage unsubsidized **$61–156/MWh**. | Solar alone is intermittent (~25–30 % CF in that EIA table). A 4-hour battery does not make a 24/7 AI hall firm without a large overbuild or another firm source. | NREL (2013): about **7.3 acres/MWac** direct, **8.9 acres/MWac** total, US utility PV average. Later plants can be denser; treat as a few to ~9 acres/MW, and more once you overbuild + store for firmness. | Already available. | Cheap energy, not automatically cheap *firm* energy. |
| **Geothermal** | EIA AEO2026: **$48.69/MWh** before tax credit, **$40.38/MWh** with credit (2025 $, ~90 % CF). Lazard 2026 unsubsidized **$67–111/MWh**. | Firm, high CF (~90 % in the EIA table). | Site-specific; needs the right resource. | Available where the resource is; not everywhere. | Strong firm, clean comparator where it exists. |
| **Advanced nuclear (class, not a named hook-up)** | EIA AEO2026: **$110.87/MWh** before credit, **$87.81/MWh** with credit (~90 % CF). FOAK SMR capital has been **~$20,000/kW** on a cancelled project vs unproven **~$5,000/kW** NOAK targets. | Design intent is firm, high 90 % class availability. | DOE / NEI: on the order of **~1 square mile per 1,000 MWe** for a typical large US site (~0.8 acre/MW), much less land than firm-equivalent solar+storage. | 2030s for new SMRs in the US, not 2028. | Firm and compact; first units are late and costly. |

**Reading for project:** if the question is "what can power a hall in 2028–29?", gas (or the existing grid) and, where it fits, geothermal or solar-plus-storage *plus a firm backup* are what actually exist. If the question is "what firm, compact, low-carbon plant should a later campus sit next to?", nuclear is a real option — and **the** methods (stores, predictive load, warm loop) are what make that plant easier to live with. Nuclear is not cheaper than gas or geothermal on today's public LCOE tables, and it is not available as soon as they are.

---

## 6. Counsel questions (do not act on these in chip files)

- Should any later *chip* specification say only a generic line such as "the site power source may include nuclear", or say nothing? **Do not add that line to a claim or draft file unless counsel says so.**
- If the owner selects a reactor-specific or plant-integration idea, it belongs in a **separate** provisional in this portfolio, with the 180-day AEA clock and Part 810 in mind (`REACTOR-CONCEPTS.md` §1 and §5).
- Inventorship: the idea is the addition of nuclear heat/power to the methods; the numbered type/hook-up options in §2 are implementation options (review) until the owner selects them.

---

## 7. Sources (opened 17 Nov 2026 unless noted)

- `REACTOR-CONCEPTS.md` and `PORTFOLIO-RUNDOWN.md` in this folder (16 Nov 2026).
- NuScale VOYGR module size, NRC certification / 77 MWe approval, cancelled Idaho project cost escalation: nuscalepower.com; NRC; contemporaneous reporting and later reviews citing about $20,139/kW FOAK and the $9.3 B / 462 MWe budget (e.g. Wikipedia "NuScale Power" and secondary 2026 reviews). Treat FOAK cost as a cancelled-project data point, not a quote for a new plant.
- eVinci class 5 MWe / 15 MWt, ~2029 target, small site: IAEA ARIS status report; westinghousenuclear.com; Nuclear Engineering International profile.
- Xe-100 80 MWe / 200 MWt, ~565 °C steam, Amazon projects, ~95 % design availability: x-energy.com (Energy Northwest / Cascade); aboutamazon.com (19 Oct 2026 Indiana note); DatacenterDynamics write-ups.
- EIA, *Levelized Costs of New Generation Resources in the Annual Energy Outlook 2026*, plants entering service 2031, 2025 dollars: https://www.eia.gov/outlooks/aeo/electricity_generation/pdf/LCOE_report.pdf
- Lazard LCOE+ 2026 (v19.0), unsubsidized ranges, as compiled in public secondary tables.
- NREL, *Land-Use Requirements for Solar Power Plants in the United States* (2013), 7.3 / 8.9 acres per MWac: https://docs.nrel.gov/docs/fy13osti/56290.pdf
- DOE / NEI public nuclear land-use figures: about 1–1.3 square miles per 1,000 MWe.
- NASA FSP ~40 kWe concept studies: Mason et al., NETS 2025, NTRS 20250000841.
- Kilopower 1–10 kWe class; KRUSTY 1 kWe-class demonstration, 2018: NASA news release "Demonstration Proves Nuclear Fission System Can Provide Space Exploration Power"; NTRS KRUSTY papers.
- MMRTG class, ~110 We and ~2 kWth beginning of life: NASA MMRTG fact sheet, science.nasa.gov (updated fact sheet PDF).
- Radiator area 960 m²/MW at 45 °C: already in the chip report (§21 / §34); arithmetic here only. Not a new physics result.

---

Nothing in this file is a promise that a vendor will sell the owner a plant, or that a regulator will license one on the site. It is a screen so the owner can pick, drop, or replace the options in §2.

---

## Fields of use already described in this folder (high level only; no new features)

Added 17 November 2026, America/Los_Angeles (PT). This list names site-power uses already discussed in this folder. It does **not** add reactor-core, fuel, enrichment, weapons, or control-of-core detail. Those stay out. Defense-site and space-nuclear items are held for counsel and are **not** listed here. This folder stays separate from the chip provisional.

- Firm site electricity for a computing campus or hall.
- Small or remote computing-site electricity.
- Optional process heat at a site, alongside electricity.
- Pairing campus cooling loops and stores with a site power plant.

## Later methods applied only at site level (17 Nov 2026 PT)

project, asked that newer pieces be used to improve all inventions, and that they stay the. Nuclear stays in this folder only (the 2:35 AM and 17 Nov 2026 direction).

Site computers, cooling loops, or stores already described at a high level in this folder may use the already-described optical-memory computing package and later methods (hold-until-change storage, laser gating, a hybrid heat-plus-electrical pump, flood-gate environmental adaptation, and climate or sealed enclosures) as already written in the chip draft. This note does not add a reactor core, fuel, enrichment, weapons, plant-control, space-nuclear, or radioisotope design, and it does not mix nuclear subject matter into the chip provisional. Anything that would need a new nuclear mechanism is not added.

*Source:* 2:24 PM, 2:35 AM, and 17 Nov 2026.

## Scale range, site level only (17 Nov 2026)

project asked for smallest-to-largest scale on every invention. In this folder only, the already-described high-level uses run from small or remote computing-site electricity up to firm site electricity for a computing campus or hall, with optional process heat and pairing to campus cooling loops. No reactor-core, fuel, enrichment, weapons, space-nuclear, or radioisotope scale is added. This is not part of the chip provisional.

*Source:* 17 Nov 2026; nuclear kept separate (2:35 AM and).

## Tiers and chip selling generations at the site (17 Nov 2026)

Site computers already described at a high level in this folder may use the chip package at its five already-supported selling generations (Gen-1, Gen-2, Gen-2.5, Gen-3, Gen-4; Gen-5 stays concept-only) and in already-described Commercial, generic Military, or Private lines. This folder does not invent reactor-core generations, fuel, enrichment, weapons, or plant-control tiers. Nuclear stays out of the chip provisional.

*Source:* 17 Nov 2026, applied only as a place-of-use pointer.

