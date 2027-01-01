# Gleiryn: Trademark Knockout and Prior-Art Novelty Screening

**Prepared:** Nov 18, 2026 (PT) for the project. **CONFIDENTIAL. Keep on the box.**

[Chat quote omitted]

---

## Part 1. Trademark knockout for "Gleiryn" (classes 9 and 42)

### Bottom line: **LOW risk on what could be checked** (provisional)

| Check | Result | Status |
|---|---|---|
| USPTO trademark database, exact "GLEIRYN" | **0 records** (live or dead) | Done |
| USPTO, 14 spelling variants (Gleirin, Glarin, Glerin, Gleyrin, Glyrin, Gleiren, Gleirn, Glaryn, Glayrin, Gleeryn, Gleiron, Gleryn, Glieren, Gleiryn) exact and phrase | **0 records** each | Done |
| USPTO fuzzy search (edit distance 2) on all variants, about 2,300 distinct marks reviewed and scored for look-alike similarity | **No mark in class 9 or 42 is confusingly similar.** Nearest are listed below. | Done |
| USPTO wildcard `GLEI*` (39 marks) | None for software. Only **GLEIPNIR** (class 42, dead) and unrelated GLEIM, GLEIF, etc. | Done |
| Web search ("Gleiryn", plus software, app, platform, GitHub) | No software, app or company by that name. **One non-software use found:** see below. | Done |
| GitHub repo search API, PyPI, npm, crates.io, Docker Hub, Hugging Face, Apple App Store (iTunes search API) | **No hits** for "gleiryn" | Done |
| Google Play search page | Page loaded but results are script-rendered, so not read. Treat as **not verified**. | Partial |
| Domains via RDAP (registry lookup): gleiryn.com, .net, .org, .dev, .app, .co, .tech, .cloud, .xyz | Registry says **"not found"** (appear unregistered) | Done |
| gleiryn.ai | RDAP returned an error rather than "not found." **Unverified.** | Partial |
| gleiryn.io | No RDAP service reachable. **Unverified.** | Not done |
| **WIPO Global Brand Database** | Blocked by an anti-bot proof-of-work check. Not bypassed. | **Not done** |
| **EUIPO TMview** | Blocked ("Request Rejected") for automated access. Not bypassed. | **Not done** |
| UK IPO search | Not reachable without a form session. | **Not done** |

The three **Not done** rows need a person in a normal browser. Free links are at the end.

### Evidence and nearest marks

**Non-software "GLEIRYN" in use (UK, furniture):**
- A "GLEIRYN 10-Cube Bookcase" (mid-century cube storage unit) is sold on a UK retail site: <https://homedone.co.uk/gleiryn-10-cube-bookcase-120-cm-mid-century-modern-storage-organizer-white.html> (also natural and brown versions). It looks like a re-labeled generic product sold under many brands.
- No USPTO record exists for it. It is furniture (class 20), not software, so **low** conflict for classes 9/42. It still matters for **UK and EU** common-law or registered rights, and for web-search cleanliness. Verify at UK IPO and TMview.

**Closest USPTO marks in classes 9/42 (all look different in sound and appearance, none a knockout):**

