# Microsoft Ignite 2026 vs. all of the inventions (PRIVATE)

**18 Nov 2026, (America/Los_Angeles).** Private. Not legal advice, not a patent search, not a clearance opinion. **Nothing filed, sent, paid or contacted.** Public facts only, with links. No claim text, spec text or secrets were put into any search; searches used only generic topic words (Maia, cooling, photonics, quantum, etc.). The inventions stay the; nothing in the drafts was changed.

the request (pt877u, 18 Nov 2026,  verbatim): *""*.

Chart: `IGNITE-COMPARE-CHART.pdf` (same folder).

---

## 0. Plain summary (main point first)

**Where the owner stands:** Ignite 2026 itself (day 1, Nov 17) was almost all software and AI models. **Nothing announced at Ignite touches the optical memory, the cooling methods, the factory methods, or the original 6.** The hardware news that matters came *before* Ignite (Maia 300, 12 Oct 2026) and from Microsoft Research (MOSAIC, microfluidic cooling). None of it kills a claim family in this free search. **One new item needs a lawyer's eyes: Microsoft's MOSAIC "wide-and-slow" optical link paper (Sept 2025).** It is new to the prior-art file.

**Top 3 opportunities (Microsoft is a likely *buyer or licensee-by-partner*, not a competitor to the claims):**
1. **Memory bandwidth per watt.** Maia 300 is built around it, and Microsoft's own researcher says AI inference is "I/O bound" on memory and network. The optical memory tower is aimed at exactly that.
2. **MOSAIC "North Star."** Microsoft Research says it wants microLED optical links "directly on top of the GPU", disaggregated memory, and "novel types of memories", and it invites industry to "work together". The low-power parallel lanes plus hold-until-change gating fit that. *File first, then talk to counsel; no contact now.*
3. **Power and cooling room.** Maia 300 racks are 167 kW, Microsoft's heat-exchanger units go past 240 kW, and Microsoft says new HBM has "tighter thermal windows" ([Azure blog](https://azure.microsoft.com/en-us/blog/microsofts-strategic-ai-datacenter-planning-enables-seamless-large-scale-nvidia-rubin-deployments/)). The in-stack cooling, warm-water loop and fan-free package help here.

**Real risks to the claims:**
- **MOSAIC (medium).** Broad "many slow parallel optical lanes, no heavy electronics" ideas are now public. The independents rest on HoldGate / TwinPath, which MOSAIC does not teach, but broad width and lane dependents are softer.
- **Power-aware rack control (medium-high, already flagged).** Maia 300's published rack and row power telemetry that "dynamically allocates power" adds to the existing risk on the latch-activity predictive-control family.
- **In-chip microfluidic cooling (medium, already on file).** Nothing new at Ignite.
- Everything else: low or none.

**Watch list:** yes, add 7 items (section 6).

**Important timing point:** nothing is filed. Anything Microsoft publishes before the filing date can count as prior art against the owner. So the **$65 provisional should go in before any outreach**, and ideally before more of these Microsoft papers appear. (This is not a rush on the lawyer call; it is why the file-first rule matters.)

---

## 1. What I read (sources, with dates)

