# Prior-art search (free, online) — 17 Nov 2026 (PRIVATE)

**America/Los_Angeles (PT).** Triggered after project’s request that a prior-art search follow the drawings. FIG. 1–36 exist (1–30 plus the v4 addendum). **Not a professional search, not an FTO opinion, not a filing.** Claims in `CLAIMS-DRAFT-v4.md` were **not amended**. Suggested amendments below are **for counsel only**, and need project’s OK before any claim is changed.

**Method.** Generic keyword queries only were used on public web indices (Google Patents, USPTO PPUBS basic page, Espacenet where reachable, Google Scholar / article indices). **No confidential claim text, specification, or drawing package was pasted into any public tool.** No paid databases, no USPTO download fees, no patent PDFs were downloaded as a work product (a USPTO image-PDF URL was probed only for HTTP status and was not saved). Links below returned **HTTP 200** from this box on 17 Nov 2026 PT unless a caveat is stated. 404s were dropped or replaced with a working kind-code URL.

**Limits (please read).** A free keyword search is **not** a substitute for a professional novelty / patentability search or an FTO opinion. Those are already costed in `COST-OPTIONS-OPEN-ITEMS.md` (search-only about **$500–$1,400**; search plus opinion about **$1,500–$5,000** in the in-between tier). This pass will have missed unpublished applications, non-English documents, different wording for the same idea, and much older art that a classified USPTO/EPO search would find. Risk ratings are **search-limited judgments**, not examiner results.

Several stacked-memory and optical-latch references were **already on file** in the idea log; they were re-checked and are included. New hits from today’s queries are marked **(new this pass)**.

---

## Independent claim families

### 1. HoldGate (claims 1–3) — hold a value until it changes

**Risk: medium.** Optical latches and flip-flops are a real, documented field. The closer question is whether anyone already teaches *holding a memory value and not updating it unless the incoming bit differs*, in a memory-interconnect setting. Nothing in this free search was an exact match for that *use* in a stacked optical memory tower; several references are close enough that counsel should read them before a non-provisional.

| Ref | Title / date | Link (200) | Overlaps | Differs |
|---|---|---|---|---|
| US8363990B1 | Optical set-reset latch; Sandia; granted 29 Jan 2013 | https://patents.google.com/patent/US8363990B1/en | All-optical / electro-absorption SR latch that stores a bit and holds it until a set or reset pulse | A photonic SR cell with continuous laser bias; not a “compare incoming bit to a held value and update only on a difference” controller for a memory link, and not a 3D memory tower |
| US7787719B1 | Optical data latch; Sandia (DOE) | https://patents.google.com/patent/US7787719B1/en | Optical latch / stored optical bit | Same class as above: a latch device, not hold-until-change *gating of a memory interconnect* |
| US20040190562A1 | All-optical flip-flop; published 2004 (new this pass) | https://patents.google.com/patent/US20040190562A1/en | Optical bistable set/reset that holds a mode until the opposite pulse | MMI laser flip-flop, not a memory-stack HoldGate |
| US9041079B1 | Optical latch and synaptic switch; IBM (new this pass; use this URL, not a 404 B2 form) | https://patents.google.com/patent/US9041079/en | Photoswitchable latch between two optical wavelengths | Device physics of a latch/synapse, not hold-until-change signalling on a tower link |
| US4964687A | Optical latch and method of latching data; 1990 (new this pass) | https://patents.google.com/patent/US4964687A/en | Times when new optical data may be presented to a latch so it does not combine with feedback | Isolation timing in a latch, not “emit an outgoing bit only when it differs from the held value” |

**Counsel suggestion (not applied):** keep the independents tied to *compare and hold-until-change* on a memory or signalling path, not to “an optical latch” as a device class. Fallback: the method form (claim 2) and placement dependents (claim 16).

### 2. Latch-driven laser gating (claims 4–6)

**Risk: medium** (same cluster as §1, slightly more specific).

