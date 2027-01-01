# PRIOR-ART SCREEN - MYSTERIUM-4MOD-001 (master filing checklist item 16)

Private, for project and counsel only. Not uploaded. Run Thu Dec 17, 2026, about 1:20-, at the instruction ("Yes real priors always you know this").
Method: live web search plus page fetches of Google Patents and arXiv entries. Dates, assignees, and abstracts below come from the fetched Google Patents and arXiv pages. Where a page could not be fetched, that is noted and the entry rests on search-result text only. Nothing here is invented. Google Patents marks its assignee and priority-date fields as "an assumption, not a legal conclusion". This is a free screen, not a legal opinion or a full search; counsel should run a professional search before the nonprovisional.
Relevance to this provisional: MYSTERIUM-4MOD-001 is not yet filed. Everything below that published before the filing date is prior art under 35 U.S.C. 102(a)(1); U.S. applications with an earlier effective filing date are also art under 102(a)(2).

## 1. Multi-host pooled memory and shared / disaggregated KV-cache

| # | Reference | Dates | Assignee / author | What it discloses (relevant parts) |
|---|---|---|---|---|
| K1 | CN120525063A "Memory pooling method, system and computer program product for model reasoning acceleration" (granted as CN120525063B) | priority/filed 2025-07-24; published 2025-08-22 | Xiamen University | Separated prefill-node pool, decode-node pool, and CXL memory pool. Prefill node computes the key-value cache and stores it in the CXL memory pool; a decode node is selected and reads it. Search text also describes coherency and scheduling for concurrent access. **Closest single reference to Mode D multi-host sharing and prefill-to-decode handover.** |
| K2 | US20260056904A1 "Memory Pooling and Sharing Enabling Scalable LLM Inference over Scaleup AI Fabrics" (granted US12619570B2, per Google Patents) | priority 2023-12-13; filed 2025-10-28; published 2026-02-26 | Unifabrix Ltd (current: Inceptix Labs Ltd, Unifabrix Ltd); inventors R. A. Hyatt et al. | A resource provisioning unit exposes shared DRAM over CXL to multiple GPU/CPU hosts as one pool; KV blocks are stored in the shared pool and reused by other inference nodes without recomputing prefill (from search text; the abstract did not render in the fetch). |
| K3 | US20260228155A1 "Processor with CXL Scale-Up Networking over IEEE 802.3 PMA for Memory Pooling and KV Caching in AI Infrastructures" | priority 2023-12-13; filed 2026-03-24; published 2026-08-06 | Unifabrix Ltd / Inceptix Labs Ltd | Memory pooling and KV caching over a CXL scale-up network (title and family data only; abstract not rendered). |
| K4 | US12271595B2 (pub. US20230297237A1) "Photonic memory fabric for system memory interconnection" | priority 2022-03-18; filed 2022-09-06; pub 2023-09-21; granted 2025-04-08 | Celestial AI Inc (current: Sicily Merger Sub II Inc) | Memory data fetched through a photonic interface and routed through an optical/electrical router fabric between memory portions. |
| K5 | US20250190357A1 "Scaling chips with optical memory appliances" | priority 2023-12-08; filed 2024-12-09; published 2025-06-12 | Celestial AI Inc (current: Sicily Merger Sub II Inc) | Compute nodes reach optical memory modules through bidirectional photonic links and a fiber shuffle, forming a shared distributed memory space (from search text). |
| K6 | arXiv 2507.14000 "Photonic Fabric Platform for AI Accelerators" | submitted 2025-07-18 (v3 2025-07-23) | J. Ding, T. Diep | Photonic Fabric Appliance: HBM3E plus on-module photonic switch plus external DDR5; up to 32 TB shared memory and 115 Tbps all-to-all switching. |
| K7 | arXiv 2607.27187 "A Photonic-CXL Memory Appliance for Scalable KV Cache Management in LLM Inference" | submitted 2026-07-29 | J. Ding, Y. Nishant, C. Ambati, J. Kamati, T. Diep | Shared photonic CXL memory appliance used as the KV-cache tier for LLM serving; compares it with host memory retrieval, recomputation, and electrical CXL pooling. Search text: 16 CXL 3.1 modules, passive 16x16 fiber shuffle, 32 TB DDR5 plus 1.125 TB HBM3E. |
| K8 | Marvell blog "Coordinating a KV Cache Too Big for One Accelerator", https://www.marvell.com/blogs/coordinating-kv-cache-too-big-one-accelerator.html | dated 2026-12-17 in search results | Marvell | Shared KV cache for disaggregated prefill/decode across up to 16 hosts; hardware semaphores give cross-host ordering. **The fetch got a 403**, so content is from search-result text and the Dec 17 research file. HPCwire, 2026-11-16: Marvell and Penguin launch the photonic memory appliance. |
| K9 | TraCT, arXiv 2512.18194 "Disaggregated LLM Serving with CXL Shared Memory KV Cache at Rack-Scale" | Dec 2025 per arXiv id | D. Yoon (Virginia Tech), Y. Min, H. Kim (SK hynix America) et al. | KV cache kept in rack-scale CXL shared memory for prefill/decode disaggregation. Two-tier locking (local mutex plus CXL global lock using loads, stores, and flushes), grouped locks, and explicit flush/fence coherence; metadata publication marks the visibility boundary. |
| K10 | Mooncake, arXiv 2407.00079 "A KVCache-centric Disaggregated Architecture for LLM Serving" | submitted 2024-06-24 | R. Qin, Z. Li et al. (Moonshot AI / Tsinghua) | Separate prefill and decode clusters with a shared KV-cache pool built from CPU DRAM, SSD, and RDMA. A scheduler picks nodes by cache hits, load, and latency targets (TTFT/TBT), and KV transfer is asynchronous. |
| K11 | LMCache, arXiv 2510.09665 | submitted 2025-10-08 (v2 2025-12-05) | LMCache team | KV-cache layer that shares cache across engines (peer-to-peer lookup and transfer) and offloads to storage tiers. |
| K12 | vLLM Automatic Prefix Caching (docs.vllm.ai design/prefix_caching) | public docs; GitHub PR 2762 | vLLM project | Hash per full KV block, chained by parent hash; shared prefix blocks map to the same physical block; reference counts prevent eviction while in use. |
| K13 | SGLang HiCache (docs.sglang.io hicache_design; LMSYS blog 2025-09-10) | 2025 | SGLang / LMSYS | Three-tier KV cache: GPU HBM, host DRAM, and shared external storage. |
| K14 | NVIDIA Dynamo docs (KVBM, KVCR) | public docs | NVIDIA | GPU-to-CPU-to-disk-to-object KV tiering (KVBM, removed in v1.8.0) and cross-worker fetch of peer-held blocks (KVCR). |
| K15 | CachedAttention / AttentionStore, USENIX ATC 2024 (arXiv 2403.19708) | 2024 | B. Gao et al. | Hierarchical KV store: hot caches in DRAM, cold in SSD; scheduler-aware prefetch and eviction. |
| K16 | US20250225134A1 "Key-value cache management system for inference processes" | priority/filed 2025-03-26; published 2025-07-10 | Beijing Zitiao Network Technology / ByteDance | KV-cache blocks written into contiguous reserved virtual memory with per-layer pointers. |
| K17 | US20260313022A1 "Distributed memory with pre-computed key and value (KV) entries for inference operations" | priority/filed 2025-04-08; published 2026-10-08 | Mellanox Technologies Ltd | A programmable network device finds precomputed KV entries on remote nodes and fetches them for an inference node. |
| K18 | US20260278423A1 "Autonomous AI agent control of multitier AI inference disaggregation" | priority 2026-01-29; filed 2026-03-26; published 2026-09-17 | Individual (D. Cartwright) | Shared inherited state (prefix) common to several branches is stored once and referenced (from abstract and search text). |
| K19 | CXL Specification r3.0 v1.0 (computeexpresslink.org) | 2022-08-01 | CXL Consortium | Multi-host shared fabric-attached memory. HDM-DB back-invalidate: the device keeps a directory or snoop filter, sends BISnp invalidations to sharers, waits for responses, then grants exclusive ownership. |
| K20 | US12399812B2 "Object sealing for cache coherency for shared memory"; US20240045804A1 "Cache coherency for shared memory" | priority 2022-08-01; filed 2023-07-25; pub 2024-02-08; granted 2025-08-26 | MemVerge Inc | Shared-memory manager over a CXL fabric grants one exclusive write lock, then seals the object as immutable on release, after which many read locks may be granted. **Close to the 4MOD "written once, then read" coherence wording.** |
| K21 | US12730765B2 "Techniques to share memory across nodes in a system" | priority/filed 2023-03-28; granted 2026-09-08 | Altera Corp | A memory region at one host is shared across multiple other hosts over CXL-family links. |
| K22 | US6633960B1 "Scalable directory based cache coherence protocol" | filed 2000-08-31; granted 2003-10-14 | Hewlett Packard (now HPE) | Directory at the home node of shared and exclusive holders, with selective invalidation. |
| K23 | Pond, ASPLOS 2023 (doi 10.1145/3575693.3578835) | 2023 | Microsoft Research et al. | CXL memory pooling across 8-16 sockets with a multi-headed external memory controller. |
| K24 | Data-comparison write / Flip-N-Write, MICRO 2009 (doi 10.1145/1669112.1669157) | 2009 | S. Cho, H. Lee | Read the old word and program only the bits that differ. Anticipates the generic "rewrite only bits that differ" idea behind the hold-until-change tier. |
| K25 | Lease plus fencing-token locking (e.g., etcd lock docs; general distributed-systems practice) | long public | various | Locks with expiring leases; a monotonically rising token rejects late writes from expired holders. Anticipates "lease plus version as fencing value". |

