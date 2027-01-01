# GAP-LIST-: what the filed packets do not cover (crystal unit + everything since)

Written (America/Los_Angeles). Read-only audit of the 32 filed applications. Nothing filed, sent or paid.

## Result
- **Covered already:** 18 entries are covered by filed text, and 21 more are covered in general wording only. The filed coverage includes:
  - the GPU-v5 partial (4866) and the-GPU concept (4958)
  - spare cores (PICK265), the raster pipeline and the cube floorplan
  - hybrid bonds and dimples
  - louvered / wavy plates and the prism spacer
  - rack pads + wrap (approved claims)
  - the converter pair, SUPERUNIT / RACKLINK, the H-tree and Syldrun
  - W2 (K4 super path) and W7 (diodes)
  - the catch-net packing (K7)
- **Not covered (NEW): 49 entries.** The main ones:
  - **all altermagnet uses** (no filed text mentions altermagnets, CrSb or MnTe)
  - the crystal single unit as one unit
  - the hex-capsule body
  - pimples and dimple+pimple
  - the gelled water cube burst buffer
  - multi-side power through the rack pads
  - the detailed GPU block design and the ladder with on/off options
  - wide-and-slow reinvest
  - the assembly method and the 16 drawings
- **All NEW and GENERAL civilian entries are now in PN-9A (JX-PPA-037)**, a draft that is not filed. The exceptions are the two failed items and the two public options listed in the ledger.
- **Held for counsel (not in PN-9A):** 5 entries.
  - A08: altermagnet next to qubits (quantum screen)
  - A10: altermagnet cache for CUDA W2 (CUDA is on hold)
  - G04: the wafer-scale P-max crystal (conservative)
  - A09 and G03: sealed military and nuclear entries

## After PN-9A is filed
- **Remaining gaps in civilian items: none**, apart from the two items the sims failed (kept out on purpose).
- **Still open (needs_sim / needs_bench):**
  - CoPoS panel crystal PF
  - superunit link losses
  - converter efficiency
  - field failure rate
  - W2 / W7 figures
  - pure altermagnet read margin
  - CrSb film readout at temperature