| Ref | Title / date | Link | Overlaps | Differs |
|---|---|---|---|---|
| US20240170055A1 | Electro-optical high bandwidth ultrafast differential RAM (new this pass) | https://patents.google.com/patent/US20240170055A1/en | Optical SRAM-class cell; a read/write path can stay off during hold; an internal bias laser may run continuously | The hold-state “off” is for the *access* path of an optical SRAM cell, not gating a *link laser* so it fires only when an outgoing bit differs from a held interconnect value |
| US8363990B1 | Optical set-reset latch (above) | https://patents.google.com/patent/US8363990B1/en | Continuous laser used to *store* the bit in the latch | Opposite structure: the laser stays on to hold the optical state, rather than being gated off when the value is unchanged |

**Counsel suggestion (not applied):** the distinguishing sentence is “emit or pass light representing an outgoing bit only when the outgoing bit differs from the held data value.” Do not broaden to “an optical memory with a laser.” Claim 118 (pulse with top storage) is a useful fallback if a continuous-laser latch is cited.

### 3. Latch-activity predictive control (claims 7–9)

**Risk: medium-high for a broad “use memory activity to predict power or cooling” claim; medium if kept tightly tied to changes of a hold-until-change storage element in this optical system.**

| Ref | Title / date | Link | Overlaps | Differs |
|---|---|---|---|---|
| US20030041289A1 | Fine-grained thermal control in memory subsystems (new this pass) | https://patents.google.com/patent/US20030041289A1/en | Samples memory-bus activity and uses that activity to increase cooling or adjust power before temperature rises | Electrical memory-subsystem activity counters, not an activity signal *from changes of a hold-until-change optical/electrical latch* |
| US7191088B1 | Method and system for memory temperature detection and thermal load management (new this pass) | https://patents.google.com/patent/US7191088B1/en | Memory access / thermal-load management | Temperature and access-based, not latch-change predictive control |
| US12019497B2 | Pattern-based activation of memory power consumption mode (new this pass) | https://patents.google.com/patent/US12019497B2/en | Pattern- or activity-based memory power modes | Power-state control in conventional memory, not the optical latch-activity loop |

**Counsel suggestion (not applied):** do not let claims 7–9 read on generic DRAM thermal or power management. Keep the generating-an-activity-signal-from-changes-of-the-hold-until-change-element limitation in every independent in this family.

### 4. TwinPath (claims 10–12) — value-dependent unequal-delay paths

**Risk: medium.** Unequal-delay or folded optical paths are old. This free search did **not** find a reference that assigns the *more frequently occurring bit value* to the *shorter* path and deskews at a storage element. That does not mean one does not exist.

| Ref | Title / date | Link | Overlaps | Differs |
|---|---|---|---|---|
| US20080054968A1 | Signal transferring system with unequal lengths of connecting paths (new this pass) | https://patents.google.com/patent/US20080054968A1/en | Unequal path lengths; compensation so signals arrive together | Deskew of electrical/optical connecting paths, not value-dependent *assignment* of a frequent 0 or 1 to the short path |
| US3571738A | Folded optical delay line; Bell Labs (new this pass) | https://patents.google.com/patent/US3571738A/en | Folded / bounced delay to make a compact optical delay | A delay-line component, not TwinPath encoding |
| US10447418B2 | Controlling delay in a device for transporting packets over an optical transport network | https://patents.google.com/patent/US10447418B2/en | Optical transport delay control | Packet OTN, not bit-value path selection in a memory tower |

**Counsel suggestion (not applied):** keep the “more frequently occurring value … determined over a window of bits or by a predetermined assignment” and the storage-element alignment limitations in the independents. Bounce/fold (claim 30) and faster short-path (claim 26) should stay dependents, not be treated as the whole invention.

### 5. Memory tower (claim 13) and computing package (claim 14)

**Risk: high as a field; medium if the tower/package independents stay tied to hold-until-change and/or TwinPath (as claim 13 and 14 already are).** The stacked-optical-memory / optical-TSV neighbourhood is crowded. These are the closest “the stack already has light in it” references, including several already on file.

