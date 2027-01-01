# PRIVATE DRAFT CLAIMS - DO NOT UPLOAD WITH PROVISIONAL (MYSTERIUM-UNF-COMPUTE-TAMP-001)

Status: Private claims for counsel and later nonprovisional conversion. Not part of the provisional specification or drawings. Combined packet docket: MYSTERIUM-UNF-COMPUTE-TAMP-001.

Build tiers used in this packet: Tier C (commercial), Tier M (middle / military), and Tier P (private / top-end best), each with multiple options.


---

## Module 4MOD - MYSTERIUM-4MOD-001

MYSTERIUM-4MOD-001 - PRIVATE CLAIMS DRAFT (NOT FILED; for counsel and the weekly claims batch; do NOT upload with the provisional)
Prepared Thu Dec 17, 2026 (PT). . Every element below is described in the specification and drawings of MYSTERIUM-4MOD-001 (reference numerals in brackets for the support check).

A. FOUR SELECTABLE MODES

1. Computing equipment comprising:
 a body selected from a container-as-rack enclosure [200], a 20 ft container [228], a 42U cabinet [224], a rack wrap [226], a 4U chassis [222] and a 2U slice [220], the body carrying a plurality of unit positions [204], a shared optical and power bus [206] branching to every unit position, and a cooling channel [208];
 a plurality of units each built on a universal unit body [230] having a keying feature [232], so that any unit type fits any unit position, the unit types comprising storage units [236, 244, 246, 248] and compute units [234, 238, 240, 242];
 a mode controller [266] holding a mode map record [268] that selects one of: a storage-only mode in which every unit position holds a storage unit; a compute-only mode in which every unit position holds a compute unit; a mixed mode in which storage units and compute units share the body in a selected ratio; and a shared key-value cache pool mode in which storage units hold key-value cache blocks [296] shared by two or more hosts [280];
 wherein every unit is a potted unit [330] having a sensitive core [332] encapsulated in a potting compound [334] and a tamper detector [338] that erases a stored key [340] when the potting or a tamper trace [336] is broken.
2. The equipment of claim 1, wherein the body, a backplane [254] and the bus are the same in all four modes and the mode is changed by reseating units without redesigning the body.
3. The equipment of claim 1, wherein neighboring units are joined by replaceable edge couplers [250] and units across a gap by bridges [252], so that any process reaches any part of any unit.
4. The equipment of claim 1, wherein each unit reports a unit identity record [270] of its type, capacity and key identity on seating, and the mode controller checks the records against the mode map record and holds a unit of the wrong type idle.
5. The equipment of claim 1, wherein in the storage-only mode a storage controller [260] places data across the storage units and a reader and emitter set [262] writes and reads optical store units [244].
6. The equipment of claim 1, wherein in the compute-only mode a power and cooling budget controller [264] reads a power feed [258] and a cooling manifold [256] and admits compute units to full power only within the available power and cooling.
7. The equipment of claim 1, wherein in the mixed mode the mode controller sets the routing of the bus so that each compute unit reaches the storage units it uses over the shortest coupler paths, and the compute share is admitted by the power and cooling budget controller.
8. The equipment of claim 1, wherein the body is the container-as-rack enclosure whose walls carry wall rack boards [202] and whose floor carries floor rack boards [216], an enclosure wall loop [212] in the wall is watched by an enclosure manager controller [214], and service is through an access door [210].
9. The equipment of claim 1, wherein the storage units comprise drive bay carriers [248] holding commercial solid-state drives, memory-only units [236], optical store units [244] with hold-until-change storage elements, and stacked memory tower modules [246], in any combination.

B. SHARED KEY-VALUE CACHE POOL