## 2. Interchangeable compute / storage units in one enclosure; container-as-rack; shared optical and power bus

| # | Reference | Dates | Assignee | What it discloses |
|---|---|---|---|---|
| E1 | US9653124B2 "Dual-sided rackmount storage assembly" | priority 2014-09-04; filed 2015-09-04; granted 2017-05-16 | Liqid Inc | Midplane couples both storage modules and compute modules; universal bays accept either through common connectors (search text). **Closest to same-body compute-or-storage bays.** |
| E2 | US8952566B2 "Chassis slots accepting battery modules and other module types" | filed 2010-10-26; granted 2015-02-10 | Microsoft Technology Licensing LLC | Multi-function slots that accept battery, server, or storage modules. |
| E3 | US10489328B2 "Universal sleds server architecture" | filed 2015-09-25; granted 2019-11-26 (search text) | Quanta Computer Inc | Universal sleds with interchangeable physical dimensions, a midplane switch, and a management processor. |
| E4 | US8441793B2 "Universal rack backplane system" | filed 2010-07-21; granted 2013-05-14 | Birchbridge Inc | Universal hardware platform with module bays, a universal backplane, and a power bus. |
| E5 | US20170257970A1 "Rack having uniform bays and an optical interconnect system for shelf-level, modular deployment of sleds" | priority 2016-03-04; filed 2017-02-24; pub 2017-09-07 | Radisys Corp | Uniform bays, each with rear optical interconnect attachment points. |
| E6 | US5980312A "Modular optical/electronic backplane assembly" | filed 1998-01-12; granted 1999-11-09 | Amphenol Corp | Electrical and fiber-optic backplanes on one frame with blind-mate module interfaces. |
| E7 | US7278273B1 "Modular data center" | filed 2003-12-30; granted 2007-10-09 | Google LLC | Computing systems mounted inside an intermodal shipping container that is shipped and deployed as a module. |
| E8 | US7724513B2 "Container-based data center" | priority 2006-09-25; filed 2007-09-25; granted 2010-05-25 | Silicon Graphics International (now HPE) | Equipment rows along the first and second interior lateral walls of a shipping container. |
| E9 | US9670689B2 "Container based data center solutions" | filed 2010-04-06; granted 2017-06-06 | Schneider Electric IT Corp | Container data center with cooling containers and chilled water. |
| E10 | OCP Open Rack V3 and MGX 1.2 rack spec (opencompute.org) | 2024 and 2026-10 | Open Compute Project | Rack-level vertical DC busbar with blind-mate power, and blind-mate liquid-cooling manifolds and quick disconnects. |
| E11 | Supermicro ASG-4116S-NU160R press release (prnewswire 302970107) | 2026-12-17 | Super Micro Computer | 4U, 160 drive bays plus 4, up to 20 PB raw (commercial baseline; not a mode-switch design). |