| Ref | Title / date | Link | Overlaps | Differs |
|---|---|---|---|---|
| US20240268131A1 | Optical signaling for stacked memory device architectures; Micron; published 8 Aug 2024 (already on file) | https://patents.google.com/patent/US20240268131A1/en | Optical signalling in a stacked memory architecture | Does not, on the records already reviewed, teach the hold-until-change gating plus TwinPath value-dependent paths as claimed; counsel should read the full specification |
| US9449653B2 | Memory chip package having optically and electrically connected chips; Samsung; granted 20 Sep 2016 (already on file) | https://patents.google.com/patent/US9449653B2/en | Optically and electrically connected memory chips in a package | Optical/electrical package connections, not the TwinPath / HoldGate methods |
| US9094135B2 | Die stack with optical TSVs; granted 28 Jul 2015 (already on file) | https://patents.google.com/patent/US9094135B2/en | Optical through-silicon vias in a die stack | Optical TSVs as interconnect, not the claimed hold/TwinPath tower |
| US11398453B2 | HBM silicon photonic TSV architecture…; Samsung; granted 26 Jul 2022 (already on file) | https://patents.google.com/patent/US11398453B2/en | HBM + silicon photonics / TSV | Lookup/AI accelerator architecture, not the methods |
| US8064739B2 | Three-dimensional die stacks with inter-device and intra-device optical interconnect; HP; granted 22 Nov 2011 (already on file) | https://patents.google.com/patent/US8064739B2/en | Intra- and inter-device optical interconnect in a 3D stack | Optical 3D interconnect generally |
| US11367711B2 | Optically interfaced stacked memories; Lightmatter; granted 21 Jun 2022 (already on file) | https://patents.google.com/patent/US11367711B2/en | Optical interface to a stacked memory | Idea-log note already recorded: outward optics; stack internals typically stay electrical |
| US12313890B2 | Through-substrate optical vias; Intel; granted 27 May 2025 (already on file) | https://patents.google.com/patent/US12313890B2/en | Optical vias through a substrate | Via structure, not HoldGate/TwinPath |
| US20260121767A1 | Free space configurable optic links for chip stacking (already on file) | https://patents.google.com/patent/US20260121767A1/en | VCSEL plus beam-steering metasurface or MEMS between chips | Free-space configurable links between chips, not the per-layer path selector and hold-until-change storage |
| US12665673B2 | Parallel microLED-based free space optical interconnects; AvicenaTech; granted 23 Jun 2026 (already on file) | https://patents.google.com/patent/US12665673B2/en | Dense free-space microLED interconnect | Free-space microLED links, not the claimed tower methods |
| US20260099454A1 | Optical memory module, cache manager for an optical memory module; Celestial AI (already on file) | https://patents.google.com/patent/US20260099454A1/en | Package-level photonic/electrical memory module | Cache manager and HBM/DDR-style interfaces, not latching optical cells / TwinPath on the stack |
| US7941056B2 | Optical interconnect in high-speed memory systems; Micron (already on file) | https://patents.google.com/patent/US7941056B2/en | Optical interconnect in a memory system | Board- or module-level fibre/waveguide, not intra-stack TwinPath |
| US12210188B2 | Semiconductor package and manufacturing method thereof; TSMC; granted 28 Jan 2025 (already on file) | https://patents.google.com/patent/US12210188B2/en | Semiconductor package structures that may include optics in a broader package context | Package manufacturing, not the core methods |
| US9691444B2 | Buffer die in stacks of memory dies (already on file) | https://patents.google.com/patent/US9691444B2/en | A die in a memory stack that buffers signals | Electrical buffer/repeater, not optical latches |

**Counsel suggestion (not applied):** claims 13 and 14 already recite hold-until-change (and claim 13 recites a path selector). Do not file a tower-only independent that drops those limitations. A professional search in optical TSV / HBM photonics is the highest-value paid search line.