10. A shared key-value cache pool comprising:
 pool memory in a plurality of unit positions holding key-value cache blocks [296], each block holding key and value tensors of a token range of a layer and head group of a machine-learning model;
 two or more hosts [280] each reaching the pool memory through a host port [282] and a pool fabric [284];
 a pool controller [288] keeping a key-value block directory [290] having a directory entry [308] per block with a block identifier field [310], an owner field [312], a lock state field [314], a version field [316], a sharer set field [318], a tier location field [320], a lease timer field [322] and an access counter field [324];
 a lock and semaphore table [292] of hardware locks having free, shared, exclusive and invalidating states;
 a coherence engine [294] that, when a write commits, raises the version field and sends an invalidation to every other host in the sharer set, the write being visible to other hosts only after every sharer acknowledges; and
 a tiering engine [306] moving blocks among a hot tier [298] of stacked memory, a hold-until-change tier [300], an optical tier [302] and a solid-state tier [304];
 wherein every unit of the pool, the pool controller and the fabric arbiter is a potted unit having a tamper detector that erases its stored key.
11. The pool of claim 10, wherein the host port is one of an optical link, an edge coupler and a cache-coherent memory expansion link over a serial expansion bus.
12. The pool of claim 10, wherein hosts register at the pool controller, the sharer set field holds one bit per registered host, and the blocks of a common prompt prefix are stored once and read-shared by many hosts.
13. The pool of claim 10, wherein a sequence moves from a prefill host to a decode host by handing over ownership in the owner field without copying blocks.
14. The pool of claim 10, wherein the lock and semaphore table further holds counting semaphores limiting the number of hosts appending to one sequence and the number of free blocks a host may allocate.
15. The pool of claim 10, wherein each lock carries a lease, an unrenewed lock is taken back, and the version field serves as a fencing value refusing a late write from a host whose lease ran out.
16. The pool of claim 10, wherein locks on several blocks are taken in rising order of the block identifier, and a waiter count limits starvation.
17. The pool of claim 10, wherein the coherence engine sends an update notice carrying the new version in place of an invalidation.
18. The pool of claim 10, wherein blocks are written once and then read, and coherence traffic is confined to the open tail block of each sequence, ownership handover and eviction, a reading host checking the version field against its copy.
19. The pool of claim 10, further comprising a fabric arbiter [286] placing each request in one of a plurality of latency class queues [326], serving higher classes first with weighted round robin, and charging each request against a per-host credit counter [328] that refills at a set rate.
20. The pool of claim 19, wherein the classes comprise decode-step reads, prefill writes, tier moves and background work, and the pool controller lowers the credit refill rate of a host whose lower-class traffic pushes the decode-read class past its latency target.
21. The pool of claim 10, wherein the tiering engine scores block heat from the access counter, the age of the last access and the size of the sharer set, demotes blocks whose score falls, promotes blocks ahead of need when a sequence resumes, never moves a locked block, and updates the tier location only after a move completes.
22. The pool of claim 10, wherein blocks whose values no longer change are moved to the hold-until-change tier whose storage elements rewrite only bits that differ.
23. The pool of claim 10, wherein a block is stored at reduced precision in a colder tier, or dropped and recomputed when recomputing is cheaper than fetching.
24. The pool of claim 10, wherein each block is encrypted with the stored key of the unit holding it, and on an erase in one unit the pool controller marks that unit's blocks lost and hosts recompute them, the keys of other units remaining.
25. A method of sharing a key-value cache among hosts, comprising: receiving a read or write request from a host through a host port; placing the request in a latency class queue and charging a per-host credit; looking up a directory entry; granting a shared or exclusive lock with a lease, or holding the request in its queue; on a read returning data from the tier in the tier location field and adding the host to the sharer set; on a write placing data in the hot tier and raising the version on commit; invalidating every other sharer and collecting acknowledgements before the write is visible; releasing the lock, resetting the owner and updating the access counter; and re-ranking the block for promotion or demotion (steps K1 to K10).

C. TAMPER PROTECTION (REQUIRED)

