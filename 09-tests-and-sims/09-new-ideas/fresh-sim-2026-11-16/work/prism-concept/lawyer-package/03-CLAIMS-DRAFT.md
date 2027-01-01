# 03 — Claim architecture, MAIN application (Commercial + Private)
**DRAFT FOR ATTORNEY REVIEW — NOT LEGAL ADVICE. Nothing filed.** . Numerals refer to DRAWINGS-KEY.md. Terms in *italics* must be defined in the specification (see 01 §1, Definiteness).

Strategy: claim **broad but defensible**. Each independent claim keeps only the core combination: value-dependent unequal paths + more-frequent value on the shorter path + a holding latch that absorbs the skew. Everything else goes in layered dependents, so that if the prior art knocks out a layer, the next one still stands. All numbers are given as ranges. A hardened/ruggedized version (for example, spare channels and wider temperature) is mentioned in one dependent and one spec paragraph only; the details go in the separate application (04).

## Independent claim 1 — Apparatus
1. A memory apparatus (100) comprising:
 a. a plurality of stacked semiconductor dies (104) including at least one memory die;
 b. electrical power and ground conductors (114) extending through the stack;
 c. a light source (106) arranged to emit light into a vertical optical channel (112) of the stack;
 d. an optical *path selector* (204) configured to direct light representing a data bit onto a *first optical path* (208) when the bit has a first value and onto a *second optical path* (210) when the bit has a second value, the first optical path having a shorter optical delay than the second; and
 e. a detector-and-storage element (108, 214) configured to receive light from the first and second optical paths and to hold a stored bit value until a different value is received;
 wherein the selector assigns whichever of the first and second values is the *more frequently occurring value*, over a determination window or by a predetermined assignment, to the first optical path; and wherein the detector-and-storage element aligns bits arriving via the first and second paths to a common clock.

## Dependent claims (layered fallbacks)
2. Claim 1, wherein the second path comprises one or more reflective folds (212) that lengthen it, and/or the first path comprises at least one fold. *(project 6:53 / 7:12 PM)*
3. Claim 1, further comprising a controller (216) that changes which value is assigned to the first path in response to a change in which value is more frequent, and signals the change by a flag. *(the flip, 7:10 PM)*
4. Claim 1, wherein the path selector comprises a passive dielectric (e.g. silicon nitride) prism or an electro-optic (e.g. thin-film lithium niobate) element, and wherein any electro-optic layer is on a die thicker than the memory dies. *(F mechanical)*
5. Claim 1, wherein light for different memory dies is carried at different wavelengths, one or more per die, and is separated by flat-top or higher-than-first-order wavelength filters. *(project 7:41 PM; distinguishes Samsung by combination; B crosstalk)*
6. Claim 1, wherein the data width per stack is between 2,048 and 17,408 bits, optionally between 3,000 and 17,408 bits, carried by parallel optical channels, serialized optical channels, or both. *(project 7:48 PM; FIG. 7)*
7. Claim 1, wherein the optical channel comprises a central shaft from which light is routed to die edges (hybrid shaft-to-edge). *(project §17)*
8. **Gating.** Claim 1, further comprising a gate (504) between the light source and the path selector that blocks light for a bit when it equals the value held by the storage element, so that light is emitted substantially only on value changes. *(project 13 Nov)*
9. Claim 8, wherein the gate opens at least one determination window before a changed bit, and the storage element holds its value while the gate is closed.
10. Claim 8, wherein the light source is a multi-wavelength comb or continuous-wave source, and the source itself is powered down only when no change is predicted for at least a threshold idle time.
11. **Activity-driven cooling.** Claim 8, wherein a coolant flow or cooling power for the stack is adjusted in response to the gate activity or the rate of value changes.
12. **Cooling layer.** Claim 1, further comprising a cooling layer (116/404) with coolant passages, located below the stack, above the stack (110), or both, wherein the power and ground conductors pass through pin-fin or pillar structures (406) of the cooling layer.
13. **Prism shaft through coolant pillar.** Claim 12, wherein the optical channel passes through the cooling layer inside a sealed optically transmissive pillar (408), so the light does not travel through the coolant.
14. Claim 12, wherein the thermal resistance of the cooling layer varies laterally, being lower above higher-power regions of an underlying processor. *(E hotspot: ≤ about 3 mm²K/W over hotspots of 14–20 W/mm²)*
15. **Placement.** Claim 1, wherein one or more stacks are placed beside a processor die (306), on top of a processor die with the cooling layer between them (308, 310), or both, on a common package substrate (302).
16. **Switch die off-stack.** Claim 1, wherein switching/serializing circuitry for the optical channels is on a die outside the memory stack.
17. Claim 1, comprising spare optical channels or spare dies that are remapped at test or in the field, optionally in a ruggedized configuration with at least 10 % spare channels.

## Independent claim 18 — Method
18. A method of transferring data within a die stack, comprising:
 (602) receiving data bits destined for a memory die of the stack;
 (604) determining which bit value is more frequent over a window, or applying a predetermined assignment;
 (610) directing light representing each bit onto a shorter optical path when it has the more-frequent value and onto a longer optical path otherwise;
 (612) detecting the light at a storage element that holds the stored value until a different value is received, and aligning bits from both paths to a common clock.
19. Claim 18, further comprising (608) emitting or passing light for a bit only when it differs from the held value, and (614) adjusting cooling in response to a rate of such emissions.

## Independent claim 20 — System
20. A computing system comprising a processor die (304) and one or more memory stacks according to claim 1 on a common package (302), at least one stack having a cooling layer (404) between it and the processor, and a controller configured to (i) gate light emission according to changes relative to the held values and (ii) adjust cooling according to the gating activity.

---
### Notes for counsel
- **Spec-only items** (support continuations, probably not claim-worthy): the tier order Commercial < Military < Private on bits and TB/s; the Value/Middle/Best lineup; specific materials (§23.17/18); heat reuse. If counsel wants them, a system dependent could read "wherein a first product configuration has fewer data channels than a second…".
- Means-plus-function: avoid "means for"; "configured to" plus structure is used instead.
- Add a "computer-readable medium" claim only if the controller logic is valuable to license separately (gating firmware).
- Keep CONCEPT §12.1 angles 1–32 as a claim bank for continuations.
