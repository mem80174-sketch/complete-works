# Where project stands against the three posts (Fri Dec 4, 2026, written)

You asked: "lmk where I stand with my things."

This file gives dates and what the filed text says, side by side. It makes no claim about the breach you raised. It does not say any company copied anything.

How this was made: the filed spec text is the local copy of each filed PDF under (the same PDFs the Dec 3 filed-check matched to the filing records). I searched all 34 filed specs for the key words and read the sections that matched. I did not re-read drawings, did not open Patent Center, and did not contact anyone. The company facts come from the three posts, the SemiAnalysis thread (read with the X connector), the NVIDIA blog the post links to, and public web pages named below.

## 1. Your filings in question (USPTO receipt dates, Eastern Time)

| Docket | Application no. | Filing date | What it is |
|---|---|---|---|
| PPA-FS-A | 64/205,038 | 11/23/2026 | Optical memory hold-until-change; memory towers |
| PPA-FS-C | 64/205,061 | 11/23/2026 | Multi-lane path family, "stacked-bridge lane" |
| PPA-14 | 64/205,094 | 11/23/2026 | Compatibility-bridging GPU software platform |
| PPA-16 | 64/205,358 | 11/24/2026 | Chambered paths; rack board as base/interposer |
| PPA-17 | 64/206,028 | 11/24/2026 | Light-decoded core, multi-lane three-way converter |
| PPA-18 | 64/206,175 | 11/24/2026 | Equal-length branching superlink |
| PPA-19 | 64/209,179 | 11/30/2026 | Self-building factory; stacked memory packages on an interposer |
| PPA-20A | 64/209,196 | 11/30/2026 | Build detail: package, towers, bridge substrate, panel |
| PN-8A | 64/209,401 | 12/01/2026 (printed 12:06:40 AM ET) | Rack pads, super path to the processing unit |
| PN-9A | 64/210,233 | 12/01/2026 (received 11:07:41 PM ET =) | Single-unit stacked processor ("crystal unit") |
| PN-9B | 64/210,235 | 12/01/2026 (received 11:12:19 PM ET =) | Plug-in memory stick family for stacked memory towers |

Sources: `filed-check-/PATENT-CENTER-RECEIPT-HISTORY-.csv` and `aia122-/project-pdfs-/CATALOG.md`. All 34 were filed between 11/23/2026 and 12/01/2026, so every one of them was filed before any of the three posts.

