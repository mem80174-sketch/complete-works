# INCLUSION-MATRIX (core + converter)

| Idea (key) | The words (verbatim excerpt) | Earliest id / date | Where included | Sims / tests | Status | PUBLIC flag | Wording fix |
|---|---|---|---|---|---|---|---|
| HoldGate: hold a value until it changes; compare incoming vs held (1-bit equality compare) (HG) |  | #0311 | core A, | func, Lean hg_* | included, tested; the | | |
| TwinPath: frequent value on the short path (TP) |  | #0316 | core A, | func cycles | included, tested; the | | |
| Light angles as 0/1 (default light = 0, focused prism light = 1) (LOGIC01) |  | #0311 | alternatives (C) | pair combine + slot sims | included, tested; the | | |
| Colour/frequency light as the matcher (decode by colour) (COLDEC) |  | #0972 | core A, | S3, func decode | included, tested; the | | |
| Reverse: normal light split into a spectrum (SPECREV) |  | #0973 | core A, | pair combine + slot sims | included, tested; the | | |
| Identifiers in order: primes / odds-evens / 1s0s / alphabet, no rounding (IDCODE) |  | #0982 | core A, | S3, func | included, tested; the | | |
| Sealed zone; keys with teeth mesh to match (KEYMESH) |  | #0969 | alternatives (B) | pair combine + slot sims | included, tested; the | | |
| Match by colour, frequency, sound, vibrations, flashes, 1s and 0s (MATCHCAR) | "?" | #0970 | alternatives (B) | pair combine + slot sims | included, tested; the | | |
| Too big: split into equal parts; too small: grow; +,-,x,/ by 0/1/correct number (FMT) |  | #1051 | core A, | func split_grow, Lean split_* | included, tested; the | | |
| Divide by zero returns 0 unless testing shows better (DIV0) |  | #1073 | core A, | func div0, Lean hisDiv_* | included, tested; the | | |
| Compare lower/equal/higher, then jump (CMPJ) |  | #1075 | core A, | func, Lean cmpj_* | included, tested; the | | |
| Store/load to memory plus cloud direct; convert to codes (LDST) |  | #1059 | core A, | pair combine + slot sims | included, tested; the | | |
| Do all math and compare using the methods; their instruction turns into the answers (MATH) |  | #1042 | core A, | pair combine + slot sims | included, tested; the | | |
| 3 big brains delegate to job sphere / smaller units that filter back when idle (BRAINS) |  | #1039 | core A, | pair combine + slot sims | included, tested; the | | |
| Beams shooting through each other at different speeds/lengths, swap places (SHOOT) |  | #1036 | alternatives (C) | S2 | included, tested; the | | |
| Syldrun as the brain / control layer (HSYLCTL1) (SYL) |  | Nov 21 2026; | core A, converter Z | all loops | included, tested; the | | |
| Always reroute idles and extra energy (IDLEREROUTE) | "Always reroute idles and extra energy appropriately" | #1045 | core A, | pair combine + slot sims | included, tested; the | | |
| Memory towers around the package (TOWERS) | towers 1..48 (FIG 30/34/43) | Nov 17 2026 (CORE doc key TW) | core A,  | pair combine + slot sims | included, tested; the |  |  |
| The CPU (package around a core) and wish to design the CPU (CPU36) | "the design aims to design my own new CPU" / "I did a cpu already I thought" | #0577; #0852 | alternatives | pair combine + slot sims | included, tested; the | | old "no core of the" → the execute/decode rules (#1051–#1075) located and used |
| The core used in SerDes, DAC, ADC (#214) (CORE3IN1) | " thes[e]" | | converter Z | pair combine + slot sims | included, tested; the | | |
| Endless cores (as software/virtual cores) #139 (ENDLESS) |  | | core A, | hyp toy | included, tested; the | | |
| Hypervisor on the core #138; hybrid #140 (HYP) | "." | | core A, | S11, hyp toy | included, tested; the | PUBLIC hypervisors | |
| Syldrun virtual/digital cores/energy to offset/boost #223 (VIRTBOOST) | "could syldruns virtual and digital cores... " | | alternatives | pair combine + slot sims | included, tested; the | | |
| Clocks/keys: sun gear, radiating gears, overlap while rotating (#33) ("; "having them overlap while rotating" | #0892; | core A, | S9 | included, tested; the | | |
| Leave units on instead of clock gating, backfill (#125) (IDLEON) |  | | core A, | S12 | needs_sim/OPEN; the | | |
| Lean prover ("Leon theory thing") for parts and Syldrun (LEAN) | "." | (/ not in log: OPEN) | core A, converter Z | Lean file | included, tested; the application of PUBLIC tool | PUBLIC tool | "Leon theory thing" → Lean theorem prover (relay note, not the words) |
| Pulse spread must not overlap the next; prisms steer spread; reverse prism refocus (OVERLAP) |  | / Nov 22 2026 1:27/1:38 PM | core A, converter Z | S4 | included, tested; the | | |
| Several lasers surrounding, timed at different/smaller times and larger/smaller amounts (MULTILASER) |  | | core A, converter Z | S4, S5, Lean laser_slots | included, tested; the | | |
| Opaque or deflecting parts at predicted overlap/spread points (BAFFLE) |  | | core A, converter Z | S4 | included, tested; the | | |
| optical glass, crystalline quartz, and candidate high-index material combinations (GLASS) | ; earlier  | #0316 Nov 12 2026; | core A, converter Z | pair combine + slot sims | included, tested; the | PUBLIC materials | |
| Radio waves as in the other work (core/converter) (RADIO) |  |; | core A, | pair combine + slot sims | included, tested; the | PUBLIC carrier | |
| Diodes in all combos; photodiode inputs (DIODE) |  | Nov 21 2026; | core A, converter Z | S1, S3 | included, tested; the | PUBLIC device | |
| Diodes on inner/outer core and prisms; C-shape lined with diodes (DIODECORE) | ; "That c shape lined with diodes" | / Nov 22 2026 | converter Z | pair combine + slot sims | included, tested; the | | |
| Bits in pulses, best pulse control, laser pulses (PULSES) |  | | core A, converter Z | S4 | included, tested; the | | |
| Light plus slightly slower energy method so they sync (SYNC) |  | | alternatives | pair combine + slot sims | included, tested; the | | |
| Laser pulsed only with the storage (light only on change) (LASERGATE) |  | (IDEA log, key LG) | alternatives | pair combine + slot sims | included, tested; the | | |
| Prism converter / optics-and-lenses converter (PRISMCONV) |  |; | core A, converter Z | S6 | included, tested; the | | |
| Nested conversion core: outer glass/prism/diamond, inner best shape, fluid or gel (NESTED) |  | | converter Z | pair combine + slot sims | included, tested; the | | |
| HoldGate principles to invent a new converter (#197) (HGCONV) | "?" | | converter Z | pair combine + slot sims | included, tested; the | | |
| Prism inside a HoldGate to sample, measure, convert; values become numbers (PRISMHG) | prism inside holdgate (row #235) | | converter Z | pair combine + slot sims | included, tested; the | | |
| Assign value / simple conversions (VALUEASSIGN) | row #234 | Nov 22 2026 | converter Z | pair combine + slot sims | included, tested; the | | |
| Capsule dots on bits-per-step (DOTS) | "?" | | converter Z | pair combine + slot sims | included, tested; the | | |
| Pill capsule fade layer combining SerDes fade and DAC non-fade (FADECAP) |  | | converter Z | pair combine + slot sims | included, tested; the | | |
| Stationed thin pins that measure and send the right amounts (PINS) |  | | converter Z | pair combine + slot sims | included, tested; the | | |
| Outs re-form to proper outgoing energy (OUTREFORM) |  | | converter Z | pair combine + slot sims | included, tested; the | | |
| Special foam/gel servicing the convertings (FOAMGEL) |  | Nov 22 2026 | converter Z | pair combine + slot sims | included, tested; the | | |
| Shaped entry spots only each type can enter; convert rest (TYPEENTRY) | row #221 | Nov 22 2026 | converter Z | pair combine + slot sims | included, tested; the | | |
| Use increasing/excess heat to help conversions (HEATCONV) | " The owner[at]" | | converter Z | pair combine + slot sims | included, tested; the | | |
| Converter before the gate + reinstater after (#92) (CONVPAIR) |  | | converter Z | S7, Lean reinstate | included, tested; the | | |
| Prism pair: smaller colours then reversed back (#96) (PRISMPAIR) |  | | converter Z | S7, S3 | included, tested; the | | |
| Filters/walls between entry and exit break down and reassemble (#115) (BREAKDOWN) | "to further break them down and reassemble" | | converter Z | pair combine + slot sims | included, tested; the | | |
| Bit patterns broken into puzzle pieces, reassembled later (TETRIS) |  | | converter Z | pair combine + slot sims | included, tested; the | | |
| Larger and/or more efficient converter; split multi-ports (#208, #207) (LARGERCONV) |  | | converter Z | pair combine + slot sims | included, tested; the | | |
| Artillery/volley in SerDes, DAC, ADC (#194) (ARTILLERY) | "?" | | converter Z | pair combine + slot sims | included, tested; the | | |
| ADC minus analog / less analog / new analog front (#212/#215/#222) (NOANALOG) | ; "the analog has to be replaced somehow" | / Nov 22 2026 | alternatives | pair combine + slot sims | included, tested; the | | |
| Analog on switches / piano keys and strings (#228) (PIANO) | "piano or piano keys and the strings attached" | | alternatives (W, P) | pair combine + slot sims | included, tested; the | | |
| Tiny wall-type switches; fuse box with buttons (SWITCHES) | "tiny switches like for walls";  | Nov 22 2026 | alternatives (P) | pair combine + slot sims | included, tested; the | | |
| Spark plug and igniter (SPARK) | "like a sparkplug and igniter" | | alternatives (P) | pair combine + slot sims | included, tested; the | | |
| Vehicle mechanics, concepts and principles (VEHMECH) | "add vehicle mechanics, concepts and principles" | | converter Z | pair combine + slot sims | included, tested; the | | |
| Catalytic converters, modern and old (honeycomb, 2-way / 3-way, closed loop) (CATCONV) |  | | converter Z | S7, S5, S4 (lanes) | included, tested; the | PUBLIC device (analogy) | "cadalic converters/tors" kept typo-accurate; = catalytic converters |
| Syldrun on ADC codes, resolution, ENOB, jitter (SYLADC) | "... effective num of bits, jitter" | | converter Z | S4, S5 | included, tested; the | | |
| Spectrum-analyzer-like help on waves (SPECAN) |  | | converter Z | pair combine + slot sims | included, tested; the | | |
| Ionizing to give/knock off electrons for core or converter (IONIZE) |  | #0926; | alternatives (W) | S14 | included, tested; the | | |
| Semi core that can ionize + noise-weakening material + straight to rack (SEMICORE) |  | | alternatives (W) | S14 | included, tested; the | | |
| Silicon core / converter / store feed (SILICON) |  | | alternatives (W) | pair combine + slot sims | included, tested; the | | |
| Something to attract or pull light at ends/joints (#202) (LIGHTPULL) |  | | converter Z | S8 | included, tested; the | | |
| Time crystals (timed magnets reading 2 of 3) (#245) (TIMECRYSTAL) | timed magnets equal readings (-) | Nov 22 2026 | alternatives (E, V) | S13 | needs_sim/OPEN; the | | |
| Timed/pulsed magnets; strong magnets near electronics with shielding (MAGNETS) | row #244/#246 | Nov 22 2026 | alternatives (V) | pair combine + slot sims | included, tested; the | | |
| Recapture unused returns via the loops (no over-unity) (RECAP) |  | | core A, converter Z | S15, Lean no_over_unity | included, tested; the | | |
| The cooling family: insulation keep colder, hollow core, pumps, flood gates, gels, superfluids (COOL) |  | #1178 | core A, | pair combine + slot sims | included, tested; the | | |
| Rad-hard latches = combo of the pieces (top secret + outer space + HoldGate) (RADHARD) | ; "Like outer space" | #0323; #0678 Nov 16 | core A, | pair combine + slot sims | needs_sim/OPEN; COMBO-OF-the-PIECES | PUBLIC technique | old "optional-only" → combo of the pieces (/) |
| Cold-running path = combo of the pieces (COLDPATH) | "keep it colder" | #1178 Nov 18 2026 | core A, converter Z | S10 | included, tested; COMBO-OF-the-PIECES | PUBLIC technique | old "cryogenic operation" → the "keep it colder" → relabelled cold-running path |
| Path tamper monitor = combo of the pieces (TAMPER) | "constantly monitor upstream... close off or contain all threats" | | core A, | pair combine + slot sims | needs_sim/OPEN; COMBO-OF-the-PIECES | PUBLIC technique | old "optional-only" → combo of the pieces |
| Trade-secret lines (names only, sealed): DM, NM, chamber, Pockets, coated-channel, #30 media (SECRETS) | (sealed pointers) | trade-secrets-private | alternatives | pair combine + slot sims | included, tested; the (sealed pointer) |  |  |
| Nuclear track (conceptual, private, separate run) (NUCLEAR) | (sealed pointer) | nuclear-private | alternatives | pair combine + slot sims | included, tested; the (sealed pointer) |  |  |
| Licensed RISC-V core inside the filed package (C3.1) | the PICK (from card 3); support: CPU36 (FIG 43 open/licensed core) | | alternatives (D) | pair combine + slot sims | included, tested; the PICK (counsel flag) | PUBLIC (RISC-V) | |
| TwinPath for instruction bits (most common instructions on the short path to decode) (C3.2) | the PICK (from card 3); support: TP #0316 | | core A, | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| HoldGate as register cells (hold until changed) (C3.3) | the PICK (from card 3); support: HG #0311 | | core A, | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| Prism / nested core splits light by colour onto a row of photodiodes; colour band = one level (C4.1) | the PICK (from card 4); support: COLDEC #0972, SPECREV #0973, PRISMCONV | | converter Z | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| HoldGate as the sample-and-hold step (C4.2) | the PICK (from card 4); support: HGCONV, PRISMHG | | converter Z | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| Dots as level labels per step (#253) (C4.3) | the PICK (from card 4); support: DOTS | | converter Z | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| The light pulses (#180) do the sampling; electronics only count (C5.1) | the PICK (from card 5); support: PULSES, LASERGATE | | converter Z | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| Keep data digital in light end-to-end; ADC only at true analog edges (C5.2) | the PICK (from card 5); support: light paths #0306 ("remove the wires entirely") | | converter Z | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| Piano keys (#228) as a bank of comparators, one key per level (C5.3) | the PICK (from card 5); support: PIANO | | alternatives (W, P) | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| Splitter then several smaller gates side by side then reinstater (C6.1) | the PICK (from card 6); support: CONVPAIR | | converter Z | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| Reinstater built as a 3R regenerator (re-amplify, reshape, retime) (C6.2) | the PICK (from card 6); support: BREAKDOWN, recapture | | converter Z | pair combine + slot sims | included, tested; the PICK (counsel flag) | PUBLIC (3R) | |
| Prism pair (#96) as colour demux before / mux after the gate (C6.3) | the PICK (from card 6); support: PRISMPAIR | | converter Z | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| Graded-index end section from the mats (C7.1) | the PICK (from card 7); support: the mats / function-placed regions (FS-E) | | converter Z | pair combine + slot sims | included, tested; the PICK (counsel flag) | PUBLIC (GRIN) | |
| Prism/diamond rifling (#201) shaped as a funnel taper at the end (C7.2) | the PICK (from card 7); support: rifling | | converter Z | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| Split ports (#207) each with its own small taper (C7.3) | the PICK (from card 7); support: split ports | | converter Z | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| Pulsed laser as master beat sent on the light paths (#155 pinhole laser) (C8.1) | the PICK (from card 8); support: LASERGATE Nov 13; pinhole laser #155 | | core A, | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| Sun gear as star layout: equal-length spokes from the centre (C8.2) | the PICK (from card 8); support: CLOCK #0892 sun gear | | core A, | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| HoldGate deskew at each arrival point (C8.3) | the PICK (from card 8); support: HG deskew (CONCEPT latch-deskew) | | core A, | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| Syldrun as scheduler and containment layer of the hypervisor (C9.1) | the PICK (from card 9); support: SYL; BRAINS #1039 | | core A, | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| Endless cores as a pool of vCPUs spawned and recycled (C9.2) | the PICK (from card 9); support: ENDLESS | | core A, | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |
| HoldGate keeps state while switching guests (C9.3) | the PICK (from card 9); support: HG #0311 | | core A, | pair combine + slot sims | included, tested; the PICK (counsel flag) | | |

## ALL rule: inventions rows 1–266 mapped

- decode/execute/core: 82
- converter: 54
- paths/carriers: 38
- thermal/materials: 33
- context knob (ALL rule): 29
- timing/clock: 19
- structures/sites: 6
- control (Syldrun): 5

Every row is in the run (as a slot knob or an ALL context knob); none unmapped.

| Row | Mapped to |
|---|---|
| 1 | thermal/materials |
| 2 | decode/execute/core |
| 3 | structures/sites |
| 4 | structures/sites |
| 5 | structures/sites |
| 6 | thermal/materials |
| 7 | converter |
| 8 | paths/carriers |
| 9 | converter |
| 10 | timing/clock |
| 11 | structures/sites |
| 12 | paths/carriers |
| 13 | thermal/materials |
| 14 | context knob (ALL rule) |
| 15 | context knob (ALL rule) |
| 16 | context knob (ALL rule) |
| 17 | context knob (ALL rule) |
| 18 | thermal/materials |
| 19 | converter |
| 20 | context knob (ALL rule) |
| 21 | context knob (ALL rule) |
| 22 | paths/carriers |
| 23 | thermal/materials |
| 24 | context knob (ALL rule) |
| 25 | converter |
| 26 | thermal/materials |
| 27 | thermal/materials |
| 28 | thermal/materials |
| 29 | thermal/materials |
| 30 | decode/execute/core |
| 31 | thermal/materials |
| 32 | thermal/materials |
| 33 | converter |
| 34 | paths/carriers |
| 35 | thermal/materials |
| 36 | decode/execute/core |
| 37 | context knob (ALL rule) |
| 38 | decode/execute/core |
| 39 | context knob (ALL rule) |
| 40 | decode/execute/core |
| 41 | control (Syldrun) |
| 42 | context knob (ALL rule) |
| 43 | thermal/materials |
| 44 | thermal/materials |
| 45 | context knob (ALL rule) |
| 46 | context knob (ALL rule) |
| 47 | converter |
| 48 | paths/carriers |
| 49 | thermal/materials |
| 50 | context knob (ALL rule) |
| 51 | thermal/materials |
| 52 | paths/carriers |
| 53 | context knob (ALL rule) |
| 54 | context knob (ALL rule) |
| 55 | context knob (ALL rule) |
| 56 | context knob (ALL rule) |
| 57 | context knob (ALL rule) |
| 58 | context knob (ALL rule) |
| 59 | paths/carriers |
| 60 | context knob (ALL rule) |
| 61 | context knob (ALL rule) |
| 62 | context knob (ALL rule) |
| 63 | context knob (ALL rule) |
| 64 | context knob (ALL rule) |
| 65 | context knob (ALL rule) |
| 66 | timing/clock |
| 67 | timing/clock |
| 68 | timing/clock |
| 69 | timing/clock |
| 70 | timing/clock |
| 71 | timing/clock |
| 72 | structures/sites |
| 73 | context knob (ALL rule) |
| 74 | context knob (ALL rule) |
| 75 | thermal/materials |
| 76 | converter |
| 77 | paths/carriers |
| 78 | converter |
| 79 | timing/clock |
| 80 | timing/clock |
| 81 | converter |
| 82 | converter |
| 83 | context knob (ALL rule) |
| 84 | thermal/materials |
| 85 | context knob (ALL rule) |
| 86 | thermal/materials |
| 87 | control (Syldrun) |
| 88 | control (Syldrun) |
| 89 | control (Syldrun) |
| 90 | thermal/materials |
| 91 | paths/carriers |
| 92 | converter |
| 93 | thermal/materials |
| 94 | thermal/materials |
| 95 | converter |
| 96 | decode/execute/core |
| 97 | converter |
| 98 | timing/clock |
| 99 | timing/clock |
| 100 | thermal/materials |
| 101 | timing/clock |
| 102 | paths/carriers |
| 103 | timing/clock |
| 104 | decode/execute/core |
| 105 | paths/carriers |
| 106 | converter |
| 107 | converter |
| 108 | paths/carriers |
| 109 | decode/execute/core |
| 110 | paths/carriers |
| 111 | paths/carriers |
| 112 | converter |
| 113 | converter |
| 114 | converter |
| 115 | converter |
| 116 | structures/sites |
| 117 | thermal/materials |
| 118 | thermal/materials |
| 119 | converter |
| 120 | thermal/materials |
| 121 | converter |
| 122 | thermal/materials |
| 123 | thermal/materials |
| 124 | decode/execute/core |
| 125 | decode/execute/core |
| 126 | converter |
| 127 | decode/execute/core |
| 128 | decode/execute/core |
| 129 | paths/carriers |
| 130 | thermal/materials |
| 131 | thermal/materials |
| 132 | thermal/materials |
| 133 | decode/execute/core |
| 134 | paths/carriers |
| 135 | thermal/materials |
| 136 | control (Syldrun) |
| 137 | thermal/materials |
| 138 | decode/execute/core |
| 139 | decode/execute/core |
| 140 | decode/execute/core |
| 141 | paths/carriers |
| 142 | timing/clock |
| 143 | timing/clock |
| 144 | timing/clock |
| 145 | decode/execute/core |
| 146 | decode/execute/core |
| 147 | decode/execute/core |
| 148 | decode/execute/core |
| 149 | paths/carriers |
| 150 | decode/execute/core |
| 151 | paths/carriers |
| 152 | timing/clock |
| 153 | timing/clock |
| 154 | decode/execute/core |
| 155 | converter |
| 156 | converter |
| 157 | converter |
| 158 | converter |
| 159 | paths/carriers |
| 160 | paths/carriers |
| 161 | paths/carriers |
| 162 | paths/carriers |
| 163 | converter |
| 164 | converter |
| 165 | converter |
| 166 | paths/carriers |
| 167 | converter |
| 168 | paths/carriers |
| 169 | paths/carriers |
| 170 | paths/carriers |
| 171 | decode/execute/core |
| 172 | paths/carriers |
| 173 | converter |
| 174 | paths/carriers |
| 175 | paths/carriers |
| 176 | converter |
| 177 | paths/carriers |
| 178 | converter |
| 179 | converter |
| 180 | converter |
| 181 | converter |
| 182 | paths/carriers |
| 183 | decode/execute/core |
| 184 | converter |
| 185 | converter |
| 186 | decode/execute/core |
| 187 | paths/carriers |
| 188 | converter |
| 189 | decode/execute/core |
| 190 | converter |
| 191 | converter |
| 192 | converter |
| 193 | converter |
| 194 | converter |
| 195 | decode/execute/core |
| 196 | paths/carriers |
| 197 | converter |
| 198 | converter |
| 199 | converter |
| 200 | decode/execute/core |
| 201 | converter |
| 202 | paths/carriers |
| 203 | decode/execute/core |
| 204 | paths/carriers |
| 205 | decode/execute/core |
| 206 | decode/execute/core |
| 207 | decode/execute/core |
| 208 | decode/execute/core |
| 209 | decode/execute/core |
| 210 | decode/execute/core |
| 211 | decode/execute/core |
| 212 | decode/execute/core |
| 213 | decode/execute/core |
| 214 | decode/execute/core |
| 215 | decode/execute/core |
| 216 | decode/execute/core |
| 217 | decode/execute/core |
| 218 | decode/execute/core |
| 219 | decode/execute/core |
| 220 | decode/execute/core |
| 221 | decode/execute/core |
| 222 | decode/execute/core |
| 223 | decode/execute/core |
| 224 | decode/execute/core |
| 225 | decode/execute/core |
| 226 | decode/execute/core |
| 227 | decode/execute/core |
| 228 | decode/execute/core |
| 229 | decode/execute/core |
| 230 | decode/execute/core |
| 231 | decode/execute/core |
| 232 | decode/execute/core |
| 233 | decode/execute/core |
| 234 | decode/execute/core |
| 235 | decode/execute/core |
| 236 | decode/execute/core |
| 237 | decode/execute/core |
| 238 | decode/execute/core |
| 239 | decode/execute/core |
| 240 | decode/execute/core |
| 241 | decode/execute/core |
| 242 | decode/execute/core |
| 243 | decode/execute/core |
| 244 | converter |
| 245 | decode/execute/core |
| 246 | decode/execute/core |
| 247 | decode/execute/core |
| 248 | decode/execute/core |
| 249 | decode/execute/core |
| 250 | decode/execute/core |
| 251 | decode/execute/core |
| 252 | decode/execute/core |
| 253 | decode/execute/core |
| 254 | decode/execute/core |
| 255 | paths/carriers |
| 256 | decode/execute/core |
| 257 | converter |
| 258 | decode/execute/core |
| 259 | converter |
| 260 | converter |
| 261 | converter |
| 262 | converter |
| 263 | timing/clock |
| 264 | decode/execute/core |
| 265 | paths/carriers |
| 266 | decode/execute/core |

## Appendix: every message with core/converter topics (255 of 2263)

| Id | Date | Topics | Verbatim (first 240 chars) |
|---|---|---|---|
| #0306 | 2026-11-12 06:12:48 PM P | multi_laser_timed, prism | . |
| #0311 | 2026-11-12 06:30:09 PM P | multi_laser_timed, prism |  |
| #0314 | 2026-11-12 06:39:57 PM P | multi_laser_timed |  |
| #0316 | 2026-11-12 06:47:14 PM P | glass_crystal_quartz, multi_laser_timed, twinpath_short_long, prism |  1 |
| #0317 | 2026-11-12 06:53:20 PM P | twinpath_short_long |  option |
| #0319 | 2026-11-12 07:12:18 PM P | twinpath_short_long | Or bounces on the shorter path |
| #0323 | 2026-11-12 07:29:09 PM P | rad_space |  |
| #0326 | 2026-11-12 07:45:44 PM P | rad_space | ? |
| #0329 | 2026-11-12 08:07:23 PM P | multi_laser_timed, twinpath_short_long |  coul |
| #0331 | 2026-11-12 08:19:46 PM P | rad_space |  privat |
| #0346 | 2026-11-12 08:57:04 PM P | car_mechanics |  |
| #0394 | 2026-11-12 11:23:05 PM P | opaque_deflect | ? |
| #0415 | 2026-11-13 12:16:47 AM P | multi_laser_timed, pulses | ? |
| #0417 | 2026-11-13 12:19:18 AM P | multi_laser_timed, pulses |  |
| #0469 | 2026-11-16 01:18:46 PM P | opaque_deflect, rad_space |  |
| #0470 | 2026-11-16 01:31:59 PM P | glass_crystal_quartz, opaque_deflect |  o |
| #0473 | 2026-11-16 02:06:59 PM P | multi_laser_timed |  ceil |
| #0476 | 2026-11-16 03:44:11 PM P | instruction_decode_execute |   |
| #0577 | 2026-11-16 07:09:27 PM P | cpu_core |  |
| #0673 | 2026-11-16 10:43:35 PM P | rad_space |  |
| #0675 | 2026-11-16 10:45:52 PM P | rad_space |  |
| #0678 | 2026-11-16 10:55:21 PM P | rad_space | . |
| #0713 | 2026-11-17 12:46:09 AM P | cpu_core | ? |
| #0734 | 2026-11-17 01:25:24 AM P | light_pull_joint | Or magnets? |
| #0735 | 2026-11-17 01:29:15 AM P | opaque_deflect, light_pull_joint | ? |
| #0737 | 2026-11-17 01:32:29 AM P | converter, light_pull_joint |  |
| #0738 | 2026-11-17 01:36:49 AM P | light_pull_joint |   |
| #0772 | 2026-11-17 03:12:14 AM P | instruction_decode_execute | ? |
| #0774 | 2026-11-17 03:15:26 AM P | multi_laser_timed |  |
| #0803 | 2026-11-17 10:38:49 AM P | instruction_decode_execute |  regi |
| #0807 | 2026-11-17 11:05:21 AM P | prism, lens |  whi |
| #0808 | 2026-11-17 11:52:24 AM P | prism, lens |  spee |
| #0811 | 2026-11-17 12:26:24 PM P | holdgate, prism, rad_space |  |
| #0833 | 2026-11-17 01:49:43 PM P | rad_space, code_carriers |   |
| #0840 | 2026-11-17 01:58:35 PM P | cpu_core | ? |
| #0852 | 2026-11-17 02:23:38 PM P | cpu_core |  pl |
| #0858 | 2026-11-17 02:42:54 PM P | cpu_core |  st |
| #0859 | 2026-11-17 02:47:08 PM P | cpu_core |   |
| #0880 | 2026-11-18 12:32:21 AM P | cpu_core | ? |
| #0883 | 2026-11-18 12:58:51 AM P | instruction_decode_execute, holdgate |  wa |
| #0887 | 2026-11-18 01:06:48 AM P | instruction_decode_execute |  |
| #0892 | 2026-11-18 01:46:04 AM P | light_overlap, multi_laser_timed, keys_teeth_match, clock_gear |   |
| #0893 | 2026-11-18 06:43:13 AM P | keys_teeth_match, clock_gear |   |
| #0906 | 2026-11-18 07:18:22 AM P | cpu_core | . |
| #0912 | 2026-11-18 07:39:12 AM P | prism |  |
| #0926 | 2026-11-18 08:39:56 AM P | ioniz_semi |  |
| #0933 | 2026-11-18 09:40:25 AM P | cpu_core, instruction_decode_execute, rad_space |  b |
| #0949 | 2026-11-18 11:09:21 AM P | cpu_core |  |
| #0953 | 2026-11-18 11:21:17 AM P | cpu_core |  |
| #0954 | 2026-11-18 11:22:56 AM P | cpu_core |  😊 |
| #0955 | 2026-11-18 11:30:57 AM P | glass_crystal_quartz | ? |
| #0958 | 2026-11-18 11:36:25 AM P | cpu_core, light_pull_joint | . |
| #0974 | 2026-11-18 12:32:06 PM P | light_pull_joint |  |
| #0982 | 2026-11-18 12:48:56 PM P | code_carriers | ? |
| #0983 | 2026-11-18 12:50:48 PM P | code_carriers |  |
| #0984 | 2026-11-18 12:51:23 PM P | code_carriers |  |
| #0985 | 2026-11-18 12:51:34 PM P | code_carriers | Braille |
| #0989 | 2026-11-18 01:03:21 PM P | code_carriers |  |
| #0991 | 2026-11-18 01:05:53 PM P | twinpath_short_long | ? |
| #0993 | 2026-11-18 01:11:42 PM P | keys_teeth_match |  |
| #0997 | 2026-11-18 01:18:11 PM P | artillery_volley | ? |
| #0998 | 2026-11-18 01:19:29 PM P | prism |  |
| #1007 | 2026-11-18 01:28:35 PM P | keys_teeth_match, clock_gear |  |
| #1019 | 2026-11-18 01:45:23 PM P | prism |  |
| #1034 | 2026-11-18 02:18:42 PM P | instruction_decode_execute |  😃😄🤗☺️💛💛💛 |
| #1036 | 2026-11-18 02:30:13 PM P | code_carriers |  vers |
| #1039 | 2026-11-18 02:37:22 PM P | instruction_decode_execute |  brai |
| #1042 | 2026-11-18 02:41:06 PM P | instruction_decode_execute |  |
| #1051 | 2026-11-18 03:00:58 PM P | instruction_decode_execute | . Wh |
| #1059 | 2026-11-18 03:19:13 PM P | instruction_decode_execute, code_carriers |  |
| #1073 | 2026-11-18 04:03:26 PM P | instruction_decode_execute |  |
| #1075 | 2026-11-18 04:06:36 PM P | instruction_decode_execute |  |
| #1096 | 2026-11-18 04:44:52 PM P | monitor_tamper |  😄 |
| #1134 | 2026-11-18 06:01:49 PM P | monitor_tamper |  b |
| #1143 | 2026-11-18 06:13:02 PM P | cpu_core |  |
| #1147 | 2026-11-18 06:16:07 PM P | cpu_core, code_carriers |  |
| #1153 | 2026-11-18 06:25:55 PM P | cpu_core | ? |
| #1159 | 2026-11-18 06:32:57 PM P | monitor_tamper |  |
| #1171 | 2026-11-18 06:52:59 PM P | cpu_core | ? |
| #1179 | 2026-11-18 07:05:37 PM P | holdgate |  |
| #1182 | 2026-11-18 07:10:52 PM P | keys_teeth_match, prism, light_pull_joint, artillery_volley | , |
| #1223 | 2026-11-18 08:41:28 PM P | cpu_core |  com |
| #1249 | 2026-11-18 10:00:14 PM P | opaque_deflect |  🥰 |
| | | instruction_decode_execute |. |
| | | instruction_decode_execute | Like the combine loop instructions for example |
| tag? | 2026-11-19 PT | cpu_core, keys_teeth_match | [, card@4526] f |
| | 2026-11-19 PT | light_overlap | (verbatim):  |
|  | 2026-11-19 PT | multi_laser_timed | (typed answer to BAs film-making card, the ideas):   |
| | 2026-11-20 PT | light_pull_joint | a |
| | 2026-11-20 PT | ioniz_semi | ? |
| | 2026-11-20 PT | rad_space |. |
| | 2026-11-20 PT | prism | |
| | 2026-11-20 PT | prism, rad_space | |
|  | 2026-11-20 PT | light_pull_joint |   |
| | 2026-11-20 PT | glass_crystal_quartz, converter, rad_space | mor |
| | 2026-11-20 PT | reinstate_split | ? |
| | 2026-11-20 PT | glass_crystal_quartz | |
| | 2026-11-20 PT | glass_crystal_quartz | p |
| | 2026-11-20 PT | glass_crystal_quartz | |
| | 2026-11-20 PT | glass_crystal_quartz | |
| | 2026-11-20 PT | rad_space | |
| | 2026-11-20 PT | car_mechanics | botto |
| | 2026-11-20 PT | car_mechanics | |
| tag? | 2026-11-20 PT | car_mechanics |  |
| tag? | 2026-11-20 PT | car_mechanics |  in |
| tag? | 2026-11-20 PT | car_mechanics |  |
| | 2026-11-20 PT | light_pull_joint | |
| | 2026-11-20 PT | car_mechanics | bull |
| | 2026-11-20 PT | car_mechanics | displ |
| | 2026-11-20 PT | cpu_core | |
| | 2026-11-20 PT | cpu_core | ? |
| | 2026-11-20 PT | monitor_tamper | Did the observer do well |
| | 2026-11-20 PT | monitor_tamper | The observer was the learning brain remember? |
| | 2026-11-20 08:14 PT | car_mechanics | |
| | 2026-11-20 08:55 PT | instruction_decode_execute | 🤔 |
| | 2026-11-20 08:56 PT | monitor_tamper | |
| | 2026-11-20 09:16 PT | cpu_core |. |
| | 2026-11-20 09:27 PT | cpu_core | |
| | 2026-11-20 09:30 PT | cpu_core | Perhaps multiple endless core box things 🤔 |
| | 2026-11-20 09:34 PT | light_pull_joint | t |
| | 2026-11-20 PT | car_mechanics | lightw |
| | 2026-11-19 PT | reinstate_split | |
| | 2026-11-19 PT | instruction_decode_execute | imp |
| | 2026-11-19 PT | instruction_decode_execute | |
| | 2026-11-19 PT | instruction_decode_execute | ? |
| | 2026-11-19 PT | glass_crystal_quartz, lens |. |
| | 2026-11-19 PT | cpu_core, instruction_decode_execute | everythin |
| | 2026-11-20 ~14:53 PT, la | glass_crystal_quartz | t |
|  | 2026-11-20 PT | prism |   |
| | 2026-11-20 PT | multi_laser_timed | ? |
| | 2026-11-20 PT | lens | 🤔 |
| | 2026-11-20 PT | car_mechanics | |
| | 2026-11-20 PT | keys_teeth_match | shoot |
| | 2026-11-20 PT | keys_teeth_match | |
|  | 2026-11-20 PT | artillery_volley |   |
| | 2026-11-20 PT | artillery_volley | |
| | 2026-11-20 PT | glass_crystal_quartz | Include magnify glass n concepts into step4 |
| | 2026-11-20 PT | instruction_decode_execute | |
| | 2026-11-20 | glass_crystal_quartz | ? |
| | 2026-11-20 PT | multi_laser_timed | I don't have laser pointer |
| | 2026-11-20 PT | glass_crystal_quartz | a0: ([-att0]. |
| | 2026-11-20 PT | instruction_decode_execute, prism | acros |
| | Fri Nov 20, 2026, 9:44 P | monitor_tamper | [RELAYED — exact main-chat wording was not on this executor and is not invented. Parent-agent relay of extension, recorded so the idea is not lost] Extend the Syldrun inventorship-preservation rule: the feed/hand-off of any AI-g |
| | Fri Nov 20, 2026, 9:57 P | monitor_tamper |, |
| | Sat Nov 21, 2026, 7:11 A | artillery_volley | Request (relayed) to run a focused, honest simulation of HPL1 (the conveyor-belt tray / volleys method) measuring how much it lifts BURST and PEAK bandwidth, not the steady-state worst case which is link/heat-gated; measured worst/mid/best |
| | Sat Nov 21, 2026, 7:26 A | converter, reinstate_split | conve |
| | Sat Nov 21, 2026, 7:28 A | converter | |
| | Sat Nov 21, 2026, 7:31 A | prism, converter | |
| | Sat Nov 21, 2026, 8:18 A | converter | fe |
| | Sat Nov 21, 2026, 8:19 A | converter | |
| | Sat Nov 21, 2026, 8:47 A | opaque_deflect | |
| | Sat Nov 21, 2026, 9:36 A | prism | |
|  | Sat Nov 21, 2026, 9:55 A | light_pull_joint, artillery_volley |   |
| | Sat Nov 21, 2026, 10:03 | reinstate_split |. |
| | Sat Nov 21, 2026, 10:19 | converter | |
| | Sat Nov 21, 2026, 11:03 | clock_gear, idle_on | ? |
| | Sat Nov 21, 2026, 11:07 | prism | |
|  | Sat Nov 21, 2026, 11:13  | converter |   |
| | Sat Nov 21, 2026, 11:42 | monitor_tamper |. |
| | Sat Nov 21, 2026, 12:15 | reinstate_split | what |
| | Sat Nov 21, 2026, 12:32 | keys_teeth_match | |
| | Sat Nov 21, 2026, 12:57 | instruction_decode_execute, monitor_tamper | thi |
| | | cpu_core, hypervisor_virtual |, |
| | | keys_teeth_match | everyt |
| | | cpu_core | reall |
| | | reinstate_split | containe |
| | | car_mechanics | en |
| | | cpu_core | |
|  |  | glass_crystal_quartz, multi_laser_timed |   |
| | | clock_gear | |
| | | clock_gear | |
| | | monitor_tamper | |
| | | hypervisor_virtual | ? |
| | | prism, converter | |
| | | multi_laser_timed, prism, ioniz_semi | outs |
| | | ioniz_semi | |
| | | multi_laser_timed, prism, ioniz_semi | the |
| | | ioniz_semi |, |
| | | multi_laser_timed, prism | bo |
| | | multi_laser_timed, ioniz_semi | hav |
|  |  | radio, diodes |   |
| | | multi_laser_timed, radio, ioniz_semi | a |
| | | twinpath_short_long | ? |
| | | holdgate | ? |
| | | holdgate | |
| | Sat Nov 21 2026, 10:09 P | holdgate, ioniz_semi | doo |
| | Sat Nov 21 2026, 10:14 P | prism | |
| | Sat Nov 21 2026, 10:22 P | multi_laser_timed, radio, ioniz_semi |. W |
|  | Sat Nov 21 2026, 10:50 P | ioniz_semi |   |
| | Sat Nov 21 2026, 11:18 P | glass_crystal_quartz, lens, code_carriers | th |
|  | Sat Nov 21 2026, 11:25 P | ioniz_semi |   |
| | Sat Nov 21 2026, 11:31 P | ioniz_semi | |
| | Sat Nov 21 2026, 11:45 P | twinpath_short_long | |
| | Sat Nov 21 2026, 11:48 P | twinpath_short_long | |
| | Sun Nov 22 2026, 12:01 A | multi_laser_timed, light_pull_joint | ? |
| | Sun Nov 22 2026, 12:04 A | ioniz_semi | |
| | Sun Nov 22 2026, 12:18 A | twinpath_short_long | d |
|  | Sun Nov 22 2026, 12:51 A | ioniz_semi |   |
| | | converter | ? |
| | | light_pull_joint | ? |
| | | multi_laser_timed, twinpath_short_long, prism, reinstate_split | poss |
| | | multi_laser_timed, prism |, pu |
| | Sun Nov 22 2026, 11:58 A | monitor_tamper | lane |
| | Sun Nov 22 2026, 12:00 P | light_pull_joint | |
|  | Sun Nov 22 2026, 12:33 P | converter |   🤔 |
| | Sun Nov 22 2026, 12:47 P | reinstate_split | |
| | Sun Nov 22 2026, 12:50 P | multi_laser_timed, pulses | |
| | | light_overlap, opaque_deflect, holdgate, adc_dac_serdes, ioniz_semi | co |
| | | light_overlap, twinpath_short_long, prism, converter, adc_dac_serdes, ioniz_semi | in |
| | | adc_dac_serdes |. Whic |
| | | instruction_decode_execute, adc_dac_serdes, clock_gear | som |
|  |  | analog, adc_dac_serdes, artillery_volley |   |
| | | artillery_volley |. |
| | | holdgate, converter, adc_dac_serdes | b |
| | | glass_crystal_quartz, prism, light_pull_joint | narro |
| | | glass_crystal_quartz, cpu_core, converter, adc_dac_serdes, larger_converter, lens, code_carriers | ha |
| | | cpu_core, converter, analog | hel |
| | | diodes, cpu_core, prism, converter, analog, lens | ana |
| | | converter | |
| | | adc_dac_serdes, hypervisor_virtual | c |
| | | adc_dac_serdes | Include adc which prob is already |
| | | diodes | 📱 |
| | | car_mechanics, keys_teeth_match, analog | princip |
| | | radio, holdgate, prism, converter | thing |
| | | cpu_core | e |
| | | glass_crystal_quartz, opaque_deflect, cpu_core, prism | stole |
| | | diodes, cpu_core, prism | |
| | | radio | e |
|  |  | multi_laser_timed |   |
| | | light_pull_joint | Would time magnets help or hurt |
| | | radio | |
| | | radio, cpu_core, converter, ioniz_semi | somet |
| | | cpu_core, converter, ioniz_semi | |
| | | radio | Plus radio waves |
| | | code_carriers | ? |
| | | monitor_tamper | |
| | | cpu_core, monitor_tamper | w |
| | | artillery_volley | artill |
| | Sun Nov 22 2026, about 9 | keys_teeth_match | ? |
| | Sun Nov 22 2026, 10:35 P | cpu_core, converter, code_carriers | 🤔 |
| | Sun Nov 22 2026, 10:41 P | artillery_volley |. |
| | Sun Nov 22 2026, 10:46 P | adc_dac_serdes, code_carriers | crea |
| | Sun Nov 22 2026, 10:52 P | code_carriers |. |
| | Sun Nov 22 2026, 11:00 P | artillery_volley | on |
|  | Mon Nov 23 2026, 11:27 P | multi_laser_timed |   |
| | Mon Nov 23 2026, 11:31 P | prism | Prism optic maybe? |
| | Mon Nov 23 2026, 11:44 P | multi_laser_timed, diodes, prism | couplin |
| | Tue Nov 24 2026, 12:17 A | ioniz_semi | constric |
| | Tue Nov 24 2026, 12:22 A | car_mechanics | [INGEST NOTE — typo-accurate full verbatim was not in the words master at this ingest. Parent relay: where provided no real dimension, size them — optimize dimensions of the shapes across the smallest-to-largest scale range using public engi |
|  | Tue Nov 24 2026, 12:36 A | glass_crystal_quartz |   |
| | | multi_laser_timed, radio, prism, adc_dac_serdes, ioniz_semi | ca |
| | | radio, prism | st |
| | Tue Nov 24 2026, about 4 | cpu_core, converter | |
| | Tue Nov 24 2026, about 1 | cpu_core, converter | illustra |
| | Tue Nov 24 2026, about 1 | light_overlap, glass_crystal_quartz, multi_laser_timed, radio, opaque_deflect, diodes, car_mechanics, cpu_core, converter | s |

Method: every message was scanned with the topic lexicon (topics.py); the key messages (about 70) were also read in full. Messages without these topics are chat, instructions or other tracks, already covered by the ALL registry.