## 3. Tamper-respondent potting, conductive trace or mesh, key erase

| # | Reference | Dates | Assignee | What it discloses |
|---|---|---|---|---|
| T1 | US6686539B2 "Tamper-responding encapsulated enclosure having flexible protective mesh structure" (also US6929900) | B2 grant; dates not fetched in this screen | IBM | Mesh of conductive lines on a flexible dielectric surrounding the IC, inside a sealed encapsulated enclosure; a resistance change triggers erasure. |
| T2 | US7760086B2 "Tamper respondent sensor and enclosure" | filed 2006-11-03; granted 2010-07-20 | Gore Enterprise Holdings / W.L. Gore | Conductive trace layers on a substrate wrapped around a board enclosure; a monitor detects a break and erases keys. |
| T3 | US9578764B1 "Enclosure with inner tamper-respondent sensor(s) and physical security element(s)" | filed 2015-09-25; granted 2017-02-21 | IBM | Tamper-respondent sensor lining inside an enclosure. |
| T4 | US10798816B1 "Tamper detection at enclosure-to-board interface" | priority 2019-05-29 | IBM | Tamper sensor that also covers the enclosure edge and board interface. |
| T5 | US8331189B1 "Tamper-protected DRAM memory module" | filed 2010-05-26; granted 2012-12-11 | Lockheed Martin Corp | DRAM module with a tamper detection circuit, a memory-clear circuit, and power retention. **Closest to tamper-erase on a memory module.** |
| T6 | US9467288B2 "Encryption key destruction for secure data erasure" | priority 2010-09-15; filed 2015-01-17; granted 2016-10-11 | Seagate Technology LLC | Electrical destruction of stored key material renders a storage device securely erased. |
| T7 | NIST FIPS 140-3 (2019) and the Section 5 physical security presentation | public | NIST | At Level 4, hard opaque potting must sit inside a tamper-detection envelope with immediate zeroization. |
| T8 | IBM 4769 Cryptographic Coprocessor, FIPS 140-2 Level 4 security policy (NIST CMVP cert 4079 document) and data sheet | public | IBM | Tamper-detection mesh; penetration triggers zeroization and permanent disablement. |