26. The equipment of claim 1 or the pool of claim 10, wherein the tamper trace is a serpentine trace on at least two layers whose runs are offset by half a pitch, the potting compound carries an opaque filler [358], a heat window [346] in a frame [348] leaves a bare heat face, a connector area [356] stays open so the potted unit is exchanged whole, and a stored-energy source [344] keeps the tamper detector alive without outside power.
27. The equipment of claim 26, wherein a seal-break sensor [350] under a tamper-evident seal [360] at a lid seam of a shell [354] and the enclosure wall loop also cause the erase, the erase is latched in an event log [352], and shock and vibration within a rated range are debounced.
28. The equipment of claim 26, wherein each unit and each controller [214, 260, 264, 266, 288] holds its own stored key in its own key store [342], so that erasing one does not erase the others.

D. FAMILIES

29. The equipment of claim 1, applied to a family selected from: container-as-rack and wrap-rack equipment [401]; all-in-one stacked units [402]; single-function unit arrays [403]; a light-linked sealed module medium [404]; a gel-carried computing medium [405]; optical memory towers with hold-until-change elements [406]; plug-in memory sticks, modules and cards [407]; an edge-length store with a front buffer [408]; a rack, path and compute chain [409]; an equal-length branching superlink [410]; a power and compute campus [411]; a game system with a dock, handheld and companion screens [412]; and tamper-protected equipment [413].
30. The pool of claim 10, wherein the memory layers of all-in-one units [234] hold blocks served to other hosts.
31. The pool of claim 10, wherein plug-in tower modules [246] attach to two or more hosts through the pool fabric.
32. The pool of claim 10, wherein the pool fabric is carried on an equal-length branching superlink and invalidations travel equal-length branches so that every host sees a write after the same delay.
33. The pool of claim 10, wherein an edge-length store serves as the solid-state tier and its front buffer stages promoted blocks.
34. The pool of claim 10, wherein a dock of a game system holds a local pool shared by a main unit, a handheld and companion screens for on-device inference.
35. The pool of claim 10, wherein the pool memory comprises memory modules dispersed in a light-linked medium or carried in a gel, one sealed module acting as the pool controller.

E. ASSEMBLY

36. A method of assembling the equipment of claim 1 as a container-as-rack, comprising steps C1 to C8: laying the wall loop; fixing wall and floor rack boards; routing the bus and backplane; fitting and pressure-testing the cooling channels; connecting the power feed; seating edge couplers; seating potted units by the mode map record and their keying features; and powering the enclosure manager controller, reading every unit identity record and arming every tamper detector.
37. A method of assembling a potted unit, comprising steps A1 to A8 of the specification, the second trace layer offset by half a pitch, and loading the stored key through an owner service step after sealing.

Counsel notes in COUNSEL-NOTES-MYSTERIUM-4MOD-001.txt.


---

## Module TAMP - MYSTERIUM-TAMP-001

PRIVATE - CLAIMS DRAFT FOR COUNSEL AND THE SATURDAY CLAIMS BATCH
Docket MYSTERIUM-TAMP-001. Prepared Thu Dec 17, 2026 (PT). NOT FOR UPLOAD (no claims with provisionals).

1. A protected unit comprising: a sensitive core holding a stored key; a potting compound encapsulating the sensitive core within a frame, the frame having a heat window that keeps a bare heat face of the core for a heat sink and leaving a connector area open; a tamper trace wound around the core on at least two layers with runs of one layer offset from runs of the other, lying in the potting compound or a shell wall; and a tamper detector powered by a stored-energy source that erases the stored key when the trace is cut, shorted or bridged.
2. The unit of claim 1, wherein the tamper detector also erases the stored key on a signal from at least one of a light sensor inside the opaque core, a pressure sensor in a sealed cavity, a seal-break sensor across a seam, a temperature sensor and a voltage and clock monitor.
3. The unit of claim 1, wherein the potting compound carries an opaque filler and an X-ray-attenuating filler of barium or tungsten kept apart from the trace.
4. The unit of claim 1, wherein the trace has a line width and a space whose sum is no greater than a drill diameter to be detected, and the second layer is offset by half a pitch.
5. The unit of claim 1, wherein the tamper detector drives a changing pattern through the trace and compares the returned pattern.
6. The unit of claim 1, wherein shock and vibration within a rated range are debounced and do not trigger the erase.
7. The unit of claim 1, wherein data and firmware of the unit are encrypted with the stored key, and the erase overwrites a battery-backed key store and removes its power.
8. The unit of claim 1, further comprising an event log latched on erase and a service port through which only an owner can re-key the unit after the core is replaced.
9. The unit of claim 1, wherein the unit is one of: a vehicle or work-bay controller; a floating-module controller; a compute module or power-converter controller of a power island or compute campus; an orbital compute block; a fab tool controller; an optical memory or path controller; a rack, enclosure or flood/empty/seal valve controller; a control-layer node; an accelerator key holder; a cable-end energy door or converter; a hybrid processor core; a superlink branch controller; a factory work-unit controller; a cooling block controller; a building retrofit controller; a stacked processor unit; a memory stick controller; or a sealed module of a gel-carried computing medium.
10. A system of a plurality of protected units of claim 1, each holding its own key, so that erasing one does not erase the others.

