# Threat scan — public prototypes, roadmaps, and 2025–2026 patents

[Chat quote omitted]

**Private working memo. 17 November 2026, America/Los_Angeles (PT).**  
project,: “” (verbatim in the idea log). Authorized_by [pt817u].

This is a **free, public, keyword-only** scan of prototypes, demos, roadmaps, announced plans, and recent (2025–2026) patent publications. **The claim text and secrets were not pasted into any search.** Closeness to the families (HoldGate / gating, predictive timing, TwinPath, tower / package, hollow uses, cooling / pump, shapes, flood-gate, cycler, materials) is judged from public descriptions only. Links were HTTP-checked from this box on 17 Nov 2026 PT; 404s were dropped; 403s are labelled where the official page was still confirmed. **Nothing was sent or contacted.** This is not a paid professional prior-art search (that work is still costed in `COST-OPTIONS-OPEN-ITEMS.md`).

---

## Limits (read this)

- Secret internal prototypes, unfiled applications, and private roadmaps **cannot be seen** from here. A company can be closer than the public record shows.
- A public product in the same *market* (optical I/O for AI racks) is not the same thing as *prior art* that blocks a patent. Both matter, for different reasons.
- “Does not ruin you” means: from what is public, no one has clearly already made or published the combination that is yours. It does **not** mean the Patent Office will allow every claim as written. Only counsel, after a real search, can say that.
- Keyword searches miss documents that use different words. A professional search can still find more.

---

## Top threats (plain order)

