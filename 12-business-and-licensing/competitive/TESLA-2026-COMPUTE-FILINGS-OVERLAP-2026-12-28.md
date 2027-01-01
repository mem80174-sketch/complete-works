# PRIVATE - Tesla 2026 self-driving compute publications vs. the project filed compute provisionals

Prepared: Monday, Dec 28, 2026 (PT). Private report for project only. Not legal advice; a registered patent attorney should confirm any prior-art or claim-scope conclusion before it is relied on.

Trigger: the Google AI summary screenshot (Dec 28, 2026) of Tesla's self-driving computer filings published Dec 24, 2026, plus "earlier 2026 filings" on 3D camera-projection pipelines, higher-precision math emulation on older hardware, and modular compute packaging (source cited: patentlyze.com and others).

## 1. Short verdict

Tesla's Dec 24, 2026 dual-computer filings (hardware arbitration and failover maneuver) are about vehicle safety control: which of two self-driving computers steers, and how the car pulls over if both fail. Nothing in the filed compute work claims that, so they are distinct. The closest Tesla filing in subject matter is the higher-precision emulation one (US 2026/0017503 A1, bit-augmented arithmetic convolution). It sits in the same general area as PPA-14 claim 11 (splitting a value too big for a format) and Bundle 10's low-bit HoldGate arithmetic, but the mechanisms differ, so this is partial topical overlap only. Every Tesla priority date here (2021 to 2025) is earlier than the earliest filing (Nov 23, 2026), so wherever subject matter overlaps, the Tesla publication is prior art against project, never the reverse. No real risk to the core compute claims was found, but the PPA-14 claim 11 wording is the one spot worth a counsel look before nonprovisional conversion.

## 2. Date rule (applies to every row below)

- the earliest filed provisional: Nov 23, 2026 (64/204,907, PPA-1). PPA-14 64/205,094 was also filed Nov 23, 2026.
- Latest checked: Bundle 10 64/235,581, receipt 12/27/2026 09:36:54 PM ET ; Bundle 11 64/235,584 payment receipt 12/27/2026 09:39:27 PM ET.
- Tesla priority dates found: Aug 19, 2021 (virtual camera family), Jul 9, 2024 (bit-augmented), Sep 26, 2024 (modular liquid-cooled), Jun 20, 2025 (dual-computer pair), Mar 28, 2025 (Oct 1, 2026 precision family).
- All of these Tesla dates are before Nov 23, 2026. A published application is prior art as of its effective filing/priority date (AIA 102(a)(2)), and once published it is public. So Tesla cannot be blocked by the later filings on overlapping subject matter. The practical question is only whether Tesla's disclosures anticipate or make obvious any of the claims.

## 3. Tesla publications found

### 3.1 US 2026/0413758 A1 - "Multiple Autonomous Compute Systems with Hardware Arbitration"
- Applicant: Tesla, Inc. Application 19/713,396.
- Filed Jun 18, 2026. Published Dec 24, 2026. Priority: U.S. provisional 63/827,744, filed Jun 20, 2025 ("Dual system architecture with unified health interface and/or minimum risk maneuver").
- 20 claims. Pending.
- Link: https://patents.google.com/patent/US20260413758A1/en
- Coverage: https://patentlyze.com/patent/tesla-dual-self-driving-computers-backup/ and https://electrek.co/2026/12/28/tesla-ai4-self-driving-computer-backup-patents/
- Independent claim 1 (summary from the published text): a control system with a first compute system that generates a first health status signal of itself, a second compute system that generates a second health status signal of itself, and an arbitration circuit that receives both health signals and selects, based on them, one of the two compute systems to control a trajectory of the device. Dependent claims add that both systems stay concurrently active, and that each system has a compute block plus a safety subsystem that generates the health signal.
- Overlap verdict: DISTINCT. the filed compute specs contain no vehicle trajectory control, no dual self-driving computers, and no hardware referee that picks which computer steers. "Arbitration" appears in the filings only as memory-fabric request arbitration (Bundle 1, 64/225,561) and quantum parity-router lane arbitration (MYSTERIUM-BUNDLE-001), which are unrelated.

