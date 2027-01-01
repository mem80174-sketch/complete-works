# HyperIDs: the medium that computes, its partners, and the crystal comparison

Baseline for compute: NVIDIA B200, 4,500 TFLOPS dense FP8 at 1,000 W (4.5 TFLOPS per watt, 222 fJ per operation), 180 GB of HBM3E at 7.7 TB/s. For density: a DGX B200 server, 8 GPUs in 192 litres at 14.3 kW, about 187 TFLOPS and 7.5 GB per litre.
System load: 424 W wall input on the hex game console core (5,773 mm2) and the all-in-one display slab (0.274 m2), 10 mm layer cooled on both faces.

Checks: the power chain reproduces the filed normal figures (70.4 W by light, 196.9 W with 80 percent of module power wired, 357.6 W fully wired). The conduction cell matches the closed form and balances energy to better than 1e-13, and doubling the grid changes it by under 0.01 percent. LightGate gel hold time reproduces the filed 0.85 ns.

## 1. The medium itself stores and computes

the core idea is that the fluid or substance is the memory, GPU, CPU and rack. Each candidate is scored from published data for the closest real device, with local wiring energy included. Two readings are given: analog in-memory (one switch per operation) and digital (100 switches per 8-bit operation). These are device-level ceilings. Readout electronics and control are not included, so a built system would do worse. Per-litre figures assume an ideally stacked medium and compare it with a whole server, so they flatter the medium. The honest system anchor is a published memristor compute-in-memory chip (Nature 2025), which reaches 28.6 to 40.9 TFLOPS per watt, 6 to 9 times the B200, but holds only 64 Mb on chip.

Break-even: 222 fJ per operation at the wall, and 187 TFLOPS per litre.

- D1 polymer diode-network gel. Filed middle case (mobility 1, 3 um): 90 ns switching, 93 times the B200 per watt if analog, 0.93 times if digital. Published organic filament synapse (50 nm, 115 ns, 32 states, retention 1e6 s, 1 kb array, with 1.23 fJ taken from a second paper): 167 times analog, 1.7 times digital. Organic electrochemical transistor (26 kHz, about 10 pJ): 0.02 times. Flexible organic transistor at 40 MHz: 0.5 times analog. Outcome: depends on an unmeasured property. Published organic devices reach the break-even only in the analog reading or at the best filament device, and only at device level. If system overhead is 100 times the device energy, the best case falls to 1.7 times.
- D2 micro-diode fluid held in traps and cup stacks. 5 um elements: 59 times analog, 0.6 times digital. 18 um elements, the size placed by fluidic assembly in Nature 2026: 6.5 times analog, 0.06 times digital. A 1 Mohm contact slows a 5 um element from 31 ps to 28 ns, so the traps and cups matter. Outcome: depends on an unmeasured property. Diodes alone store nothing.
- Diode-only logic. A chain of passive diodes loses a forward drop per stage and has no gain, so at 1 V the signal dies after 1 to 4 stages. A working diode medium needs a gain element or an in-memory analog scheme.
- D3 superconducting fabric at 4 K. RSFQ 8-bit operation at about 1 fJ: 0.6 times the B200 with a large 360 W per W cooler, 0.03 times with a small 7,700 W per W cooler. AQFP 8-bit adder at 12 aJ: 51 times with the large cooler, 2.4 times with the small one. Memory is about 0.13 times the B200 server per litre, before counting the cryostat. Break-even is 0.62 fJ per operation with the large cooler. Outcome: mixed. AQFP-class logic can win per watt; memory density loses.
- Other candidate media are reported in the private result.

## 2. Named partners modeled with the HyperID system