| Rank | Who / what | When | Threat | Why it matters — and why it does not “ruin” you |
|---|---|---|---|---|
| 1 | **U.S. patent publication 2026/0299193 A1** (application 19/563,126), Sorger, Yang, and Rahman, Gainesville, FL. Title: *Hollow core vertical waveguides for photonic interconnects and routing fabrics.* Priority to a 31 Mar 2025 provisional; filed 11 Mar 2026; **published 1 Oct 2026.** | Published 1 Oct 2026 | **High** for the hollow-core / vertical-waveguide *family* if you file after this publication and do not clearly distinguish your uses. **Low** for HoldGate, TwinPath, flood-gate, pump, and shapes. | This is the closest public document found to hollow-core *vertical* optical interconnects. It is prior art against later filings (35 U.S.C. 102(a)(1)) once published. It describes waveguides and routing fabrics, not hold-until-change memory, not your pump, not flood-gate uses. Counsel must read it and write around what it actually teaches. Cite Justia / USPTO application 19/563,126. **Do not** use the Google Patents path `US2026/0299193A1` (that path has previously resolved to the wrong patent). Justia: https://patents.justia.com/patent/20260299193 (box curl 403; page body retrieved 17 Nov 2026 PT). |
| 2 | **Photonic latch / pSRAM research, 2025–2026.** University of Wisconsin–Madison and USC ISI demonstrated a cross-coupled differential regenerative photonic latch on GlobalFoundries Fotonix (IEDM 2025). Related design papers: arXiv 25 Mar 2025; an npj Nanophotonics article in 2026. | IEDM 2025; papers 2025–2026 | **Medium** as prior art against a *broad* “optical latch / optical memory cell” claim. **Low** for HoldGate / predictive / TwinPath, unless those papers already teach hold-until-change and early-open gating (public abstracts describe ordinary photonic SRAM / latch cells, not that control method). | Closest public *memory* work. It shows people are building optical storage cells in a real foundry process. It does not, from the public abstracts, take your gating and timing story. Counsel must read the full papers against the claims. DOI: https://doi.org/10.1109/iedm50572.2025.11353814 (HTTP 202). IEEE: https://ieeexplore.ieee.org/document/11353814 (202). arXiv: https://arxiv.org/abs/2503.19544 (200). npj: https://www.nature.com/articles/s44310-026-00142-4 (200). ISI / Wisconsin news pages 403 from this box. |
| 3 | **Co-packaged optics is now a product, not a poster.** NVIDIA Spectrum-X / Quantum-X Photonics switches announced 18 Mar 2025; NVIDIA’s official product page, retrieved 17 Nov 2026 PT, states **Spectrum-X Ethernet Photonics is in full production.** Broadcom announced 8 Oct 2025 that Tomahawk 6 – Davisson (102.4 Tb/s CPO Ethernet switch, third generation, using TSMC COUPE) is **shipping** to early-access customers. Ayar Labs has a UCIe TeraPHY optical I/O chiplet (31 Mar 2025) and 2026 live demos with Wiwynn / TSMC / GUC. | 2025–2026 | **Medium** as market / product competition and as a backdrop that “optical I/O on a package” is known. **Low** as direct prior art for HoldGate, TwinPath, flood-gate, shapes, or your pump. | These are **network switches and I/O chiplets**, not optical memory towers and not your control methods. They raise demand and are also **buyer** candidates. They do not, from public materials, teach your families. |
| 4 | **Optical links *to* memory (plans and patents), not optical memory cells.** SK hynix and co-authors published a CPO roadmap in *Nature Electronics* (SK hynix newsroom 20 Aug 2026) arguing optical connectivity should extend to the memory interface and to shared memory pools. Celestial AI’s Photonic Fabric (HBM cache + optical I/O; module announced 29 Aug 2025) was **acquired by Marvell** (deal announced 2 Dec 2025, closed 2 Feb 2026). Apple’s U.S. patent on an optics-based distributed unified memory (published 20 Mar 2025 as US 2025/0094093 A1; granted 24 Mar 2026 as US 12,585,411) puts optical interfaces on memory packages so processors can reach a unified memory over light. | 2025–2026 | **Medium** as a future-product and patent backdrop in “optical paths to memory.” **Low to medium** as prior art for your latch / gating families. | These teach or plan optical *I/O around electrical memory*, not hold-until-change optical storage. They make the market real, and they make **Samsung, SK hynix, Micron, Marvell, and even Apple** look like licensees as much as rivals. Counsel should read the Apple patent. |
| 5 | **Lightmatter Passage M1000**, announced 31 Mar 2025: a 3D photonic interposer (about 114 Tb/s, 256 fibers, programmable waveguide network, and built-in solid-state optical circuit switching). L200 CPO line planned for 2026. Official Lightmatter pages 403 from this box; the announcement is widely reported and was confirmed in search results from Lightmatter’s own 31 Mar 2025 press title. | 31 Mar 2025; EVK / demos into 2025–2026 | **Medium** for tower / package / on-chip optical switching crowding. **Low** for HoldGate and the other control families. | Closest *commercial package* to “optics under or through a big die complex.” Still an interconnect interposer, not your memory method. Could be a partner or a competitor on I/O, not a copy of your gating story. |