---

## Key dependents and later additions

### Bounce / fold delay (claim 30) and faster short-path laser (claim 26)

**Risk: medium-low as a combination with TwinPath; medium if claimed as a delay line alone.** Folded optical delay is old (US3571738A, above). This search did not find “fire a faster laser on the short path of a value-dependent two-path memory link.” Keep 26 and 30 as dependents of TwinPath or gating, not as standalone independents.

### One-third then edges (claim 107)

**Risk: low-to-medium in this search only.** No close hit was found for a vertical optical channel that is a central shaft in the lower third of a memory tower and then switches to edge paths. Absence of evidence is not evidence of absence. Keep the one-third limitation (already added for that reason).

### Hollow-core uses, coolant, light shaft (claims 56, 111–112, 125–126, 148–149)

**Risk: medium-high** for “a hollow that carries light, or coolant, or both.” Several references already combine fluid and optics, or teach hollow vertical waveguides.

| Ref | Title / date | Link | Overlaps | Differs |
|---|---|---|---|---|
| US8989532B2 | Integrated circuit package connected to an optical data transmission medium using a coolant (new this pass) | https://patents.google.com/patent/US8989532B2/en | Coolant used with an optical transmission medium in a package | Package-to-medium coupling using coolant, not the hollow-core *tower* uses (power/speed/heat, wires, light shaft, sensor/storage, pump / flow gauge / pocket traps) as a set |
| US9398730B2 | Fluid-cooled electronic circuit device with cooling fluid conduits having optical transmission medium (new this pass) | https://patents.google.com/patent/US9398730B2/en | Coolant conduits that also have an optical transmission medium | Fluid conduit as optical path in a cooled circuit, not the claimed memory-tower hollow catalogue |
| US 2026/0299193 A1 | Hollow core vertical waveguides for photonic interconnects and routing fabrics; indexed as published 1 Oct 2026 (new this pass) | Google Patents URL `…/US20260299193A1` **did not stably resolve** from this box (404/503). Confirm on USPTO PPUBS: https://ppubs.uspto.gov/pubwebapp/ (HTTP 200 for the public search app). Title and date taken from a public Justia index result the same day (the Justia page itself returned 403 to this box). | Hollow-core *vertical* waveguides for 3D photonic routing | Photonic routing fabric / hollow vertical waveguide, not (on the indexed title) the coolant, wires, pump, or pocket-trap uses. **Counsel should pull the document** — this is the most important *new* hollow-via reference in the 2026 file |

**Counsel suggestion (not applied):** claim the hollow as *the uses and combinations* (125–126, 148–149), not “a hollow optical via” alone. Read US 2026/0299193 A1 in full before a utility.

### Nature and letter shapes (claims 106, 113–121, 127–129, 138–140)

**Risk: low-to-medium.** Letter-shaped fibre arrays exist in a different setting. Nature-inspired microchannels are a known cooling theme generally (not fully searched here).

| Ref | Title / date | Link | Overlaps | Differs |
|---|---|---|---|---|
| US3544192A | Shaped energy transmission arrays; 1970 (new this pass) | https://patents.google.com/patent/US3544192A/en | Fibre-optic filaments shaped so one edge forms letters or symbols | A display / sign-style fibre array, not letter-shaped *paths, pillars, or planforms* in a memory tower or TwinPath |

**Counsel suggestion (not applied):** keep letter and nature shapes as species of the tower / path claims, not as a bare “letter-shaped waveguide” independent.

### Gravity / flood-gate media steering (claims 150–151)

**Risk: medium.** Fluid and ferrofluid optical switches are old. A gravity- or powder-driven “flood gate” in a memory tower was not found as such; the class is still close.