## 4. Gap / differentiation table

"Known" means a reference above discloses it. "Likely distinct" means none of the references screened here disclosed it; that is a screen finding only, not a patentability opinion.

| 4MOD feature | Status | Nearest references |
|---|---|---|
| Shared KV-cache pool reached by many hosts (prefill writes, decode reads) | **Known** | K1, K2, K7, K8, K9, K10 |
| KV block terminology; block hashing / prefix stored once | **Known** | K10-K13, K16, K18 |
| Prefill-to-decode handover through the pool | **Known** | K1, K8, K9, K10 |
| Optical or photonic attach of hosts to pooled memory | **Known** | K4-K8 |
| Directory with sharer set; invalidate, then ack, then grant exclusive | **Known** | K19, K22 |
| Exclusive write lock, then immutable, then many readers | **Known** | K20; similar idea in K9 |
| Hardware semaphores for cross-host ordering | **Known** | K8 |
| Leases with version or fencing token | **Known (generic)** | K25 |
| KV tiering HBM / DRAM / SSD with prefetch and eviction | **Known** | K10, K13-K15 |
| Rewrite only the bits that differ | **Known (memory generic)** | K24 |
| Latency-class queues with per-host credits on a pool fabric | **Partly known.** SLO-aware scheduling appears in K10; generic network QoS is well known. No KV-pool-specific credit arbiter was found in this screen. | K10 |
| Universal bays taking compute or storage modules | **Known** | E1-E4 |
| Optical plus power backplane, blind-mate | **Known** | E5, E6, E10 |
| Container interior walls as rack rows | **Known** (rows along walls) | E7, E8 |
| Potting plus conductive trace plus key erase; on a memory module | **Known** | T1-T8; T5 for memory modules |
| **ONE body (2U / 4U / 42U / wrap / 20 ft / 40 ft) switchable among four modes, including a KV-cache-pool mode, by a mode map record and reseating units on a universal keyed unit body, with power/cooling admission of the compute share** | **Likely distinct** as a combination | Nearest: E1 + K1 / K2 |
| Single-function units (memory-only, accelerator-only, core-only, converter-only) and all-in-one units on one body, mixed at any ratio and also acting as pool hosts and pool memory | **Likely distinct** as a combination | E1-E3 |
| KV tier ladder: stacked memory, then a hold-until-change optical store tier, then an optical tier, then SSD, inside the same unit body, with unchanged KV blocks routed to the hold-until-change tier | **Likely distinct.** No KV reference uses an optical hold-until-change tier. | K24 + K13 / K15 |
| Each pool unit encrypts its KV blocks with its own tamper-erasable key; on a tamper erase the pool controller marks that unit's blocks lost in the directory and hosts recompute, while other units keep their keys | **Likely distinct.** Tamper plus key erase is known (T1-T6), but tying it to KV-directory loss handling was not found. | T5 + K19 |
| Required tamper potting on every unit and controller of a pooled / disaggregated KV system | **Likely distinct** as applied (individual parts known) | T5, T7 + K7 |
| Invalidations sent over equal-length branching links so every host sees a write after the same delay | **Likely distinct** (not found) | K19 |
| Dock-held local KV pool shared by a game main unit, handheld, and companion screens | **Likely distinct** (not found) | none found |
| KV pool in a light-linked sealed-module medium or a gel-carried module medium | **Likely distinct** (not found) | none found |
| Container-as-rack holding the pool plus hosts, with an enclosure wall tamper loop | **Partly known** (container: E7 / E8; tamper enclosures: T3 / T4); the combination was not found | E7, E8, T3 |