**Unfiled items checked:**
- The unfiled run (`full-run-`): I searched the Dec 4 gap ledger and item lists for KV cache, cache swapping, tuning/serving configuration, silicon bridge, EMIB, interposer and reticle. No item there is about those. The plug-in memory stick row (#378) was filed as PN-9B. The run's sim records do hold two related sim results on your own items: HBM stack thermal (FAIL at worst case: without channels and with underfill bonds, 16-, 24- and 32-high stacks exceed 95 C; the rest of that line, about your interleaved channels plus hybrid bonds, is cut off in the source file) and single-die yield over the reticle (FAIL for one die; PASS for one package/3D stack with known-good chiplets). Those are run records, not filed text.
- JX-PPA-040 (lanes draft, not filed): one line about lanes in "a data path or memory path of a processing device, or in a light path of an optical stack" (claim 14 of the draft). Nothing on caches, tuning or silicon bridges.
- PN-9C (held, not filed): heat-activated split cells on exhaust. No overlap with these posts.

---

## 2. Post 1: SemiAnalysis, KV cache swapping (thread of 3)

**What they showed.** An analysis thread, not a product.
- (1/3) "We think KV cache swapping becomes the metric that matters most for agentic inference. Agents work in turns, and while one waits on a tool, its cache often leaves the chip. Every turn has to bring it back."
- (2/3) "On HBM GPUs, a slow fetch can hide behind the queue... Nvidia's LPX pairs 128 GB of SRAM with 12 TB of DDR5, which, as we wrote in March, can hold KV cache."
- (3/3) "SSDs are best for holding long contexts that sit idle. DDR5 is best for active agent sessions: one DDR5-6400 DIMM moves 51.2 GB/s, 3.7x a PCIe Gen5 SSD (14.0 GB/s)."
- The other posts in the thread are replies from other accounts. They are not SemiAnalysis statements and are not used here.

**What was public before, and since when** (all before your 11/23–12/01 filings unless marked):
- Offloading KV cache from GPU to CPU memory or disk: FlexGen (2023); the vLLM PagedAttention paper, arXiv 2309.06180 (Sept 2023), which describes block tables and CPU-RAM swapping for preempted requests; Mooncake's KV-cache store over CPU, DRAM and SSD (Qin et al., 2024); LMCache multi-tier backends; NVIDIA Dynamo documentation lists LMCache and FlexKV as KV offload backends (I did not pin the Dynamo date).
- DRAM next to the accelerator for KV cache: NVIDIA Groq 3 LPX, 128 GB SRAM and 12 TB DDR5 per rack, NVIDIA technical blog dated Mar 16, 2026; SemiAnalysis's GTC 2026 write-up is dated Mar 24, 2026.
- Plug-in memory in the expansion-slot form: Samsung announced its CXL memory module (CMM-D) on May 11, 2021; Micron announced sampling its CZ120 E3.S 2T CXL 2.0 modules on Aug 7, 2023.
- The Dec 4, 2026 thread itself is after all your filing dates.

**Your matching items and what the filed text says**

| Item | Filed | Spec text |
|---|---|---|
| PN-9B (JX-PPA-038) | 64/210,235, 12/01/2026 | "Path A (M tier 9302): a memory-slot stick 9310 carries the towers behind an interface bridge 9314 so the stick presents as standard memory to the host." "Path B (P tier 9303): an own-protocol plug-in module 9320 (drive form) or add-in card 9326 carries the towers behind a protocol controller 9322 on an expansion link (for example CXL on PCIe)." "Path C 9330 has a host board 9335 with host memory slots 9334 holding public DDR5 sticks 9333, and a host package 9331 with towers on the host package 9332." Link ceilings in the spec: "about 44.8 GB/s for DDR5-5600, 64 GB/s for DDR5-8000, 31.5 GB/s for PCIe 5.0 x8 and 63 GB/s for x16." Limit: "Every path is capped by its slot link. The family is a capacity and buyer-option family, not a bandwidth family; the on-package towers stay the bandwidth tier." Also: "Tower height in this application is a design choice. It is not yet modelled and is set by test." Figures are labeled "first-order model estimates (sim)... not measurements." |
| PN-9A (JX-PPA-037) | 64/210,233, 12/01/2026 | Version table: P version "towers as main memory"; C version "high-bandwidth memory plus towers." "A memory-cooling layer 9201 with coolant tunnels 9203 lies between the logic stack 9200 and each memory stack 9202, so the logic heat leaves through the tunnels and the hollow core instead of passing through the memory." Model rows: memory on logic with hybrid bonds 49-63 °C, with the tunnel layer and hollow core "about 32 °C". "keeping chip-to-chip messages inside one unit gives 1.04 / 1.17 / 1.50× decode throughput and saves 88.9-97.8 % of inter-chip data-movement energy" (labeled a model figure). |
| PPA-FS-A (JX-PPA-FS-A) | 64/205,038, 11/23/2026 | "A storage element holds a data value until an incoming bit differs from that value... The storage element may sit in a memory tower of the package." |
| PPA-20A | 64/209,196, 11/30/2026 | Table row 32: "Memory tower ... Stack of memory dies 34 with per-layer prism 106 and latch 122 ... Stacked dies, 8 to 16 high in the example class." Row 34: memory die with "power and ground through-vias only (no data through-vias)." Two-phase coolant inside the tower and a hollow tower core (rows 202, 208). |
| PN-8A | 64/209,401, 12/01/2026 | Super path "placed between the power/light source and the GPU, CPU, HBM or other part"; super unit "lessens ''". |

**Search result for the posts' own subject.** I searched all 34 filed specs for "KV", "kv cache", cache swapping/offload, "tool call", and agent-turn language. There are zero hits for KV cache. The word "cache" appears in only two places: PN-9A (last-level cache per unit in the processor table) and PN-8E1 ("", the Nov 21 words about path length). "Agent" appears in PPA-15 etc. only as malicious software agents, not AI agents waiting on tools.

**Gaps, stated as facts**
- In your filed text and not in their thread: optical hold-until-change memory in towers; a memory-cooling layer and hollow coolant core between logic and memory; stick and module forms that carry towers behind a bridge or protocol controller; with-and-without control-layer versions; tower count and height sized to the slot link.
- In their thread and not in your filed text: the KV-cache-per-agent-turn framing, tool-wait behavior, DDR5-vs-SSD tiering by session activity, DDR5-6400 at 51.2 GB/s (your spec lists DDR5-5600 and DDR5-8000), and SRAM-plus-DDR5 racks.
- Your PN-9B says its family does not raise bandwidth beyond the slot link. The thread's subject is how fast a cache can be brought back. The filed text does not describe KV cache or cache-return time.

---

## 3. Post 2: NVIDIA AI, NIM tuned configurations (blog dated Dec 4, 2026)

**What they showed.** NVIDIA's blog "How NVIDIA NIM Tuning Delivers 2x Throughput for Open Models" (the nvda.ws link redirects there). Key facts from it:
- An automated agentic workflow tunes "KV cache precision, batching, CUDA graph sizes, and speculative decoding" while holding "model weights, checkpoint, precision, GPU topology, and context length constant."
- 37 open models on B200, H200 and GB300 NVL72: "a geometric mean of 1.39x over 58 model–GPU combinations." The largest gain listed is 2.01x (Gemma 4 26B on H200). "Up to 2x" in the post is the top case, not the average.
- Shipped profiles use "FP8 KV cache and KV cache offloading to host memory for long-context models," tuned token budgets, larger CUDA graph captures, kernel selection, and speculative decoding (MTP, EAGLE3, draft heads).

**What was public before, and since when**
- NVIDIA NIM itself: launched Mar 18, 2024 at GTC (NVIDIA press release): pre-built containers with Triton Inference Server and TensorRT-LLM. NVIDIA's NIM technical blog from that launch says NIM "leverages optimized inference engines for each model and hardware setup."
- KV-cache offload to host memory: see Post 1 list (2023 onward).
- Speculative decoding and FP8 KV cache are named in the blog as existing techniques. I did not date them separately.
- The agentic tuning workflow and the 37-model profile set are published Dec 4, 2026, after your filings.

**Your matching items and what the filed text says**

| Item | Filed | Spec text |
|---|---|---|
| PPA-14 | 64/205,094, 11/23/2026 | "[0002] ... software platforms that let programs written for an existing graphics-processing-unit (GPU) or accelerator programming platform run on a different, native platform." It is "a replacement for an existing accelerator programming platform" released "as a ladder of packages." It contains a sealed matching zone, a whole-difference rounding rule, and a tier ladder. Job router: "decides which jobs go to a brain by strength of task plus duration, or strength of task times duration; both may be tried and the better chosen." Also "[0051] ... may also act as a control layer for hardware (cooling, power, burst, prefetch, and routing timing)." |
| PPA-20C | 64/209,170, 11/30/2026 | Build detail, parts and assembly order for the hybrid software package (PPA-14's family). |
| PN-9B control layer | 64/210,235, 12/01/2026 | "A tower gate 9342 idles towers that are not in use, and an interface gate 9343 idles bridge or link parts that are not in use." This gates hardware power. It does not pick serving settings. |

**Search result.** I searched all 34 filed specs for tuning / auto-tuning / profile / serving configuration, KV cache precision, batching, CUDA graphs, and speculative decoding. PPA-14 and PPA-20C have no text on tuning serving settings for a model on a GPU. The earlier chat line that NIM is "the same idea as your GPU software platform" was a loose description. The filed text of PPA-14 is a CUDA-compatibility translator with tiers. NIM tuning is runtime configuration search. The overlap in the text is general only (software drawing more from the same hardware, and job routing).

**Gaps, stated as facts**
- In your filed text and not in NVIDIA's blog: the sealed translation zone, vendor-to-native tier unlock, whole-difference rounding, hybrid packages that carry both paths.
- In NVIDIA's blog and not in your filed text: measurement-gated automatic search over serving settings, FP8 KV cache precision, KV offload to host memory as a tuned option, CUDA graph sizing, speculative decoding, the 37-model benchmark set.

---

## 4. Post 3: Intel EMIB-T per @imnotharsh / ZDNet Korea (post ; roundtable Dec 4, 2026 Korea time)

**What they showed (Dec 4 roundtable, as reported).** First customer tape-outs on EMIB-T done; HBM testing on 9x-reticle packages complete with Samsung, SK hynix and Micron; 120×120 mm (9x reticle) packages validated with 20+ EMIB-T bridges and initial production begun (Chosun, MoneyToday); 14x-reticle warpage control solved; 240×240 mm (40x reticle) with 200+ bridges in development; ramp in 2027; Microsoft announced Nov 18, 2026 that it will use EMIB for its own silicon (Microsoft's release names no chip or date). Sources: ZDNet Korea 2026-12-04 (zdnet.co.kr/view/?no=20261204143035), Chosun English 2026-12-04, MoneyToday 2026-12-04, Neoteo, Microsoft Source 2026-11-18.

**What was public before, and since when**
- EMIB (silicon bridges embedded in the package substrate in place of a full interposer): described publicly in a May 2016 ECTC paper (Mahajan et al.); Altera announced Stratix 10 devices using EMIB on Jun 8, 2015 (per a secondary summary); Intel announced the first consumer product using it on Nov 6, 2017 (Intel press release, Core + HBM2 + AMD graphics in one package); Intel states EMIB has been in volume production since 2017.
- EMIB-T (TSVs in the bridge for vertical power delivery, aimed at HBM): announced Apr 29, 2025 at Intel Foundry Direct Connect; Intel's EMIB Technology Brief is dated July 2025.
- HBM beside a processor on a silicon interposer (2.5D): public for years. Your own PN-9A background says so.
- Everything specific to the Dec 4, 2026 roundtable (tape-outs, three-supplier HBM validation, 120×120 mm production, 240×240 mm plans) and Microsoft's Nov 18, 2026 announcement are after your 11/23–11/30 filings. The Nov 18 date is before your 12/01 filings (PN-9A, PN-9B) and before PN-8A (12/01) but the Microsoft release only says EMIB will be used; it describes no chip design.

**Your matching items and what the filed text says**

| Item | Filed | Spec text |
|---|---|---|
| PPA-20A | 64/209,196, 11/30/2026 | Table row 26: "Bridge substrate | Under package 22 | Embedded bridges join dies side by side | Organic substrate with embedded silicon bridges." Row 22: "T3 package outline ... Example outline 120 x 150 mm ... Bridge-type substrate." Tier text: "C (cheapest): bridge substrate 26 with tiles on the bridge base." Row 24 puts the T4 package on a glass panel "not placed on a bridge substrate of today's maximum size." The spec uses bridge substrates as the base the package sits on. It does not name EMIB and does not call the bridge the invention. |
| PN-9A | 64/210,233, 12/01/2026 | Background: "Today's large processors place compute dies and high-bandwidth memory side by side on an interposer, or stack compute dies on base dies... package size is capped by reticle multiples." "Public examples include 2.5D packages, hybrid 3.5D stacks, wafer-scale processors, interlayer microfluidic cooling, vertical power modules and backside power networks." Section 6.15: "a larger reticle-class crystal 9221 of about 8,151 mm² (9.5 reticles) or about 12,012 mm² (14 reticles)." Joints: "hybrid bonds (copper or nanotwinned copper) between layers; through-silicon vias." Power: "Four sides through the pads" and "Base converters" with modeled delivery loss. No silicon bridges between dies are described. |
| PN-9B | 64/210,235, 12/01/2026 | "Interface bridge 9314" is defined as "a memory-interface PHY and bridge between the towers and the edge connector" on a memory stick. That is a different part from Intel's die-to-die silicon bridge. The word "bridge" means two different things here. |
| PPA-FS-C | 64/205,061, 11/23/2026 | "A path family: path pairs, stacked paths, a rotated stack as an alternate, a tall or thick lane, and a stacked-bridge lane." Claim 6: "...an upper path, a lower path, and a connecting bridge." PPA-20A row 858: "Stacked-bridge lane | Lane carried over a stack of bridges | Waveguide on stacked bridges." This is a light-path geometry. The text does not define the bridge as an embedded silicon bridge. |
| PPA-16 / PPA-19 | 64/205,358 (11/24), 64/209,179 (11/30) | PPA-16: the rack board piece "may be the base, interposer, or package board on which memory and processors sit." PPA-19: hexagonal stacked memory modules "mounted on a rectangular interposer 516." Interposers are described; bridges replacing an interposer are not. |
| PPA-18 (superlink), PPA-17 (multi-lane converter) | 64/206,175, 64/206,028 (11/24) | Rack- and system-level equal-length links and a processor core with multi-lane converter. Nothing in them describes a die-to-die bridge, TSV-in-bridge power, or HBM package validation. |

**Search result.** "EMIB" appears in none of the 34 filed specs. "Silicon bridge(s)" appears only in PPA-20A (row 26 above). "TSV/through-silicon" appears in PN-9A (joints list) and PPA-20A (memory die power and ground vias).

**Sizes, so the numbers are not mixed up.** Your 8,151 mm² and 12,012 mm² are silicon areas (858 mm² per reticle × 9.5 and × 14). Intel's 120×120 mm is the package outline (14,400 mm²), which it calls 9x reticle size. Your PN-9A model lists a 6P crystal at "9.5-reticle CoWoS-L (2027)" and a "14-reticle CoWoS (2028, planned)" as public reference points.

**Gaps, stated as facts**
- In your filed text and not in what Intel showed: hex and hex-capsule stacked body, hollow coolant core, textured interlayer tunnels, memory-cooling layer, gelled water burst buffer, edge prism and reverse-prism optics, optical memory towers with hold-until-change latches, altermagnetic hold layers, spare units with map-out, Rubik's-cube light-trap rooms, rack pads as multi-side power entry.
- In what Intel showed and not in your filed text: embedded silicon bridges between dies as the package-level connector, TSVs inside the bridge for vertical power, 20+ bridges at 120×120 mm and 200+ at 240×240 mm, three-supplier HBM validation, warpage control at 14x, yield and reliability results, named customers.

---

## 5. Plain date facts

1. **What counts against you.** Under the first-inventor-to-file rules (35 U.S.C. 102(a)(1) and (a)(2)), what was publicly disclosed before a claim's effective filing date can be used against that claim. For you that means: EMIB (2015–2017), EMIB-T (Apr 29, 2025), NIM (Mar 18, 2024), KV-cache offload work (2023–2024), CXL memory modules (2021, 2023) and NVIDIA LPX (Mar 16, 2026) were all public before 11/23/2026. They bear on what you could claim in each area. They do not change what your filed text says.
2. **What cannot count against what you filed.** Material first made public after your filing date cannot be prior art against subject matter that your filed provisional supports, if a later nonprovisional claims that provisional's date. The three posts (Dec 4, 2026), the Intel roundtable (Dec 4, 2026), NVIDIA's tuning blog (Dec 4, 2026) and the Microsoft announcement (Nov 18, 2026) are all after your 11/23–11/30 filings. Only the Dec 4 items are also after the 12/01 filings. The Microsoft announcement (Nov 18) is before the 12/01 filings but says only that EMIB will be used.
3. **New matter gets the later date.** Anything added after the provisional (for example, later ideas you add to the run) is dated by the nonprovisional that adds it, not by the provisional. Public material between the two dates is then prior art to that added matter.
4. **Overlap is not copying.** Two parties working on the same problem (memory near the chip, bigger packages, tuned serving) can arrive at similar things. A match in topic does not show that anyone took anything. This file does not say that any company did.
5. **A provisional is not examined and cannot be enforced.** Patent rights come only from an issued patent. A provisional gives a priority date only if a nonprovisional (or PCT) claiming it is filed within 12 months (35 U.S.C. 119(e); 37 CFR 1.78). For these filings that is by 11/23/2027 (11/23 filings), 11/24/2027 (11/24 filings), 11/30/2027 (11/30 filings) and 12/01/2027 (12/01 filings). All four dates are weekdays. The priority date holds only for claims the provisional text actually supports (written description and enablement under 35 U.S.C. 112(a)).
6. **Where your text stops short, in each direction:**
   - Post 1: no KV cache or agent-turn text in any filing. The memory items (towers, memory-cooling layer, sticks) exist in filed text with dates 11/23, 11/30 and 12/01.
   - Post 2: no serving-configuration tuning text. PPA-14 is a different thing (translator).
   - Post 3: silicon bridges appear once, as a baseline substrate in PPA-20A. EMIB-T's TSV-in-bridge is not in any filing of yours. Your stacked 3D body with memory cooling is not in what Intel showed.

---

## 6. Limits of this comparison

- Text search and section reading of the local filed PDFs. Drawings (FIG PDFs) were not re-read. Spec text was not re-compared to what Patent Center stores.
- Company facts are from public pages and posts read today. The Dec 4 roundtable facts come from press reports of the roundtable, not Intel transcripts. The Altera 2015 date is from a secondary summary. The FlexGen and Mooncake dates are from a search summary of surveys; the vLLM paper date is from its arXiv listing.
- I did not search patents or patent applications from NVIDIA, Intel, or others. Published patent filings could add earlier dates than the ones above.
- This is a factual date and text comparison. Claim-by-claim freedom-to-operate or patentability analysis is for counsel (counsel).
- You raised a breach. Nothing here makes any statement about it.
