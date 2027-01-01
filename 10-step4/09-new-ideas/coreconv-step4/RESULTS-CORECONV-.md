# Step-4 super combine: CPU core + converter 

Run:. Private, box only. Nothing filed, sent or paid. 100% the project; review is not a co-inventor. Secrets and nuclear named only (sealed pointers).

## Plain summary

- **Winning core: A, colour-decode hybrid core.** Instructions arrive as light; each instruction is a colour code (2 colours lit out of 16 or more). A prism of glass/crystal/quartz sends each colour to its own diode, so the diode row reads the instruction. Your rules then do the work: split too-big values into equal parts, grow small ones, add/subtract/multiply/divide with 7 / 0 = 0, compare lower/equal/higher and jump, store and load. HoldGates are the registers (fire only on change). Several timed lasers around it, each with its own time slot and amount, plus opaque/deflecting parts at the predicted overlap points, keep pulses from smearing into each other. Syldrun is the brain.
- **Winning converter: Z, three-way honeycomb converter.** Built like a catalytic converter: a honeycomb of many small lanes in one body that does SerDes, DAC and ADC together. ADC lane: the incoming signal steers light through a crystal prism so it lands on one diode in a row; that diode number is the digital value; timed laser pulses take the snapshots and a HoldGate holds each one. DAC lane: several lasers with bigger/smaller amounts add up on one diode. Syldrun is the oxygen-sensor-style feedback loop that keeps every lane calibrated.
- **Tests:** 5 of 5 test programs ran correctly on your instruction rules; colour decode stayed correct at all three light levels (weak light only costs re-fires). 18 Lean proofs check (rules and math, not physics). 9,120 two-way knob pairs evaluated, 0 skipped. Syldrun: 18 control loops, each with a sensor; none missing.
- **Honest limits:** the yes/no decision happens at the diode in electronics; doing it in light alone needs very high power (S2). The ADC analog part is moved into the crystal prism and the laser pulses, not deleted. No GHz, energy-per-operation or ENOB claim: those stay OPEN until built and measured. No over-unity (0 violations).
- **PPA-17 verdict:** now warranted for core + converter (details at the end), after your go. Several mappings are optional suggestions: they are sealed choices and need your OK in your own words first (counsel flag).

## Run facts

- Messages checked (whole log, day one to): **2263**; with core/converter topics: **255** (all listed in INCLUSION-MATRIX appendix with quotes).
- Knobs in the main combine: **96** (incl. 21 card picks tagged the PICK  and 3 combo-of-the-pieces). Inventions rows ingested (ALL rule): **266**, all mapped (see matrix). Ordered pairs evaluated: **9120**, skipped **0**, negative-scored **573** (all involve SHOOT, TIMECRYSTAL or sealed pointers).
- Claims v9/v10/v11 md5 unchanged. Filed upload PDFs untouched. Words master backed up before each append (– logged;,   not relayed: OPEN, never "not the").

## Core candidates (ranked)

| Rank | Core | The knobs | Not-yet-filed knobs | Physics flags | Score |
|---|---|---|---|---|---|
| 1 | A  Colour-decode hybrid core (the pieces) | 40 | 18 | none | 40.8 |
| 2 | B  Key-mesh decode core (sealed-zone match) | 17 | 6 | none | 19.3 |
| 3 | D  Licensed core in the filed package (baseline, card 3.1) | 6 | 0 | none | 10.9 |
| 4 | C  All-optical core (beams through each other) | 10 | 4 | S2 Kerr power | -1.9 |
| 5 | E  Time-crystal clocked core | 5 | 2 | S13 no mechanism | -5.4 |

Score = the knobs x0.5 + average two-way synergy x0.1 + not-yet-filed knobs x0.7 + physics penalty x5. It favours bigger stacks of the pieces; physics flags override.

## Converter candidates (ranked)

