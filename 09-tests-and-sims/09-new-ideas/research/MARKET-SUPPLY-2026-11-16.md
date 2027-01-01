# Market, buyers, supply chain and trade research (private)

**For:** the project  
**Opened:** 16 November 2026, America/Los_Angeles (Pacific Time). All "opened" dates below are this date unless a source's own publication date is given.  
**Scope:** Public, free sources only. No paid downloads, no sign-ups, no spending, nobody contacted. Search queries used only generic industry terms (for example "co-packaged optics market," "glass substrate semiconductor packaging," "HBM supply share"). This file does **not** describe the methods and should not be posted or shared outside the private work folder.

**This is not a valuation, not legal advice, not export-control advice, and not a promise that any product will sell or any patent will license.** Figures from market-research firms often conflict and are frequently behind paywalls; only numbers visible on freely opened pages are used. Company forecasts and IPO-commissioned studies are labelled as such. Estimates and conflicts are marked. Nothing has been filed or sent.

**Internal context (not edited, not repeated here):**  
`../prism-concept/base-v6/BASE-v6.md`, `../improve-list/MASTER-IMPROVE-LIST.md`, `../LICENSING-FIELDS-AND-IDEAS.md`.

---

## How to read the numbers

- **Audited company revenue** (for example NVIDIA's reported data-centre sales) is treated as a hard public anchor.
- **Market-size forecasts** from research firms are treated as estimates. When two reputable sources disagree by a wide margin, both are shown and neither is treated as a fact.
- **Royalty rates** are comparables from other companies and surveys. They are not a quote for the work and are not a predicted income.
- **Supply-chain shares** move quarter to quarter. Shares given here are the latest freely reported figures, with the period named.
- **Trade and licensing rules change.** Counsel should re-check official primary sources before any filing, foreign filing, sale or licence discussion.

---

## 1. Market sizes and growth

### 1.1 AI accelerators and AI data-centre compute

Public forecasts for an "AI accelerator market" **conflict sharply**, and several popular report figures are too small to be consistent with audited company revenue.

**Hard public anchor.** NVIDIA reported record fiscal-2026 results (year ended 25 January 2026): total revenue **$215.9 billion** (up 65%), and fourth-quarter data-centre revenue **$62.3 billion** (up 75% year on year). Trade press covering the same release put full-year data-centre revenue at **$193.7 billion**, up 68% (NVIDIA Newsroom, 25 February 2026; Data Centre Dynamics, 25 February 2026). That is one company's data-centre segment, not the whole market, but it already exceeds many "global AI accelerator market" forecasts for 2030.

**Company / bank-style forecasts (estimates, broad definitions).** AMD CEO Lisa Su has said the AI accelerator market was about **$200 billion in 2025** and could reach **$1.4 trillion by 2030**, implying a ~45% CAGR (GamesBeat report of her keynote; also widely attributed to Bloomberg Intelligence). Treat this as a vendor/analyst outlook, not a measured market.

**Narrower research-firm figures (conflict with the revenue anchor).** The Business Research Company / Research and Markets "AI Accelerator Market Report 2026" projects growth to **$68.38 billion in 2030** at a 26.9% CAGR. That 2030 total is far below NVIDIA's already-reported FY2026 data-centre revenue, so this series is using a much narrower (or stale) definition and should **not** be used to size the opportunity.

**Custom AI ASICs are a second demand wave.** Counterpoint and trade press reported that custom AI-server compute ASIC shipments are expected to triple by 2027 as Google TPU, Amazon Trainium, Meta MTIA and Microsoft Maia programmes grow. One 2026 industry recap put 2026 unit estimates on the order of ~3.3 million Google TPU, ~1.5 million AWS Trainium, ~600,000 Meta and ~330,000 Microsoft Maia units (Insightology / similar secondary recaps; **estimate, not official company figures**). This matters because ASIC buyers (hyperscalers and their chip partners Broadcom and Marvell) are a distinct licensee set from NVIDIA and AMD.

**WSTS backdrop.** SK hynix's 5 January 2026 market outlook, citing World Semiconductor Trade Statistics, said the global semiconductor market is projected at about **$975 billion in 2026**, up more than 25%, with the memory segment growing about 30%. Some firms estimated the 2026 memory market above **$440 billion**. These are industry forecasts, not an addressable-market figure for one invention.

**Implication:** The relevant money is in AI training/inference packages, HBM, and the optical and packaging stack around them. Use NVIDIA's reported data-centre revenue plus HBM and optics figures below, not the $68 billion "AI accelerator" report, when thinking about licence or product scale.

### 1.2 Co-packaged optics and silicon photonics

Definitions differ. Some figures are **CPO only**, some are **CPO + near-packaged optics (NPO)**, and some are the broader **silicon-photonics** component market. The ranges are very wide.

| What is being counted | Recent / 2026 figure | Later figure | Source (opened 16 Nov 2026 PT) |
|---|---|---|---|
| CPO only (Grand View Research) | $138.6 million (2025); **$172.8 million (2026)** | **$1.22 billion by 2033**, 32.2% CAGR from 2026 | Grand View Research CPO market report page |
| CPO only (Yole, as cited by CIOE) | ~$46 million (2024) | **$8.1 billion by 2030**, 137% CAGR | CIOE English brief, 10 June 2026, citing Yole |
| CPO + NPO (TrendForce) | ~$100 million (2025) | **over $39 billion by 2030**, acceleration 2028-2029 | TrendForce press release, 15 June 2026 |
| Silicon photonics (The Business Research Company) | $2.84 billion (2025); **$3.55 billion (2026)** | **$8.77 billion by 2030**, 25.4% CAGR | TBRC silicon-photonics report page |
| Optical chips in transceivers / LPO / CPO (LightCounting, Nov 2025 note) | $1.7 billion (2024); SiPh about one-third | **over $5 billion in 2030**; SiPh share rising from ~30% (2025) to ~60% (2030) | LightCounting, "Silicon Photonics is a must have technology," updated Nov 2025 |

North America was 45.0% of Grand View's 2025 CPO market; silicon photonics was 86.7% of that CPO architecture mix. Broadcom's third-generation CPO (200G/lane, announced May 2025) and NVIDIA's silicon-photonics switch roadmap (Quantum-X / Spectrum-X Photonics) are the public commercial anchors. LightCounting (May 2025, updated Nov 2025) cautioned that Meta and Microsoft want an open CPO ecosystem, while early products will be proprietary, which slows hyperscaler adoption unless a multi-vendor path exists.

**Estimate / caution:** Do not treat $39 billion (TrendForce, CPO+NPO, 2030) and $1.22 billion (Grand View, CPO only, 2033) as the same market. The honest statement is: CPO is still early in 2025-2026 (hundreds of millions of dollars), and serious houses expect a steep ramp in the late 2020s, but the 2030 totals differ by more than an order of magnitude depending on whether NPO and system content are included.

### 1.3 Optical interconnect (data-centre / AI cluster optics)

| Series | Recent | 2030 | Notes and source |
|---|---|---|---|
| Data-centre optical interconnect (CIC, commissioned by Yuanjie Semiconductors for a Hong Kong IPO; draws on LightCounting and interviews) | **$13.7 billion (2024)** | **$144.4 billion**, 48.1% CAGR; silicon photonics **63.7%** of 2030 revenue (~$91.9 billion) | Tom's Hardware, 17 August 2026. **IPO-commissioned — treat as an estimate with an interest.** Growth is back-loaded after 2027. 1.6T is projected as the largest speed tier (~$65.6 billion); 3.2T appears from 2027 (~$44.5 billion). Scale-out is the largest use-case by 2030 revenue (~$64.5 billion); scale-up grows fastest off a near-zero base (~$32.1 billion). |
| Global optical interconnects (LightCounting, as cited in a 2026 HKEX filing industry overview) | **$24.8 billion (2025)**; datacom $19.4 billion | **$111.0 billion**, 31.6% CAGR from 2026-2030; datacom **$98.6 billion**, 33.8% CAGR | HKEX industry-overview extract, 30 July 2026 filing |
| Pluggable transceivers (TrendForce) | — | still nearly **$26 billion in 2030** | TrendForce, 15 June 2026. Pluggables do not disappear when CPO/NPO grows. |
| Data-centre interconnect / DCI, a narrower long-haul and campus-to-campus market (TBRC / Research and Markets) | — | **$29.85 billion in 2030**, 14.2% CAGR | Research and Markets DCI report 2026 page. This is **not** in-rack AI optics. |

Tom's Hardware also reported that over the prior year the industry had put more than **$15 billion** into CPO, photonic chips, high-speed modules and fibre, including NVIDIA investments of **$2 billion each** into Coherent and Lumentum (with purchase commitments), **$2 billion** into Marvell, and a **$500 million** warrant/commitment structure with Corning; Marvell closed a **$3.25 billion** acquisition of Celestial AI; Ayar Labs raised **$500 million** at a reported ~$3.75 billion valuation. These are capital-flow facts, not market-size forecasts, and they show that large buyers are locking up lasers, fibre and photonic IP rather than waiting for a spot market.

**Implication:** In-rack and package-level optical links (scale-up) are the fastest-growing slice, which is the slice a package-and-tray optical design would sit in. Pluggables remain a large 2030 business, so a product line that can also ride standard optics (the already-chosen alternate board-link embodiment) still has a market.

### 1.4 Glass substrates for semiconductor packaging

**Status first, then dollars.** As of late August 2026, glass-core substrates were **still not in a single commercial product**, despite years of promotion (Tom's Hardware, 27 August 2026). Absolics (SKC) samples from Covington, Georgia, were in package-level reliability evaluation in Taiwan, with results possible before year-end 2026, and a mass-production target of **end of 2026**. Samsung Electro-Mechanics' GLASEM joint venture with Dongwoo Fine-Chem (Sumitomo Chemical) targets first production in **H2 2027**. Intel's own deployment is pointed at around **2030**, with a shift toward licensing patents and showing demo vehicles. TSMC's panel-level CoPoS line is aimed at pilot production in 2027 and mass production in H2 2028; glass in that platform was "under review, not committed," with commercial-scale glass-core at TSMC often placed after 2030. Japan's Dai Nippon Printing targeted full mass production in fiscal 2028; LG Innotek targeted 2027-2028. Every public timeline in this segment has slipped at least once.

**Market-size figures conflict and some look too large for a market with no commercial product yet.**

- Meticulous Research (report sales page): glass-core substrates **$0.95 billion (2025)**, **$1.3 billion (2026)**, **$14.2 billion by 2036**, 27.0% CAGR. Given the lack of commercial products in 2025-2026, this 2025-2026 "market" is either much broader than production substrates, or is a projection, or both. **Use with caution.**
- IDTechEx, cited by MIT Technology Review (13 March 2026): semiconductor market for glass from **$1 billion in 2025** to as much as **$4.4 billion by 2036**.
- SEMI and Global Net Corp. (May 2026, cited by Meticulous and Tom's Hardware): limited-volume production around **2028** in selected high-performance uses; **67.2% CAGR from 2028 to 2040**; a potential ~**$13 billion** opportunity by 2040 in their average scenario.
- Yole, cited by Tom's Hardware: advanced IC substrate market **$31 billion by 2030**, with glass cores among the drivers (glass is only a part of that total).
- Mordor Intelligence "glass substrates" **$7.42 billion (2026)** to **$9.01 billion (2031)** at 3.96% CAGR is a **broad** glass-substrate market (displays and other uses), not the semiconductor-core niche. Do not use it as a packaging-substrate size.

Absolics Phase 1 capacity is **12,000 m2 per year**, enough for a Georgia Tech engineer's estimate of **2-3 million** H100-sized packages (MIT Technology Review, 13 March 2026; Tom's Hardware, 27 August 2026). The plant is a ~$600 million facility with up to **$75 million** in CHIPS direct funding (NIST / Commerce). Early production-run breakage was reported during testing (MIT Technology Review, cited by Tom's Hardware). Yield and edge-cracking remain open manufacturing risks.

**Implication:** Glass is the preferred base in the private design work, but it is still in qualification. A cheapest / fastest-to-make tier cannot assume qualified glass volume in 2026-2027. The already-chosen plan to **claim all three bases** (glass, large silicon photonic interposer for breadth only, and bridge-based / organic) is consistent with this public timeline.

### 1.5 Data-centre power and cooling

**Electricity (IEA, official).** The IEA's April 2025 *Energy and AI* report put global data-centre electricity at about **415 TWh in 2024** (~1.5% of world electricity), doubling to about **945 TWh by 2030** in the Base Case (~3% of world electricity). The follow-on April 2026 *Key Questions on Energy and AI* update said demand grew **17% in 2025**, AI-focused sites grew **50% in 2025**, and consumption is set to **double by 2030**, with AI-focused sites set to **triple**. Secondary summaries of that 2026 report give **485 TWh in 2025** and about **950 TWh in 2030**, with AI-focused sites around **465 TWh in 2030**. The United States, China and Europe remain the largest regional loads; the US and China account for nearly 80% of growth to 2030. Five large technology companies' capex exceeded **$400 billion in 2025** and was expected to rise another **75% in 2026**. Bottlenecks include turbines, transformers, advanced chips, grid connections and permitting. On-site batteries are becoming critical because AI loads swing rapidly. Conditional offtake for small modular reactors grew from 25 GW at end-2024 to 45 GW by the 2026 report. Waste heat from liquid cooling is typically **45-70 C**, which is in the range where reuse becomes more economic (IEA 4E / EDNA liquid-cooling report, February 2026). That report also estimated liquid cooling can cut overall data-centre energy use on the order of **10-21%** (up to 8% from server fans, 30-40% from the cooling plant).

**Cooling equipment market (research firms, figures conflict).**

- Research and Markets / TBRC: data-centre liquid cooling **$5.11 billion (2025)** to **$6.44 billion (2026)** to **$16.32 billion (2030)**, ~26% CAGR (report pages opened 16 Nov 2026). A February 2026 GlobeNewswire summary of a similar 2026 report gave **$16.16 billion by 2030**.
- McKinsey (24 September 2025): total data-centre cooling **$40-45 billion by 2030**, of which liquid cooling **$15-20 billion**.
- Earlier figures already logged in the improve-list sources (PR Newswire "$29.5 billion by 2033," Mordor) also conflict. **Do not pick one.**

**Implication:** Power, cooling and heat-reuse are first-order buying criteria, not side features. An activity-driven control story for regulators, coolant and storage lines up with what operators and the IEA say they need (fast load swings, batteries, heat reuse at ~45 C). The already-chosen Commercial 45 C heat-reuse loop sits on that public temperature band. This supports a mid and top tier that includes the rack control ladder, and it supports licensing into cooling and power-island uses as a separate filing family (already on the cheap-first map), not as a reason to overload the chip provisional.

---

## 2. Likely buyers and licensees, and how they take IP

Nobody below has been contacted. This is a map of who buys or builds the relevant stack, and how they usually obtain technology, based on public behaviour.

### 2.1 Who would actually need this class of technology

Grouped by role, not by any outreach plan.

**Accelerator and switch chip vendors (highest strategic fit).**  
NVIDIA, AMD, Intel, Broadcom, Marvell, and custom-ASIC programmes at Google, Amazon, Microsoft and Meta. These parties already spend on CPO, photonic fabric, glass evaluation and advanced packaging. They are also the parties most able to pay for a licence — and the hardest to approach as a solo inventor without filed claims and a demonstration.

**Foundries and OSATs (manufacturing partners, sometimes licensees of process or substrate IP).**  
TSMC (CoWoS, COUPE silicon photonics, CoPoS panel line), Intel Foundry, GlobalFoundries (US silicon photonics and the first US silicon-interposer source under a 2026 CHIPS amendment), Samsung, ASE / SPIL, Amkor, and later Rapidus (Japan, studying panel-level packaging). Foundries usually do not "license an invention into their process book" from an individual. They take customer-owned IP into a process, or they license or co-develop process technology with materials and equipment firms.

**Photonics and materials firms (more realistic early licensees or partners).**  
Lightmatter, Ayar Labs and similar optical-I/O firms; laser firms Coherent and Lumentum; fibre and glass firms Corning, AGC, SCHOTT, Nippon Electric Glass; glass-core makers Absolics, Samsung Electro-Mechanics, LG Innotek, Dai Nippon Printing, Toppan. These firms already buy or license process IP (see Intel's glass-patent licensing, below) and are natural homes for substrate, waveguide, attach and related know-how. They are also acquisition targets (Marvell-Celestial AI; AMD's acquisition of Enosemi to speed CPO work, reported by LightCounting).

**Hyperscalers and cloud operators (end buyers; sometimes licensors of open specs, rarely of unsolicited patents).**  
Microsoft, Meta, Amazon, Google, and in China Alibaba and Tencent (see the trade-rules section before any China path). Publicly they are funding open interconnect efforts: OCI-MSA (Meta, Microsoft and others) and, for Chinese operators, NPO work through the Open Data Center Committee. Amazon has been reported as working with STMicroelectronics on NPO. They also make long-term fibre and laser commitments (Corning has been reported as receiving investment or long-term commitments from Meta, NVIDIA and Amazon — TrendForce, 15 June 2026). A hyperscaler is more likely to pull a technology in through a chip vendor or an open MSA than to sign an unsolicited inventor licence.

**Systems, cooling and power firms (for the rack-control and heat-reuse slice).**  
Liquid-cooling vendors, CDU and rack-power firms, and campus energy developers. This is a different licence field from the package itself and is already staged on the separate NP-4 / harsh-environment map.

### 2.2 How these parties typically license or buy IP

Public patterns, not a prediction of what they would offer project.

1. **Acquire the company.** The current default in photonics. Examples: Marvell's $3.25 billion purchase of Celestial AI; AMD's purchase of Enosemi; earlier Cisco / Intel / Broadcom optical acquisitions. This path needs a company, employees and usually a prototype. It is not a typical solo-inventor outcome.
2. **Standard-essential or de-facto-standard licence (Arm model).** Up-front architecture or use licence, then a running royalty on the chip's average selling price. Arm's CEO has said Armv8 CPU IP is on the order of **2.5-3% of ASP**, Armv9 about **5% of ASP**, and Arm Compute Subsystems about **10% of ASP** (EE Times report of the FY2026 Q1 earnings call, 31 July 2025). Arm also sells many CSS licences to a small number of companies (16 CSS licences to 10 companies as of that call). This model exists because Arm is the instruction-set standard. **It is not a realistic comparable for a single optical-package invention.**
3. **Interface / memory / high-speed patent portfolio (Rambus model).** A closer structural comparable: a specialised high-speed interface patent and product-IP business licensed to memory and SoC firms. Historical public rates include about **1.5% of net sales** on certain DDR/GDDR generations in an older settlement, and a NVIDIA licence that used **1% (SDR) / 2% (other memory controllers)** (public historical agreements; not current rate cards). Rambus no longer publishes a current percentage rate card in the 2026 materials opened here. In the first nine months of 2026 it reported **$230.9 million of royalties** out of **$605.9 million** total revenue (~38% of sales), and those royalties mix patent licences with Silicon IP technology licences (Rambus Q3 2026 10-Q / earnings). Licences are often fixed-fee, minimums, or sales-based, for terms of one to ten years. **Estimate only:** a granted, well-written interface patent family in this style has sometimes been licensed in a **low-single-digit percent of a narrow royalty base**, or as a portfolio lump sum. That is a historical pattern, not a quote.
4. **SEP / cellular portfolio (Qualcomm model).** Qualcomm's public 5G handset programme has offered **3.25% of net selling price** for a cellular-SEP-only licence and **5%** for a broader portfolio, with per-device caps (Qualcomm 5G handset licensing programme PDF). This is a standard-essential phone portfolio. **Poor comparable** for a non-SEP optical package.
5. **High-tech "deals that happened" survey.** Licensing Executives Society 2021 High-Tech royalty survey (already cited in `../LICENSING-FIELDS-AND-IDEAS.md`): average **4.82%**, median **4.75%**; patent-only deals averaged **3.77%**. These are averages across signed deals with many different royalty bases. They are not a market-clearing rate for an unproven, ungranted idea.
6. **Process and materials licensing (Intel glass model).** Trade press reported in August 2025 that Intel began **licensing glass-substrate patents** to materials and substrate firms, moving from "make it all inside" toward external supply plus royalties (TrendForce, 22 August 2025; ET News). In 2026 Intel has also discussed packaging collaborations (including a reported MoU path with Lens Technology). This is a relevant model for **substrate and process claims**, and a reminder that the glass-core field is already being licensed by a large incumbent. Claims in this area should stay tied to the methods, not to "a glass interposer" alone (already the private prior-art note).
7. **Foundry / OSAT services.** The customer brings the design; the factory sells wafers or assembly. IP flows under a customer-owned-tooling and NDA structure, not a royalty on the foundry's revenue. A licence, if any, would sit with the chip vendor who is the foundry's customer.
8. **Unsolicited inventor submissions.** Large chip and cloud firms generally do not accept unsolicited ideas, or they accept them only under terms that can weaken later claims. The earlier licensing note already recorded how steep consumer-product funnels are (~0.2-0.4% of submissions). For AI packaging and photonics, the bar is at least as high and usually requires a **filed (better: allowed) claim** plus a lab demonstration.

**Practical reading for pricing talks (estimate, not advice):**  
If a licence is ever discussed, the royalty base should be narrow — the licensed package, optical engine, or licensed feature — not the full GPU or rack ASP. Arm-like 5-10% of a whole-chip ASP is the wrong starting point and would likely be rejected. A more defensible public comparable band is **Rambus-style low-single-digit percent of a narrow base, or a fixed annual fee plus a smaller running royalty**, after claims are filed and preferably after a demo. Up-front money, if any, is not predictable from public comps for a solo inventor in this field; the earlier note already recorded that many consumer licences pay little or no advance. Most patents still earn nothing.

**Not found this pass:** a public, recent licence for a solo inventor's optical-memory or optical-interconnect concept; current (2026) Rambus percentage rates; any official NVIDIA or TSMC "we license unsolicited packaging patents at X%" rate card. Those absences are themselves information: this would be a negotiated, relationship-driven deal, not a posted price list.

### 2.3 Who is already crowding the field (licence and filing relevance)

Public, already-known product classes — not a claim that they anticipate the methods:

- Optical interposers and photonic fabric: Lightmatter Passage; Celestial AI / Marvell Photonic Fabric; Ayar Labs optical I/O.
- Glass-core substrates: Intel, Absolics, Samsung Electro-Mechanics, LG Innotek, DNP, Toppan, NEG; Corning glass and co-packaged-optics attach.
- Foundry silicon photonics: TSMC COUPE; Intel 300 mm InP-on-silicon (Intel has claimed a high-volume 300 mm InP silicon-photonics capability — TrendForce, 20 October 2026); GlobalFoundries; STMicroelectronics; Tower / OpenLight.
- CPO switches: Broadcom and NVIDIA.

**Filing implication (unchanged, reinforced):** claims on "an optical interposer" or "a glass core" alone are crowded and, in glass, may collide with Intel's licensing programme. Breadth should stay on the method combinations already listed in the private claim-group outline. The Intel licensing move also means a future glass-core product tier may need a **freedom-to-operate review** of Intel and other substrate patents, separate from the own filing.

---

## 3. Supply chain by country, and single-source risks

### 3.1 Glass cores and panel glass

| Player | Country of production / HQ | Public status (2026) |
|---|---|---|
| Absolics (SKC) | United States (Covington, Georgia); Korean parent | First dedicated plant; Phase 1 12,000 m2/year; CHIPS award up to $75 million; samples in qualification in Taiwan; mass-production target end-2026 (already slipped from 2024) |
| Samsung Electro-Mechanics / Dongwoo (GLASEM) | South Korea (Pyeongtaek / Sejong); Japanese chemical partner | JV 66/34; production target H2 2027 |
| LG Innotek | South Korea (Gumi) | Production target 2027-2028 |
| Intel | United States (demos incl. Rio Rancho, NM); licensing rather than volume making | Commercial deployment ~2030; patent licensing underway |
| Dai Nippon Printing, Toppan, Nippon Electric Glass, Rapidus (study) | Japan | Pilots 2026; DNP mass production target FY2028; Rapidus late 2020s study |
| TSMC CoPoS | Taiwan (Chiayi) | Panel line 2027 pilot, H2 2028 mass production; glass "under review" |
| Corning | United States (Canton, NY fused silica / ULE glass — CHIPS award up to $32 million, full production targeted 2029) | Materials and CPO attach (GlassBridge and related); long-term hyperscaler commitments reported |
| AGC, SCHOTT, HOYA, Ohara | Japan / Germany / Japan | Specialty glass suppliers |
| BOE and other Chinese display-derived programmes | China | Pilot sampling reported. Higher policy risk for a US-origin advanced design — see section 4 |

**Friendly alternates:** US (Absolics, Corning, Intel IP), Korea (SEMCO, LG Innotek), Japan (DNP, Toppan, NEG, AGC).  
**Single-source / timing risk:** There is **no qualified volume source today**. A preferred glass-core product is, for now, a single-path-in-time risk even though several countries are building plants. US production exists, which is good for a US-centric filing and for CHIPS-aligned partners, but it is one plant still in reliability testing, and early runs had breakage.

### 3.2 Silicon photonics (the light tiles and engines)

- **Taiwan:** TSMC is the lead foundry for NVIDIA and Broadcom CPO engines (COUPE). This is the centre of gravity for leading-edge photonic engines attached to AI packages.
- **United States:** Intel (own 300 mm photonics, including a claimed high-volume InP-on-silicon flow); GlobalFoundries (Malta, NY and Burlington, VT — 14 October 2026 Commerce/NIST announcement reallocating up to **$955 million** of an existing CHIPS award toward silicon photonics, silicon-germanium, and the first US source of silicon interposers, against a $5 billion expansion).
- **Europe:** STMicroelectronics (re-entered; Amazon NPO collaboration reported).
- **Singapore / Malaysia / Israel / others:** GlobalFoundries Singapore platform (after acquiring AMF); Silterra (Malaysia) (*Singapore and Malaysia: export licence required for advanced chips under the 16 Nov 2026 BIS rule — see §4.5*); Tower Semiconductor (with OpenLight design kits now in Cadence tools — Tom's Hardware, 17 August 2026).

**Friendly alternates to a TSMC-only path:** Intel and GlobalFoundries in the US, STMicroelectronics in Europe, Tower / OpenLight, GF Singapore (licence required for advanced-chip exports since the 16 Nov 2026 BIS rule). These are generally a generation behind TSMC's CPO attach to the hottest AI packages, but they are real second sources for silicon-photonic tiles.  
**Single-source risk:** For the top AI package, photonic-engine attach is still concentrated at **TSMC in Taiwan**. That is a geographic concentration risk (earthquake, blockade, policy rules), not a company-quality judgement.

### 3.3 Lasers (comb sources, CW / EML / InP)

This is one of the tightest bottlenecks in the public record.

- **Devices (lasers, EMLs, photodetectors):** Lumentum and Coherent (United States) are the two names hyperscalers and NVIDIA have been locking up. Tom's Hardware (17 August 2026) reported Lumentum as the only vendor then shipping **200G-per-lane EMLs** for 1.6T modules at volume — a **single-vendor risk** at the leading data rate. NVIDIA's reported $2 billion investments in each of Coherent and Lumentum came with multi-year purchase commitments, which can squeeze remaining supply for everyone else.
- **InP substrates and wafers:** capacity has been tight since 2024 (TrendForce, 15 June 2026 and 6 August 2026). China tightened **indium phosphide export licensing** in 2026; trade press described this as a threat to AI-optics rollout (Reuters headline 11 June 2026 — full text was not retrievable here without a paid/login wall; TrendForce and other free reports corroborate the tightness and the China-licence issue). Coherent has been associated with AXT (China-made substrates) and has signed additional supply (TrendForce, 11 November 2026, long-term deal with a China-based 6-inch InP substrate supplier). Lumentum has been associated mainly with Japanese substrate suppliers (Sumitomo, JX) and was reported as sold out a long way forward. Yole (press release on a NVIDIA laser investment) likewise framed an InP wafer crunch.
- **China** is a large producer of optical modules (for example Innolight and other pluggable vendors) and of some III-V materials. That capacity is commercially important and, for advanced or US-origin designs, policy-sensitive.

**Friendly alternates:** US device makers (Lumentum, Coherent, and smaller III-V firms); Japanese InP substrate sources (Sumitomo, JX) rather than a China-only substrate path; Intel's heterogeneous InP-on-silicon (if it is actually available as a foundry service, which is not fully clear from the free pages opened); Tower / OpenLight wafer-level laser integration (aims to ease, not instantly remove, the laser bottleneck).  
**Single-source risks:** (a) leading-rate EMLs concentrated at Lumentum; (b) InP substrates exposed to **Chinese export licences**; (c) long-term purchase commitments by NVIDIA and hyperscalers that can starve later buyers.  
**Design implication:** The already-preferred "tray lasers plus rack-shelf backup" helps availability, but it does **not** remove a wafer-level InP shortage. A cheapest / fastest tier should be able to use more available laser types and, where needed, standard pluggable or NPO sources. A best-in-slot Gen-2 tier that needs leading-rate comb or 200G-class sources should assume tight supply and higher laser cost through at least the late 2020s, unless a second source is under contract.

### 3.4 HBM

- **Suppliers and countries:** SK hynix (South Korea), Samsung (South Korea), Micron (United States). That is the entire leading-edge merchant supply.
- **2026 market size (estimate):** Bank of America, cited in SK hynix's 5 January 2026 outlook, estimated the 2026 HBM market at **$54.6 billion**, up 58%. Other free recaps in 2026 sit in a roughly **$50-60 billion** band for 2026. 2030 totals in secondary reports range very widely (on the order of **$90 billion to well above $200 billion**). **Conflict — do not pick one 2030 number.**
- **Shares (period-specific, they are moving):** SK hynix said Counterpoint put it at **62% of HBM shipments in Q2 2025** and **57% of revenue in Q3 2025**, and cited Goldman Sachs as expecting SK hynix to stay **above 50%** of the total HBM market at least through 2026. Korean press in late 2026 put Q2 2026 revenue shares at about **SK hynix 50%, Samsung 33%, Micron 18%**, with Samsung forecast to approach ~40% later in the year as HBM4 ramps (Aju Press, Korea Herald, Edaily — secondary). UBS, as cited by SK hynix, predicted about a **70% SK hynix share of HBM4 for NVIDIA's Rubin platform in 2026**. HBM3E was expected to remain about two-thirds of 2026 shipments, with HBM4 ramping.
- **Packaging tie-in:** SK hynix has a packaging-technology partnership with TSMC. HBM attach is part of the same advanced-packaging bottleneck as the logic die.

**Friendly alternates:** Micron (US) is the only non-Korean leading-edge source and is expanding; Samsung is the second Korean source and is closing the share gap. There is **no** leading-edge HBM maker in Japan, Europe or Taiwan, and none in a commercially meaningful US-owned node other than Micron.  
**Single-source risk:** Not a literal monopoly, but **high concentration** — two Korean firms plus one US firm, with one firm still above or near half the market and reported to hold a very high share of a key NVIDIA generation. A shock on the Korean peninsula, or a TSMC packaging squeeze, hits every high-tier AI package at once. China is trying to enter HBM but is not a usable alternate for a US-origin advanced design under current US rules.

### 3.5 Advanced packaging (2.5D / CoWoS-class, OSATs, US build-out)

- **Taiwan, TSMC:** still the bottleneck and the centre. TrendForce (15 June 2026) reported the CoWoS supply-demand gap narrowing from about **20% to 10%** by end-2026 as capacity expands, with TSMC often estimated around **120,000-140,000 wafers/month** by end-2026 and OSAT partners adding more. Later bank notes (UBS and others, mid/late 2026) raise 2027 capacity further and have NVIDIA's **share** of CoWoS demand falling from about **60% in 2026 to ~49% in 2027** even as NVIDIA's absolute demand rises — meaning custom ASICs are taking more of the line. These capacity figures are **reported estimates**, not TSMC official disclosures.
- **Taiwan OSATs:** ASE, SPIL and others are taking outsourced CoWoS-related steps (TrendForce, 5 August 2026).
- **United States:** Amkor's Peoria, Arizona advanced-packaging and test campus has a CHIPS award of up to **$407 million**; production is planned to begin around **early 2028** (NIST; Amkor ground-breaking releases). GlobalFoundries is adding a US silicon-interposer source (October 2026 CHIPS amendment). Intel packages in the US and is the glass-and-EMIB pioneer. This is a real but **later** alternate, not a 2026 substitute for TSMC CoWoS.
- **Korea / Japan:** Samsung and a growing Japanese packaging/substrate base (Ibiden, Shinko, DNP, Toppan, Rapidus studies).
- **China:** large and growing OSAT and substrate capacity, not a safe leading-edge alternate for a US-origin advanced AI package.

**Single-source risk:** Leading-edge 2.5D capacity is still **geographically concentrated in Taiwan**, with TSMC the critical firm. US and Japan/Korea build-outs reduce this after 2028, not before. A cheapest / fastest-to-make tier that can use more standard organic substrates, smaller interposers, or OSAT-available flows will be easier to produce than a max-site glass or CoWoS-L giant package.

### 3.6 One-page risk list (for tiers and pricing)

| Input | Concentration | Friendly alternate | Effect on a product tier |
|---|---|---|---|
| Glass core | No volume source yet; first plants US/KR/JP | Several in allied countries, all late | Preferred glass base is a 2027-2030 item, not a 2026 one |
| Leading-edge photonic engine + 2.5D package | TSMC / Taiwan | GF and Intel US, later Amkor AZ (2028), ST EU | Top Gen-2 package is Taiwan-heavy; mid/cheap tiers should have a non-CoWoS path |
| HBM | KR + Micron US; one firm often at or above 50% | Micron; Samsung vs SK hynix | High-tier BOM and lead time are HBM-limited |
| Leading-rate lasers / InP | Lumentum at 200G EML volume; InP wafers tight and partly China-licence exposed | Japanese substrates; second US device maker; slower laser rates | Best optical tier: higher cost, allocation risk. Cheap tier: use more available sources |
| Fibre | Corning and a few others, with hyperscaler offtakes | Multiple allied fibre makers exist | Less of a package risk; more of a rack/campus risk |
| Advanced lithography (context only) | ASML (Netherlands) for leading-edge logic | None at the leading edge | Indirect: foundry capacity, not a factory project would run |

---

## 4. Tariffs, trade deals, CHIPS incentives, and US licensing rules for advanced chips

### 4.1 US tariffs

**Already in force — Section 301, China strategic-sector review (2024).** USTR's 13 September 2024 final action on the China Section 301 four-year review raised tariffs on listed semiconductor products. Trade-law write-ups of that determination (and of the implementing Federal Register notice) state that tariffs on 16 semiconductor HTSUS subheadings, including electronic integrated circuits and parts, rose from **25% to 50%**, effective **1 January 2025**. The USTR press release itself confirms the strategic-sector tariff increases but does not restate every rate in the HTML text opened here; the **50%** figure is taken from consistent secondary legal summaries of that notice and should be confirmed from the HTSUS/FR notice by counsel before any cost model uses it.

**New, stacked action — Section 301 semiconductor-dominance investigation (2025-2027).** USTR, Federal Register 29 December 2025 (90 FR 60848), effective 23 December 2025: a new Section 301 action on China's targeting of the semiconductor industry. The **initial additional tariff is 0%**, rising on **23 June 2027** to a rate that USTR will announce at least 30 days earlier. Covered goods include semiconductors, ICs, chip parts, and related inputs listed in the notice (including HTSUS 8542 lines). This stacks on other duties that already apply, including the 50% action above. The 2027 rate is **not yet known**. Coverage is on the listed semiconductor goods themselves, not automatically on every finished electronic product that contains a chip; counsel should check the exact HTSUS notes.

**Other tariff layers** (Section 232, reciprocal tariffs, and any later 2026 actions) can also apply and have been in flux. They are **not fully mapped in this pass**. Do not treat 50% plus the 2027 add-on as the complete duty stack.

**Implication for cost and siting:** Assembling or originating advanced ICs or packages in China and importing them into the US is already duty-heavy and will likely get heavier in mid-2027. The cheap and mid tiers should assume **allied-country assembly** (US, Taiwan, Korea, Japan, Mexico/Canada under USMCA where it applies; Singapore only with export-licence diligence under the 16 Nov 2026 BIS rule). A "made in China to save cost" path is probably a false saving for a US-origin advanced design.

### 4.2 Trade deals and partnerships (not a formal "Chip 4 treaty")

- **USMCA (US-Mexico-Canada):** the in-force regional trade agreement. Useful for North American assembly, materials and some electronics, subject to rules of origin. It is not a semiconductor-subsidy pact.
- **US-Japan critical minerals cooperation:** a 2026 US-Japan Action Plan for critical-minerals supply-chain resilience exists (USTR, 19 March 2026 PDF). It is an action plan, not a concluded tariff-reducing semiconductor FTA. Earlier critical-minerals arrangements also did not by themselves change US semiconductor tariffs.
- **IPEF:** has not produced a comprehensive, binding market-access trade agreement (CRS summaries).
- **"Chip 4" (US, Japan, South Korea, Taiwan):** remains an **informal** coordination idea, not a signed alliance or FTA. Useful politically; not something to rely on as a legal tariff preference.
- **Policy alignment** with Japan, the Netherlands (ASML), Korea and Taiwan is the more important "deal" in practice: these governments have at times aligned tools and destination limits with US advanced-node policy. Details change and were not re-verified line by line this pass.

### 4.3 CHIPS Act incentives (manufacturers, not inventors)

Awards go to companies building US capacity. They do not pay a patent holder, but they **do** mark which US partners are being subsidised to make the inputs a product would need.

| Recipient | Amount (public) | What it supports | Timing notes |
|---|---|---|---|
| Absolics, Covington, GA | Up to **$75 million** direct CHIPS funding (NIST page; Commerce Dec 2024 award) | Glass substrates for advanced packaging | NIST page still says first deliveries expected 2025 and capacity in 2027; company/trade press in 2026 point to end-2026 mass-production *targets* and ongoing qualification |
| Corning, Canton, NY | Up to **$32 million** (NIST) | High-purity fused silica and ultra-low-expansion glass | Full production targeted 2029 |
| GlobalFoundries, Malta NY and Burlington VT | Up to **$955 million reallocated** from an existing award (not new money), against a **$5 billion** expansion (Commerce/NIST, 14 October 2026) | Silicon photonics, silicon-germanium, and a US silicon-interposer advanced-packaging source | Expansion of existing US fabs |
| Amkor, Peoria, AZ | Up to **$407 million** (NIST) | Advanced packaging and test campus | Production around early 2028 |
| Other 2026 R&D letters of intent | Commerce announced LOIs totalling $874 million (July 2026), including reported amounts for co-packaged-optics R&D at GlobalFoundries and other packaging-materials firms | R&D, not necessarily volume supply | LOIs are not final awards |

**Implication:** A US manufacturing story (glass from Georgia, photonic tiles or interposers from NY/VT, later packaging in Arizona) is becoming real in the **2027-2029** window. That supports a mid-term "allied / US-assembled" tier and may make US OSATs and GF/Intel more natural licensees. It does not create 2026 volume for a glass plus CPO plus CoWoS-class package.

### 4.4 BIS / EAR snapshot for advanced chips and photonics (not a classification)

This is a snapshot of freely published rules and guidance as opened on 16 November 2026 PT. **It is not a commodity classification and not legal advice.** Counsel should classify any actual product, especially any rugged, airborne, unmanned or separate military-line item, before foreign filing, shipment, or a licence talk with a non-US party.

**Advanced computing chips and computers.** ECCNs **3A090** and **4A090** (and related .z items) remain the core US controls on advanced AI chips and systems. A licence is required for exports, reexports or transfers to entities **headquartered in, or whose ultimate parent is headquartered in, Country Group D:5 or Macau**, even if the entity is located in a third country (BIS guidance, 31 May 2026, as explained in contemporaneous law-firm summaries). Country Group D:5 is the US arms-embargoed list and **includes China, Russia, Iran and North Korea**, among others (15 CFR Part 740, Supp. 1).

The January 2025 "AI Diffusion Rule," which would have imposed a broader worldwide destination licence, is **not being enforced** pending rescission/replacement, but the D:5 / Macau end-user control **is** being enforced (BIS, 31 May 2026). Licence-review policy for some lower-performance shipments to China has been adjusted at times (Commerce has in 2026 described case-by-case review for certain chips below stated performance thresholds, with conditions). Those thresholds and exceptions change; do not assume a given accelerator is shippable to China.

**Remote access.** Law-firm alerts dated 16 November 2026 describe a new BIS focus on **remote access** to advanced chips in overseas data centres that serve China, Macau or other D:5 parties above an aggregate performance threshold. If that rule is in force, "we only sold the rack to a friendly country" may not be enough. Counsel should read the primary BIS text before any foreign hosting plan.

**Photonics-specific controls.** Free reports in 2026 describe added CCL coverage for certain **photonic integrated modules at 220 GHz and above** (sub-THz / 6G-type uses), including listings of some Chinese optical-module firms. **Standard data-centre CPO and silicon-photonics links operate at telecom optical wavelengths, not 220 GHz**, so that particular control may not be the one that bites. The more likely hook for a high-end AI package is that the **finished accelerator or system** falls under 3A090 / 4A090, or that related technical data, software or manufacturing equipment is controlled. This was **not** a full ECCN review.

**Entity List and military end-use / end-user rules** can block parties even in otherwise friendly countries. They were not re-enumerated this pass.

**ITAR vs EAR.** A civilian chip, package and data-centre rack is normally an EAR item, if it is controlled at all. A product **specially designed** for military, airborne, naval or space use can fall under ITAR or become a more tightly controlled EAR 600-series item. That is why the private filing map already keeps a **separate, generally worded military application**, and why ships, aircraft and unmanned uses were flagged for a policy review before filing or sale.

**Patents and foreign filing.** A US patent application is subject to a security-review / foreign-filing-licence process. Publishing a US application will eventually disclose the invention worldwide, including in places where product sales would be licence-required. Foreign filing in China or other D:5 countries is a **counsel decision**: it can be needed to enforce there, and it also puts a legally recognised text in that jurisdiction. This file does not recommend for or against it.

### 4.5 Allied versus restricted places to make and to sell

**Generally friendly for making and for selling advanced civilian tiers** (allied or close partners with relevant industry, not a legal safe list): United States, Japan, South Korea, Taiwan, EU members with a photonics or equipment base (especially the Netherlands, Germany, France, Ireland), the United Kingdom, Canada, Australia, Israel, and, under USMCA rules, Mexico. **Singapore and Malaysia: licence required.** Under the BIS interim final rule of 16 November 2026, exports of advanced chips to Indonesia, Malaysia, Singapore, Thailand and Brazil now need an export licence unless the end user's ultimate parent is US-headquartered (with reporting); effective on Federal Register publication ([BIS](https://www.bis.gov/media/documents/rin-0694-ak50.pdf)). They remain possible places for assembly/test and SiPh second sourcing, but only with licence diligence — not as licence-free friendly destinations. These are the realistic homes for glass, lasers, HBM, SiPh tiles and advanced packaging, and the realistic first customers (US and allied hyperscalers, chip vendors and governments).

**Restricted or high-risk for making or selling advanced products:** Country Group D:5 destinations (including **China, Russia, Iran, North Korea**) and Macau; Entity List parties anywhere; other comprehensively sanctioned destinations. China is simultaneously one of the two largest data-centre power-growth markets (IEA) **and** a licence-required destination for advanced computing items. That tension is the main geographic limit on a "sell everywhere" pricing plan.

**Gray / case-by-case:** shipments to friendly-country data centres that are owned or controlled by a D:5-headquartered parent; remote access from D:5; older or lower-performance chips that sometimes receive case-by-case licences; NPO/pluggable optics that may be less tightly controlled than a full advanced accelerator. All of these need a formal classification.

**Friendly alternate sourcing (summary):** glass — US/Korea/Japan; SiPh foundry — Taiwan plus US and EU seconds; lasers — US devices plus Japanese substrates, avoiding a China-only InP path; HBM — Korea plus Micron US; packaging — Taiwan now, US/Korea/Japan increasingly from 2028. A production plan that stays inside that set is consistent with current tariff and destination policy.

---

## 5. Future trends to 2030 and after

These are public directional trends, not a product roadmap.

1. **AI compute spend stays very large, but definitions vary.** NVIDIA's already-reported FY2026 data-centre revenue ($193.7 billion in trade-press totals) and vendor forecasts up to ~$1.4 trillion by 2030 (AMD CEO / Bloomberg Intelligence, estimate) describe a market in which a packaged accelerator, its HBM and its interconnect are the scarce goods. Custom ASICs take a rising share of packaging capacity through 2027-2030, so licensees are not only GPU vendors.
2. **Copper remains inside the rack longer than CPO marketing implies.** LightCounting and TrendForce both describe NVIDIA using copper for scale-up inside a single high-power rack (for example a Rubin-class rack) and needing optics for multi-rack scale-up. CPO/NPO growth is expected to **accelerate in 2028-2029**. Pluggables are still ~$26 billion in 2030. A product family that claims both "methods over fibre" and a standard-optics alternate matches this mixed future.
3. **1.6T becomes the volume optical speed, then 3.2T.** CIC's IPO-commissioned study (estimate) puts most 2030 interconnect revenue in 1.6T and 3.2T. Lane rates of 200G, then 400G, are the industry's stated path. Laser and packaging yield, not just design, will gate the top tier.
4. **Glass cores, if they work, are a late-2020s to 2030 product.** SEMI: limited volume around 2028. Intel: ~2030. Absolics and Korean firms are trying to be earlier and have slipped before. Panel-level organic or mixed packaging (TSMC CoPoS) may arrive first. A "best" glass tier should be timed to qualification, not to wishful mass-production dates.
5. **Power, water and grid hooks become buying criteria.** Data-centre electricity roughly doubles to ~945-950 TWh by 2030 (IEA). Heat reuse at 45-70 C, on-site batteries, flexible loads and, later, SMRs are mainstream planning topics. Efficiency per watt and controllable power ramps are not optional features on a hyperscale tier.
6. **Open interconnect efforts versus integrated stacks.** OCI-MSA and similar groups (Meta, Microsoft and others) want multi-vendor optical scale-up. NVIDIA is offering integrated CPO systems. A licence that can sit in either an open MSA engine or a proprietary stack is more saleable than a design that only works in one company's rack.
7. **Supply security is now a design input.** Hyperscalers and NVIDIA are pre-buying lasers, InP, fibre and photonic startups. China has used InP export licences as leverage. The US is subsidising glass, SiPh and packaging onshore. Tiers that can be built from allied sources will be easier to sell to US and allied buyers than a cheaper China-heavy BOM.
8. **Beyond 2030 (qualitative only).** IEA's Lift-Off sensitivity has data-centre electricity above 1,700 TWh by 2035; the Headwinds case plateaus near 700 TWh. SEMI's glass-core average scenario runs to 2040. Foundries are investing in silicon photonics as a long-term "every large ASIC will need optical I/O" bet (LightCounting). None of these is a precise 2035 product forecast.

---

## 6. What this means for tiers, pricing and filing

These are research implications for the private design work. They are not new technical results and they do not change any simulated number.

### 6.1 Tiers (best-in-slot, cheapest / fastest-to-make, and in-between)

The public supply picture supports keeping **at least three civilian production stories**, which lines up with the standing "all options plus combo tiers" rule.

**Cheapest and fastest-to-make (near-term, roughly now to ~2027).**  
Do not wait for qualified glass or leading-rate CPO lasers. Use a base that can be made on **qualified organic / bridge / CoWoS-class** flows in Taiwan (and later Korea/US), **small known-good silicon-photonic tiles** from a foundry that already runs SiPh, **HBM3E** (still the 2026 volume AI memory), and **standard or NPO / pluggable** off-package optics where needed. Tray lasers, if used, should accept more widely available laser types, not only 200G-class EMLs. This tier exists so something can actually be built while glass and CPO yield catch up. It is also the right place to put a lower price and a faster production story.

**In-between (roughly 2027-2029, if qualification holds).**  
Introduce **glass-core** once Absolics or a Korean/Japanese line clears package-level reliability, still with a drop-back organic path. Use NPO or early CPO, tray lasers with rack-shelf backup (already the preferred light source), and a mix of HBM3E and early HBM4. US inputs (Georgia glass, NY/VT SiPh or interposers) can start to appear, even if final attach is still in Taiwan. This is the natural "datacentre" commercial tier.

**Best-in-slot (late 2020s into ~2030, not a 2026 ship date).**  
Preferred glass core, finer endpoint pitch, the 16-site package maximum **and** the 12-site rack-best build (already requested), leading-rate optical scale-up, HBM4/next, tray lasers plus shelf backup, and the full activity-signal control ladder including job and light routing. Time this to (a) glass qualification, (b) a second laser source or a contracted allocation, and (c) packaging capacity (TSMC plus, after 2028, Amkor Arizona / GF / Intel). Public sources say CPO scale-up and glass volume, if they arrive, bunch in **2028-2030**. Pricing and production-speed claims for this tier should use that window, not "next year."

**Keep, for claims only, not as a product tier:** the one-large-silicon-photonic-interposer base (already decided). Public yield and cost of large active interposers, plus Lightmatter-class incumbents, make this a poor production SKU.

**Military / rugged line:** remains a **separate** application, general wording only, and needs a policy review before any foreign filing or buyer talk. Allied defence and rugged industrial customers only. Do not mix this line into a civilian price list.

**Geographic SKU logic:** sell advanced tiers in allied markets; do not plan a default China SKU for a top-tier accelerator package. If a non-advanced or licence-excepted variant is ever considered, that is a later counsel task, not a 2026 pricing assumption.

### 6.2 Pricing and cost (directional, no fabricated BOM)

- **Value story that matches public buyer pain:** energy per bit, rack watts, and controllable power and cooling. IEA and cooling-market growth are independent evidence that operators will pay for efficiency and for controllability, including heat reuse around **45 C** (Commercial loop) and batteries / ramp smoothing (Private / L2-L3 control). Do not quote private sim multipliers as if they were measured.
- **BOM pressure is real on the high tiers:** HBM is in a supplier-described "supercycle" (BofA: 2026 HBM market $54.6 billion, +58%; DRAM ASPs +33% in that same outlook). Leading-rate lasers are allocation-constrained. CoWoS was still short into 2026. Glass yield is unproven and early panels have cracked. A best-in-slot price must assume **expensive memory, expensive lasers and non-trivial packaging yield loss**, not a smooth learning curve in year one.
- **Tariffs:** a China-origin IC or package imported to the US already faces a high Section 301 rate (secondary sources: 50% from 1 January 2025) and a further, still-unannounced increase from 23 June 2027. Allied-country build is the cost-stable path.
- **Licence pricing, if any:** use a **narrow royalty base** and Rambus-like low-single-digit or fixed-fee public comps, not Arm 5-10% of GPU ASP. Do not price a provisional idea as if it were a granted standard-essential portfolio. Up-front value is more likely, if at all, after filing and a demonstration, or via a sale of the application to a photonics or packaging firm.
- **CHIPS money** does not flow to the owner. It can improve a US partner's ability to put the design on a subsidised line, which is a partner-selection fact, not a price uplift by itself.

### 6.3 Filing strategy (suggestions for counsel, nothing to file)

Reinforces the cheap-first map already in the improve list; does not replace it.

1. **Keep the US chip / package provisional first**, micro-entity, and keep brand names out of the claims. Nothing is filed until project says so.
2. **Claim all three bases and both link types**, as already decided. Public glass delays and CPO serviceability concerns are exactly why the organic/bridge and standard-optics embodiments must stay in the application. A glass-only filing would be hostage to a still-unqualified supply chain and would sit in a field Intel is already licensing.
3. **Keep claims tied to the methods**, not to "glass interposer," "co-packaged optics," or "activity-based laser power control" alone. Those areas are crowded and, in glass, actively licensed by incumbents. A freedom-to-operate review of Intel and other substrate and CPO patents should be on the pre-lawyer checklist.
4. **PCT / foreign filing within the Paris year, focused on where things are made and sold in allied markets:** United States (already), then realistically **Taiwan, Korea, Japan, and Europe** (and possibly Singapore, the UK, Canada). These are the manufacturing and first-customer jurisdictions. **China is a counsel-only call** (large market, enforcement and tech-transfer risk, and advanced products may be unsaleable there under US rules anyway). This file does not decide that call.
5. **Keep the military / rugged application separate**, general wording, and run a policy and secrecy review before any foreign filing of that text. The same review flag remains on ships, aircraft/avionics and unmanned uses. Civilian filing should avoid "specially designed for" military language.
6. **Do not put process recipes, yield tricks or unreleased supplier names in the patent text.** Publication will reach every country, including those where making or selling the advanced product would need a licence. The already-adopted rule of keeping an internal "still needs lab proof" list **out** of the patent remains the right one.
7. **Timing versus supply.** A provisional can and should be written now, while glass and CPO are still early: that is when claim date matters. Production dates for a best-in-slot tier should not be written into the patent as commitments. The fresh sim pass and drawings should stay embodiment-complete (all bases, all light sources) so later supply choices do not force new matter.

---

## 7. Sources (freely opened, 16 November 2026 PT unless a publication date is given)

Company and official:

- NVIDIA Newsroom, "NVIDIA Announces Financial Results for Fourth Quarter and Fiscal 2026," 25 February 2026, https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2026
- Data Centre Dynamics, "Nvidia reports record quarterly data center revenue of $62.3bn, up 75% YoY," 25 February 2026, https://www.datacenterdynamics.com/en/news/nvidia-reports-record-data-center-revenues-of-623bn-up-75-yoy/
- SK hynix Newsroom, "2026 Market Outlook – Focus on the HBM-Led Memory Supercycle," 5 January 2026, https://news.skhynix.com/en/2026-market-outlook-focus-on-the-hbm-led-memory-supercycle/
- IEA, *Energy and AI*, "Energy demand from AI" chapter (415 TWh in 2024; ~945 TWh in 2030 Base Case), https://www.iea.org/reports/energy-and-ai/energy-demand-from-ai
- IEA, "Data centre electricity use surged in 2025…," 16 April 2026, and *Key Questions on Energy and AI* executive summary, https://www.iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions and https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary
- IEA 4E EDNA, "Liquid cooling in Data Centres," final report, February 2026, https://www.iea-4e.org/wp-content/uploads/2026/02/EDNA-2026-LIQUID-COOLING-IN-DATA-CENTRES3.pdf
- USTR, "USTR Finalizes Action on China Tariffs Following Statutory Four-Year Review," 13 September 2024, https://ustr.gov/about-us/policy-offices/press-office/press-releases/2024/september/ustr-finalizes-action-china-tariffs-following-statutory-four-year-review
- USTR / Federal Register, "Notice of Action: China's Acts, Policies, and Practices Related to Targeting of the Semiconductor Industry for Dominance," 29 December 2025, 90 FR 60848, https://www.federalregister.gov/documents/2025/12/29/2025-23912/notice-of-action-chinas-acts-policies-and-practices-related-to-targeting-of-the-semiconductor
- BIS guidance, 31 May 2026, as described in Baker McKenzie, 8 June 2026, https://sanctionsnews.bakermckenzie.com/bis-clarifies-that-license-requirements-for-advanced-computing-items-to-country-group-d5-and-macau-headquartered-entities-remain-in-force-despite-ai-diffusion-rule-non-enforcement/
- eCFR, 15 CFR Part 740 Supplement No. 1, Country Groups, https://www.ecfr.gov/current/title-15/subtitle-B/chapter-VII/subchapter-C/part-740/appendix-Supplement%20No.%201%20to%20Part%20740
- NIST / Commerce, Absolics (Georgia) award page, https://www.nist.gov/chips/absolics-georgia-covington
- NIST / Commerce, Corning (New York) award page, https://www.nist.gov/chips/corning-new-york-canton
- NIST / Commerce, "Department of Commerce Announces Agreement with GlobalFoundries to Amend Its Existing CHIPS Program Award and Reallocate $955 Million…," 14 October 2026, https://www.nist.gov/news-events/news/2026/10/department-commerce-announces-agreement-globalfoundries-amend-its-existing
- NIST, Amkor Technology, Inc. (Arizona) award page, https://www.nist.gov/chips/amkor-technology-inc-arizona-peoria
- USTR, "United States-Japan Action Plan for Critical Minerals Supply Chain Resilience," 19 March 2026 (PDF on ustr.gov)

Market, trade and technical press (free pages):

- TrendForce, "Optical Interconnects Become Critical… CPO/NPO Market Expected to Exceed US$39 Billion by 2030," 15 June 2026, https://www.trendforce.com/presscenter/news/20260615-13098.html
- TrendForce, CoWoS supply-demand and OSAT outsourcing notes, 15 June 2026 and 5 August 2026
- TrendForce, Intel 300 mm InP silicon photonics, 20 October 2026; InP shortage, 6 August 2026; Coherent InP substrate agreement, 11 November 2026; Intel glass-substrate licensing, 22 August 2025
- Tom's Hardware, glass-substrate roadmaps, 27 August 2026, https://www.tomshardware.com/tech-industry/manufacturing/glass-substrate-roadmap-examined
- Tom's Hardware, AI data-centre optical interconnect / CIC-Yuanjie figures, 17 August 2026, https://www.tomshardware.com/tech-industry/photonics/ai-data-center-optical-interconnect-market-to-hit-usd144-billion-by-2030-an-over-ten-fold-increase-from-2024-figures-according-to-new-projections-silicon-photonics-expected-to-account-for-nearly-two-thirds-of-revenue-driven-by-co-packaged-optics
- MIT Technology Review, "Future AI chips could be built on glass," 13 March 2026, https://www.technologyreview.com/2026/03/13/1134230/future-ai-chips-could-be-built-on-glass/
- Grand View Research, Co-Packaged Optics market report page (2026-2033 figures)
- The Business Research Company, silicon photonics and AI accelerator report pages (2026-2030 figures)
- Research and Markets / TBRC, data-centre liquid cooling and DCI report pages
- GlobeNewswire, data-centre liquid cooling 2026 report summary, 4 February 2026
- McKinsey, "Keeping cool in the data age," 24 September 2025, https://www.mckinsey.com/capabilities/operations/our-insights/operations-blog/keeping-cool-in-the-data-age
- LightCounting, "Silicon Photonics is a must have technology," May 2025 updated November 2025, https://www.lightcounting.com/newsletter/en/may-2025-silicon-photonics-linear-drive-pluggable-and-cpo-updated-november-2025-334
- CIOE English brief citing Yole CPO figures, 10 June 2026, https://www.cioe.cn/mail/2026/20260610-CPO-EN/20260610-CPO-EN.html
- HKEX industry-overview extract citing LightCounting optical-interconnect totals, 30 July 2026
- Meticulous Research, glass-core substrates market page (2026-2036 figures)
- EE Times, "Armv9 and CSS Royalties Drive Growth in $1bn Arm Q1 Earnings," 31 July 2025, https://www.eetimes.com/armv9-and-css-royalties-drive-growth-in-1bn-arm-q1-earnings/
- Qualcomm, 5G handset licensing programme PDF (3.25% / 5% public offer)
- Rambus Q3 2026 financial results / 10-Q (royalty revenue; no current percentage rate card found)
- GamesBeat, AMD CEO AI-accelerator market comment ($200 billion in 2025 to $1.4 trillion by 2030)
- Sheppard Mullin and CRS / trade-law summaries of the 50% Section 301 semiconductor tariff and the June 2027 stacked action
- Korean press recaps of 2026 HBM supplier shares (Aju Press, Korea Herald, Edaily) — secondary, period-specific

Internal (not edited): `../LICENSING-FIELDS-AND-IDEAS.md` (LES 2021 High-Tech royalty survey figures, already sourced there).

---

## 8. Not found, not opened, or not checked this pass

- The full paid texts of Yole, TrendForce, LightCounting, Grand View, Meticulous, BofA, Goldman, UBS and WSTS reports. Only figures repeated on free pages or company newsrooms were used.
- Reuters' 11 June 2026 InP-export article body (fetch returned 401). The tightness and China-licence issue were corroborated on free TrendForce and other pages; the Reuters article should be opened by counsel if a laser-supply memo is written.
- Official TSMC CoWoS capacity disclosures (all figures above are press estimates).
- A current Rambus or NVIDIA percentage royalty rate card.
- Any public licence for a solo inventor's optical-interconnect or optical-memory patents.
- A complete HTSUS duty stack (Section 232 and later 2026 tariff actions were not fully mapped).
- A formal ECCN classification of any embodiment, including whether a civilian package would be 3A090, EAR99, or something else, and whether the 220 GHz photonic-module control could ever apply.
- The 16 November 2026 BIS remote-access rule's primary Federal Register text (only law-firm alerts were opened).
- Entity List contents, 28 U.S.C. 1498, and ITAR category review for the military outline.
- Country-level tariff rates into the EU, Japan, Korea or Taiwan for a US-origin package (outbound market-access was not priced).
- Detailed OSAT and foundry standard contract terms (NRE, IP indemnity, tool depreciation).
- Independent confirmation of every reported "customer" for glass substrates (AMD, AWS, Broadcom, NVIDIA). Tom's Hardware notes that named customers come from industry reporting and are not official.

*End of research note. For private use only. Do not file, post, or send.*