Counsel note: the tamper text gets this filing's date only; it does not reach back to the earlier families' dates.


---

## Module SYL-GPU - MYSTERIUM-SYL-GPU-001

# PRIVATE DRAFT CLAIMS FOR PATENT COUNSEL ONLY - MYSTERIUM-SYL-GPU-001

DO NOT UPLOAD THIS FILE WITH THE PROVISIONAL APPLICATION.
Saved privately per inventor instruction (Dec 16, 2026): claims are not filed with USPTO provisionals; they are maintained privately for patent counsel and future nonprovisional conversion.
Every element recited below is enabled in MYSTERIUM-SYL-GPU-001-specification.pdf and illustrated in MYSTERIUM-SYL-GPU-001-drawings.pdf.

## Independent Claims

**Claim 1 (System).** A hybrid parallel compute system (100) comprising:
- a dual-path runtime selector (104) receiving parallel kernel graphs from a host application layer (102) and dynamically routing execution among a legacy parallel compute interface path (106), a native parallel compute runtime path (108), and a concurrent dual-path hybrid mode synchronized by a concurrent dual-path synchronizer (210) and a deterministic numerical rounding unit (212);
- a zero-persistence staging boundary (110) comprising an ingress ciphertext buffer (300), a hardware boundary encryption engine (302), a one-way wipe-to-placeholder relay (304), a deterministic memory zeroization engine (306), an isolated matching zone (308), an egress ciphertext buffer (310), and a monotonic erasure proof register (312);
- a tiered capability unlock controller (112) comprising a hardware identity root (402), an entitlement verification engine (404), Entry (406), Mid (408), and Top (410) capability gates, per-unit cryptographic keyed boxes (412), and a fail-closed default lock (414);
- an outward defensive verification interface (114) comprising an independent builder subsystem (500) without self-approval authority, an independent checker subsystem (502) controlling a fail-closed quarantine hold gate (504), a two-way verification handshake unit (506), a continuous observer telemetry unit (508), a policy rule store (510), an owner emergency halt switch (512), and an audit log append buffer (514); and
- a mandatory tamper-zeroizing compute hardware module (116) comprising a rigid outer shield enclosure (600), continuous opaque potting encapsulant (602), a six-sided active tamper-sense mesh (604) surrounding a multi-layer compute substrate (606) and parallel compute silicon die (608), a volatile cryptographic key-store vault (610), a tamper detection and zeroization controller (612) powered by a backup retention energy cell (614) to zeroize stored keys on tamper detection, a thermal conduction baseplate (618), and a sealed owner service port (616).

**Claim 2 (Method).** A method of executing parallel compute workloads comprising: ingesting kernel graphs into a workload ingestion queue (200); classifying compatibility via a kernel compatibility classifier (202); selecting legacy-only, native-only, or concurrent dual-path hybrid execution via a mode selection gate (204); building schedules in an independent builder subsystem (500) and auditing them in an independent checker subsystem (502) before releasing a quarantine hold gate (504); staging encrypted payloads across a zero-persistence staging boundary (110) through a one-way wipe-to-placeholder relay (304) with verified zeroization logged in an erasure proof register (312); executing on a tamper-potted parallel compute silicon die (608) with active key-zeroization monitoring (612); and returning results through a deterministic numerical rounding unit (212).