### 3.2 US 2026/0413743 A1 - "Multiple Autonomous Compute Systems with Failover Maneuver"
- Applicant: Tesla, Inc. Application 19/713,256. Same inventor team as 3.1.
- Filed Jun 18, 2026. Published Dec 24, 2026. Priority: same provisional 63/827,744, filed Jun 20, 2025.
- 21 claims. Pending.
- Link: https://patents.google.com/patent/US20260413743A1/en
- Coverage: https://patentlyze.com/patent/tesla-self-driving-car-pulls-computers-fail/
- Independent claim 1 (summary): a first compute system with a first compute block and first safety subsystem, outputting a first health status signal; a second compute system selected by an arbitration circuit when the first is unsuitable; the second compute block generates its own health status and calculates a pre-computed trajectory; the second safety subsystem, when the second compute block becomes unsuitable, generates a control signal for at least one actuator based on the pre-computed trajectory or a fixed safety maneuver procedure to bring the device to a safe state. Dependents add interpolation of the stored trajectory (dynamic safety planner), a fixed procedure (static safety planner), periodic recalculation, RTOS hosting, and a complete stop in a safe location.
- Overlap verdict: DISTINCT on the vehicle maneuver. PARTIAL, LOW, on the general idea of failover only: the Bundle 10 claims 63-65 and 72 (and the Syldrun Part VII claims 74-75, 87) describe a hardware cut-off isolation bar and an O(log N) failover multiplexer that cuts over to independent fallback compute planes in a modeled 3 to 5 clock cycles when a primary runtime faults, stalls, or is compromised. Differences: the failover moves accelerator compute between severed runtime planes for integrity and fault tolerance; it does not select between two self-reporting computers by health signals, does not use an arbitration circuit reading self-reported health, and does not drive actuators along a pre-planned safe-stop path. the Dec 12, 2026 catch-up filing 64/218,617 has an independent hardware watchdog that drives actuators to a passive safe state, but that is a single-module safety interlock, not dual-computer arbitration, and hardware watchdogs and safe-state interlocks are long-known.
- Because Tesla's priority (Jun 20, 2025) predates Bundle 10 (Dec 27, 2026), Tesla's disclosure is prior art for the generic "redundant compute with failover" concept. It does not appear to disclose the severed N-plane fallback fabric, isolation bar, or attestation switch.