| Rank | Converter | The knobs | Not-yet-filed knobs | Physics flags | Score |
|---|---|---|---|---|---|
| 1 | Z  Three-way honeycomb converter (catalytic-converter body) | 46 | 16 | none | 39.7 |
| 2 | X  Electro-optic prism flash ADC (prism-angle to the right diode) | 15 | 5 | none | 17.2 |
| 3 | W  Ionizing / semi-core photoconductive sampler | 11 | 1 | none | 14.3 |
| 4 | Y  Multi-laser weighted DAC (amounts summed on a diode) | 6 | 2 | none | 12.8 |
| 5 | P  Piano-key / switch comparator bank (electronic flash) | 6 | 0 | none | 8.7 |
| 6 | V  Time-crystal converter | 3 | 1 | S13 no mechanism | -3.1 |

## How core A works, step by step (the pieces in brackets)

1. **Fetch** on the light paths; the most-used instructions ride the short path [TwinPath #0316; card 3.2].
2. **Decode by colour**: each instruction id (in prime order) is a 2-of-M colour code; a prism splits the colours onto a diode row [#0972 colour matcher, #0973 reverse split, #0982 primes/odds-evens, #0970, diodes , glass/crystal/quartz]. A lost colour always shows as the wrong count, so Syldrun re-fires (Lean `lit_lt`).
3. **Execute** at the diode, in the rules [#1051 split/grow and + - x /, #1073 7/0 = 0, #1075 compare-and-jump, #1059 store/load, #1042 all math and compare].
4. **Registers** are HoldGates: fire only on change [#0311; card 3.3; Lean `hg_*`].
5. **Timing**: several lasers surround the core, each timed to its own slot and amount; opaque/deflecting parts sit at the predicted overlap points; prisms steer and a reverse prism refocuses spread [; /;].
6. **Clock**: a pulsed master laser sent out on equal-length "sun gear" spokes; HoldGates deskew on arrival [#0892, ; cards 8.1–8.3].
7. **Brain**: Syldrun runs all 18 loops, learns timing/amount calibration, schedules guests (hypervisor + endless-core vCPUs), contains faults [, #1039, , cards 9.1–9.3].
8. **Checked**: Lean proves the rules . Cooling, cold path, rad-hard and tamper monitor as combos of the pieces.

## How converter Z works

1. **Body**: catalytic-converter style honeycomb of many small lanes in one housing; the old two-way vs modern three-way idea becomes one body doing SerDes + DAC + ADC [; vehicle mechanics ; larger converter / split ports ; the core in all three ; pill-capsule combo].
2. **ADC lane**: the signal steers light through a crystal prism so it lands on one diode in a row; diode number = value [prism converter /; PPA-14 prism-angle "energy hits only the correct places or sensors"; card 4.1]. Timed laser pulses take the snapshots [, ; card 5.1]; a HoldGate with a prism inside holds each snapshot [, ; card 4.2]; dots label levels [; card 4.3].
3. **Ionizing lane (alternative)**: a light pulse knocks electrons free in the semi core so it conducts only during the pulse: a light-timed sample gate [#0926, ,].
4. **DAC lane**: several lasers with larger/smaller amounts add up on one diode; outs re-form to the right energy .
5. **Feedback**: Syldrun works like the oxygen sensor on a modern converter: it reads outputs (spectrum-analyzer-like) and corrects codes, timing and laser amounts over learning passes .
6. **Warm-up / heat**: heat-assisted conversion and recapture, capped at the unused remainder .
7. **Gate pair**: split into lanes before the gate, pass side by side, reinstate after [, ; cards 6.1–6.3; Lean `reinstate_identity`]. Joints use graded-index tapers / rifling funnels [; cards 7.1–7.3].

## Sims (first-principles, worst / mid / best)

All constants exact SI or cited. "(A)" = scan value chosen to bracket the case, not a result; real values are OPEN until measured.

| Sim | What it checks | Worst / mid / best |
|---|---|---|
| S1 | Photon energy 1550 nm; quantum-limit photons per bit (BER 1e-12) | 1.28e-19 J; 13.5 photons/bit (floor, not a design point) |
| S2 | Light-only logic (beams through each other): peak power for a pi Kerr phase, silica | 2.98e+04 / 2.98e+03 / 298 W |
| S2 | same, silicon | 172 / 17.2 / 1.72 W |
| S3 | C-band channels on 100 GHz grid; 2-of-M and 3-of-M colour codes | 43 channels; 903 / 12341 codes |
| S3 | Broadcast split penalty avoided by colour routing (N=16/64/256) | 12 / 18.1 / 24.1 dB |
| S3 | Colour decode raw error (2-of-16, 10/30/100 photons per line, Monte Carlo) | 0.0955 / 0.00325 / 0 fraction (all caught as invalid codes in S-func) |
| S4 | Pulse overlap energy, no baffle (period/width 3/5/8) | 0.134 / 0.0124 / 6.33e-05 fraction |
| S4 | with opaque/deflecting baffles 10/20/30 dB | 0.0134 / 0.000124 / 6.33e-08 fraction |
| S4 | Timing-jitter ceiling, ENOB at f·sigma = 1e-2/1e-3/1e-4 | 3.7 / 7.02 / 10.3 bits |
| S4 | Syldrun skew learning, residual after 64 passes | 0.0625 / 0.025 / 0.00625 of start |
| S5 | Multi-laser DAC INL, 4 lasers, mismatch 2%/0.5%/0.1% | 0.258 / 0.0783 / 0.0119 LSB |
| S5 | Multi-laser DAC INL, 6 lasers, mismatch 2%/0.5%/0.1% | 0.994 / 0.296 / 0.0617 LSB |
| S5 | Multi-laser DAC INL, 8 lasers, mismatch 2%/0.5%/0.1% | 4.56 / 1.05 / 0.236 LSB |
| S5 | DAC mismatch after Syldrun passes (1→64) | 1 → 0.125 x measurement noise |
| S6 | Prism flash bits with 16/64/256 diodes | 4.0 / 6.0 / 8.0 bits per step (before noise/jitter) |
| S7 | Gate pair, 2 lanes, overhead 30/15/5% | 1.4 / 1.7 / 1.9 x (energy per bit unchanged) |
| S7 | Gate pair, 4 lanes, overhead 30/15/5% | 2.8 / 3.4 / 3.8 x (energy per bit unchanged) |
| S7 | Gate pair, 8 lanes, overhead 30/15/5% | 5.6 / 6.8 / 7.6 x (energy per bit unchanged) |
| S8 | Joint coupling, mode-size ratio 3/2/1.5, no taper | 0.36 / 0.64 / 0.852 fraction (matched taper → 1 × taper transmission, OPEN) |
| S9 | Clock skew per 1 mm / 0.1 mm / 10 µm spoke mismatch | 4.82e-12 / 4.82e-13 / 4.82e-14 s |
| S10 | Cold path: detector thermal noise vs 300 K at 250 K / 77 K | 0.913 / 0.507 |
| S11 | Hypervisor efficiency, trap 5%/1%/0.1% at 20x cost | 0.5 / 0.833 / 0.98 fraction |
| S12 | Leave-on vs gate-off (#125) | rule only: backfill value minus leakage, both OPEN |
| S13 | Time crystals (#245) | no usable mechanism: tested badly, kept as needs_sim |
| S14 | Ionizing / photoconductive sample gate | aperture = pulse width + carrier lifetime (material, OPEN); jitter from laser (S4) |
| S15 | Over-unity check | 0 violations |

## Functional tests (the instruction rules, emulated)

| Program | Correct | Cycles equal paths → TwinPath | HoldGate fires / holds | Re-fires per run at 10/30/100 photons | Silent wrong |
|---|---|---|---|---|---|
| sum1to10 | True and 100%/100%/100% | 54.0 → 47 | 23 / 1 | 3.705 / 0.095 / 0.0 | 0.0 |
| fact5 | True and 100%/100%/100% | 39.0 → 37 | 12 / 2 | 2.995 / 0.08 / 0.0 | 0.0 |
| gcd48_18 | True and 100%/100%/100% | 25.5 → 22 | 6 / 0 | 1.855 / 0.045 / 0.0 | 0.0 |
| div0_rule | True and 100%/100%/100% | 7.5 → 6 | 1 / 2 | 0.5 / 0.015 / 0.0 | 0.0 |
| split_grow | True and 100%/100%/100% | 9.0 → 7 | 3 / 0 | 0.69 / 0.025 / 0.0 | 0.0 |

Hypervisor toy (Syldrun scheduling endless-core vCPUs on 4 cores, 6 guests): 45 cross-guest attempts trapped and denied, 0 allowed, equivalence held = True.

Note: the 2-of-M colour code is a constant-weight code: losing light can only lower the lit count, so every such error is detectable (proved in Lean). Gaining stray light (crosstalk) could still forge a valid code; baffles (S4) and thresholds address that; rate OPEN.

## Lean ("Leon theory thing" = Lean prover; Lean 4.36.0, core only, Apache-2.0)

File `lean/CoreConv.lean` checks with no errors and no `sorry`. Proved: compare-and-jump picks lower/equal/higher correctly and the cases cover everything; 7 / 0 = 0 rule; split-into-parts rebuilds the value and the low part fits; HoldGate holds the new value, does not fire on the same value, fires on change; unidirectional colour loss always lowers the lit count; reinstater gives back the original; recapture never exceeds the unused remainder; timed laser slots never collide; only the owner can stop Syldrun. Lean proves logic and math, not physics.

## Syldrun: everything it controls ("")

| Controls | Sensor / input | Lean rule | Learning / test |
|---|---|---|---|
| laser timing / amount per laser (MULTILASER) | timing-skew detector diodes; pin probes #217 | Lean laser_slots_distinct | skew learning curve S4 |
| baffle / deflector state at overlap points (BAFFLE) | ISI monitor at diode row; periscope #248 | - | S4 ISI |
| prism / EO steering voltage (PRISMCONV, converter X) | diode-row position readback | - | level calibration S5/S6 |
| colour decode re-fire (COLDEC/IDCODE) | line-count check on diode row | Lean lit_lt (unidirectional loss always caught) | retries in FUNCTIONAL-TESTS |
| compare-and-jump, divide rule, split/grow (FMT/CMPJ/DIV0) | instruction stream | Lean cmpj_*, hisDiv_*, split_rebuild | ISA tests 5/5 pass |
| HoldGate write/hold (HG) | held vs incoming compare | Lean hg_* | fires vs holds counted |
| TwinPath assignment (TP, card 3.2) | opcode frequency counter | - | cycles saved in tests |
| gate opening / reinstater lane count (CONVPAIR, card 6) | gate queue depth, heat | Lean reinstate_identity | S7 |
| cooling: pumps, flood gates, refreeze (COOL, COLDPATH) | temperature sensors | - | S10 noise vs T |
| power gating vs leave-on backfill (IDLEON, IDLEREROUTE) | utilization + leakage meter | - | S12 rule (OPEN numbers) |
| converter codes, ENOB, jitter (SYLADC, SPECAN) | spectrum-analyzer-like readout #198 | - | S4/S5 learning passes |
| heat-assisted conversion + recapture (HEATCONV, RECAP) | heat flow meters #176 | Lean no_over_unity | S15 zero violations |
| clock deskew (CLOCK, card 8) | arrival-time compare at HoldGates | - | S9 |
| hypervisor scheduling, vCPU spawn/recycle, containment (HYP, ENDLESS, card 9) | trap events | - | hypervisor toy: 45 trapped/denied, 0 allowed; S11 |
| tamper alarm and door close (TAMPER) | received-power monitor, observers #91 | - | needs_measurement |
| radiation events (RADHARD) | error counters on latches | - | OPEN |
| owner-only stop (#255) | owner token | Lean only_owner_stops | - |
| inventorship routing of any AI output to project (#88-#90) | output log | - | standing rule |

Coverage check: every controlled item has a sensor; missing = 0. Syldrun stays a control layer: it raises use toward physical limits, never past them.

## Where the card topics already sit in the other parts 

| Card | Already in the parts |
|---|---|
| 3 core | TwinPath + HoldGate (64/205,038 FS-A claims 1–7); instruction rules split/grow, + - x /, 7/0, compare-and-jump, store/load (64/205,094 PPA-14 [0045]–[0046]); colour matcher and prism-angle to the right sensor (PPA-14 [0034]) |
| 4 converter | prism converter, nested core, HoldGate-converter, dots (FS-A [S02]–[S05]); type-entry shapes (FS-B [S02]) |
| 5 analog front | pulses and sync (FS-A [S04]); piano-key analog stage, diodes (FS-A [S06]); light paths instead of wires (FS-A/FS-C) |
| 6 reinstater | multi-lane paths and branching (FS-C); wavelength-splitting element (FS-A claim 12); recycle (FS-D) |
| 7 joints | function-placed material regions (FS-E); rifling, split ports, primed joints (FS-C [S05]–[S06]) |
| 8 clock | laser pulsed with storage (FS-A); clock-and-gear arrangements (PPA-14 [0032]); HoldGate deskew |
| 9 hypervisor | control layer (FS-F); endless cores, observers, containment (PPA-15); virtual cores boost (FS-F [S02]) |

## Ownership of the three earlier items

Rad-hard latches, cold-running path and path tamper monitor: COMBO OF the PIECES (see INCLUSION-MATRIX). Hardening, cryogenics and tamper seals themselves are PUBLIC. Counsel flag.

## Honest limits and gaps

- Decision step: thresholds happen at diodes in electronics (O-E). Light-only logic (core C) needs 1.7–29,800 W peak per pi-phase switch in this scan (S2): kept, ranked low.
- ADC analog front cannot vanish: real-world inputs are analog. Converter Z moves it into the crystal prism steering and the laser timing (Valley 2007: all photonic ADC types still need some electronic sampling or quantizing).
- No clock speed, instructions per cycle, energy per operation, ENOB or throughput claimed for the built device: OPEN, needs_measurement. Scans marked (A) bracket cases only.
- The instruction set is small and the; running x86/Arm/CUDA software relies on the filed translator (PPA-14). Out-of-order, caches, branch prediction: not in the words (OPEN).
- EO prism deflection range/resolution, lane matching, baffle extinction, taper loss, carrier lifetime: OPEN.
- Catalytic converter is a structural and control analogy (honeycomb lanes, three-way, oxygen-sensor loop, light-off); the chemistry itself does not convert signals.
- Time crystals (#245): no usable mechanism found; stays in run, ranked low.
- No over-unity: recapture capped at unused remainder (S15 = 0, Lean `no_over_unity`).

## PPA-17 verdict

**Warranted now (after your go): core A + converter Z.** New since the 16 filings: multi-laser timed core with baffles at overlap points and the catalytic three-way converter body, Lean checking, plus unfiled #92/#96 pair, #33 clock, #138–#140, #125, #202, #194, #208. The core rules (instruction handling, colour matcher) were filed in PPA-14 only in the software-translator setting; claiming them as a hardware core is new. Rough size: spec 18–26 pages, 12–18 figures, 40–60 optional claims, about 4–6 hours with the PPA-16 pipeline; $65 micro. Counsel flags: card picks tagged the PICK; optional mappings in the sealed file need the adoption in the words; Lean is a public tool; PUBLIC overlaps (EO deflector ADCs, photoconductive sampling, constant-weight codes, WDM, hypervisors) go to the prior-art phase. Not built: no packet, drawings or claims until the go.

## Sources

- SI: BIPM SI Brochure 9th ed. (2019): c, h, e, k exact
- n2_silica: Agrawal, Nonlinear Fiber Optics: n2 ~ 2.6e-20 m^2/W (silica, 1.55 um)
- n2_si: Dinu, Quochi, Garcia, APL 82, 2954 (2003): n2(Si) ~ 4.5e-18 m^2/W near 1.55 um (with two-photon absorption)
- n_silica: Malitson, JOSA 55, 1205 (1965): n(silica) ~ 1.444 at 1.55 um
- grid: ITU-T G.694.1 DWDM grid (100 GHz spacing used here)
- jitter: Walden, IEEE JSAC 17, 539 (1999); SNR = -20 log10(2 pi f sigma_t)
- enob: IEEE Std 1241: ENOB = (SINAD - 1.76)/6.02
- photonic_adc: Valley, Opt. Express 15, 1955 (2007)
- eo_adc: Taylor, Proc. IEEE 63, 1524 (1975), electro-optic ADC
- pc_switch: Auston, APL 26, 101 (1975), photoconductive switching in silicon
- eom: Wang et al., Nature 562, 101 (2018)
- popek: Popek & Goldberg, CACM 17(7) 412 (1974)
- gauss_overlap: Gaussian beam mode overlap (standard optics texts, e.g. Saleh & Teich)
- quantum_limit: Poisson photon statistics, ideal on-off detection

Nothing filed.