A crowded but **lower** “ruin” risk: in-chip microfluidic cooling (Microsoft official article, 2025, URL 403 from this box: https://news.microsoft.com/source/features/innovation/microfluidics-liquid-cooling-ai-chips/), TSMC / conference microcoolers, and MEMS optical circuit switches for the datacenter (Lumentum, HTTP 200). Those crowd cooling and switching in general. They do not, from public pages, teach your hybrid heat-plus-electric pump, the taller outside loop, or flood-gate uses.

---

## What still looks like yours (from the public record)

From this scan, the following still look **differentiated** — meaning no public prototype, roadmap slide, or 2025–2026 patent found here clearly already has them:

- Hold-until-change / activity-signal **gating** of optical paths (HoldGate).
- The **predictive, one-window-early** gate rule.
- **TwinPath** timing (the earlier / higher treatment of the short path).
- The **memory-tower package** as you have it, including your combinations.
- **Typographic / symbol path shapes.**
- **Flood-gate** uses (cooling valve, shielding, climate / environment), as setup-scale gates, not a rack MEMS switch.
- The **hybrid heat-plus-electrical pump**, including the named drive species, and the **taller external loop** with the package / CDU hybrid.
- The **combinations** of the above.

What is *not* uniquely yours, and should not be claimed as if it were: “optical I/O,” “co-packaged optics,” “a photonic interposer,” “a photonic latch cell” in the abstract, “hollow-core waveguides” in the abstract, or “liquid cooling a package.” Those are now a crowded public field. Your value is in the **control methods, combinations, and specific structures** that the public products do not show.

---

## Urgency — should you file the $65 provisional soon?

**Yes. File the $65 micro-entity provisional soon.**

Plain reasons:

1. Optical I/O for AI is no longer only a conference demo. NVIDIA’s official product page says Spectrum-X Ethernet Photonics is in full production. Broadcom is shipping a third-generation CPO switch. Waiting does not make the field quieter.
2. A hollow-core vertical-waveguide patent application **published on 1 Oct 2026** — six weeks ago. Photonic-latch papers landed in 2025–2026. Anything published before you file can be used against you. You cannot “get in front of” what is already public, but you can stop the next wave from counting against a later filing.
3. This scan cannot see secret work. The only way to lock a date against what you have already invented is to file.
4. Filing first is also the rule already on the books for outreach: no teasers, no offers, no talks that teach the invention until at least the $65 paper is on file.

Filing does **not** by itself beat the Sorger hollow-core publication or the pSRAM papers. It *does* give you a date, and it lets counsel write claims that point at what is still yours. That is the honest urgency.

---

## Suggestions for counsel (not applied — claims were not changed)

1. Read **US 2026/0299193 A1** (app. 19/563,126; priority 31 Mar 2025) in full. Distinguish hollow-core *uses* that it does not teach (coolant in a core, micro-assist, flood-gate, typographic shapes, combinations with HoldGate / TwinPath). Do not claim “a hollow-core vertical waveguide” as if it were new in the abstract.
2. Read the **IEDM 2025 photonic latch** and the 2025–2026 pSRAM papers in full. Keep independents on **hold-until-change and timing / path control**, not on “an optical latch” or “photonic SRAM” as such.
3. Read **Apple US 2025/0094093 A1 / US 12,585,411** (optics-based distributed unified memory) and the Oxford photonic CAM patents (US 12,456,515, granted 28 Oct 2025; related US 12,469,550). Distinguish optical *access to electrical or CAM memory* from your storage-and-gating method.
4. Keep the independents **narrow enough to be yours** (control, timing, tower combinations) and **not so broad** that a CPO switch, a Passage-style interposer, or a TeraPHY chiplet looks like the same invention.
5. A professional prior-art search, already costed, should specifically cover hollow-core vertical interconnects, photonic SRAM / latches, optical HBM or optical memory-package I/O, and package-level heat-driven pumps. This free scan is not a substitute.
6. File at least the $65 provisional **before** any outreach or demo conversation.

Nothing above was written into the claim drafts. v1–v6 were not edited this pass.

---

## Companies that look like buyers or partners, not only threats

These names showed up because they are building or planning optical I/O around AI compute and memory. That is exactly the buyer map already in `MARKET-MAP.md`. A rival product in interconnect is often a **licensee** for a differentiated memory or gating method:

- **NVIDIA** — CPO switches in production; huge packaging and memory-I/O need. Buyer / partner candidate. Not, from public materials, a HoldGate prototype.
- **AMD** — acquired Enosemi (28 May 2025) to speed CPO for next-gen AI systems. Buyer / partner candidate. Trade-press notes about a 2027 optical MI500 are not treated here as an official product spec.
- **Broadcom** and **Marvell** (now with Celestial AI’s Photonic Fabric) — switch and scale-up fabric vendors who may want a memory-side story. Buyer / partner candidates.
- **Intel** — OCI chiplet still described as a prototype (OFC 2024 demo; 2025 technical follow-up). Optical I/O, not optical memory. Possible licensee; Intel still will not take unsolicited invention submissions (already in the outreach guide).
- **TSMC** — COUPE is a **foundry platform** (confirmed in Broadcom’s 8 Oct 2025 release, with a TSMC quote). Not a product rival. Later, a place to build, not a patent buyer in the usual sense.
- **Samsung, SK hynix, Micron** — memory companies moving toward optical interconnects at the memory interface (SK hynix’s 20 Aug 2026 *Nature Electronics* roadmap is the clearest official statement). Natural licensees for a differentiated optical-memory or gating family. Samsung’s detailed 2027–2029 foundry/CPO dates appeared only in trade press this pass and are labelled as such. Micron has no public optical-HBM product roadmap found here (a job posting and older patents are a weak signal, not a prototype).
- **Ayar Labs** and **Lightmatter** — I/O and interposer specialists. Could be partners or I/O competitors; they are not, from public pages, selling your memory method.
- **Apple** — no public optical-memory product, but a granted 2026 patent on optics-based unified memory. A possible quiet buyer; not a public prototype.

The rule still stands: some buyers can be worth more than cash. That is not authorization to contact anyone.

---

## Company and topic notes (what, when, closeness, threat)

### Co-packaged optics and optical I/O

**NVIDIA Spectrum-X / Quantum-X Photonics.** Announced 18 Mar 2025 (GTC / newsroom): silicon-photonics CPO Ethernet and InfiniBand switches, liquid-cooled, for AI factories. Developer blog 18 Aug 2025: Quantum-X planned early 2026, Spectrum-X second half of 2026. Official product page retrieved 17 Nov 2026 PT: “NVIDIA Spectrum-X Ethernet Photonics in Full Production” (HTTP 200). Closeness: switch-package optical I/O and liquid cooling of photonics — **not** HoldGate, TwinPath, flood-gate, shapes, or your pump. Threat: **medium** market, **low** prior art for the families. Also a top buyer. Links: https://nvidianews.nvidia.com/news/nvidia-spectrum-x-co-packaged-optics-networking-switches-ai-factories (200); https://www.nvidia.com/en-us/networking/products/silicon-photonics/ (200); https://developer.nvidia.com/blog/scaling-ai-factories-with-co-packaged-optics-for-better-power-efficiency/ (200); Optica OPN 18 Mar 2025 coverage https://www.optica-opn.org/home/industry/2025/march/nvidia_looks_to_co-packaged_optics_for_ai_factories/ (200).

**Broadcom Tomahawk 6 – Davisson.** Official release 8 Oct 2025: third-generation CPO Ethernet switch, 102.4 Tb/s, 200 Gb/s per lane, 16 optical engines, **now shipping** to early-access customers; uses **TSMC COUPE**; fourth-generation CPO at 400 Gb/s/lane is in development. Earlier TH5-Bailly CPO is already in the field (customer quotes). Closeness: same as NVIDIA — switch CPO, not optical memory. Threat: **medium** market, **low** for the families. Buyer candidate. Link: https://www.broadcom.com/company/news/product-releases/63626 (200). Investors page for the 200G/lane CPO announcement 403 from this box; the 8 Oct 2025 product release is enough.

**Ayar Labs TeraPHY.** 31 Mar 2025: first UCIe optical I/O chiplet, 8 Tb/s bidirectional, SuperNova external laser, mm-to-km reach (https://ayarlabs.com/news/ayar-labs-unveils-worlds-first-ucie-optical-chiplet-for-ai-scale-up-architectures/ 200; product https://ayarlabs.com/teraphy/ 200). 2026: Wiwynn rack-scale CPO partnership (announced ~12 Mar 2026 on Wiwynn’s site); TSMC North America Technology Symposium “Demo of the Year” for a manufacturing-ready optical engine in a chassis-level AI server (Business Wire URL failed to connect from this box; not relied on as a primary link). A January 2026 interview (Gazettabyte) said a *next* step is linking GPUs to extended memory with the same I/O chiplet — a plan, not a photonic memory chip. Closeness: optical I/O chiplet; possible future optical link *to* memory. Threat: **medium** I/O competition, **low** for HoldGate. Buyer / partner candidate.

**Celestial AI Photonic Fabric, now Marvell.** Photonic Fabric Module described 29 Aug 2025 as an SoC / module with in-die / mid-die optical interconnect, HBM3e + DDR5, 7.2 Tb/s optical connectivity, and a rack appliance for a shared memory pool. Marvell agreed to acquire Celestial AI on 2 Dec 2025 (~$3.25 B up front) and **closed 2 Feb 2026**; Marvell expects revenue later (second half of fiscal 2028). Official: https://investor.marvell.com/news-events/press-releases/detail/1000/marvell-to-acquire-celestial-ai-accelerating-scale-up-connectivity-for-next-generation-data-centers (200); https://investor.marvell.com/news-events/press-releases/detail/1005/marvell-completes-acquisition-of-celestial-ai (200). Closeness: **memory-adjacent** optical fabric (electrical HBM behind optical links), mid-die optical I/O. Threat: **medium** product / plan, **low to medium** prior art for gating families. Buyer candidate (Marvell).

**Intel OCI.** First fully integrated optical I/O chiplet demo at OFC 2024 (26 Jun 2024 newsroom; 4 Tb/s bidirectional, on-chip lasers, co-packaged with a CPU). Intel called it a **prototype** and said it was working with select customers. A September 2025 technical article still describes the path to product, not a volume ship date. Intel newsroom URL 403 from this box; coverage and a 29 Sep 2025 article: https://opticalconnectionsnews.com/2025/09/high-bandwidth-co-packaged-optical-i-o-chiplets-for-ai-interconnect/ (202). Closeness: optical I/O chiplet. Threat: **low to medium**. Possible licensee. Do not send them an unsolicited invention.

**TSMC COUPE.** A foundry photonic-engine platform. Confirmed in Broadcom’s 8 Oct 2025 release (TSMC North America president quoted; TH6 uses COUPE). Trade press describes a 2025–2026 path from pluggable modules toward COUPE-on-substrate and later on-interposer; those dates were **not** confirmed on tsmc.com this pass and are not treated as official. Threat: **low** (enabling platform, not a rival product).

**AMD.** Official blog 28 May 2025: acquired Enosemi to accelerate photonics and CPO for next-gen AI systems (https://www.amd.com/en/blogs/2025/amd-acquires-enosemi-to-accelerate-co-packaged-optics-innovation.html 200). That is a real plan. Trade-press stories about a 2027 Instinct MI500 optical / CPO design are **not** treated as an official datasheet here. Threat: **low to medium** market; **low** prior art. Buyer candidate.

### Memory vendors and “optical HBM”

**SK hynix.** Official newsroom 20 Aug 2026: a *Nature Electronics* paper, “Co-packaged optics for high-performance computing and artificial intelligence,” with a roadmap that memory, packaging, and optical compute interconnects should co-evolve, and that optical connectivity should eventually extend to the memory interface and shared memory pools (https://news.skhynix.com/en/cpo-in-nature-electronics/ 200). This is a **roadmap and a research paper**, not a shipping optical-HBM stack. Threat: **medium** as a future plan in the market; **low** as a prototype of the method. Prime buyer / partner.

**Samsung.** Trade-press reports (not samsung.com this pass) describe a silicon-photonics / CPO foundry path (optical engine around 2027, turnkey CPO later). Treat as unconfirmed official dates. No public “optical HBM product” was found. Threat: **low** as a verified prototype; **medium** as a likely future player. Buyer candidate.

**Micron.** No public optical-HBM or photonic-memory product roadmap was found this pass. A job posting for an optical-interconnect design architect is a weak signal. Older patents on optical vias in stacked memory (reported in secondary commentary) should be on counsel’s list; they were not independently opened as 2025–2026 publications here. Threat: **low** public prototype; residual patent risk for stacked optical vias is for counsel.

### Optical memory / latch research and patents

**Wisconsin / ISI photonic latch (IEDM 2025)** and **pSRAM design papers (2025–2026).** See Top threat #2. Closest public *memory cell* work. Does not, from abstracts, take HoldGate or predictive timing.

**Oxford University Innovation — photonic content-addressable memory.** US 12,456,515 B2 granted 28 Oct 2025 (filed from a 2022 PCT, 2021 UK priority): a photonic CAM that compares search and content on wavelengths. https://patents.google.com/patent/US12456515B2/en (200). Related US 12,469,550 B2 (200). This is associative / CAM search in optics, not hold-until-change random-access optical memory. Threat: **low to medium** if a claim is written too broadly as “optical memory”; **low** for HoldGate as described publicly.

**Apple — optics-based distributed unified memory.** US 2025/0094093 A1 published 20 Mar 2025; granted 24 Mar 2026 as US 12,585,411. Memory die packages with optical interfaces, processors reaching a unified / distributed memory over light. https://patents.google.com/patent/US20250094093A1/en (200). Threat: **medium** as a big-company patent on optical *access* to memory packages; **low** for your gating / tower methods unless a claim is written as “optical memory I/O” in the abstract. Also a possible quiet buyer.

### Hollow-core / vertical optical interconnects

**US 2026/0299193 A1 (Sorger et al.).** See Top threat #1. Hollow-core vertical waveguides for 3D photonic routing; priority 31 Mar 2025; published 1 Oct 2026. **Highest prior-art hit** in this scan for the hollow-core family.

**Other 2025 papers** on through-silicon or 3D nitride waveguide interposers exist (IEEE JSTQE and ECOC 2025 items appeared in search). They add to a crowded “vertical / 3D optical interconnect” literature. Counsel should include them in a professional search. They do not, from titles and abstracts, take HoldGate.

### Package cooling

**Microsoft / Corintis microfluidic cooling.** Microsoft Source feature (2025) describes coolant in hair-thin channels in the silicon, better heat removal than a standard cold plate. Official URL https://news.microsoft.com/source/features/innovation/microfluidics-liquid-cooling-ai-chips/ (403 from this box; article confirmed via search). Later 2026 conference talk titles mention direct-to-silicon microfluidic cooling, including a GH200-class validation in secondary reports. IBM had stacked-chip water cooling many years earlier. Threat: **medium** crowding of in-package liquid cooling; **low** for your specific hybrid pump, taller external loop, and flood-gate valve uses, which were not found in these public pages.

### Switch fabrics (MEMS / acousto-optic / solid-state)

**Lumentum** and others sell MEMS **optical circuit switches** for AI datacenters (millisecond-scale, rack or spine). https://www.lumentum.com/en/blog/optical-circuit-switches-in-ai-hyperscale-data-centers (200). **Lightmatter** claims built-in solid-state optical circuit switching on the M1000 interposer. Acousto-optic fabrics were **not** found as a shipping AI-datacenter product in this pass. Threat: **low to medium** for a generic “optical switch / shutter” claim; **low** for your cycler and flood-gate *uses*, which are not rack OCS.

---

## Bottom line

No public prototype or announced plan found today **copies your core method** or clearly “ruins you in everything.” The risky part is narrower: hollow-core vertical waveguides are now in a published 2026 patent application, photonic latch cells are in 2025–2026 papers, and optical I/O to memory is a live industry plan. That is enough reason to **file the $65 provisional soon** and to have counsel read the documents named above. It is not enough reason to panic or to sell the family.

Nothing was sent or contacted in the making of this scan.
