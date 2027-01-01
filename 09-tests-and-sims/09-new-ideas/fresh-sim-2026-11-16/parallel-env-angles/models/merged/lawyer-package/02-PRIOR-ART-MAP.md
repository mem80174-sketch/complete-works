# 02 — Prior-art map (refreshed 16 Nov 2026), PRIVATE
*Draft for attorney review, not legal advice. This is not a professional freedom-to-operate or patentability search; counsel should order one. Builds on CHECK-2026-11-16.md tables A1–D4.*

Legend: ● discloses the element, ◐ partial / similar, ○ not found in what we read. Column abbreviations:
- **Opt-data:** optical inter-die data in a stack
- **Base-src:** source at the base firing upward
- **0/1 split:** prism splits 0/1 onto unequal paths
- **Freq→short:** the more-frequent value goes on the shorter path
- **Latch:** top latching storage that holds until changed + deskews
- **λ/layer:** a colour per layer
- **Gate:** laser gating on transitions
- **Cool:** cooling in the stack / optics through coolant

| Ref | What it is | Opt-data | Base-src | 0/1 split | Freq→short | Latch | λ/layer | Gate | Cool | Threat to |
|---|---|---|---|---|---|---|---|---|---|---|
| **Samsung US9449653B2** | Free-space optical vias through a stack, wavelength per layer, photodetector per layer | ● | ◐ | ○ | ○ | ○ | ● | ○ | ○ | **Closest.** Kills any claim to "optical data + colour per layer" alone |
| **IBM US9748218B1** (Emma) | Optical-only data between stacked dies; power/ground electrical; coolant in the gap; LEDs; 400–500 µm pitch | ● | ◐ | ○ | ○ | ○ | ○ | ○ | ● | Kills "light replaces TSVs, power stays electrical" alone and "coolant in the gap" alone |
| **Microsoft US20250284075A1** (+US20230422435A1 / US12219734B2) | Fluidic channels used as optical waveguides in a chip stack; **final rejection mailed 5 Nov 2026** (pending, may narrow) | ◐ | ○ | ○ | ○ | ○ | ○ | ○ | ● | Light *through* coolant. We distinguish with a sealed pillar where light never enters the fluid |
| **Bell Labs US4236256A** | Transition-encoded optical receiver driving an SR flip-flop | ◐ | ○ | ○ | ○ | ◐ | ○ | ◐ | ○ | Old (expired), but kills "latch toggled by optical transitions" alone |
| **EcoLaser** (ISLPED 2014) | Adaptive laser power gating for on-chip photonic networks | ◐ | ○ | ○ | ○ | ○ | ○ | ● | ○ | Kills "laser gating to save power" alone; ours is tied to latch state + transitions |
| **Broadcom US20150023660A1** | Laser/driver power control by data activity | ○ | ○ | ○ | ○ | ○ | ○ | ◐ | ○ | Same as EcoLaser |
| **AMD US9331053B2** | Phase-change-material pockets for transient chip heat | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ◐ | PCM embodiments only |
| **Micron US11152333B2 / US11915997B2** | Thermal structures in memory stacks | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ◐ | Cooling dependents only |
| **US2026/0276921 / EP4823313** | Optics above an HBM stack with a cooling die; claim 16 flow control | ◐ | ○ | ○ | ○ | ○ | ○ | ○ | ● | **Threat to activity-driven cooling.** Our version must be tied to the gating/latch activity signal |
| **Lightmatter US11367711B2** | Photonic interposer | ● | ○ | ○ | ○ | ○ | ◐ | ○ | ○ | Optical-interposer placement |
| **WO2025207532A1** | Flagged by refresh search as related stacked-optics art; full text NOT read, contents unverified | ◐ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | Counsel to read in full |
| **US20130202292A1, US11509260** | Optical power recapture/recycling | ○ | ○ | ○ | ○ | ○ | ○ | ◐ | ○ | Heat/light reuse dependents |
| **Ayar US11700068B2; Celestial US12737118B2; US20250355171A1; US20250258606A1** | Optical I/O chiplets / photonic fabric | ● | ○ | ○ | ○ | ○ | ● | ○ | ○ | Placement beside the GPU |
| **Freescale US9094135B2; IBM US2011/0205708** | Die-stack optical / thermal | ◐ | ○ | ○ | ○ | ○ | ○ | ○ | ◐ | Background |
| **Bus-invert coding** (Stan & Burleson 1995) | Flip flag to cut transitions | ○ | ○ | ○ | ◐ | ○ | ○ | ○ | ○ | Do not claim the flip flag alone (already in CONCEPT §12.1 note) |
| **Werner et al., MEMSYS 2019** | 3D photonics for deep DRAM stacks (abstract only read) | ● | ◐ | ○ | ○ | ○ | ◐ | ○ | ○ | Counsel to read in full |
| **Bakir (Georgia Tech); IBM interlayer cooling; TSMC 14.6 W/mm² demo** | Microfluidic / pin-fin interlayer cooling with TSVs through fins | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ● | Cooling layer alone is old; only claim it in combination |
| **arXiv 2603.21576 "PRISM"** | Unrelated TFLN photonics paper using the name "PRISM" | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | **No technical threat; name/trademark clash.** Do not use "PRISM" as the product mark without a trademark search; use it as a project codename only |

## What survives (novelty / non-obviousness hooks)
None of the references read so far combines **(1) a splitter that sends data bits onto two unequal optical paths by value, (2) assignment of the more-frequent value to the shorter path, and (3) a top latching store that holds until changed and absorbs the path skew.** That combination is the (§3, 6:31–7:27 PM, 12 Nov 2026) and should be in every independent claim, written functionally. Gating that is *coordinated with the latch state* (emit only when the next bit differs from the latched bit) is the strongest second hook.

**Weak alone (keep as dependents only):** colour per layer (Samsung); coolant gap (IBM); light through coolant (Microsoft); gating for power (EcoLaser); flip flag (bus-invert); cooling dies (Bakir/IBM/EP4823313); tier ordering and lineup levels (business choices, probably not patentable).

**Biggest uncertainty:** how an examiner reads "value-dependent path" against ordinary optical on-off keying with delay lines. Define the term clearly and keep the latch/deskew in the independent claims.