## 5. What this means for the private claims draft (for the weekly claims batch)

- Draft claim 10 (shared pool with directory, locks, coherence, tiering) and draft method claim 25 (steps K1-K10) are **at high risk** over K1 + K19 + K20 + K8 + K13 / K15. Each element appears in the art, and the combination is what K7 / K8 / K9 already do.
- Narrow them before the nonprovisional by adding one or more of:
  - (a) the per-unit tamper-erasable key with directory loss-marking and recompute;
  - (b) the hold-until-change optical tier receiving unchanged KV blocks;
  - (c) the KV-pool mode as one selectable mode of the same body under the mode map record;
  - (d) equal-length-branch invalidation timing.
- Draft claim 1 (four modes on one body) is the strongest independent claim found in this screen. Watch for an obviousness argument from E1 (Liqid universal bays) + E7 / E8 (container) + T1 / T5 (tamper) + K2 (KV pool). Keeping "KV-cache pool mode", "mode map record" and "power and cooling admission" in the claim helps.
- Draft claims 11-18 and 21-23 read on known art if standing alone; keep them as dependents only.
- Draft claims 26-28 (tamper details) are known individually (T1, T2, T5); their value is as dependents of claim 1 or claim 10.
- Draft claims 30-35 (family applications) are mostly not found in the art and are good dependent fallbacks.

## 6. Specification wording check

