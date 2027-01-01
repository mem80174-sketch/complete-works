# NVL72 post check and comparison to the related items (-)

Written (America/Los_Angeles). PRIVATE. Read-only research. NOT a filing, NOT a clearance, NOT a patentability opinion. Nothing sent, filed, or paid. The post was not added to the run, master, REGISTRY.json, NEWK, or any filing.

Labels: **PUBLIC** = NVIDIA / vendor / news, with URL. **the** = the words or the logged row. **MODEL** = a number from an existing sim file on this box (paper estimate, not a lab or bench measurement).

---

## Part 0. Your question (priority)

The words,: 

### 0a. The item names (as the owner and the files name them; not renamed)

| The words / name | Where | Master / filed name |
|---|---|---|
| "superlink" / "super unit superlink" / "hive mind" |,: "...." | master #264 all-in-one super cable (HSUPCABL1), #265 SUPERUNIT, #286 |
| "the H connect thing" |,: "...." | master #286 "H-TREE SUPERLINK" (the alias per) |
| "hive thing ... all connected and combined into one" | Nov 29, 2026 (the pick of the sealed battery choices): "" | #265 / #286 |
| "container" / "full rack container" |,: "The entire container...." | master #153 container-as-rack; #152 |
| "rack board" → "super unit" |,: "...incorporate that to this supercable... build a while new superunit... Thus eliminating common racks all together potentially" | #265 SUPERUNIT; #266 RACKLINK |

Honest note on the name "H-TREE": (line for -) says the exact text for was **not relayed**; the "equal-length branching (H-tree) layout... hive-style sharing of spare power, cooling and capacity... sectional opt-out... redundancy" description is marked there as a **relay note, not the words**. The verbatim words on this are and above. The filed text PPA-18 carries the equal-length wording.

Filed texts (read from the filed PDFs):
- **PPA-18**, 64/206,175, "Equal-length branching superlink with shared spare capacity, unit energy accounting, energy-loss follower recapture, and crystal test cores for linked computing systems and facilities." Optional claim 1: "a superlink having a root fed by the power source and a plurality of branch levels, each branch point splitting into two branches of equal length, such that a plurality of end points each lie at the same path length from the root; a chain of units joined by the superlink, the chain comprising at least two of a chambered cable, a super cable, a memory tower, a rack wrap, and a pull-out board rack; and a control layer configured to read spare power, spare cooling, and spare computing capacity of the units and to lend spare power, spare cooling, or spare computing capacity from a unit having spare to a unit needing it over the superlink." Claim 2: "the superlink carries at least two of electrical energy, coolant, light, and data along the same branches."
- **PPA-16**, 64/205,358: super cable, SUPERUNIT with wrap-around rack boards, short light and radio links from rack board to parts, claim 47 (superunits piled in a rectangular container, hexagonal or round case, open room, wall unit, "without separate racks").
- **PPA-FS-G** (64/205,090): container-as-rack; **PPA-FS-E** (64/205,075): functional rack frame; **PPA-FS-C**: multi-lane path family "in a computing package or rack" with a switchable midpoint and depot.

### 0b. What the earlier checks actually said (none compared the whole hive / H / container method to NVIDIA)

1. **Nov 30, 2026, evening PT ** `10-step4/09-new-ideas-root/COVERAGE-RACK-SUPERLINK-.md`. requested: "?" The file answers only whether each option is written in the filed texts: "Almost every option in this group is written into a filed provisional as a named embodiment, not only the preferred one. The Superlink, the new racks, the containers... are all in filed specification text." It has no NVIDIA / NVLink / Rubin comparison. It names one gap: rack feet / rack pads.
2. **Thu Nov 26, 2026, about 3 PM PT ** the words: "the cable issue is ok now right?" Recorded as internal sims, `09-tests-and-sims/SIM-REGISTRY.md`: "cables C1-C14 ... 28 records: 24 PASS, 1 partial (C7 #240 ...), 3 needs_sim". Master #286: "reach with 1 alternate per branch 94.2% at 10% break odds, 98.4% at 5%, 99.93% at 1%; 2 alternates 99.4-100%." That is a model of the branch redundancy. No NVIDIA reference.
3. **Dec 2, 2026, about 9:18- **: "Is the no cable thing like mine?" / "this procedure can check?..." note says the check compared #243, #266 RACKLINK, PPA-FS-C and PPA-16 with the Vera Rubin copper midplane. I found **no write-up file** of that check on disk. It covered the cable / midplane piece only, not the hive / H-link / container method. The "Phewww ok I'm safe" is the reaction, not a recorded clearance.
4. **Nov 26, 2026** `12-business-and-licensing/11-go-to-market/BEST-IN-WORLD-VS-MINE.md`: NVLink 6 "3.6 TB/s per GPU" row marked "No." (no defensible mapping to the headline set).

### 0c. NVIDIA public answer: is connecting the whole rack as one new?

**No. Connecting every GPU in a rack as one NVLink domain has been NVIDIA's public design since GB200 NVL72, announced Mar 18, 2024.** Vera Rubin NVL72 keeps that idea with newer parts.