### 3.3 US 2026/0017503 A1 - "Systems and methods for bit-augmented arithmetic convolution" (higher-precision math emulation on older hardware)
- Applicant: Tesla, Inc. Application 19/258,535. Inventors include Ritvik Rawat, Hasan Unlu, Valeriy Rotan, Srihari Sadhu Sampathkumar.
- Filed Jul 2, 2025. Published Jan 15, 2026. Priority: U.S. provisional 63/669,049, filed Jul 9, 2024.
- Link: https://patents.google.com/patent/US20260017503A1/en
- Coverage: https://evmagz.com/tesla-patent-points-to-software-path-for-extending-life-of-older-fsd-hardware/ (Jan 19, 2026).
- Independent claim 1 (read from the USPTO PDF, page 14): a method on processing hardware, where a circuit hardware-limited to a first bit-width obtains input data with elements of a second, greater bit-width; generates first and second data structures from it, each with a bit-width not exceeding the first bit-width; executes one or more neural-network layers on the first data structure and a first set of weights to get a first output; executes one or more layers on the second data structure and a second set of weights to get a second output; and combines the outputs using the second bit-width. The specification describes "deplaning" a 2n- or 4n-bit value into n-bit planes (for example most-significant and least-significant bytes), processing each plane on fixed-width MAC arrays, and recombining the partial products to approximate the higher-precision convolution. It says this can be done at compiler or low level, transparent to the model, to reuse older hardware for higher-precision models.
- Overlap verdict: PARTIAL (topical), LOW to MODERATE for one PPA-14 dependent claim.
  - PPA-14 (64/205,094, filed Nov 23, 2026) claim 11: "for a value too big for a format, splitting it into equal parts that fit; for a value too small, growing it to the correct bit size..." Specification paragraph [0045] says the same. This is the closest wording in the portfolio to Tesla's split-into-smaller-bit-width approach. Differences: claim 11 depends from claim 1, the compatibility-bridging hybrid package with vendor and native paths and a sealed matching zone; it splits into "equal parts" for format fit inside instruction handling, and does not recite fixed-width MAC hardware, neural-network layers run separately on each part, separate weight sets, or recombining partial outputs at the wider bit-width. So it is not the same claimed invention, but an examiner could cite Tesla's publication as background or against broad readings of "splitting" a too-big value. Counsel should consider narrowing or tying claim 11 to the sealed-zone translation context at conversion.
  - Bundle 10 (64/235,581, filed Dec 27, 2026) claims 1-8: a low-bit tensor arithmetic engine that scales inputs down into a low-bit range, accumulates in low-bit registers, stores dropped quantization remainders in per-lane residual-carry buckets, feeds signed quanta back, and flushes remainders (with scale boost) to reach zero accumulator drift relative to the exact product of the quantized inputs. This goes the opposite direction from Tesla: Tesla splits a high-precision value into low-bit pieces and recombines; project runs low-bit math and keeps the lost remainders so the low-bit result matches the exact quantized result. Bundle 10's compact-mantissa transport with a separate scale exponent (Section 8C) is also different: it carries magnitude in an exponent rather than splitting bits across planes. Partial topical overlap only.
  - Related Tesla precision filings published Oct 1, 2026, same inventor group, priority Mar 28, 2025: US 2026/0299881 A1 "Mixed precision transformer with integer multiply accumulate" (per-token dynamic quantization; https://patents.google.com/patent/US20260299881A1/en), US 2026/0299946 A1 "Quantized Flash Attention" (https://patentlyze.com/patent/tesla-quantized-flash-attention-ai-chips/), and US 2026/0296410 A1 "Systems and Methods for Attention Computation in Quantized Transformer Models" (integer compare, bit shifts, base-2 exponent instead of floating-point softmax; https://patentlyze.com/patent/tesla-faster-ai-attention-self-driving-cars/). These are quantization and attention-speed methods. They are in the same low-precision AI neighborhood as Bundle 10, but none of the summaries reviewed shows per-lane residual-carry buckets that return dropped remainders. Treat as background prior art on quantization, not as a match. Their full claim text was not reviewed line by line.

### 3.4 US 2026/0089878 A1 - "Liquid cooled processing system with replaceable modules" (modular compute packaging)
- Applicant: Tesla, Inc. Application 18/897,640. Inventors include Mohamed Haitham Helmy Nasr and Cindy Au.
- Filed Sep 26, 2024. Published Mar 26, 2026. (Also filed in KR, EP, CN, JP.)
- Link: https://patents.google.com/patent/US20260089878A1/en
- Coverage: https://www.notateslaapp.com/news/3879/teslas-modular-computer-patent-explained-its-for-service-not-upgrades (Apr 1, 2026), which describes it as a serviceability design, not an upgrade path.
- Independent claim 1 (summary): a first electronics module with a first PCB and component, a second electronics module with a second PCB and component, and a cold plate between them that circulates coolant to cool both PCBs; at least a portion of the cold plate is included in the first module; and the first module is removably secured to the second module. Dependents add thermal interface materials, an interposer on the second PCB thermally coupled to the cold plate, and thermal gap pads.
- Overlap verdict: DISTINCT to LOW partial. the filed compute work uses cold plates, interposers, and ceramic edge frames (for example Bundle 10 claims 66-69, the Gem-Silicon substrate stack with side/top cold-plate and ceramic edge spreader, and the adaptive-stiffness flexible-to-rigid package). None of the filed project text reviewed claims two removable electronics modules clamped around a shared cold plate, or a cold plate partly belonging to one removable module. the interposers are routing, thermal, or stiffness structures inside a package, not the removable thermal bridge between two serviceable boards. Identification note: the Google summary did not give a number for "modular compute packaging"; this is the best match found. A separate Tesla cabinet filing, US 2025/0120034 A1 "Connector assembly with pullback" (priority Oct 5, 2023), covers blind connectors between computing cabinets and is packaging only in a loose sense.

### 3.5 US 2026/0127891 A1 - "Vision-based machine learning model for autonomous driving with adjustable virtual camera" (3D camera-projection pipeline)
- Applicant: Tesla, Inc. Application 19/355,465.
- Filed Oct 10, 2025. Published May 7, 2026. Continuation of 17/820,859 (filed Aug 18, 2022); priority to provisionals filed Aug 19, 2021, Dec 9, 2021, and May 20, 2022. The parent granted as US 12,462,575 B2.
- Link: https://patents.google.com/patent/US20260127891A1/en
- Independent claim (claim 21 in the publication, read from the USPTO PDF): obtaining images from image sensors positioned about a vehicle; determining features from the images output by a forward pass through a first portion of a machine learning model, which has a first branch for vulnerable road user objects and a second branch for non-vulnerable road user objects; projecting the features into a vector space associated with a virtual camera; aggregating, based on video modules, the projected features with other projected features; and determining heads of the machine learning model, a plurality of objects positioned according to the virtual camera.
- Overlap verdict: DISTINCT. No filed project compute specification reviewed claims camera feature projection, virtual cameras, or perception pipelines. "Projection" hits in the filings are display, holographic, or drawing projections, not camera perception.
- Identification note: the Google summary did not give a number for the 3D camera-projection pipeline. This is the best match found. Other 2026 Tesla perception publications exist (for example US 2026/0330841 A1, camera prediction of road surface data, published Oct 22, 2026 per Patentlyze; and granted US 12,618,976 B2, 2D-to-3D annotation cross-labeling, granted May 5, 2026). They are perception or labeling methods and were not found to touch the compute claims.

## 4. project filings checked

| Filing | Application | Filed | Relevance |
|---|---|---|---|
| PPA-14 compatibility-bridging GPU software platform, sealed-zone instruction translator, tiered hybrid unlock, whole-difference rounding | 64/205,094 | Nov 23, 2026 | Precision/rounding; claim 11 splitting a value too big for a format |
| Bundle 10 HoldGate tensor engine, 3D cube, overflow and sandwiched lanes, multi-plane CUDA fallback | 64/235,581 | Dec 27, 2026 | Low-bit residual-carry arithmetic, zero-drift flush, fallback planes, substrates |
| Bundle 1 four selectable KV-cache pool modes with tamper protection | 64/225,561 | Dec 21, 2026 ET (Dec 20 PT) | Fabric arbitration only (unrelated) |
| JX-PPA-065 catch-up modular firmware and safety architecture | 64/218,617 | Dec 12, 2026 | Hardware watchdog to passive safe state |
| PPA-15 malicious-agent containment | 64/205,101 | Nov 23, 2026 | Heartbeat/dead-man stop (unrelated to vehicle failover) |
| Bundles 05-09, 11, #451, #453 | 64/229,159; 64/229,174; 64/234,306; 64/235,175; 64/235,176; 64/235,584; 64/227,083; 64/228,045 | Dec 22-27, 2026 | Defense/logistics, nuclear, refinery, oil, ceramics, rocket; no compute overlap found with these Tesla filings |
| Other compute filings (PPA-17, PPA-18, PN-9A, PN-9B, FS-A to FS-G, bundles 001-005) | various, Nov 23 - Dec 18, 2026 | | Keyword scan found no dual-computer vehicle arbitration, safe-stop maneuver, or camera projection claims |

Keyword scans covered arbitration, failover, redundancy, watchdog, health/heartbeat, safe stop, lockstep, zero-drift, rounding, bit-width, precision, quantization, emulation, cold plate, interposer, removable modules, and camera/projection across the filed specification texts on disk.

## 5. Licensing angles (only from filed material)

- Precision and determinism: the filed HoldGate residual-carry and flush (Bundle 10 claims 1-8) and whole-difference rounding (PPA-14 claims 7-8) aim at keeping low-bit or translated results identical to an exact or vendor reference. Tesla's filed approach instead emulates higher precision by splitting values across low-bit passes, which costs extra passes. A complement story, not a conflict: the filed remainder-keeping could be offered as a way to keep low-bit inference faithful without re-running split planes. Any performance comparison is first-order modeled only; nothing here is silicon-measured, and no claim should be made that the approach beats Tesla's on hardware.
- Fault tolerance: Bundle 10 claims 63-65 and 72 describe severed fallback planes and hardware cut-over on fault, stall, or compromise. That could complement a redundant compute design by protecting the compute substrate itself, but it is not a vehicle safety controller and should not be pitched as one. Keep Syldrun (Bundle 10 Part VII) out of any commercial outreach, per the standing instruction.
- Packaging: Bundle 10 claims 66-69 (Gem-Silicon heat-spreading substrate, adaptive-stiffness package) address heat spreading and mechanical compliance, a different problem from Tesla's serviceable cold-plate sandwich. Possible complement only, and only as filed.
- Outreach caution: do not tell Tesla, or anyone publicly, that the filings overlap or improve on Tesla's patents. Any technical disclosure belongs behind an NDA.

## 6. Bottom line

- US 2026/0413758 A1: distinct.
- US 2026/0413743 A1: distinct on the maneuver; low partial overlap on generic compute failover with Bundle 10 fallback planes.
- US 2026/0017503 A1: partial topical overlap with PPA-14 claim 11 and Bundle 10 low-bit arithmetic; mechanisms differ; prior art against project because of its Jul 9, 2024 priority. Worth a counsel look at claim 11 before conversion.
- US 2026/0089878 A1: distinct to low partial; different packaging problem.
- US 2026/0127891 A1: distinct.
- No real risk found to the core filed compute claims. This is a first-pass comparison of published texts, not a freedom-to-operate or patentability opinion.

Sources saved locally: 12-business-and-licensing/competitive/tesla-src (Google Patents text captures and USPTO PDFs for the bit-augmented and virtual-camera publications).