| # | Source | Date | What it gave |
|---|---|---|---|
| S1 | [Ignite 2026 hub](https://news.microsoft.com/events/ignite/2026/) | 17–20 Nov 2026 (event still running) | Headlines only |
| S2 | [Nadella keynote, Official Microsoft Blog](https://blogs.microsoft.com/blog/2026/11/17/ignite-2026-building-the-frontier-ecosystem/) | 17 Nov | Maia 300 "40 percent more tokens per watt"; Azure Boost and Integrated HSM "into purpose-built silicon"; Cobalt 200 GA |
| S3 | [Book of News](https://news.microsoft.com/events/ignite/2026/book-of-news/) | 17 Nov (summaries are AI-generated and may be wrong, per the page itself) | I searched the full text for Maia, memory, HBM, cooling, power, photonics, optics, quantum, rack. **Only hits:** Cobalt 200 GA; Cobalt on Azure DB; "post-quantum cryptography" in Windows Server 2028 preview; MI350P / GB300 desktop support. **No** cooling, HBM, photonics or quantum-hardware items. |
| S4 | [MAI blog: seven new models](https://microsoft.ai/news/microsoft-ignite-2026/) | 17 Nov | Says Maia 200 is "in production running our largest models, achieving 1.7x more tokens per watt" (baseline not stated). |
| S5 | [Maia 300 announcement](https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/) and [Azure deep dive](https://azure.microsoft.com/en-us/blog/deep-dive-into-azure-maia-300-architecture/) | **12 Oct 2026 (before Ignite)** | Specs below |
| S6 | [Maia 200 announcement](https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/), [Maia 200 deep dive](https://techcommunity.microsoft.com/blog/azureinfrastructureblog/deep-dive-into-the-maia-200-architecture/4489312), [Maia 200 paper](https://arxiv.org/html/2608.24664) | Jan 2026 | Specs below |
| S7 | [Cobalt 200 GA blog](https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era/), [Azure silicon-to-systems security](https://azure.microsoft.com/en-us/blog/protecting-azure-infrastructure-from-silicon-to-systems/) | 17 Nov / earlier | Cobalt, Azure Boost, Integrated HSM |
| S8 | [Next-gen HXU](https://techcommunity.microsoft.com/blog/azureinfrastructureblog/next-generation-hxu-doubling-cooling-power-for-the-ai-era/4460953), [Microfluidics feature](https://news.microsoft.com/source/features/innovation/microfluidics-liquid-cooling-ai-chips/) | 2025 | Cooling |
| S9 | [MOSAIC paper (SIGCOMM 2025, Best Paper)](https://www.microsoft.com/en-us/research/publication/mosaic-breaking-the-optics-versus-copper-trade-off-with-a-wide-and-slow-architecture-and-microleds/), [Microsoft Source on MicroLED + hollow-core fiber](https://news.microsoft.com/source/features/innovation/using-inexpensive-microleds-microsoft-networking-innovation-aims-to-make-datacenters-more-efficient/), [MediaTek AOC release](https://www.mediatek.com/press-room/mediatek-develops-active-optical-cable-technology-with-microsoft-research-to-deliver-significant-improvements-in-data-center-efficiency) | Sept 2025; Mar 2026 | Optics |
| S10 | [Majorana 2 at Build](https://news.microsoft.com/build-2026-live-blog/microsoft-build-2026-live/), [Microsoft Quantum](https://quantum.microsoft.com/) | Jun 2026 | Quantum |
| S11 | [Project Silica, Library of Congress deck](https://www.digitalpreservation.gov/meetings/DSA2026/0124_Silica-2026-03-09-Library-of-Congress-sharing.pdf), [Microsoft Research](https://www.microsoft.com/en-us/research/blog/project-silicas-advances-in-glass-storage-technology/) | 2026 | Optical glass storage |
| S12 | [Reuters on TMI-1 / Crane restart waiver](https://www.reuters.com/legal/litigation/us-regulator-grants-waiver-three-mile-island-restart-2026-06-02/), [Fairwater / AI superfactory](https://blogs.microsoft.com/blog/2025/11/12/infinite-scale-the-architecture-behind-the-azure-ai-superfactory/) | Jun 2026; Nov 2025 | Power and site cooling |

**Number mismatches I found (public sources disagree with each other):** Maia 300 is "40% more tokens per **watt**" in the Nov 17 keynote post but "40% more tokens per **megawatt**" in the Oct 12 release (the Oct 12 wording is the more careful one). Cobalt 200 is "24 regions" in the Book of News but "23" in the Azure blog and Microsoft Source. I report both and do not pick one.

**Not found / not verified:** I did not find any Ignite announcement on photonics, optical memory, in-package optics, quantum hardware, or orbital compute. Ignite runs to Nov 20 and I only saw day 1 (Book of News may grow). The Maia 300 technical paper is promised by Microsoft but I did not find it. I did not verify a search-summary line about a Microsoft executive saying the company is not "betting on" satellite data centers; do not rely on it.

---

## 2. Microsoft's hardware, in plain facts

### Maia 300 (public 12 Oct 2026; production deployments begin 2027)
- Memory: **eight HBM4 stacks, 288 GB, 18 TB/s peak per accelerator, within a 950 W TDP**; on-die SRAM used as a software-managed scratchpad. About 2.5x Maia 200's HBM bandwidth and about 2x HBM bandwidth per watt (Microsoft's own claim). ([S5](https://azure.microsoft.com/en-us/blog/deep-dive-into-azure-maia-300-architecture/))
- Chip: multi-chiplet; compute on TSMC N2P. ([S5](https://azure.microsoft.com/en-us/blog/deep-dive-into-azure-maia-300-architecture/))
- Rack: **96 accelerators, 167 kW, 27.6 TB HBM, 1.7 PB/s aggregate**; 50 V busbar, dual feeds; "liquid cooling removes more than 80% of the rack's thermal load" (accelerators, regulators, switch chips) while **air cooling handles memory, storage and ancillary parts**; can use facility water or a heat-exchanger unit. ([S5](https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/))
- **Optics:** in-rack links are **electrical**; **optics only in a second tier across racks** (up to 128 racks, 12,288 accelerators). No co-packaged optics, no optical memory interface in the public text I read. ([S5](https://azure.microsoft.com/en-us/blog/deep-dive-into-azure-maia-300-architecture/))
- Telemetry: rack and row power telemetry "connect with datacenter operations, enabling operating points to be managed against available power and cooling capacity", and algorithms "dynamically allocate power and optimize workload placement". ([S5](https://azure.microsoft.com/en-us/blog/deep-dive-into-azure-maia-300-architecture/))

### Maia 200 (in production, Jan 2026)
- TSMC 3 nm, **216 GB HBM3e at about 7 TB/s** (six stacks), 272 MB on-die SRAM, 750 W SoC TDP, CoWoS-S packaging, Ethernet scale-up with on-die NIC (2.8 TB/s bidirectional), up to 6,144 accelerators per cluster. Liquid-cooled package; air-cooled sites use a second-generation closed-loop Heat Exchanger Unit. ([S6](https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/), [paper](https://arxiv.org/html/2608.24664))

### Cobalt 200, Azure Boost, Integrated HSM (Ignite, GA 17 Nov)
- Cobalt 200: Microsoft's **Arm CPU**; each vCPU a full core, 3 MB private L2, 192 MB system cache, **custom memory controller with 12 DDR5 channels, memory encryption on by default**; up to 50% better CPU performance than Cobalt 100. ([S7](https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era/))
- Azure Boost: moves network and storage processing off the host CPU; Integrated HSM: server-local key protection (FIPS 140-3 Level 3). Security and offload silicon. ([S7](https://azure.microsoft.com/en-us/blog/protecting-azure-infrastructure-from-silicon-to-systems/))

### Cooling and power (not new at Ignite)
- Next-gen HXU: 2x the cooling capacity in the same footprint, **above 240 kW per rack in air-cooled halls**. ([S8](https://techcommunity.microsoft.com/blog/azureinfrastructureblog/next-generation-hxu-doubling-cooling-power-for-the-ai-era/4460953))
- In-chip **microfluidic cooling** prototype (Sept 2025): coolant through channels etched into the silicon; "up to 3x better" than cold plates; no production date. ([S8](https://news.microsoft.com/source/features/innovation/microfluidics-liquid-cooling-ai-chips/))
- Fairwater AI sites: closed-loop liquid cooling; 20-year power agreement behind Constellation's **Crane (Three Mile Island Unit 1)** restart, still targeting 2027 with NRC safety licensing pending per the latest reports I found. ([S12](https://www.reuters.com/legal/litigation/us-regulator-grants-waiver-three-mile-island-restart-2026-06-02/))

### Photonics, memory, quantum
- **MOSAIC:** "wide-and-slow" optical link: hundreds of parallel low-speed channels (prototype 100 channels at 2 Gbps), **directly modulated microLEDs instead of lasers**, multicore imaging fiber, low-power analog back end, no heavy signal processing; up to 68% less power in the paper; reach up to 50 m; **commercialization with partners expected late 2027**. The researcher's stated "North Star" is putting microLEDs "directly on top of the GPU", and the owner says memory could be disaggregated and "novel type[s] of memories" explored. ([S9](https://www.microsoft.com/en-us/research/publication/mosaic-breaking-the-optics-versus-copper-trade-off-with-a-wide-and-slow-architecture-and-microleds/))
- **Hollow-core fiber:** already in some Azure regions; for long links between and beyond datacenters (up to 47% faster, about 33% lower latency than standard fiber, per published research). ([S9](https://news.microsoft.com/source/features/innovation/using-inexpensive-microleds-microsoft-networking-innovation-aims-to-make-datacenters-more-efficient/))
- **Project Silica:** laser-written glass for *archival* storage, about 2 TB per plate, tens of Mbit/s write; research phase, no product. ([S11](https://www.digitalpreservation.gov/meetings/DSA2026/0124_Silica-2026-03-09-Library-of-Congress-sharing.pdf))
- **Quantum:** Majorana 2 (Build, June 2026; topological qubits; commercially relevant machine targeted for 2029) and a Maryland research center. **No new quantum hardware at Ignite**; the only quantum item in the Book of News is post-quantum *cryptography*. ([S10](https://news.microsoft.com/build-2026-live-blog/microsoft-build-2026-live/))

---

## 3. The numbers, for like-for-like context (all are **model results**, nothing measured)

- Ceiling-v4 model: **101 TB/s "buildable-today" Private versus 32 TB/s for 8x HBM4E** (PORTFOLIO-RUNDOWN §1).
- Gen-2, 1 tower, 16,384-bit, Private: **36.864 TB/s** at **371 W package (model)**, under a 60 W GPU assumption (TIERS-GENS-SIM-REPORT).
- Gen-2, 48 towers, 16,384-bit, Private: **about 1,769 TB/s, about 15.4 kW package (model)**.
- Gen-1 runs too hot at 8,192 bits and up; Gen-2 and later are fine (same report).

**How to read these next to Maia 300's 18 TB/s:** Maia 300's number is a published spec for 8 HBM4 stacks on a real chip at 950 W TDP. The numbers are untested model estimates for a different architecture. They are **not directly comparable** (different assumptions, no bench build), so I do not compute a "the owner beats Microsoft by X" ratio. The fair statement is: Microsoft's public roadmap shows how much it values bandwidth per watt; the model says the design has headroom, which still needs a bench demo.

---

## 4. Invention-by-invention comparison

Legend. **Overlap:** None / Low / Medium / High. **Direction:** Threat (could weaken novelty or compete), Opportunity (Microsoft would need or buy), Neutral. Claim families are named by the labels only.

### 4.1 Optical memory tower (Prism; HoldGate, latch gating, TwinPath; claims 13–14 and dependents)
- **Closest Microsoft item:** Maia 300 HBM4 system (S5); MOSAIC (S9) as the optics cousin.
- **Overlap: Medium (competes as a memory approach; no overlap on the methods).** Maia 300 stays on electrical HBM4 in-package and electrical links in-rack; the public text I read shows no optical memory interface and no hold-until-change or value-dependent-path idea.
- **Prior-art risk:** no new reference for HoldGate, latch gating or TwinPath. The stacked-optical-memory neighbourhood stays "high as a field" in the prior-art file (Micron, Samsung, Lightmatter, Celestial AI, Avicena, etc.). Nothing from Ignite changes that.
- **Opportunity: High (strongest).** Maia 300's pitch is bandwidth per watt and "keeping more model and KV state close to compute". Maia 300 air-cools its memory parts, and Microsoft's own Azure blog on NVIDIA Rubin says new HBM4/HBM4e stacks demand "tighter thermal windows and higher rack densities" ([Azure blog, Jan 2026](https://azure.microsoft.com/en-us/blog/microsofts-strategic-ai-datacenter-planning-enables-seamless-large-scale-nvidia-rubin-deployments/)). The tower's hold-until-change gating saves light-source power and the cooling methods target heat in the stack.
- **How Microsoft would actually buy:** most likely through memory suppliers or an accelerator partner (the MARKET-MAP already says hyperscalers "often buy through a chip vendor"). Not a direct-contact target now.

### 4.2 Wide parallel optical lanes and the width ladder (single lane up to 16,384 bits; "no SerDes in the stack")
- **Closest Microsoft item:** **MOSAIC** (S9).
- **Overlap: Medium.** MOSAIC's core idea is many slow parallel optical channels with low-power electronics. The design also uses many per-bit optical channels at 16–18 Gb/s (CONCEPT §23 "Lever 1") and goes down to a single lane.
- **Prior-art risk: MEDIUM (new, needs counsel).** MOSAIC was published Sept 2025 and won SIGCOMM Best Paper, so it is public prior art for the *generic* idea of wide-and-slow microLED links in data centers. **It is not in the PRIOR-ART-SEARCH-2026-11-17 file** (that file has Avicena microLED, Lightmatter, Celestial AI, etc., not MOSAIC). Differences visible in the public text: MOSAIC is a *cable / link between machines* (reach to 50 m) using imaging fiber; the is *inside a memory tower*, tied to hold-until-change storage and path timing. That difference looks real, but a lawyer must judge it.
- **Opportunity: High (conditional).** The MOSAIC researcher says the "North Star" is microLEDs on top of the GPU and memory moved off or into novel forms, and asks industry to collaborate. The in-stack lanes plus gating fit the part MOSAIC says still needs "a lot more innovation" (packaging and thermal).
- **Suggested handling (for counsel, not applied):** add MOSAIC and its Microsoft/MediaTek family to the paid-search read list; keep HoldGate / TwinPath visible in the independents; do not change claims without the OK.

### 4.3 In-stack cooling, hybrid pump, hollow coolant/light shaft, flood-gate cooling uses
- **Closest Microsoft item:** in-chip microfluidics (S8); Maia 300 rack liquid cooling and HXU (S5, S8).
- **Overlap: Medium.**
- **Prior-art risk: Medium (already on file).** The prior-art file already rates "hollow that carries light, coolant, or both" as medium-high and already lists Microsoft/Corintis microfluidics. Nothing new at Ignite. Microsoft's published HXU and Maia 300 cooling are rack-level, not in-stack.
- **Opportunity: Medium-high.** Microsoft must cool memory that its own rack air-cools today; it is racing past 240 kW racks. Gen-1 heat limits in the sims show the need for the stronger in-stack cooling path already on record.

### 4.4 Optical CPU package v2, fanless package (not a new core)
- **Closest Microsoft item:** Cobalt 200 (Arm CPU, 12-channel DDR5, 192 MB cache, Azure Boost, Integrated HSM) (S7).
- **Overlap: Low.** Cobalt is a real processor core. There is no core (the files say so: memory and gating around an open or licensed core). Nothing public says Cobalt uses optical memory or a fanless package; servers are fanned/liquid-cooled.
- **Prior-art risk: Low** from Ignite.
- **Opportunity: Low-medium.** Cobalt's custom memory controller and memory encryption show Microsoft designs its own memory path, so the memory/gating could only come in by license. Microsoft makes its own CPUs, so a direct sale is unlikely. Fanless matters more to laptops, edge, drones and space, none of which Ignite covered for hardware.

### 4.5 Quantum-rack control build (classical package for a quantum control rack; no qubit)
- **Closest Microsoft item:** Majorana 2 (Build, June 2026), Atom Computing "Magne" machine, Maryland quantum center (S10).
- **Overlap: Low.** Different layer: Microsoft's news is about qubits and logical qubits. The is the classical memory, timing and cooling package next to a cold system. Ignite had no quantum hardware news.
- **Prior-art risk: None found** from Ignite.
- **Opportunity: Low-medium, long-dated.** Microsoft targets a commercially relevant machine for 2029, which will need control electronics. This is a "watch" item, not a near-term deal. The owner still has no qubit, fridge or error-correction method (the open questions Q1–Q8).

### 4.6 Factory / manufacturing methods (five concepts; recipes are trade secrets)
- **Closest Microsoft item:** none. Microsoft designs; Maia 300 is on TSMC N2P and Maia 200 on TSMC N3 with CoWoS-S packaging (S5, S6).
- **Overlap: None. Risk: None.** Nothing public touches the methods, and they stay secret anyway.
- **Opportunity: Indirect.** Microsoft would need foundry/packager partners to build any optical-stack part; the methods are a *foundry/packager* license, not a Microsoft one. **Do not disclose recipes to anyone, Microsoft included.**

### 4.7 PPA-1 Self-propelled long-body service and care vehicle
- **Closest Microsoft item:** none at Ignite. **Overlap: None. Risk: None. Opportunity: None** (not Microsoft's business).

### 4.8 PPA-2 Floating fibre-ice module with thermosyphon cooling, foam-cored pontoon
- **Closest Microsoft item:** Fairwater closed-loop liquid cooling and Microsoft's "cooling designs that conserve water" ([S12](https://blogs.microsoft.com/blog/2025/11/12/infinite-scale-the-architecture-behind-the-azure-ai-superfactory/); [keynote transcript PDF](https://news.microsoft.com/events/wp-content/uploads/2026/11/Nadella_TRANSCRIPT_Ignite-Keynote_Nov-2026.pdf)).
- **Overlap: Low** (both reject evaporative water use; the is a floating cold-core module, theirs is chilled loops). **Risk: Low. Opportunity: Low** (a floating cold-core idea could suit remote or water-edge sites; no Microsoft signal).

### 4.9 PPA-3 Lightweight hull (laser-welded sandwich panels, foam-glass flood limiting)
- **Closest Microsoft item:** none. **Overlap/Risk/Opportunity: None.** (ITAR/secrecy-box flag from the file still applies.)

### 4.10 PPA-4 Power island and modular compute campus (curtailable tie, DC bus, warm-water loop, heat export)
- **Closest Microsoft item:** Maia 300 rack power and telemetry (50 V busbar, dual feeds, power-capped operating points, dynamic power allocation) (S5); Fairwater sites and the Crane nuclear agreement (S12).
- **Overlap: Medium.** Microsoft already runs datacenters on firm power deals and manages workloads against power and cooling limits.
- **Prior-art risk: Medium-high on the *general* ideas** (the strategy file already rates PPA-4 weak, with section 101 risk, and cites US 2025/0192559 A1 and US 12,244,147). Microsoft's Oct 12 public text adds to the "power-aware compute" pile. The specific pieces (warm-water loop *with* heat export and thermal store, curtailable battery-backed tie) were not described in what I read.
- **Opportunity: Low-medium.** Microsoft is a *customer of power*, not a licensee of campus layouts. Still, the heat-export and warm-loop ideas pair with the "community-first" and water-saving messages in Nadella's remarks.

### 4.11 PPA-5 Orbital solar compute blocks and energy return packs
- **Closest Microsoft item:** Azure Space / Orbital (satellite connectivity and ground data), Microsoft Research OrbitalBrain (ML training with satellite compute).
- **Overlap: Low.** I found **no** Microsoft orbital datacenter announcement at Ignite or this year. The prior art file already lists Google Suncatcher for this family.
- **Risk: Low from Microsoft. Opportunity: Low** (no Microsoft sign it wants space compute).

### 4.12 PPA-6 Multi-fab industrial park
- **Closest Microsoft item:** none. **Overlap/Risk/Opportunity: None.**

### 4.13 Nuclear power and heat (site use only; separate from the chip filing)
- **Closest Microsoft item:** Crane (TMI-1) restart power agreement (S12).
- **Overlap: Low.** Microsoft is a nuclear power *buyer*; the file is balance-of-plant / campus loops and stores, no core, fuel or plant design.
- **Prior-art risk: None for novelty** (site-level only). Keep it in its own folder and filing as planned.
- **Opportunity: Low-medium.** The Crane deal shows Microsoft will pay for firm clean power next to compute; the warm-loop and heat-store site notes could pair with such a site, but only via a site developer or utility, and only after counsel review of the nuclear and export questions.

### 4.14 Not one of the, but related: Project Silica (Microsoft optical glass storage)
- **Overlap: Low** in name only: archival write-once glass versus the fast latching memory. No risk found; no product. Put on the watch list in case it moves into active memory.

---

## 5. Honest limits

- Free keyword searching only. It cannot see unpublished Microsoft patent applications (18-month delay) and it is not a freedom-to-operate opinion. **Microsoft Technology Licensing files a lot**; I found one relevant granted patent on hollow-core fiber coupling ([US 12,791,796, granted 10 Nov 2026](https://exa.ai/library/legal/patent/f4b2ky2tdwg)) but its subject (coupling solid-core fiber to hollow-core fiber) is different from the memory tower. Counsel should still look at Microsoft's optical and cooling filings.
- Ignite is still running (Nov 17–20). Days 2–4 may add hardware or photonics items.
- No Microsoft person, email, or site was contacted.
- Dates matter: any Microsoft publication **before the filing date** is potential prior art against later-filed claims. Nothing here is a reason to rush a bad filing; it is a reason not to sit on the $65 provisional once the owner is ready.

---

## 6. Watch-list additions (suggested; nothing added to a routine without the OK)

1. **Maia 300 technical paper** (promised by Microsoft; check for any optics, memory-interface or thermal text).
2. **MOSAIC follow-ups and commercialization** (late 2027), and Microsoft / MediaTek patent publications on microLED imaging-fiber links.
3. **In-chip microfluidic cooling** moving toward production.
4. **Ignite days 2–4 and the Book of News** updates (Nov 18–20): hardware, photonics, quantum items.
5. **Project Silica** (any move from archive toward active memory).
6. **Majorana 2 / quantum control hardware** news (for the quantum-rack use).
7. **Crane (TMI-1) restart status** (NRC licensing, 2027 target) for the nuclear-site note.

## 7. Choices for project (numbered; the pick makes it the)

1. Tell counsel about MOSAIC when the lawyer package goes out (add it to the paid-search read list)? A yes adds one line to COUNSEL-LIST; claims stay as they are.
2. Add the 7 watch-list items to a weekly check? (A routine; free; nothing sent.)
3. Add a "buyer notes" line to MARKET-MAP: Microsoft as a likely partner-route buyer for memory and cooling, with MOSAIC as the contact door, **after filing only**?
4. Run the full refresh (sims, drawings, claims) for this? **My recommendation: no.** This changed no content. Per design rule, I ask before any refresh.

*Backup: this file is new and no existing file was edited.*