| Date (PT) | NVIDIA public fact | Source |
|---|---|---|
| Before GB200 NVL72 | NVLink domain was limited to 8 GPUs on an HGX H200 baseboard (900 GB/s per GPU) | https://developer.nvidia.com/blog/nvidia-contributes-nvidia-gb200-nvl72-designs-to-open-compute-project/ (Oct 15, 2024) |
| **Mar 18, 2024** (GTC) | GB200 NVL72: 72 Blackwell GPUs + 36 Grace CPUs in one liquid-cooled rack; 18 compute trays, 9 NVLink switch trays; "cable cartridges interconnecting the GPUs and switches"; 5,000+ copper cables, "two miles"; 130 TB/s all-to-all; "the entire system to act as one giant GPU"; every GPU on all 9 switches | https://developer.nvidia.com/blog/nvidia-gb200-nvl72-delivers-trillion-parameter-llm-training-and-real-time-inference/ ; https://www.datacenterdynamics.com/en/news/nvidia-announces-liquid-cooled-gb200-nvl72-system-with-72-blackwell-gpus/ |
| Oct 15, 2024 | "four NVLink cartridges mounted vertically at the rear of the rack ... over 5,000 active copper cables ... 130 TB/s" ; NVIDIA contributed the rack design to Open Compute | OCP blog link above |
| GB300 NVL72 (shipping) | Same shape: 72 Blackwell Ultra + 36 Grace, 9 NVLink switch trays, "all 72 GPUs to function as a single multi-GPU unit"; "one per in-rack NVSwitch via the copper backplane" | https://docs.nvidia.com/reference-architectures/nvl72-ai-factory/components ; https://www.nvidia.com/en-us/data-center/gb300-nvl72/ |
| Mar 2025 / Jan 5, 2026 / **Mar 16, 2026** | Vera Rubin NVL72 (first shown as NVL144; NVL72 at CES, Jan 5, 2026; full rack release at GTC Mar 16, 2026): 72 Rubin GPUs + 36 Vera CPUs, NVLink 6, 9 switch trays; "highly modular spine as its backplane, consisting of up to four preintegrated ... copper cable cartridges that connect each tray as one"; trays are cable-free, hose-free, fanless with a PCB midplane inside each tray | https://developer.nvidia.com/blog/nvidia-vera-rubin-pod-seven-chips-five-rack-scale-systems-one-ai-supercomputer ; https://nvidianews.nvidia.com/news/nvidia-vera-rubin-platform ; https://nvidianews.nvidia.com/news/rubin-platform-ai-supercomputer |
| Mar 16, 2026 | Across racks: "a supercomputer where multiple racks purpose-built for AI work together as one massive, coherent system" (POD scale; NVLink, Quantum-X800 InfiniBand, Spectrum-X) | newsroom link above |
| **Dec 1, 2026** (GTC Washington, D.C.) | DSX POD container: "seven liquid-cooled Vera Rubin racks, fully cabled and factory tested," delivery to running in as little as 14 days; DSX MaxLPS software "steers power to the racks that need it"; Kyber Galaxy (orbital, 2027) replaces "the rack's heavy cable cartridges with a single circuit-board midplane" | https://blogs.nvidia.com/blog/ian-buck-gtc-dc-26/ |

**Is the Dec 2 post's rack a new interconnect method?** No. The post's rack is the Vera Rubin NVL72 NVIDIA announced Mar 16, 2026 (NVL144 name Mar 2025; CES Jan 5, 2026). The "one computer" rack-wide connection is the NVLink copper-spine design dating to Mar 18, 2024. What is newer in Vera Rubin: NVLink 6, cable-free / hose-free trays, 45 C cooling updates. The only new-as-of-Dec-1 interconnect item I found is the single-PCB-midplane Kyber Galaxy version for orbit (2027), which is not what the post claims. I could not tell from the photo which build it shows.

### 0d. How the all-connected hive / super-link / container method differs (the words and filed text only; PUBLIC labeled)

| | PUBLIC NVIDIA NVL72 | the (words / filed text) |
|---|---|---|
| What is linked as one | 72 GPUs + 36 CPUs, **data** all-to-all through NVSwitch trays and a copper cable spine (NVLink). Power is on a separate liquid-cooled busbar; coolant on separate manifolds. |: ; PPA-18 claim 2: "carries at least two of electrical energy, coolant, light, and data along the same branches." |
| Reach | One rack is one NVLink domain; racks join at POD scale by InfiniBand / Ethernet; NVLink domains up to 576 GPUs (GB200 blog). |: "the standard pull board rack containers...... all one like hive mind." |
| Topology | All-to-all through switch trays (every GPU to each of 9 switches). | PPA-18 claim 1 (filed text; the equal-length wording is relay text, not the verbatim): equal-length branching tree, same path length from root to each end point. The verbatim: "the H connect thing." |
| Sharing | Facility-level: DSX MaxLPS steers power to racks that need it (software; public, Dec 1 and Mar 16). | PPA-18 claim 1: control layer "lends spare power, spare cooling, or spare computing capacity ... over the superlink." The row #286 lists "hive-style sharing of spare power, cooling and capacity ... sectional opt-out." |
| Container | DSX POD: container holding seven discrete racks, cabled and factory tested. |: "The entire container... or the very walls... are the racks now"; PPA-FS-G; PPA-16 claim 47 "without separate racks." |
| Rack board | PCB midplane inside each compute tray; copper cartridge spine. |: rack board "incorporate[d]... to this supercable"; "." |

What I can and cannot say: (a) NVIDIA already connects a whole rack as one computer (public, since Mar 2024). That part is PUBLIC and not the. (b) In the NVIDIA pages I read for this check, I did not see a single link that carries power, coolant and data together on an equal-length branching tree out to containers, or a control layer lending spare cooling and computing capacity over such a link. NVIDIA does steer power across racks in software (DSX MaxLPS). That is a statement about the pages I read, not a prior-art search, and it is not a clearance. (c) the row #286 labels the public base: "H-tree clock/power distribution, mesh/ring redundancy, microgrids," and says any gain is needs_sim. (d) None of the numbers exist for this: no bandwidth, loss, or cost for the hive / superlink in the words. The only superlink number is the internal redundancy sim quoted in 0b.2.