| Ref | Title / date | Link | Overlaps | Differs |
|---|---|---|---|---|
| US4121884A | Optical fiber switch; 1978 (new this pass) | https://patents.google.com/patent/US4121884A/en | Liquid vs vapor in a cell to pass or block a fibre path | Fluid switch, not gravity/powder flood-gate in the path selector, and not combined with TwinPath |
| US6072924A | Optical switch and method for assembling the same; granted 6 Jun 2000 (new this pass) | https://patents.google.com/patent/US6072924A/en | Index-matching liquid moved at a waveguide crossing | Liquid-displacement switch |
| US4384761A | Ferrofluid optical switches; IBM (new this pass) | https://patents.google.com/patent/US4384761A/en | Ferrofluid used to switch light | Magnetic fluid, not the gravity/flood-gate with gas/liquid/solid/powder as claimed |

**Counsel suggestion (not applied):** keep 150–151 as dependents of the TwinPath path selector, and keep the already-written use as slow reconfiguration (physics-limited). A bare “fluid optical switch” independent would be weak.

### Phoropter-like cycling element (claims 144–145)

**Risk: medium** for the mechanical cycler alone; lower as a combination with the timing.

| Ref | Title / date | Link | Overlaps | Differs |
|---|---|---|---|---|
| US20060072873A1 | Rotary optical switch (new this pass; first HEAD was 200, a later retry was 503) | https://patents.google.com/patent/US20060072873A1/en | Rotary arrangement of optical elements in a path | A rotary optical switch, not a lens-strength / aperture cycler used to select timing or path in the HoldGate / TwinPath system |
| US4516842A | Aperture wheel (new this pass) | https://patents.google.com/patent/US4516842A/en | Rotating apertures in an optical instrument | Instrument aperture wheel, not the memory-link cycler |
| US7159984B2 | Subjective optometric apparatus (phoropter class; new this pass) | https://patents.google.com/patent/US7159984B2/en | Motor-driven lens discs to select lens combinations | Clinical eye-examination device, not an optical-memory path or timing selector |

**Counsel suggestion (not applied):** keep 144–145 tied to selecting a timing or a path in the claimed apparatus, and to the combination with the earlier timing (145). Do not claim a phoropter.

### Materials genus (claims 141–142)

**Risk: high as a broad “any material composition” claim; lower as a dependent that the composition is selected so the bit is registered in *this* apparatus.** Silicon, SiN, LiNbO3, InP/GaAs, glasses, ceramics, polymers, and phase-change materials are all well-known photonic or packaging materials. This search did not try to exhaust that field and should not be read as clearing it.

**Counsel suggestion (not applied):** keep 141–142 as dependents of claim 104 / the TwinPath apparatus. A professional search is needed if a materials-heavy independent claim is wanted later.

---

## Must-fix? and overall reading

- **No must-fix amendment was made.** project asked for a search after the drawings, not for a silent rewrite of the claims. Nothing in this free search proves a family is dead, and nothing in it proves a family is clear.
- **Highest-priority professional reads before a utility:** the stacked-memory optical set (especially US20240268131A1, US20260121767A1, US11367711B2, US8064739B2, US9449653B2, US12313890B2) and **US 2026/0299193 A1** (hollow-core vertical waveguides — pull the official document). Then the optical-latch set (US8363990B1, US7787719B1, US20240170055A1, US4964687A) against claims 1–6.
- **Best-looking differentiators in this limited search** (still not a clearance): hold-until-change *gating of the link*, TwinPath’s frequent-value-to-short-path assignment, one-third-then-edges, and the *combinations* of the catalogue. Those should stay visible in the independents and in the preferred fallbacks.
- **Paid search** remains the item that actually closes this, at the COST-OPTIONS search-only or search+opinion bands. This memo is a map for that search, not a replacement.

Nothing filed, sent, paid, or contacted. Nuclear / reactor subject matter was not searched as part of this chip draft (it stays out).


---

## Addendum — new features (17 Nov 2026, after the v5 claims and FIG. 37–39)

Free keyword search only. **No claim text was pasted into any public tool.** This is not an FTO and is not a professional search. Links below returned HTTP 200 from this box on 17 Nov 2026 PT unless noted. Nuclear / reactor subject matter was not searched (it stays out of this draft).