**Claim 3 (Apparatus - Mandatory Tamper-Zeroizing Compute Module).** A tamper-protected compute module (116) comprising a rigid outer shield enclosure (600), a thermal conduction baseplate (618), a multi-layer compute substrate (606) carrying a parallel compute silicon die (608), a hardware identity root (402), a volatile cryptographic key-store vault (610) holding per-unit cryptographic keyed boxes (412), a backup retention energy cell (614), a tamper detection and zeroization controller (612), a six-sided active tamper-sense mesh (604), continuous opaque potting encapsulant (602) filling internal voids, and a physically shrouded sealed owner service port (616) for authenticated owner re-keying.

## Dependent Claims
**Claim 4.** The system of Claim 1, wherein the deterministic memory zeroization engine (306) performs hardware readback verification before incrementing the erasure proof register (312) and rotating ephemeral session keys via a session key rotation timer (314).
**Claim 5.** The system of Claim 1, wherein the tamper detection and zeroization controller (612) discharges the volatile cryptographic key-store vault (610) in under 10 microseconds upon detecting mesh open/short, resistance drift over 5%, enclosure opening, temperature excursion, or voltage glitching, even without external power.
**Claim 6.** The system of Claim 1, scaling across an Entry-Tier edge or handheld unit (800), a Mid-Tier console or docked accelerator unit (802), and a Top-Tier rack-scale compute node (804) over a three-stage build progression bus (812).
**Claim 7.** The system of Claim 6, wherein the Top-Tier rack-scale compute node (804) couples to a four-mode pooled memory subsystem (806), an optical isolation and light-coupling stage (808), and a thermal and power co-scheduler link (810).
**Claim 8.** The system of Claim 1, wherein the outward defensive verification interface (114) appends signed hashes of verification passes, quarantine events, and owner emergency halt switch (512) assertions to an audit log append buffer (514).
**Claim 9.** The method of Claim 2, further comprising executing a mutual nonce exchange in a two-way verification handshake unit (506) prior to releasing workloads from the quarantine hold gate (504).
**Claim 10.** The apparatus of Claim 3, wherein the continuous potting encapsulant (602) is vacuum-degassed silica-filled thermoset resin of Shore D hardness 75 to 90 and the active tamper-sense mesh (604) has trace width and spacing of 0.10 mm to 0.25 mm.


---

## Module VIS - MYSTERIUM VIS-001

# VIS-001 Private Draft Claims (Not for Provisional Upload)

Extracted verbatim from `src/PPA-385-spec.md` on Dec 17, 2026 (America/Los_Angeles).

Per the Dec 16, 2026 rule, claims are held privately for counsel and later nonprovisional filings and are not uploaded with USPTO provisional applications. Nothing here has been filed, signed, paid, or sent.

---

## 7. CLAIMS
What is claimed is:

1. A system for visual perception by an artificial-intelligence system, comprising: a visual input configured to supply video or live visual data; a change-detection stage configured to compare the visual data with a retained reference and to produce a change measure; a frame-selection stage configured to hold a current scene representation while the change measure is below a criterion and, when the change measure meets the criterion, to select frames or regions of the visual data that changed, the frame-selection stage forwarding to the perception model only the changed frames or regions and carrying unchanged regions forward from the held scene representation; a perception model configured to produce an updated scene representation from the selected frames or regions; a control layer configured to receive the scene representation and to use it in reasoning or action; and a safeguard stage comprising a privacy-by-design safeguard, a no-military-use safeguard, a deepfake safeguard and a limited-surveillance safeguard, the safeguard stage acting on the selected frames or regions before they reach the perception model or before data leaves control of a user, wherein the system is configured to withhold the scene representation from the control layer unless each of the four safeguards is active.