### 0e.: "It was never mentioned... ?"

The words,: "?"

**Timeline: the steps vs when NVL72 came up in this work (all PT)**

| Date / time | The step (the words, master row) | NVL72 / NVLink raised? |
|---|---|---|
| Nov 12-13, 2026 | #11 rack board base / interposer: "[logB-4142]"; #12 rack power and cooling | Nov 16 `FINAL-RECHECK-2026-11-16.md`: earlier NVL72 yardstick (GB200: 576 TB/s at 132 kW) for the memory-package TB/s |
| Nov 16-18 | Prism optical stack tiers C/M/P |: the "NVL72?"; yardstick was memory TB/s and TB/s per kW (`PRODUCT-LADDER.md`) |
| Nov 19-20 | (sims) | `COMBINE-AI-SI-2026-11-19.md` lists Vera Rubin NVL72 and GB200 NVL72 as baselines (HBM, FP8, NVLink 3 TB/s per GPU). `ENCLOSURE-SWEEP-2026-11-20.md`: "at board scale the owner trails NVLink-5-class copper bandwidth and wins modeled latency vs PCIe/NVLink" (a modeled link-level number, not a rack-as-one check) |
| | #146 plumbing,: "... each one can be flooded" | Not raised |
| Nov 21, 3:36-3:51 PM | #151 gravity circulation (-); #152 racks and containers ("") | Not raised |
| | #153 container-as-rack | Not raised |
| Nov 22, 5:54-6:04 PM | #249 "connect straight thru to the rack" ; #252  | Not raised |
| Nov 22 (evening) | PPA-FS-A to G supplement; FS-G, FS-E, FS-C already in the filed set (listed by number in PPA-16's cross-reference table) | Not raised |
| | #264 all-in-one super cable | Not raised |
| Nov 24, 2:01 / 2:25 AM | #265 SUPERUNIT , #266 RACKLINK  | Not raised |
| **** | **PPA-16 filed**, 64/205,358 (receipt 6:59:51 AM ET) | Filed text has no NVIDIA / NVLink / NVL72 hit (my own read of the PPA-16 filed PDF) |
| **** | ****: "hive mind" / "super unit superlink" (about 14.5 hours after PPA-16 was filed) | Not raised |
| Nov 24 (evening), about 8:51 PM onward | PPA-18 packet prepared (onward) | PPA-18 filed (64/206,175; exact filing time not found in the record; the packet README still says draft, the Nov 30 master note counts it filed) |
| |: "the H connect thing" | Not raised |
| Nov 26 | `BEST-IN-WORLD-VS-MINE.md`: NVLink 6 (3.6 TB/s per GPU) row marked "No." (no defensible mapping) | Public-baseline table only |
| Dec 1 | gpu_block_ and bloom_ sims vs the Rubin **GPU** (17.5 PF FP8 dense, ~1.8 kW reported, not official) | GPU chip, not the rack, link or container |
| Dec 2, ~9:18-9:22 AM | "no cable thing like mine?" check vs Vera Rubin copper midplane (#243, #266, FS-C, PPA-16) | Chat only; no write-up file found |

So: NVL72 and NVLink appear in this work only as (a) the memory / compute TB/s yardstick, (b) a link-bandwidth number in one Nov 20 sweep, and (c) the Dec 2 cable / midplane look. I found **no file** where whole-rack-as-one NVLink was raised against the H-tree / hive / container-as-rack / PPA-16 / PPA-18 / FS-G drafts before they were written or filed. So "never mentioned" matches the record.

**What the filed texts say (read from the filed PDFs; the same three also match the parent's filed-corpus copies at `09-tests-and-sims/09-new-ideas/improve-sizing/outputs/filed-corpus`)**

Searched PPA-16, PPA-18 and PPA-FS-G for: NVLink, NVL72, NVIDIA, Grace, Blackwell, Rubin, "one computer", "single GPU", "rack-scale". **Zero hits** in all three. Also zero hits for "hive" in all three (the "hive mind" is in the words , not in these filed texts). They do not describe NVIDIA's rack, NVLink, or a public copper whole-rack-as-one as known art. They do say, in general terms, what is public:

- **PPA-18** background [0004]: "Large computing sites, vehicles, and facilities contain many units that each hold a reserve of power and cooling for their own peaks. Reserves held separately add up, and a unit with spare capacity usually cannot lend it to a neighbor. Single feed paths also fail as a whole when one link breaks or is attacked." Description [0019]: "...the superlink splits at a first branch point 114 into two branches 116 of equal length. Each branch splits again at a right angle ... as in an H-shaped tree, so that every end point 118 lies at the same path length from the root 112. Equal path lengths give equal delay, equal resistance, and equal pressure drop to every end point." [0020]: the chain is "chambered cables and a super cable ..., memory towers ..., rack wraps 124, and pull-out board racks 126 ... may carry energy, coolant, light, and data together." [0021]: control layer "lends spare from units that have it to units that need it, so the units act together as one linked group." It has no statement that a rack of GPUs on a switch fabric already acts as one computer.
- **PPA-FS-G**: "Ordinary honeycomb packing, ordinary immersion cooling, and ordinary flooded enclosures, standing alone, are not the invention. The invention is the open shape menu applied to both the container and the rack, the container or room wall used as the rack with a packed interior, the per-component housings in a shared medium, and the flood / empty / seal network in this system." It also says hexagon packing is "a public geometric fact."
- **PPA-FS-E**: "Public racks that bus power, and public material classes standing alone, are not the invention."
- **PPA-16** background [0005]: "Power cables, optical fibres, free-space optical links, radio links, serializer/deserializer (SerDes) circuits, ... are each known on their own. None of them is claimed standing alone in this application." [0062]: superunit with rack board pieces wrapped around the super cable; claim 47: superunits "piled in an enclosure ... without separate racks."
- **PPA-FS-C**: "Public on-chip wavelength multiplexing and folded optical fabrics, standing alone, are not the invention."

**Honest reasoning (not a legal conclusion).**
1. NVIDIA's "72 GPUs in a rack connected to act as one computer" is public: GB200 NVL72 (Mar 18, 2024), GB300 NVL72, then Vera Rubin NVL72 (Mar 16, 2026). See Part 0c.
2. The filed PPA-16 / PPA-18 / FS-G text describes the arrangements (equal-length branching from source through super cable, rack wraps and pull-out board racks; lending spare power, cooling and capacity over the link; container or wall as the rack; short light and radio rack-board links). It does not describe the NVLink copper whole-rack-as-one, and it does not claim it. In the filed text I read, the public pieces are named only generally, as above.
3. The record does not show a check of those filed texts against NVIDIA's rack-as-one design before filing. A difference only counts if the filed text actually describes it, and that depends on the claims in a full application. A lawyer decides that.
4. Being better does not by itself settle it. Being different only helps where the filed text states the difference.
5. This file does not say the provisionals are fine or cleared. Nothing was filed or changed. For a full application, treat NVIDIA's whole-rack-as-one as known art, and take the question to counsel.

---

## Part 1. The post, claim by claim

Post: Caveman Tech (@Cavemtech), https://x.com/Cavemtech/status/2128372690910126539, created 2026-12-03 06:16:07 UTC = ****. A third-party account, not NVIDIA.

| # | Claim in post | Verdict | What NVIDIA / sources say |
|---|---|---|---|
| 1 | "72 GPUs + 36 CPUs" | **Correct** | NVIDIA: "72 Rubin GPUs, 36 Vera CPUs" https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/ and https://nvidianews.nvidia.com/news/nvidia-vera-rubin-platform |
| 2 | "acting as ONE computer" | **Correct as marketing wording** | NVIDIA DGX datasheet: "72 NVIDIA Rubin GPUs connected as one massive GPU" and "single NVLink domain" https://resources.nvidia.com/en-us-dgx-systems/dgx-vera-rubin-nvl72-datasheet . NVIDIA newsroom: "designed to operate together as one incredible AI supercomputer." "One computer" is the poster's paraphrase. |
| 3 | "3.6 EXAFLOPS of AI inference" | **Correct, with a qualifier** | NVIDIA spec table: NVFP4 inference **3,600 PFLOPS** (= 3.6 EF), with the table's footnote marking the inference figure as the **sparse** spec. NVFP4 *training* is 2,520 PFLOPS; FP8/FP6 training 1,260 PFLOPS; FP16/BF16 288 PFLOPS (dense). https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/ |
| 4 | "75TB of fast memory" | **Partly correct (a sum)** | NVIDIA page lists **20.7 TB HBM4** (GPU memory, 1,400 TB/s) plus **up to 54 TB LPDDR5X** (CPU memory) = about 74.7 TB. The "75 TB fast memory" phrasing is from Supermicro / Cisco materials: https://www.engineering.com/supermicro-unveils-ai-systems-based-on-nvidia-vera-rubin/ , https://www.cisco.com/c/dam/en/us/solutions/collateral/global-partners/supermicro/nvidia-vera-rubin-nvl72-ds.pdf . NVIDIA's own page lists the two parts, not "75 TB". Only 20.7 TB is GPU HBM. |
| 5 | "100% liquid cooled" | **Correct** | NVIDIA DGX datasheet: "100% liquid-cooled rack-scale design" https://resources.nvidia.com/en-us-dgx-systems/dgx-vera-rubin-nvl72-datasheet . Also DCD: https://www.datacenterdynamics.com/en/news/coreweave-claims-to-have-first-nvidia-vera-rubin-nvl72-up-and-running/ |
| 6 | "Up to 10x cheaper per token than Blackwell" | **Partly correct (not NVIDIA's exact wording)** | NVIDIA product page: "one-tenth the cost per million tokens compared to NVIDIA GB200 NVL72 for highly interactive, deep reasoning agentic AI"; footnote: Kimi-K2-Thinking, 32K/8K in/out, "performance subject to change." Newsroom (Mar 16, 2026): "up to 10x higher inference throughput per watt at one-tenth the cost per token" https://nvidianews.nvidia.com/news/nvidia-vera-rubin-platform . So it is NVIDIA's own projected figure, for one workload type, versus GB200 NVL72. Not a measured universal 10x. |
| 7 | "The world's FIRST NVL72 rack just went live. This is what comes after Blackwell." | **Not correct as new news** | See timeline below. This is the **poster's** claim. Not NVIDIA's. I found no NVIDIA statement that the rack in this post is "the world's first." |

### Is it new? (answer to)

**(1) Vera Rubin / NVL72 is not a new architecture.** Timeline (dates are PT unless noted):
- Sun **Jun 2, 2024** (Computex): Jensen Huang first named the Rubin platform, due 2026. Reuters, 14:34 UTC =: https://www.reuters.com/technology/nvidia-says-its-next-generation-ai-chip-platform-be-rolled-out-2026-2024-06-02/
- **Mar 2025** (GTC 2025): shown as "Vera Rubin NVL144" (counting dies); later renamed NVL72 (counting packages). CRN: https://www.crn.com/news/data-center/2026/nvidia-touts-new-storage-platform-confidential-computing-for-vera-rubin-nvl72-server-rack
- **Jan 5, 2026** (CES): NVIDIA launched the Rubin platform with Vera Rubin NVL72, "in full production," partner products 2H 2026: https://nvidianews.nvidia.com/news/rubin-platform-ai-supercomputer
- **Mar 16, 2026** (GTC): NVL72 rack, five-rack platform, 10x per-watt and one-tenth cost per token claims: https://nvidianews.nvidia.com/news/nvidia-vera-rubin-platform

**(2) "World's first rack live" was already public long before the Dec 2 post.**
- Mar 2026: Microsoft said it was "the first cloud to bring up an Nvidia Vera Rubin NVL72 system for validation" (as quoted by DCD; Microsoft's own page not opened by me): https://www.datacenterdynamics.com/en/news/coreweave-claims-to-have-first-nvidia-vera-rubin-nvl72-up-and-running/
- ~May 31 to **Jun 1, 2026**: Dell shipped the first PowerEdge XE9812 NVL72 racks to CoreWeave; Michael Dell: "The world's first Nvidia Vera Rubin NVL72 server rack is here." CoreWeave press release dated Jun 1, 2026 (published 15:47 UTC =) claimed the first validated, operational NVL72: https://www.coreweave.com/news/coreweave-completes-industry-first-bring-up-of-nvidia-vera-rubin-nvl72 ; https://www.dell.com/en-us/blog/dell-first-to-ship-systems-built-on-nvidia-vera-rubin-platform-to-coreweave/ . NVIDIA's Ian Buck is quoted in the CoreWeave release; a secondary source says Jensen referenced the Dell shipment at GTC Computex (exact PT time not found).
- **Nov 18, 2026**: Nscale brought up its first NVL72 racks (Dell XE9812): https://www.nscale.com/press-releases/nscale-first-nvidia-vera-rubin-nvl72-brought-up
- **Dec 1, 2026** (GTC Washington, D.C.): Ian Buck said Vera Rubin "went from its first production rack to customers in one month," is "at every hyperscaler and leading neocloud," ships "more than 1,000 racks a month," and gives 10x more tokens per megawatt than Grace Blackwell: https://blogs.nvidia.com/blog/ian-buck-gtc-dc-26/ . (Page gives the date, not a PT time.)

So the post is **not** the first live NVL72. It may be someone's first rack, or a repost. I could not identify the site. The photo shows a Dell-branded rack in a data hall with an ABB cabinet, with no caption naming the owner. I did not guess.

NVIDIA also said on Dec 1 that it replaced the rack's heavy cable cartridges with a single circuit-board midplane for the orbital version (Kyber Galaxy, launching 2027), same blog link. PUBLIC.

---

## Part 2. Comparison to the related items

Rule used: only the real rows and words. No flop rate, memory size, price, or cooling capacity is specified for a rack. Where a number exists below, it is MODEL from an existing sim file, labeled that way. The NVL72 side is PUBLIC and is not the. No "best" is locked. No clearance is stated or implied.

### 2a. The rows that relate (master)

| Master # | What the owner actually said (short) | Relates to NVL72 how | Number on record? |
|---|---|---|---|
| #12 | "" | Rack power and cooling. NVL72 is public 100% liquid-cooled. | None |
| #104 | "ensure it's built so that " | Whole-system cooling topology. Closest of the to "acting as one." | None |
| #146 | Self-contained flood / empty / seal for every piece or the rack itself (the row notes ordinary immersion / liquid cooling is PUBLIC) | Liquid cooling of racks | None |
| #151 | Gravity / aqueduct / water-wheel circulation for plumbing and loops (row says needs lifting energy, not free energy) | Cooling loop | None |
| #152 | ; shape menu open, hex only a starting test, not locked | Rack and box shape. NVL72 is the standard MGX rack: PUBLIC. | None |
| #153 |: "The entire container...... are the racks now" | Container-as-rack, public NVL72 uses discrete racks (DSX POD container with seven racks is NVIDIA's own, Dec 1) | None |
| #154 | Per-component sphere / best-fit housings in a shared cooling fluid  | Immersion-style cooling | None |
| #72 | "C5, arrange the stacks as hexagons ... Try honeycomb. Sides, middle, offset" | Rack / stack packing | None (row says needs a proper sim) |
| #11 | "[logB-4142]" | Package base / board under GPU + HBM | None |
| #7 | Prism optical memory / HBM stack, light-based bits | GPU memory (HBM4 is NVL72's) | MODEL numbers only (see 2b) |
| #264, #265 SUPERUNIT, #266 RACKLINK, #286 H-TREE SUPERLINK | The rack board piece incorporated into an all-in-one super cable;: ; RACKLINK links with no cable (#243 / #232 radio-light) | Rack-as-one-unit and cable-free links. NVL72 public: cable-free trays (NVIDIA page), copper cable cartridges / midplane (Dec 1 blog) | None. Row says needs_sim for any gain. |
| #237, #104  | "Everything as one unit" / one-unit cookie, all components not only CPU and GPU | One-computer idea | None |
| #3 (PPA-4) | "... and cities" | Power and compute campus around racks | See PPA-4 note below |
| #400 (PN-3) | Liquid-cooling fin block; "" | Cold-plate / fin cooling | The words say "more efficient" with no number; row says results are MODEL designs, "not bench, not the numbers" |
| #6 | "" | Data-center cooling | None |

Not found: no row that is a rack-sized compute system with the flops or token cost. The creature / spider rows (#305, #329 families) are vehicle units, not racks. I did not use them.

**PPA-4 note.** `03-unfiled/02-patents/PPA-4-wellspring-power-compute-campus.md` text has racks of "about 130 kW to about 250 kW," an 800 V DC bus, and compute blocks "of about 50 MW ... and about 350 racks." I searched `WORDS-MASTER.txt` for those figures and found none in the words. They are draft specification text, not numbers noted. (The file's own header still says "draft, not filed"; `09-new-ideas/COVERAGE-RACK-SUPERLINK-.md` lists PPA-4 among the 27 filed families. I did not resolve that.)

### 2b. What the earlier NVL72 yardstick actually compared (/)

Source files (all still on disk, no edits by me):
- `09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/PRODUCT-LADDER.md` (written Nov 17, 2026, about 1:48 to ; file last saved)
- `09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/FRESH-SIM-REPORT.md` (§5 yardstick, §18; saved)
- Prompted by the words:,  then "NVL72?".

**What was compared:** the **Prism optical memory / HBM-style tower package (#7)**, Gen-2 "Best T4" SKU, versus NVIDIA's NVL72 **GPU memory bandwidth only**: "1,400 TB/s at 227 kW = 6.17 TB/s per kW" (FRESH-SIM-REPORT §5).
**Metric:** memory bandwidth (TB/s), total and per kW. **Not** flops, **not** cost per token, **not** total memory capacity, **not** cooling performance, **not** whole-rack compute.
**Nature:** the file states: "Every performance or cost number is a simulation estimate, not a lab measurement." Gen-2 depends on glass-based units with a first unit date of 2029-05 and items still on `LAB-PROOF-LIST.md`. So these are **paper / model estimates**, not built or tested hardware.
**Recorded numbers, Gen-2 Best-in-slot Best T4** (PRODUCT-LADDER.md §32; C and M cost figures estimated from the P package):

| Line (the C / M / P, worst to best) | Package TB/s | kW | TB/s per kW | x NVL72 on total | x NVL72 on per kW | Rack x per kW (vents) |
|---|---:|---:|---:|---:|---:|---|
| C Commercial | 7,312.4 | 52.79 | 138.5 | 5.2x | 22.5x | 13.2x (11 packages) |
| M Military | 10,617.5 | 67.82 | 156.6 | 7.6x | 25.4x | 15.7x (9 packages) |
| P Private | 14,597.7 | 86.55 | 168.7 | 10.4x | 27.3x | 16.8x (7 packages) |

Gen-1 (today's memory), same file W6: "Best-in-slot Best T4 5.0x; cheapest Best T4 3.6x; cheapest Value T3 3.2x" and the note "still beat or match VR on the best cells, not on the cheapest datacentre cell." Gen-3 and Gen-4 are marked **PROJECTION, not proven.**

**Caveats before anyone repeats these:**
1. The "x on total" column compares one *package* to one *whole NVL72 rack*. The per-kW and rack columns are the fairer ones.
2. The 1,400 TB/s figure matches NVIDIA's page today. The **227 kW** figure comes from an NVIDIA datasheet PDF cited in the report; it is **not** on the NVIDIA pages I opened today, so I did not re-verify it.
3. That work is one item (#7) on one metric. It is **not** a check of the other rack, cooling, container, SUPERUNIT, plumbing, or power-campus items against the NVL72 design, and it is **not** a clearance. Earlier files also mixed GB200 and Vera Rubin yardsticks until fixed (FRESH-SIM-REPORT §5).
4. I did not re-run any sim. I did not find a sim of the rack, cooling, container, or SUPERUNIT items against NVL72 in cost per token or flops. Those rows say needs_sim / needs_measurement.
5. "better still, especially the top tiers": the files record that the model's P line is above the NVL72 yardstick **on memory bandwidth per kW**, as DERIVED model output. Nothing on disk supports "better" on compute, cost per token, memory capacity, or cooling.

### 2c. Only the public rack, not the
NVL72 itself and all of: NVLink 6 (216 TB/s per NVIDIA's table; Cisco quotes 260 TB/s aggregate, so I did not rely on one), 3,600 PFLOPS NVFP4 inference, 20.7 TB HBM4, up to 54 TB LPDDR5X, ConnectX-9 / BlueField-4, MGX rack, cable-free trays, 100% liquid cooling, DSX POD container, Kyber Galaxy midplane, 1,000+ racks per month, the 10x claims. All PUBLIC.

Public generic ideas the rows already say are public: ordinary immersion / liquid cooling, honeycomb close-packing, gravity-fed fluid systems, rack-as-chassis or rackless designs.


---

## Part 3. Item-by-item compare against the whole public NVL72 design 

PUBLIC NVL72 design elements checked (sources fetched for this file):
- **D1 rack:** 3rd-gen MGX, 18 compute trays (4 Rubin GPU + 2 Vera CPU each), 9 NVLink switch trays, 4 power shelves of 110 kW each. https://docs.nvidia.com/dgx/dgxvr-user-guide/hardware.html ; https://www.cisco.com/c/dam/en/us/solutions/collateral/global-partners/supermicro/nvidia-vera-rubin-nvl72-ds.pdf
- **D2 trays:** cable-free, hose-free, fanless; PCB midplane per tray; about 5 minute assembly. https://developer.nvidia.com/blog/inside-the-nvidia-rubin-platform-six-new-chips-one-ai-supercomputer/
- **D3 spine:** up to four copper cable cartridges connect each tray "as one." https://developer.nvidia.com/blog/nvidia-vera-rubin-pod-seven-chips-five-rack-scale-systems-one-ai-supercomputer
- **D4 cooling:** 100% liquid; 45 C warm-water single-phase direct liquid cooling; tray manifolds, UQD08; water or PG25; dry-cooler free cooling; "nearly doubling thermal performance in the same rack footprint." Same two blogs.
- **D5 power:** AC to 54 V DC in power shelves; liquid-cooled busbar up to 5,000 A. POD blog; DGX guide above.
- **D6 energy storage / power:** rack capacitors, "400 J per GPU," closed-loop power smoothing, up to 25% lower peak current; Max-Q provisioning (up to 30% more GPUs in the same power). POD blog.
- **D7 fabric:** NVLink 6, 72 GPUs one domain. **D8 memory:** HBM4 + LPDDR5X. **D9 superchip:** 1 Vera + 2 Rubin via NVLink-C2C. nvidia.com NVL72 page.
- **D10 facility:** DSX POD container (7 racks, 14 days), DSX MaxLPS, dry coolers, reference design. https://blogs.nvidia.com/blog/ian-buck-gtc-dc-26/ ; newsroom Mar 16, 2026.
- **D11 orbital:** Kyber Galaxy, NVL72 redesigned with SpaceX, launching 2027, single PCB midplane. Dec 1 blog.
- **D12 inter-rack optics:** Spectrum-X Ethernet Photonics co-packaged optics. Newsroom Mar 16, 2026.

How to read the columns: "Filed" = in the filed set I counted (27 provisionals per `COVERAGE-RACK-SUPERLINK-.md` and `FILING-PACKET-INDEX.md`, plus PN-9A and PN-9B per). "Overlap" = where the same kind of thing is public. "Not seen" = not found in the NVIDIA pages I read for this file. That is not a prior-art search and not a clearance. No best is locked and none of the numbers were invented.

| Item | Filed? | the (quote or filed text) | PUBLIC counterpart | Honest compare |
|---|---|---|---|---|
| #153 / FS-G container-as-rack, container and rack shapes | Filed (FS-G) | . FS-G: "enclosure itself... is the rack. The interior is packed with the components" | D10: DSX POD, seven discrete liquid-cooled racks, cabled, factory tested (Dec 1, 2026) | Container holding racks is public (NVIDIA POD). Container or wall as the rack with packed interior: not seen in NVIDIA pages. No numbers by the owner. |
| #146 / FS-G flood, empty, seal; #154 housings; #151 gravity loops | Filed (FS-G text; #151 gravity loop in master) |: "... flooded"; the row marks public immersion and flooded enclosures as PUBLIC | D4: single-phase direct liquid cooling, tray manifolds, quick disconnects, rack/tray manifolds | NVL72 is cold-plate direct liquid, not flooded. The rack-flooding is a different approach; public immersion is public. No numbers by the owner. |
| FS-E / #12 functional rack frame (power path, heat path, short signal path in the frame) | Filed (FS-E) | FS-E: "a computing rack has a structural frame that also includes at least two of a power path in the frame, a heat path in the frame, and a short signal or optical path along the frame." Its own text: "Public racks that bus power ... are not the invention." | D5 liquid-cooled busbar (power) and D3 copper spine (signals), D4 manifolds | Same kind of thing (rack spine carrying power and cooling) exists publicly in separate parts. The text combines at least two in the frame. NVIDIA's busbar carries power and is liquid cooled. Not seen: a rail that also carries a short optical path. |
| #264 / PPA-16 super cable; #265 SUPERUNIT; #266 RACKLINK; #249 straight-through | Filed (PPA-16) | "Thus eliminating common racks all together potentially"; "." PPA-16 [0062] rack board wrapped around the super cable | D2/D3 cable-free trays, PCB midplane, copper spine (Vera Rubin); Kyber Galaxy single midplane (Dec 1) | Shared goal (fewer cables, short straight path). Methods differ as worded: the = light/radio short links and wrap-around boards; NVIDIA = PCB midplane and copper cartridges. No numbers by the owner. The Dec 2 check covered this piece only. |
| #286 / PPA-18 superlink, H-tree, hive | Filed (PPA-18) | See Part 0d | D7 NVLink all-to-all; D10 MaxLPS | See Part 0d. |
| #72 / HC5 honeycomb rack stacks; #152 shape menu | Filed (FS-G; PPA-19 claim 33 honeycomb rack) | "Try honeycomb. Sides, middle, offset". the row says needs a proper sim | D1 standard 19-inch rack | Honeycomb packing is public (the texts say so). NVL72 rack is rectangular. No sim of the honeycomb rack vs NVL72 exists. |
| PPA-17 energy buffers and recapture ("battery packs of any chemistry with pocket buffers, thermal hold") | Filed (PPA-17) | PPA-17 text lines on pocket buffers; master #85 / #86 "stores... fund the loop" | D6: rack capacitors, 400 J per GPU, power smoothing | Both buffer power transients near the load. Mechanisms and scale as worded differ. No numbers by the owner; PPA-17's physics numbers are labeled public. |
| #3 / PPA-4 power island and compute campus | Filed (PPA-4) | ""; filed text: solid-state transformers feed a DC bus (800 V example), warm-water loop, heat export | D5, D4, D10 (MaxLPS, dry coolers, POD, 45 C) | Strong overlap in kind with NVIDIA's public DSX / 45 C / dry-cooler / grid-flexible design. The 800 V, 130-250 kW and 50 MW numbers are in the filed text, not in the words. I did not check NVIDIA's 800 V DC plans. |
| #4 / PPA-5 orbital compute | Filed (PPA-5) | Claim 1: spacecraft in a dawn-dusk sun-synchronous orbit with accelerators, liquid cooling loop, radiators, optical link, and a ground scheduler assigning latency-tolerant jobs; no power beamed down | D11 Kyber Galaxy (Dec 1, 2026): NVL72 in orbit, 2027, solar in, radiator out | Both put NVL72-class compute in orbit. The NVIDIA blog I read does not mention a dawn-dusk orbit, a liquid loop detail, or a ground scheduler. The words date to Nov 9, 2026; NVIDIA's announcement to Dec 1, 2026. Dates only, no conclusion. |
| PN-3 / #400 thin-fin cooling block | Filed per coverage list (64/209,221). The master #400 header says "held / unfiled"; the records disagree, not resolved |:  | D4 cold plates | NVIDIA does not publish cold-plate fin geometry on the pages I read, so no mechanism compare. The MODEL result (about 193 W/cm2 water, mid pump) is in `NUMBERS-TRACE-.md`, not benched. |
| PN-9A crystal unit / #399 | Filed Dec 1, 2026 (64/210,233) |; hex or hex-capsule body, hollow coolant core, pad power feed | D9 superchip; D8 HBM4 on package | NVIDIA's unit is a 3-chip superchip on a tray. The is a single sealed stacked body. The filed table PF numbers vs Rubin (e.g. mid 18.6 PF at 1.8 kW vs 17.5 PF) are MODEL, per `NUMBERS-TRACE-.md`. That is the GPU, not the rack, spine or container. |
| PN-9B plug-in memory stick | Filed Dec 1, 2026 (64/210,235) | memory-slot stick with interface bridge | D8 (HBM4 / LPDDR5X) | Not compared in detail; I did not verify NVIDIA's Vera memory module design. |
| #7 Prism optical memory / HBM stack, C/M/P | FS-A (hold-until-change) filed; stack tiers in master | See Part 2b | D8 HBM4, 1,400 TB/s | **Only item in the Nov 17-18 yardstick.** MODEL, memory TB/s per kW only. |
| PPA-FS-C multi-lane paths in a package or rack | Filed | "path system for a computing package or rack"; midpoint switch, depot | D7 NVLink 6 / NVSwitch | NVIDIA does not publish NVSwitch lane geometry on the pages I read, so no mechanism compare. the Nov 20 sweep: "trails NVLink-5-class copper bandwidth" at board scale (modeled). |
| FS-A, FS-B, FS-D, FS-F, PPA-17 core | Filed | optical hold-until-change, intake cone, edge-length store, control layer | D8, D7 | No counterpart seen in NVIDIA's rack pages; they are at memory / path level, not rack level. Not a clearance. |
| #104 whole-system distributed cooling; #93, #105, #106 | Master; #104 in filed cooling text only where PN-3 / PPA-17 cover | #104: "ensure it's built so that  the entire system" | D4 | Public rack cooling reaches CPUs, GPUs, NICs by cold plates (DGX guide). The is a goal and a topology idea with no number. |
| PN-8A, PN-8E1 rack feet, pads, whole-rack wrap, super path to the processing unit | **Not filed** (draft, "proposed" docket) | master row number not found; the words (rack feet, pads, wrap) | not in NVIDIA's NVL72 pages | Nothing public found on the pages I read for rack-foot wrap. Unfiled. |
| PN-9C exhaust split cells (#379) | **Held, not filed** | | | no NVL72 counterpart read |
| #386 / JX-PPA-040 self-refilling lanes | filing status not found | | | not compared |
| PPA-14 GPU software platform | Filed | "Compatibility-bridging GPU software platform" | CUDA; Mission Control | Software, not rack hardware; not compared here. |
| PPA-1, 2, 3, 6, 15, 19 (except claim 33), 20A-D, PN-4, PN-6, PN-7 | Filed | vehicle, ice, hull, fab park, containment, factory, retrofits | none | Not NVL72 elements. |

### Part 3b. What the earlier yardsticks actually covered
- **In the Nov 17-18 yardstick:** #7 Prism optical memory / HBM-style package only (memory TB/s and TB/s per kW). Recorded numbers are in Part 2b with caveats.
- **Also compared to NVIDIA parts, but not to the rack:** Dec 1 `run-gpu-block-/BUILD-CHAIN-LADDER-.md`: "On T4, the rungs at 1.8 kW beat Rubin in the mid and best cases, but not in the worst case." Only one rung below: "T4 C with all options off... 9.6 / 13.5 / 24.8 PF at 1.8 kW against Rubin's 17.5 PF." These compare a modeled GPU to the Rubin GPU chip. Dec 1 `run-bloom-fp64-/RESULTS-.md`: emulated FP64 vs Rubin at the same power: "Level (1.14x mid, 0.69x worst, 2.38x best)", marked "paper estimate."
- **Not compared to NVL72 at all:** container-as-rack, plumbing / flooding, functional rack frame, SUPERUNIT, RACKLINK, superlink / H-tree / hive, honeycomb racks, PPA-4 campus, PPA-5 orbital, PN-3 cooling block as a rack element, energy buffers, rack feet, and every unfiled newer item (PN-8x, PN-9C, #386). This file is the first side-by-side of those with the public NVL72 design, and it is a text compare, not a sim.

### 2d. No lock
No best was locked. The shape, size, and tier options all stay open as the owner set them.

---