- LightGate. A gel loop holds light 0.85 ns, about 40 bits at 50 Gb/s. With a published 3 ns switch it keeps 1.6 percent per event; with a 100 ps switch, 49 percent. A silicon nitride loop holds 224 ns and keeps 54 percent. Used to redirect stray light, LightGate returns up to about 7.7 W to light-powered modules. Outcome: mixed. Useful as a short buffer in silicon nitride; the gel loop needs a switch near 100 ps.
- Golden-ratio timing. Two pulse trains at the golden ratio coincide 2 percent of the time, the same as root 2 or random jitter, against 20 to 50 percent for simple ratios. When routes are added one at a time, golden spacing keeps the worst gap at 0.47 of the ideal, against 0.53 for a bit-reversed sequence, 0.06 for fixed steps and 0.008 for random. Outcome: matches standard practice. It avoids the clashes of simple ratios and sits close to other well-spread schedules.
- Split-path readout. A 1 percent tap costs 0.044 dB on the main path.
- Probe stack inside the medium. Light resolves about 0.6 um. Shot noise limits a measured shift to 1.4 fm at 1 mW and 1 Hz. A 1 mK change over 1 mm of fluid shifts the path about 0.4 nm. Outcome: depends on an unmeasured property. Picometre shifts are plausible with tight temperature control; attometre mapping is far below what light reaches here.
- Air-gap computer. A commercial isolator plus a three-bounce dark trap gives 91 to 111 dB reverse isolation for 0.4 to 0.6 dB loss, 10 to 15 percent more energy on that entry link. Outcome: matches standard practice for a one-way optical entry.
- Self-refilling lanes. In FC-40, switching lane width saves 2 percent of pump power on an even varying load. On a moving hot spot it saves 0 to 9 percent against a zone valve and 63 to 74 percent against a uniform plate. A shear-thinning gel widens the flow range fourfold. Outcome: mixed, small gains.
- Chaos cooling. At equal pump power, a 27 percent heat gain with a 27 percent friction cost changes water from 3.65 to 3.75 K and FC-40 from 22.0 to 20.8 K. Published chaotic enhancement is mostly measured above Reynolds number 200, and these channels run at 40 to 180, so the data does not reach this case. Curved data paths add 22 to 255 fJ per bit on a 10 mm hop. Outcome: depends on an unmeasured property.
- 4 K quantum computer. Fluorocarbons, oils and water gels freeze at 4 K; only helium stays liquid. A 1.5 W cold stage can host about 1,500 TFLOPS of RSFQ-class logic, but the cooler costs about 7,700 W per W, so that is 0.13 TFLOPS per wall watt. Sorting emitters by color before pairing cuts the color gap between partners from 1.1 to 0.002 standard deviations. AQFP-class logic reaches 10.9 TFLOPS per wall watt at device level. Outcome: mixed. Color pairing helps; RSFQ and CMOS at 4 K lose, AQFP-class logic could win per watt.
- Syldrun control layer. Lookahead power gating and pre-cooling across 16 module groups cuts energy per unit of work by 4 percent against a slow reactive controller and is about even with a fast one. The gain disappears when the controller draws about 2 W against the fast baseline or about 10 W against the slow one. Outcome: about even with a good modern controller.
- Super cable: fully wired power delivers 357.6 W, 161 W more than the filed 80 percent fix.
- Recapture and reuse: about 1.3 W from thermoelectric recovery and up to 8.8 W from stray light on the light-powered version.
- HoldGate: firing only on change cuts optical link energy from 6.3 to 3.8 pJ per bit at a 20 percent change rate.
- Tamper-protected potted cores: a 100 um coat adds 0.1 to 2 K.
- Four-mode computing: a quarter-compute fill gives 402 TFLOPS and about 445 GB.
- Flood, empty and seal: gravity circulation gives about 22 Pa of head over 0.1 m.
- Security hooks: a 5 percent fallback plane costs 5 percent of throughput.
- Color-coded optical core: 400 Gb/s per guide with 8 colors and 1.6 Tb/s with 32, at 50 Gb/s each.
- H-tree superlink: a ladder manifold whose header resistance is a tenth of a branch leaves its weakest branch 22 percent short of the mean; equal-length H-tree branches remove that.
- Crystal hyperlink: bridged crystal units give 1,636 TFLOPS with 2 mm bridges and 1,588 with 20 mm.
- Liquid cooling fin block: at the same 0.68 W pump, 100 to 400 um fin gaps give 2 to 5 K, before header losses.
- Cone intake: a 77 K superconducting intake saves the 5.9 W cable loss only if its cryostat load stays under about 0.4 W.
- Rack-edge storage: avoiding half the cable loss returns 3 W.
- Multi-lane signal paths: halving a 10 mm route adds 0.8 percent throughput.
- Material regions: a thin lined metal vessel wall runs 23.5 K against 31 K for silica.
- Tiny BA seed: boron arsenide spreads a 1 mm2 hot spot at 0.11 K per W, against 0.36 for copper and 0.07 for diamond.
- Heat-activated split cells: 70 C waste heat has a Carnot limit of 56 W.
- Meteorite-style interlocking layers: joints of 10 to 200 mm2K/W add 0.4 to 7.3 K.
- Hybrid battery and capacitor store: 0.2 kg heavier for a 1 hour run with 2x bursts; half the mass (1.7 against 3.4 kg) for a 6 minute run with 4x bursts.
- Fuel and power mixes: battery is lightest for 1 hour (1.7 kg); a fuel cell hybrid is 10 kg for 100 hours against 14 kg for diesel and 170 kg for battery.
- Combined latest module system (super cable, GEM graphite, three-tier links, 5 percent security fallback, 0.5 W control layer): 1,496 TFLOPS, 3.52 per wall watt, 60 GB, 13.9 K.