## Gap list
| ID | Item | Status | Goes in |
|---|---|---|---|
| A01 | Altermagnet hybrid hold layer in stores / towers (AM reference, FM free layer) HAMMEM1 | NEW | PN-9A §7.9, claim 11 |
| A02 | Altermagnet power-off idle state hold, chosen per block vs idle-on (#125) HAMLOGIC1 | NEW | PN-9A §7.9, claim 10 |
| A03 | Field-robust altermagnet event record for the controller (civil) HAMSYL1 | NEW | PN-9A §7.9, claim 12 |
| A04 | Altermagnet field-robust sensors, incl. inside motors/maglev as sensor only HAMSENSE1 | NEW | PN-9A §7.9, claim 13 |
| A05 | Altermagnet heat-flux (Nernst) sensor feeding cooling timing; trickle to stores HAMCONV1 | NEW | PN-9A §7.9, claim 13 |
| A06 | CrSb on hot side; MnTe cooled side only; Mn5Si3 cryo; KV2Se2O pending; RuO2 last HAMMAT1 | NEW | PN-9A §7.16 (qubit-side placement held) |
| A07 | Altermagnet THz link inside RACKLINK HAMLINK1 | NEW | kept out (failed; research mode only) |
| A08 | Altermagnet next to qubits HAMQUBIT1 | HELD | HELD for counsel (quantum screen, as PN-8H) |
| A09 | Altermagnet nuclear-instrument records / military records / signature | SEALED | SEALED (B1-B4, C1-C4) |
| A10 | Altermagnet cache for CUDA W2 HAMCUDA1 | HELD | HELD (CUDA on hold by the word) |
| A11 | Altermagnet motors / shields replacement HAMMOTOR1/HAMSHIELD1 | NEW | kept out (failed) |
| B01 | One-unit package keeps chip-to-chip messages inside (1.04/1.17/1.50x decode) | GENERAL | PN-9A §7.10, claim 16 |
| B03 | One package or 3D stack, never one die (1.9-33x cost) | NEW | PN-9A §7.12 (rule) |
| B04 | Package skin h 3,500-12,500 W/m2K | NEW | PN-9A §7.3 data |
| C03 | Detailed GPU block design: units, MAC/unit, clocks, SRAM, LLC, floorplan per T1-T4 x C/M/P | NEW | PN-9A §7.12 |
| C04 | Package options PK0-PK9 (board / 2.5D / hybrid / stack / capsule tube / wafer-scale) | GENERAL | PN-9A §7.12 (wafer-scale P-max held) |
| C06 | Wide-and-slow reinvest of saved watts (1.15-1.28x perf/W) | NEW | PN-9A §7.13, claim 15 |
| C07 | HoldGate electrical hold inside the stack (0.4-3.4 %) | GENERAL | PPA-17 / PN-8A; arrangement in PN-9A |
| C08 | Light only beyond 7.5-11 mm crossover; copper bonds inside stack | NEW | PN-9A §7.5 |
| C10 | Cold coolant / freezer-enhanced (2.5-7.5 %) | GENERAL | PN-8BC (#34); arrangement PN-9A |
| C11 | P run harder: 4-8 layers to 2.4 GHz, designed delivery caps | NEW | PN-9A §7.13 (sustained+burst; >8.8 kW sustained not claimed) |
| C15 | CPU core chiplet in the unit (#214; #36 qubit part held) | GENERAL | PN-8D (#214); #36 in held PN-8H |
| D01 | Crystal single unit: one sealed unit, modular inside, all parts combined | NEW | PN-9A §7.1, claim 1 |
| D02 | Hex body | GENERAL | PPA-16 (#265 chambers), PN-8E1 4820; body use PN-9A |
| D03 | Hex-capsule body with domed coolant caps | NEW | PN-9A §7.2, claim 1 |
| D04 | Hollow coolant core 5-15 % (coolant distance -57 % at 5 %) | GENERAL | PN-8BC 5820 (lattice); body core PN-9A claim 2 |
| D05 | Capsule / square / triangle / rhombus / circle kept as lesser shapes | GENERAL | PPA-FS-C/PPA-16; listed PN-9A |
| D07 | Pimples (protrusions) and dimple+pimple in hottest layers | NEW | PN-9A §7.3, claim 3 |
| D09 | Grooves in silicon; rifling in metal feed tubes | GENERAL | rifling in PPA-6/20C etc.; grooves new; PN-9A claim 4 |
| D10 | Ducts: round tubes (feeds), slot tunnels between layers, deep 8:1 channels | GENERAL | PN-8A K3 pipes; ducts in unit PN-9A claim 2 |
| D11 | Equal-length (H-tree) coolant manifold rooted at a ring around the hollow core | GENERAL | PPA-19 (#286 power and path); coolant use PN-9A claim 2 |
| D12 | Non-stick (slip) feed walls (pump -10 to -30 %) | GENERAL | PPA-20B (non-stick fill); feeds PN-9A claim 4 |
| D13 | Lightly gelled water cube burst buffer (cap, base pocket, pad, clip-on) | NEW | PN-9A §7.4, claim 5 |
| D14 | Prism out + reverse prism in, both; colour IDs | GENERAL | PPA-FS-A (#19), PPA-17 (#96), PN-8A; placement PN-9A claim 6 |
| D15 | PIN photodiode catch points + monitor PINs | GENERAL | PN-8D 8.41 (#218); catch-point use PN-9A claim 6 |
| D16 | Clear medium: glass / fused silica (C), silicon nitride (M/P) | GENERAL | PPA-2/20A; PN-9A §7.16 |
| D22 | Two-phase / HIMMERS1 / ice store above unit | GENERAL | PPA-2/20A etc. |
| E01 | Power entry from several sides through the rack pads | NEW | PN-9A §7.7, claim 8 |
| E02 | Power converters in the base under the stack | GENERAL | #11 base PPA-16; vertical feed PN-9A claim 8 |
| E04 | Backside power on die (public PowerVia-class) | NEW | PN-9A mentions as known option; not claimed |
| E05 | Higher-voltage input (48 V / facility) | NEW | PN-9A mentions as option; not claimed |
| E06 | Memory-cooling layer with tunnels between logic and memory + hollow core | GENERAL | PPA-20A numeral 200 (cooling layer between towers and processor); tunnel+core PN-9A claim 7 |
| E07 | Pre-tested sub-stacks + 1-2 spare units + controller map-out | GENERAL | PN-8E1 4942 (spare stem modules), 5937; unit form PN-9A claim 9 |
| E08 | Package-size options: 9.5-reticle, 14-reticle, superunit of crystals | GENERAL | superunit filed PPA-16; sizes in PN-9A; wafer-scale held |
| E09 | Gel burst turbo: +10 % power for 4.6-46 s | NEW | PN-9A claim 5 |
| G01 | One build-chain ladder, step 0 to superunit; lower rungs stay buyer options | GENERAL | filed packets state "every lesser tier stays a selectable option"; ladder itself PN-9A claim 14 |
| G02 | On/off option matrix per rung | NEW | PN-9A claim 15 |
| G03 | Military-specific variants (robust, secure-domain); nuclear instrument compute | SEALED | SEALED; HELD for counsel |
| G04 | Wafer-scale crystal P-max (43-47 kW) | HELD | HELD for counsel (conservative export / secrecy screen) |
| S01 | Pre-test sub-stacks | NEW | PN-9A §7.15, claim 18 |
| S02 | Bond logic layers with tunnel layers | NEW | PN-9A §7.15, claim 18 |
| S03 | Bond memory-cooling layer and memory | NEW | PN-9A §7.15, claim 18 |
| S04 | Mount on base with converters and core chiplet | NEW | PN-9A §7.15, claim 18 |
| S05 | Attach edge optics block | NEW | PN-9A §7.15, claim 18 |
| S06 | Fit domed caps with gel cubes | NEW | PN-9A §7.15, claim 18 |
| S07 | Connect manifold and non-stick feeds | NEW | PN-9A §7.15, claim 18 |
| S08 | Fit rack pads and wrap | NEW | PN-9A §7.15, claim 18 |
| S09 | Burn-in and map spares | NEW | PN-9A §7.15, claim 18 |
| S10 | Insert in rack via superlink | NEW | PN-9A §7.15, claim 18 |
| DR01-DR16 | 16 drawing sheets | NEW | PN-9A drawings |