- The specification was searched for "new", "novel", "first", "unique", "invent", "conventional", "prior", "known" and "existing". There is no wording that presents directory coherence, leases, prefix sharing, KV tiering, CXL-type links or potting meshes as the new idea. They are described as parts of embodiments.
- The Background describes the problem only and names no reference, which follows checklist 6g (no admission that prior art exists).
- No change to the specification is needed, and none was made. Adding a statement that these parts are "known" would be an admission, so it is left out on purpose. The spec and drawings files and their hashes are unchanged.
- Counsel should still present these as embodiment parts, not as the point of novelty, when writing the nonprovisional claims.

## 7. Limits of this screen

- Google Patents pages for some entries did not render an abstract (K2, K3, K5, T3); those summaries rest on search-result text.
- The Marvell blog fetch got a 403.
- Chinese, Korean and Japanese literature was screened only through what search surfaced (CN120525063A).
- No paid database was used.


---

## Section A - Real Prior-Patent Search (Granted Patents and Published Patent Applications) [items 16 and 16a] - added Dec 18, 2026

Added Fri Dec 18, 2026 (PT), for master filing checklist items 16 and 16a (a real prior-patent search of granted patents and published patent applications, listed separately from non-patent literature). PRIVATE: for project and counsel only; not uploaded with the filing. Every document below was opened on Google Patents on Dec 18, 2026, and its number and title were read from the opened record. The numbers come from the references already cited in this screen; no new numbers were added. Nothing above this section was changed.