## 3. Crystal alone, HyperID alone, and mixed

Same B200-class silicon, same 424 W, console core. Half of memory traffic crosses between modules.

| Version | TFLOPS | TFLOPS per wall W | Memory GB | Rise K |
|---|---|---|---|---|
| Baseline 2.5D package | 1,606 | 3.79 | 64 | 11.3 |
| Crystal alone | 1,654 | 3.90 | 66 | 10.5 |
| HyperID modules, fully wired, copper links | 1,591 | 3.75 | 64 | 13.9 |
| HyperID modules, fully wired, optical links | 1,346 | 3.17 | 54 | 13.9 |
| HyperID modules, filed 80 percent wired | 740 | 1.75 | 30 | 13.9 |
| HyperID modules, light powered | 263 | 0.62 | 11 | 11.6 |
| Mixed, copper between units | 1,631 | 3.84 | 65 | 29.2 |
| Mixed, optical between units | 1,380 | 3.25 | 55 | 29.2 |

Crystal alone is about 3 percent ahead of the baseline because hybrid bonds replace the memory interface. Mixed sits between crystal alone and HyperID alone and runs warmer, so mixing does not beat crystal alone. Crystal also packs the same silicon into about a seventeenth of the volume of dispersed modules. HyperID as the computing medium itself is in section 1.

## 4. Standalone vessel, GEM and interconnect

- Standalone vessel. A 1 litre vessel of FC-40 with a cooling jacket. Still liquid with natural convection rises 56 K. Vortex circulation at 1,200 rpm brings that to 31 K for 0.3 W of stirring, and 2,400 rpm to 24 K for 2.4 W. So the vortex does remove heat through the jacket. With wired modules the vessel gives 1,589 TFLOPS against 1,606 for an immersion blade; light powered, 262. Radio heating in FC-40 at 1 kV/m is 0.08 W per litre at 2.45 GHz and 0.0002 W at 5.82 MHz. Outcome: about even with an immersion blade when wired; loses when light powered.
- GEM carrying HyperIDs. Close graphite (100 um at 1.12 mm) holds the core rise to 3.9 K before coolant warming. Fully wired it gives 1,591 TFLOPS; with the filed 80 percent fix 875; light powered 311. The filed 1 mm graphite at 5 percent means a 20 mm pitch, and that only cuts 154 K to 145 K because heat must cross 10 mm of gel. The same 5 percent at 1 mm pitch gives 3.6 K.
- GEM hybrid. With diamond or SiC, a 100 um layer adds 0.02 K or less. As gel, 4 to 12 K.
- Three-tier interconnect. Copper now includes the 250 fJ interface: 314 fJ at 1.3 mm, 780 fJ at 10 mm. Commercial optics win only past 123 mm; 2 pJ wireless past 33 mm; the assumed 400 fJ optics past 3.2 mm. Across a mix of hops, the three-tier choice adds 0.2 percent throughput with commercial parts and 0.8 percent with the assumed optics. Compact payloads halve link energy at 8 bits against 16, on any link.
- Circulation. FC-40 through 1 mm modules holds 10 K on the core for 0.19 W of pumping. Gas with graphite works on the slab; through-thickness air flow needs about 840 L/min.
- Light-weight carrier cuts carrier mass share from 50 to 5 to 9 percent.

## Combinations
42 combinations modeled (34 public, 8 private). 93 owed (62 public, 31 private). 52 out with item reasons. 26 pairings owed by earlier batches are listed in COMBOS-DONE.csv. Catalog items, knobs and picks are grouped in catalog-and-knob-screen.csv; most of those are owed. The lookup check passes on combination-screen.csv for both HyperID dossiers.

## Limits
Device-level media figures exclude periphery. Silicon efficiency is assumed equal across architectures. Memory is scaled with compute power. The vessel uses a stirred-tank correlation. The further partners in more_partners.py are first-order estimates with assumed class values. No cost data. Nothing built or measured.