### Keyboard / typographic symbols as path, pillar, or planform shapes (claims 153–155)

Already cited for letter-shaped optical elements: [US3544192A](https://patents.google.com/patent/US3544192A/en) (200). Additional signage / illumination hits, not memory-tower interconnects: [US20030049007A1](https://patents.google.com/patent/US20030049007A1/en) (waveguide microstructures scattering light into letter, numeral, or icon patterns); [US6550952](https://patents.google.com/patent/US6550952/en) (waveguide with illuminated indicia); [US6024476](https://patents.google.com/patent/US6024476/en) (fiber lighting of channel letters or other sign shapes).

**Risk: medium-high** for a bare “character- or symbol-shaped waveguide or sign” idea, because letter and symbol *illumination* is crowded and US3544192A already covers letter-like optical shapes. **Lower** when the shape is a species of a memory-tower path, pillar, or planform in this HoldGate / TwinPath package. No must-fix amendment was made.

### Hybrid heat-plus-electrical coolant pump (claims 159–161)

Electronics cooling already includes heat-driven and electrically assisted pumps. Working links: [US6917522](https://patents.google.com/patent/US6917522/en) (Intel: thermosiphon plus thermoelectric elements); [US9983641B2](https://patents.google.com/patent/US9983641B2/en) (thermoelectric module used with a pump in a two-phase liquid-cooling loop); [US11209215B2](https://patents.google.com/patent/US11209215B2/en) (micropumps in thermosiphons); [US20070289313A1](https://patents.google.com/patent/US20070289313A1/en) (thermosiphon with a thermoelectric spreader). A more recent bubble-pump vapor chamber: [US12648120B2](https://patents.google.com/patent/US12648120B2/en) (also published as [US20240334662A1](https://patents.google.com/patent/US20240334662A1/en); both 200).

**Risk: medium-high** for a bare “heat plus electric pump” or “bubble / thermosiphon assist” claim, which is a known cooling class. **Lower** when the electrical part is power saved by *the* latch-gating or hold-until-change, in this tower/package, with the main pump at the package or CDU because the 2.75–3.6 mm core cannot hold a rack-module pump. Named thermoelectric / thermoacoustic / thermosiphon / bubble species are implementation options of the “heat plus regular power” direction (counsel confirms). No must-fix amendment was made.

### Flood-gate uses for cooling valves, shielding, and climates (claims 162–164)

Already cited for fluid / flood-gate optical switching: US4121884A, US6072924A, US4384761A (see the main memo). Additional hits: [US4935621A](https://patents.google.com/patent/US4935621A/en) (200; an earlier `/patent/US4935621/en` form returned 503 and is not used) — an optical switch that can be liquid-filled, including a low-freezing liquid for cold places; [US6389189](https://patents.google.com/patent/US6389189/en) (fluid-encapsulated MEMS optical switch); [US3708219A](https://patents.google.com/patent/US3708219A/en) (flowing-fluid light valve). Public summaries also describe gravity-operated dielectric-coolant flap valves in electric machines (confirm the official number on USPTO before a utility; no unstable URL is cited here). A published fluidic optical shutter reports a response on the order of ~100 ms, which is consistent with the already-stated physics limit (milliseconds, not a per-bit 125 ps unit interval).

**Risk: medium** as an extension of the already-flagged flood-gate family, especially for a generic fluid optical switch or a generic gravity coolant flap. **Lower** as a slow setup / reconfiguration / cooling-valve / shield / climate-adaptation use in *this* package, expressly not a per-bit TwinPath selector, and with nuclear uses kept out. No must-fix amendment was made.

**Highest-priority professional reads** before a utility are unchanged from the main memo (stacked-memory optical set, US 2026/0299193 A1, optical-latch set), plus, for these new dependents only, a lawyer-directed read of the hybrid-pump cooling set above and the letter/signage set. This addendum is still not a clearance.