| # | Patent / Publication No. | Document Type | Title (as on Google Patents) | Assignee / Applicant | Filing / Publication Dates (Google Patents) | Google Patents Link | Screen Ref. |
|---|---|---|---|---|---|---|---|
| P1 | CN120525063A | Published application | Memory pooling method, system and computer program product for model reasoning acceleration | Xiamen University | 2025-08-22 | https://patents.google.com/patent/CN120525063A/en | K1 |
| P2 | CN120525063B | Granted patent | Memory pooling method, system and computer program product for model reasoning acceleration | Xiamen University | 2025-10-14 | https://patents.google.com/patent/CN120525063B/en | K1 (grant) |
| P3 | US20260056904A1 | Published application | Memory Pooling and Sharing Enabling Scalable LLM Inference over Scaleup AI Fabrics | Unifabrix Ltd | 2026-02-26 | https://patents.google.com/patent/US20260056904A1/en | K2 |
| P4 | US12619570B2 | Granted patent | Memory pooling and sharing enabling scalable LLM inference over scaleup AI fabrics | Unifabrix Ltd | 2026-05-05 | https://patents.google.com/patent/US12619570B2/en | K2 (grant) |
| P5 | US20260228155A1 | Published application | Processor with CXL Scale-Up Networking over IEEE 802.3 PMA for Memory Pooling and KV Caching in AI Infrastructures | Unifabrix Ltd | 2026-08-06 | https://patents.google.com/patent/US20260228155A1/en | K3 |
| P6 | US12271595B2 | Granted patent | Photonic memory fabric for system memory interconnection | Celestial AI Inc | 2025-04-08 | https://patents.google.com/patent/US12271595B2/en | K4 |
| P7 | US20230297237A1 | Published application | Photonic memory fabric for system memory interconnection | Celestial AI Inc | 2023-09-21 | https://patents.google.com/patent/US20230297237A1/en | K4 (publication) |
| P8 | US20250190357A1 | Published application | Scaling chips with optical memory appliances | Celestial AI Inc | 2025-06-12 | https://patents.google.com/patent/US20250190357A1/en | K5 |
| P9 | US20250225134A1 | Published application | Key-value cache management system for inference processes | Beijing Zitiao Network Technology Co Ltd | 2025-07-10 | https://patents.google.com/patent/US20250225134A1/en | K16 |
| P10 | US20260313022A1 | Published application | Distributed memory with pre-computed key and value (kv) entries for inference operations | Mellanox Technologies Ltd | 2026-10-08 | https://patents.google.com/patent/US20260313022A1/en | K17 |
| P11 | US20260278423A1 | Published application | Autonomous artificial intelligence (ai) agent control of multitier ai inference disaggregation | Individual | 2026-09-17 | https://patents.google.com/patent/US20260278423A1/en | K18 |
| P12 | US12399812B2 | Granted patent | Object sealing for cache coherency for shared memory | Memverge Inc | 2025-08-26 | https://patents.google.com/patent/US12399812B2/en | K20 |
| P13 | US20240045804A1 | Published application | Cache coherency for shared memory | Memverge Inc | 2024-02-08 | https://patents.google.com/patent/US20240045804A1/en | K20 |
| P14 | US12730765B2 | Granted patent | Techniques to share memory across nodes in a system | Altera Corp | 2026-09-08 | https://patents.google.com/patent/US12730765B2/en | K21 |
| P15 | US6633960B1 | Granted patent | Scalable directory based cache coherence protocol | Hewlett Packard Development Co LP | 2003-10-14 | https://patents.google.com/patent/US6633960B1/en | K22 |
| P16 | US9653124B2 | Granted patent | Dual-sided rackmount storage assembly | Liqid Inc | 2017-05-16 | https://patents.google.com/patent/US9653124B2/en | E1 |
| P17 | US8952566B2 | Granted patent | Chassis slots accepting battery modules and other module types | Microsoft Technology Licensing LLC | 2015-02-10 | https://patents.google.com/patent/US8952566B2/en | E2 |
| P18 | US10489328B2 | Granted patent | Universal sleds server architecture | Quanta Computer Inc | 2019-11-26 | https://patents.google.com/patent/US10489328B2/en | E3 |
| P19 | US8441793B2 | Granted patent | Universal rack backplane system | Birchbridge Inc | 2013-05-14 | https://patents.google.com/patent/US8441793B2/en | E4 |
| P20 | US20170257970A1 | Published application | Rack having uniform bays and an optical interconnect system for shelf-level, modular deployment of sleds enclosing information technology equipment | Radisys Corp | 2017-09-07 | https://patents.google.com/patent/US20170257970A1/en | E5 |
| P21 | US5980312A | Granted patent | Modular optical/electronic backplane assembly | Amphenol Corp | 1999-11-09 | https://patents.google.com/patent/US5980312A/en | E6 |
| P22 | US7278273B1 | Granted patent | Modular data center | Google LLC | 2007-10-09 | https://patents.google.com/patent/US7278273B1/en | E7 |
| P23 | US7724513B2 | Granted patent | Container-based data center | Silicon Graphics International Corp | 2010-05-25 | https://patents.google.com/patent/US7724513B2/en | E8 |
| P24 | US9670689B2 | Granted patent | Container based data center solutions | Schneider Electric IT Corp | 2017-06-06 | https://patents.google.com/patent/US9670689B2/en | E9 |
| P25 | US6686539B2 | Granted patent | Tamper-responding encapsulated enclosure having flexible protective mesh structure | International Business Machines Corp | 2004-02-03 | https://patents.google.com/patent/US6686539B2/en | T1 |
| P26 | US6929900B2 | Granted patent | Tamper-responding encapsulated enclosure having flexible protective mesh structure | International Business Machines Corp | 2005-08-16 | https://patents.google.com/patent/US6929900B2/en | T1 (also US6929900) |
| P27 | US7760086B2 | Granted patent | Tamper respondent sensor and enclosure | Gore Enterprise Holdings Inc | 2010-07-20 | https://patents.google.com/patent/US7760086B2/en | T2 |
| P28 | US9578764B1 | Granted patent | Enclosure with inner tamper-respondent sensor(s) and physical security element(s) | International Business Machines Corp | 2017-02-21 | https://patents.google.com/patent/US9578764B1/en | T3 |
| P29 | US10798816B1 | Granted patent | Tamper detection at enclosure-to-board interface | International Business Machines Corp | 2020-10-06 | https://patents.google.com/patent/US10798816B1/en | T4 |
| P30 | US8331189B1 | Granted patent | Tamper-protected DRAM memory module | Lockheed Martin Corp | 2012-12-11 | https://patents.google.com/patent/US8331189B1/en | T5 |
| P31 | US9467288B2 | Granted patent | Encryption key destruction for secure data erasure | Seagate Technology LLC | 2016-10-11 | https://patents.google.com/patent/US9467288B2/en | T6 |