| Mark | Serial | Status | Class | Owner | Why it is not close enough |
|---|---|---|---|---|---|
| GLEYNA | 99944841 | Live (filed Jul 16, 2026) | 9, 42 | Gleyna LLC (FL) | AI productivity software and SaaS. Sounds like "GLAY-na," 2 syllables vs "GLAIR-in." **The only live mark in both classes with a similar pattern. Watch it.** |
| GLEIPNIR | 97020475 | Dead (abandoned) | 42 | Gleipnir Technologies LLC (FL) | Starts alike, ends differently. Dead. Separately, "Gleipnir" is used by several small AI/agent software projects (e.g. <https://gleipnir.dev/>, <https://github.com/Felag-Engineering/gleipnir>), which share the "GLEI-" opening and the software field. |
| ALERYN | 99792574 | Live (Apr 2026) | 42 | Aleryn Holdings LLC | AI-as-a-service. Different first syllable. |
| HEIRYN | 99357723 | Live (Aug 2025) | 42 | Heir Tight LLC | AI consulting. Different first syllable. |
| GLEPON | 90500473 | Live | 9 | individual (CN) | Hardware accessories. |
| GLOIYN | 86634017 | Dead | 42 | Concordia Group | Interior design. Dead. |

How to read it: no live USPTO record contains "GLEIRYN," and none of the 9/42 look-alikes is likely to be cited against it. A USPTO examiner also looks at sound, so the one to keep an eye on is GLEYNA (newly filed, same two classes). Full variant list and scores are in (scratch).

### Trademark risk rating

- **USPTO (US filing):** **LOW**.
- **Overall:** **LOW, provisional.** It becomes final only after WIPO, TMview and UK IPO are checked by a person. If any of those show GLEIRYN or a near twin in classes 9/42, raise to **MEDIUM**.
- **Other watch items:** (1) the UK/EU furniture use of the word, (2) GLEYNA's pending application (it could be cited if an examiner reads "GLEIRYN" and "GLEYNA" as alike, unlikely), (3) the "Gleipnir" software projects as sound-alikes in marketing and search.
- **Name hygiene:** "CUDA" is NVIDIA's trademark. Describe Gleiryn as "a parallel computing platform" and never use "CUDA" in the name or marketing.

### Free links for the three manual checks
- WIPO Global Brand Database (choose "Phonetic" and "Fuzzy"): <https://branddb.wipo.int/branddb>
- EUIPO TMview: <https://www.tmdn.org/tmview/>
- UK IPO: <https://trademarks.ipo.gov.uk/ipo-tmcase>
- USPTO (to re-run or confirm my results by hand, "Wordmark" box): <https://tmsearch.uspto.gov/>
- A law-school trademark clinic or a USPTO pro bono referral can confirm before the $700 filing.

*Method note:* the USPTO result was gathered from the same public search service the tmsearch.uspto.gov web page uses (read-only queries, no login). The numbers can lag the live site by a day or so.

---

## Part 2. Prior-art novelty scan (generic terms only)

**How to read the ratings.** *Likely new* = I found nothing close. *Partly known* = some elements are published, but I did not find the whole combination. *Well known* = the idea itself is textbook or widely patented. These are screening ratings from web and patent-snippet searches, not a full search. A professional search (patent librarian, attorney, or a search firm) covers far more, including non-English patents and unpublished applications. Applications filed in the last 18 months are not yet public, so any "likely new" can be wrong.

### Summary table

| Family | Rating | One-line reason |
|---|---|---|
| (a) Redundant "main brain" schedulers, 3-of-3 / majority vote, adaptive 3→2→1, one-way observer learners, temporary shadow instances | **Partly known** (core voting and 3→2→1 switching: well known; observer-learner plus shadow combination inside a GPU runtime scheduler: likely new) | TMR voting, graceful 3→2→1 degradation and one-way shadow replicas are all published. I found no GPU-runtime scheduler that combines them with learner tiers. |
| (b) Multi-key mesh authentication in a DMZ, adaptive key count | **Partly known, leaning well known** | m-of-n keys, quorum approval and risk-adaptive authentication factors are common and patented. A "mesh" tied to a compute-runtime DMZ is a narrower slice. |
| (c) Overflow by splitting into equal parts across slots, LCD splitting, next-slot padding | **Partly known** (limb splitting and carry: well known; LCD-based equal splitting and next-slot padding: likely new) | Multi-word and multi-lane big-integer arithmetic is old and common on GPUs. I found nothing using an LCD rule to pick equal parts. |
| (d) Non-numeric sentinel encodings (dot/line patterns) instead of NaN/Inf | **Partly known** (idea of a non-NaN/Inf error value: known; the specific dot/line pattern scheme: likely new) | Posit "NaR," NaN payloads and status flags exist. I found no dot or line pattern scheme. |
| (e) Layered filters that route items and bounce faulty ones, per-task check order | **Well known** (routing and bouncing); per-task order **partly known** | Message Filter, Content-Based Router, dead-letter queues and adaptive filter ordering are standard. |
| (f) Tiered personal / buyer / third-party clouds with temporary clouds | **Partly known** | Tiered personal-cloud sharing, ephemeral clouds and hybrid-cloud tiers are patented. The specific buyer and third-party tiering for a compute platform was not found. |

### (a) Redundant main-brain schedulers, voting, adaptive 3/2/1, observers, shadow instances

| # | Reference | Date | Link | Overlap |
|---|---|---|---|---|
| 1 | US 9,116,531 B2 (Analog Devices) and US 10,338,548 B2 (Moore Products): triple-redundant controllers that drop to dual, then to single ("simplex") mode when one fails | 2013 / 2017 | <https://patents.google.com/patent/US9116531B2/en>, <https://patents.google.com/patent/US10338548B2/en> | **Closest for adaptive 3→2→1 switching.** Industrial output control, not a GPU scheduler. |
| 2 | WO 2021/101643 A2, "CPU-GPU lockstep system" (Intel) | 2020 | <https://patents.google.com/patent/WO2021101643A2/en> | Three or more CPU-GPU pairs, outputs compared, **majority vote** picks the output. Lockstep, not a scheduler. |
| 3 | "Achieving diverse redundancy for GPU kernels" (IEEE TETC) and "Software-only triple diverse redundancy on GPUs" (DSN-S 2020) | 2021 / 2020 | <https://doi.org/10.1109/tetc.2021.3101922>, <https://doi.org/10.1109/dsn-s50200.2020.00045> | Redundant GPU kernels on different units with output comparison. The first also notes **replicating the scheduler** itself. |
| 4 | US 10,841,277 B2, "One step removed shadow network" (Kaspersky) | 2018 | <https://patents.google.com/patent/US10841277B2/en> | A **one-way (data-diode) shadow replica** that watches but cannot affect the live system. Closest for the read-only observer idea. |
| 5 | "Large-scale cluster management at Google with Borg" (Borgmaster replicated 5 ways with consensus, separate scheduler) | 2015 | <https://static.googleusercontent.com/media/research.google.com/en/us/pubs/archive/43438.pdf> | Replicated schedulers with consensus and failover. Also see US 8,001,422 B1 "Shadow testing services" <https://patents.google.com/patent/US8001422B1/en> for shadow-mode instances. |

Other relevant: US 7,249,358 (TMR with voting, processors reassigned for reliability or performance) <https://patents.google.com/patent/US7249358B2/en>; US 2023/0168636 A1 voter-based redundancy over processing-element arrays <https://patents.google.com/patent/US20230168636A1/en>; PBFT job-selection scheduler <https://doi.org/10.1109/ccgrid64434.2025.00043>; difficulty-adaptive redundancy surveys, e.g. <https://arxiv.org/abs/2510.19669>.

**Rating: partly known.** Observer and sub-observer **learners** that feed controllers one way, plus **temporary secure shadow instances** inside a scheduler, is where I found the least overlap.

### (b) Multi-key mesh authentication in a DMZ, adaptive key count

| # | Reference | Date | Link | Overlap |
|---|---|---|---|---|
| 1 | US 11,068,615 B2, "Dynamic multi-factor authentication" (Bank of America) | 2019 | <https://patents.google.com/patent/US11068615B2/en> | Number and type of authentication factors **adjusts with a risk score**. Closest for adaptive count. |
| 2 | US 2020/0053088 A1, "Access control based on combined multi-system authentication factors" (Optum) | 2018 | <https://patents.google.com/patent/US20200053088A1/en> | An access gateway asks for more factors until a threshold is met. |
| 3 | US 9,774,446 B1, "Managing use of security keys" | 2012 | <https://patents.google.com/patent/US9774446B1/en> | Criteria-driven key use and dynamic policy. |
| 4 | US 11,722,491 B2, "Cumulative risk-based scoring for quorum authorization" | 2023 | <https://exa.ai/library/legal/patent/gg365wwnclx> (Google Patents page did not load; not re-verified) | Risk-adjusted quorum of approvers. |
| 5 | HSM "K-of-N smart-card quorum" key ceremonies (Entrust nShield docs) and IETF quorum draft | ongoing | <https://nshielddocs.entrust.com/security-world-docs/secworld-admin/security-worlds.html>, <https://datatracker.ietf.org/doc/html/draft-schrock-ep-quorum-04> | Multiple keys required, K-of-N, separate custodians, DMZ-isolated management. |

**Rating: partly known, leaning well known.** The idea of more or fewer keys by risk is established. Anything novel would be in the **mesh structure** and how it is wired into a compute runtime.

### (c) Overflow handling by equal-part splitting, LCD splitting, next-slot padding

| # | Reference | Date | Link | Overlap |
|---|---|---|---|---|
| 1 | NVIDIA cuPQC-BigInt: values split into 32-bit limbs across adjacent GPU lanes, **padding limbs placed in the highest lane** | current | <https://docs.nvidia.com/cuda/cupqc/libraries/cupqc_bigint/cupqc_bigint_feature.html> | Closest: split across slots plus padding. Fixed-width, not LCD-based. |
| 2 | Multi-precision integer addition with carry chains (ISO C++ P0103 / P0104) | 2017 | <https://www.open-std.org/Jtc1/sc22/wg21/docs/papers/2017/p0103r1.html> | Overflow carried into the next limb. |
| 3 | "Efficient GPU implementation of multiple-precision addition based on residue arithmetic" | 2020 | <https://doi.org/10.14569/ijacsa.2020.0110901> | Value split across independent parts (residues) on a GPU. |
| 4 | Multiple-precision matrix-vector multiplication on GPUs | 2020 | <https://doi.org/10.25209/2079-3316-2020-11-3-61-84> | Multi-word values across GPU threads. |
| 5 | "Extending general-purpose registers with carry and overflow bits" | n/d | <https://www.complang.tuwien.ac.at/anton/tmp/carry.pdf> | Hardware carry and overflow handling across registers. |

**Rating: partly known.** I found nothing that uses a least-common-denominator rule to choose equal parts. Because "LCD" may be read several ways, a professional should search it with the exact meaning.

### (d) Non-numeric sentinel encodings for divide-by-zero and other non-numbers

| # | Reference | Date | Link | Overlap |
|---|---|---|---|---|
| 1 | Posit standard: divide-by-zero and invalid results return a single **NaR** pattern (no NaN or Inf) | 2022 | <https://www.posithub.org/docs/posit_standard-2.pdf> | Closest: drops NaN and Inf for one special non-number value. |
| 2 | IEEE 754-2019 NaN payload rules (diagnostic bits in a NaN) | 2019 | <https://grouper.ieee.org/groups/msc/ANSI_IEEE-Std-754-2019/background/nan-propagation.pdf> | Carries error-cause information inside a special value. |
| 3 | US 7,363,337 B2, "Floating point divider with embedded status information" (AMD) | 2001 | <https://patents.google.com/patent/US7363337B2/en> | Status information embedded in the divide result. |
| 4 | "Parallel floating point exception tracking and propagation" (Agner Fog) | n/d | <https://agner.org/optimize/nan_propagation.pdf> | Tracking exceptions through parallel code. |
| 5 | Posit survey, ACM Computing Surveys | 2025 | <https://dl.acm.org/doi/full/10.1145/3772284> | Survey of non-IEEE number formats and their exception values. |

**Rating: partly known.** The concept of "a different non-number" is known. I found no dot or line pattern scheme, so that specific encoding looks **likely new**.

### (e) Layered filters that route items and bounce faulty ones, tailored check order

| # | Reference | Date | Link | Overlap |
|---|---|---|---|---|
| 1 | Enterprise Integration Patterns: Message Filter, Content-Based Router | 2003+ | <https://www.enterpriseintegrationpatterns.com/patterns/messaging/MessageRoutingIntro.html> | Routing items and discarding non-matching ones. |
| 2 | EIP "Invalid Message Channel" | 2003+ | <https://www.enterpriseintegrationpatterns.com/patterns/messaging/InvalidMessageChannel.html> | **Bouncing faulty items** to a separate channel. |
| 3 | Microsoft Durable Task: work-item filtering by task type | current | <https://learn.microsoft.com/en-us/azure/durable-task/scheduler/work-item-filtering?tabs=dotnet> | Routing tasks to matching workers. |
| 4 | Dead-letter queue and reject-sink pipeline patterns | current | <https://docs.npipeline.net/error-handling/dead-letter-queues> | Faulty items diverted and not retried. |
| 5 | "Filter optimizer for data streams" (US 2018/0329959 A1) | 2018 | <https://www.patents-review.com/a/20180329959-filter-optimizer-data-streams.html> | **Adaptive reordering of filters** by measured cost and selectivity. |

**Rating: well known.** Per-task tailored order is **partly known** from adaptive filter-ordering patents. A claim would have to rest on the specific checks, not the layering.

### (f) Tiered personal, buyer and third-party clouds, with temporary clouds

| # | Reference | Date | Link | Overlap |
|---|---|---|---|---|
| 1 | US 8,914,441 B2, dynamic access rules for personal cloud information (IBM family): contacts grouped into tiers that see different data | 2011 | <https://patents.google.com/patent/US8914441B2/en> | **Tiered personal-cloud sharing.** |
| 2 | US 11,593,350 B2, "Temporary shared storage" | 2020 | <https://patents.google.com/patent/US11593350B2/en> | **Temporary, time-limited cloud storage** deleted after expiry. |
| 3 | US 9,202,076 B1, sharing data on secure third-party storage platforms | 2013 | <https://patents.google.com/patent/US9202076B1/en> | Third-party cloud, temporary access tokens. |
| 4 | US 2016/0350205 A1, "Concurrent execution of a first instance and a cloned instance of an application" (IBM) | 2016 | <https://patents.google.com/patent/US20160350205A1/en> | Cloned or temporary instances in cloud systems. |
| 5 | Hybrid-cloud tiered storage across private and public clouds (e.g., US 11,836,360) | 2023 | <https://patents.us/US11836360> | Tiers across private and public clouds. |

**Rating: partly known.** A buyer tier plus a third-party tier for a compute platform was not found.

---

## Freedom-to-operate watch list (screening only)

These are not "blocking" patents. They are the nearest **in-force or recently active** documents a seller or buyer's counsel will probably want to look at first. Status is as shown on Google Patents when checked. Confirm claim scope, expiry, jurisdiction and family members with counsel.

| Priority | Patent | Why it is on the list | Status shown |
|---|---|---|---|
| High | **US 9,116,531 B2** and **US 10,338,548 B2** (adaptive TMR, dual, simplex controller switching) | Closest to the 3→2→1 adaptive scheme, though in industrial control. | Active |
| High | **US 11,068,615 B2** (risk-adaptive number of authentication factors) and **US 2020/0053088 A1** (gateway asks for more factors until a threshold is met) | Closest to the adaptive key count in (b). | Active / Granted |
| Medium | **US 10,841,277 B2** (one-way data-diode shadow network) | One-way read-only shadow replica. | Active |
| Medium | **US 11,722,491 B2** (risk-scored quorum authorization) | Adaptive quorum of approvers. Not re-verified on Google Patents. | Not verified |
| Medium | **US 8,914,441 B2**, **US 11,593,350 B2**, **US 9,202,076 B1** | Tiered and temporary cloud sharing. | Active |
| Low | **WO 2021/101643 A2** (CPU-GPU lockstep majority vote), **US 2021/0004235 A1** (replicated GPU instructions) | Related GPU redundancy, but lapsed or abandoned. Watch for continuations. | Ceased / Abandoned |
| Low | **US 2023/0168636 A1** (voter-based redundancy over processing-element arrays) | Voting redundancy in hardware. | Granted (check scope) |
| Low | **US 7,363,337 B2**, **US 6,035,416 A**, **US 7,249,358 B2** | Older and expired, useful as prior art and not as FTO risks. | Expired |

**Not searched and worth a professional look:** NVIDIA, AMD, Intel, Google, Microsoft and Amazon patents on GPU work scheduling, memory management and confidential computing. Their volume is large and the claims are broad. Also, many redundant-scheduler and secure-enclave ideas are filed by these companies in continuation families. I made no attempt to read claim text, so no patent above should be described as "clear" or "not infringed."

## Limits of this screening
- Web and patent-snippet searches only. No paid databases (Derwent, PatBase, Lens full-text), no non-English search, no claim-by-claim reading.
- Unpublished applications (about the last 18 months) cannot be seen.
- Descriptions of patents above come from titles, abstracts and search summaries. Assignee names were left off where Google Patents and search results disagreed.
- WIPO, TMview and UK IPO trademark databases were **not** searched (blocked or script-gated). I did not try to bypass those blocks.
- Nothing here changes what is in the sealed claims or any filing. No claim language was altered.
- **Next steps if wanted:** (1) a person runs the three trademark links above (about 10 minutes), (2) a patent librarian or the USPTO Pro Bono Program or a law-school clinic runs a fuller prior-art search on (a), (b) and (c) before the provisionals are written, (3) an attorney reviews the High-priority FTO items before any sale.

*Screening only. Not legal advice.*