2. The system of claim 1, wherein the perception model is a plug-in module that the control layer calls through an interface when the control layer requires visual perception.

3. The system of claim 1, wherein the perception model is built into the control layer and the safeguard stage operates within a processing path of the control layer.

4. The system of claim 1, wherein the system supports both a plug-in form and a built-in form of the perception model, using the same change-detection stage and frame-selection stage.

5. The system of claim 1, wherein the retained reference is one of a prior frame, a running average, a set of region summaries, and a scene representation previously produced by the perception model.

6. The system of claim 1, wherein the frame-selection stage forwards a refresh frame after a maximum hold time even when the change measure is below the criterion.

7. The system of claim 1, wherein the criterion is set by the control layer according to a task of the control layer.

8. The system of claim 1, wherein the visual data are divided into tiles, the carried-forward unchanged regions are tiles kept in a shared scene log, and the frame-selection stage recalls a logged tile set when a returning background matches it.

9. The system of claim 1, wherein the control layer can request a full-rate view of the visual data for a period.

10. The system of claim 1, wherein the privacy-by-design safeguard redacts or replaces personal identifiers of persons not party to a session before the scene representation is formed or stored, and does not retain raw frames by default.

11. The system of claim 10, wherein the privacy-by-design safeguard causes processing to occur on a device or computer under control of a user where available, and limits data sent to remote computing resources to redacted selected frames or regions.

12. The system of claim 1, wherein the no-military-use safeguard comprises at least one of a license condition limiting use to civilian purposes and a refusal of tasks that identify, track or target people or equipment for use in weapons or armed conflict.

13. The system of claim 1, wherein the deepfake safeguard comprises refusing to generate or alter likenesses of real people, and checking provenance information of incoming visual material before applying a detector for synthetic or manipulated material.

14. The system of claim 13, wherein material of unknown or synthetic provenance is labelled as such in the scene representation.

15. The system of claim 1, wherein the limited-surveillance safeguard restricts operation to sessions authorized by a user supplying the visual input, and prevents identification of bystanders by biometric features and tracking of individuals across separate sessions.

16. The system of claim 1, wherein the system is configured such that a safeguard cannot be disabled by content of the visual data or by ordinary instructions to the control layer.

17. The system of claim 1, wherein the stages run on a device of a user, on a computer under control of the user, on remote computing resources with the safeguard stage running before data leaves control of the user, or a combination thereof.

18. A method of visual perception by an artificial-intelligence system, comprising: receiving visual data; computing a change measure against a retained reference; holding a scene representation while the change measure is below a criterion; when the change measure meets the criterion, selecting changed frames or regions and carrying unchanged regions forward from the held scene representation; applying a privacy-by-design safeguard, a no-military-use safeguard, a deepfake safeguard and a limited-surveillance safeguard to the selected frames or regions before they reach a perception model or before data leaves control of a user; updating the scene representation with the perception model using the selected frames or regions; and providing the scene representation to a control layer only if each safeguard is active.

19. The method of claim 18, wherein the perception model is called by the control layer as a plug-in, and the method further comprises the control layer using the scene representation to compare scenes over time or to answer questions about the visual data.

20. A non-transitory computer-readable medium storing instructions that, when executed by a processor, cause the processor to perform the method of claim 18.

21. The system of claim 1, wherein, in a first build stage using today's equipment, the system is in a plug-in form on an ordinary computer, the change measure is whole-frame differencing against the prior frame with a fixed criterion and a refresh timer, the perception model is a commercially available multimodal model, and the privacy-by-design safeguard blurs faces and plates before storage with session-only retention.

22. The system of claim 1, wherein the stages run on the computing units of the incorporated applications, with the safeguard stage on the user side of any link.

23. The system of claim 8, wherein, in an intermediate build stage, the criterion is set by the control layer per task and redaction occurs before any data leaves the device.

24. The system of claim 11, wherein the perception model runs on the user's own device or local computer with an accelerator and forms the scene representation incrementally.