Count: 31 patent documents opened and confirmed on Google Patents (21 granted, 10 published applications).

## Section B - Non-Patent Literature (NPL) Prior Art (Rule 16 & 16a) - separated list, added Dec 18, 2026

The non-patent references already cited in sections 1-3 above, listed here separately from the patent documents. Their descriptions and distinctions stay in the rows above; nothing there was changed.

| Screen Ref. | Non-Patent Reference | Dates | Author / Source |
|---|---|---|---|
| K6 | arXiv 2507.14000 "Photonic Fabric Platform for AI Accelerators" | submitted 2025-07-18 (v3 2025-07-23) | J. Ding, T. Diep |
| K7 | arXiv 2607.27187 "A Photonic-CXL Memory Appliance for Scalable KV Cache Management in LLM Inference" | submitted 2026-07-29 | J. Ding, Y. Nishant, C. Ambati, J. Kamati, T. Diep |
| K8 | Marvell blog "Coordinating a KV Cache Too Big for One Accelerator", https://www.marvell.com/blogs/coordinating-kv-cache-too-big-one-accelerator.html | dated 2026-12-17 in search results | Marvell |
| K9 | TraCT, arXiv 2512.18194 "Disaggregated LLM Serving with CXL Shared Memory KV Cache at Rack-Scale" | Dec 2025 per arXiv id | D. Yoon (Virginia Tech), Y. Min, H. Kim (SK hynix America) et al. |
| K10 | Mooncake, arXiv 2407.00079 "A KVCache-centric Disaggregated Architecture for LLM Serving" | submitted 2024-06-24 | R. Qin, Z. Li et al. (Moonshot AI / Tsinghua) |
| K11 | LMCache, arXiv 2510.09665 | submitted 2025-10-08 (v2 2025-12-05) | LMCache team |
| K12 | vLLM Automatic Prefix Caching (docs.vllm.ai design/prefix_caching) | public docs; GitHub PR 2762 | vLLM project |
| K13 | SGLang HiCache (docs.sglang.io hicache_design; LMSYS blog 2025-09-10) | 2025 | SGLang / LMSYS |
| K14 | NVIDIA Dynamo docs (KVBM, KVCR) | public docs | NVIDIA |
| K15 | CachedAttention / AttentionStore, USENIX ATC 2024 (arXiv 2403.19708) | 2024 | B. Gao et al. |
| K19 | CXL Specification r3.0 v1.0 (computeexpresslink.org) | 2022-08-01 | CXL Consortium |
| K23 | Pond, ASPLOS 2023 (doi 10.1145/3575693.3578835) | 2023 | Microsoft Research et al. |
| K24 | Data-comparison write / Flip-N-Write, MICRO 2009 (doi 10.1145/1669112.1669157) | 2009 | S. Cho, H. Lee |
| K25 | Lease plus fencing-token locking (e.g., etcd lock docs; general distributed-systems practice) | long public | various |
| E10 | OCP Open Rack V3 and MGX 1.2 rack spec (opencompute.org) | 2024 and 2026-10 | Open Compute Project |
| E11 | Supermicro ASG-4116S-NU160R press release (prnewswire 302970107) | 2026-12-17 | Super Micro Computer |
| T7 | NIST FIPS 140-3 (2019) and the Section 5 physical security presentation | public | NIST |
| T8 | IBM 4769 Cryptographic Coprocessor, FIPS 140-2 Level 4 security policy (NIST CMVP cert 4079 document) and data sheet | public | IBM |

Count: 18 non-patent literature references.
