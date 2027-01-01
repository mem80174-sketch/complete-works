# v3 — Consolidated claim set, organised by licensable component (DRAFT)
**DRAFT FOR ATTORNEY REVIEW — NOT LEGAL ADVICE. Nothing filed, sent or paid.** This merges v1 (03-CLAIMS-DRAFT.md), the v2 suggestions S1–S12 and the v3 fixes. The v1 and v2 files are not edited.

**Inventor:** the project. The conception (12–13 Nov 2026):
- the prism 0/1 split, with the more-common bit on the short path;
- bounces and the flip;
- top latching storage (hold until changed, deskew);
- colour per layer;
- the 3,000-bit base;
- the hybrid shaft-to-edge route;
- laser gating coordinated with the latch.

Every other feature is an implementation option added by review/project-tooling. Counsel decides inventorship for any claim built on one.

**Numerals:** v3 drawings (DRAWINGS-v3-KEY.md).

**Structure:** five claim groups (A–E), each with its own independent claim. The examiner will probably issue a restriction requirement. Each group can then become its own divisional patent, which gives more licensable assets that all share the first filing date. Group A is the core and is filed first. The ranges are the **broadest supported**, and the dependents step down to the **narrowest fallbacks**.

## Group A — Value-dependent optical path selector (core; field: photonics / interconnect vendors)
**A1 (independent, apparatus).** An optical data-transfer device comprising:
- a light input (206);
- a path selector (204/1004) that directs light representing a data bit onto a first optical path (208) when the bit has a first value, and onto a second optical path (210) of greater optical delay when the bit has a second value;
- a detector-and-storage element (214) receiving both paths;

wherein the value assigned to the first path is the more frequently occurring value, over a window of 8–4,096 bits or by a predetermined assignment, and the storage element aligns the bits from both paths to a common clock.

Dependent claims:
- A2: folds/reflectors (212) on either or both paths.
- A3: assignment flip with a flag (216).
- A4: selector is a passive dielectric prism (SiN/glass).
- A5: selector is electro-optic (TFLN), located on a die at least 2× thicker than a memory die and bonded at ≤150 °C.
- A6: selector is a polarization rotator plus a polarization beam splitter (1004, 1006).
- A7: two orthogonal polarizations carry two independent bits per beam.
- A8: path delay difference ≤1 unit interval at 16–32 Gb/s (supported: 19.4 ps p99.9 ≤0.35 UI at 18 Gb/s).
- A9: NRZ 16–32 Gb/s, or multilevel with an amplified receiver.
- A10: path delay difference ≥5 % (definiteness).

## Group B — Holding latch + latch-coordinated gating (field: memory makers, controller IP)
**B1 (independent, method).** A method comprising:
1. receiving a sequence of data bits for a storage location;
2. comparing each bit with a value held by a storage element;
3. emitting or passing light for the bit only when it differs from the held value;
4. routing the emitted light onto one of two unequal-delay optical paths according to the bit's value, the more frequent value using the shorter path;
5. updating the held value on detection and holding it while no light is received.

Dependent claims:
- B2: gate opens at least one window early.
- B3: comb/CW source powered down only after a predicted idle period of at least a threshold.
- B4: storage element held partly by photocurrent during dark periods.
- B5: detector node capacitance ≤5 fF, receiverless; or an amplifier between detector and latch.
- B6: gate is an SOA, EO modulator, MEMS shutter or direct source modulation.
- B7: cooling adjusted according to gate activity.

## Group C — Cooling layer with sealed optical pillar (field: thermal / packaging vendors)
**C1 (independent, apparatus).** A cooling layer (404/906) for a die stack comprising:
- coolant passages (406, 410);
- electrical power and ground conductors passing through pin-fin structures of the passages;
- at least one sealed, optically transmissive pillar (408/1108) passing through the coolant region, so that a vertical optical signal crosses the layer without entering the coolant.

Dependent claims:
- C2: pillar is glass or silicon, transparent at 1,260–1,360 nm, with anti-reflection faces.
- C3: thermal resistance of the layer ≤3 mm²K/W above processor regions exceeding 10 W/mm², and higher elsewhere (graded, 908).
- C4: layer between a processor and a memory stack mounted on it.
- C5: interlayer coolant cavities every 2–4 memory dies.
- C6: coolant is non-fluorinated (water-glycol, ester, mineral oil).
- C7: coolant outlet temperature 40–70 °C, supplied for heat reuse.

## Group D — Optical memory tower (field: DRAM / HBM makers)
**D1 (independent, apparatus).** A memory tower (100) comprising:
- stacked memory dies (104) with electrical power/ground (114);
- a base light source or source input (106/1102);
- a vertical optical channel (112) with per-die optical taps (120);
- a path selector per Group A;
- a top storage element (108) that holds values until changed;
- a data width of 2,048–65,536 bits per tower.

Dependent claims:
- D2: 3,000–24,000 bits.
- D3: one or more wavelengths per die.
- D4: 33–128 wavelengths per waveguide from a mode-locked comb, lines locked to a common grid, with flat-top/AWG demux (supported: 64 colours at 100 GHz, p95 penalty 0.39–0.53 dB).
- D5: central shaft plus edge rows (804, 808, 810), with lane pitch 40–1,000 µm.
- D6: rectangular footprint with aspect ratio 1:1–4:1.
- D7: stack height 0.5–2.5 mm; 8–48 dies.
- D8: spare channels/dies remapped at test, with at least 10 % spares (ruggedized option).
- D9: one source line split to feed 2–8 data lanes (1106).
- D10: switch/serializer die outside the stack.

## Group E — Package / system (field: GPU / accelerator makers, system OEMs)
**E1 (independent, system).** A computing package comprising:
- a processor die (304);
- one or more towers per D1 placed beside the processor, on top of it with a cooling layer per C1 between them, or both;
- a controller that (i) gates light according to changes relative to held values, and (ii) adjusts the number of active lanes, the lane rate, or the cooling according to measured thermal headroom or package power.

Dependent claims:
- E2: package power limit, with lanes scaled to that limit.
- E3: 4–24 towers.
- E4: external laser source modules or comb chips off the stack.
- E5: towers cover 50–100 % of the processor area over a graded cooling layer.

## Notes for counsel
- **Claim fees:** five independent claims in one application go over the 3-independent / 20-total claims covered by the basic fee. Either pay excess-claim fees or split the groups (restriction or divisionals). Groups A + B are the priority.
- **Spec-only items:**
  - tier order C<M<P;
  - Value/Middle/Best lineup (Tables 23.19 and 23.20);
  - materials and heat reuse (§23.17–23.18);
  - the hardened variant, kept general and in a separate outline (07-MILITARY-OUTLINE-v3.md).
- **Not claimed:**
  - gas lasers and thermal emitters (not workable);
  - photovoltaic power delivery to the top (inefficient);
  - a comb laser alone or microLEDs alone (prior art; Avicena WO2025207532A1).
