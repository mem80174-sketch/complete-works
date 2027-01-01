# 010 Super cable and Superunit (#264, #265)

## Versions retained

- Everything as one unit (to).
- Full-volume packed paths with optical entry and exit ports (to).
- Stripped thick cable with no store or feed and chamber couplings.
- Inflating and constricting cable with fins, linings, magnet strips and fills.
- All-in-one super cable with a large outside version and smaller inside versions.
- Superunit with rack boards wrapped around the cable and short light and radio links (to).
- Dec 13 and 14: super cable in the console, controllers and display, with dual DC inlets (to).
- Standalone super cable that ties into other systems.

## Latest complete design

Purpose: carry power and data in one chambered cable with fewer stages, and build computing equipment around that cable instead of in racks.

Super cable:
- A large outside chamber cable runs from the power supply to an energy door. Smaller inside chamber cables run from the door to the parts. No separate store or feed, though a buffer may be kept.
- Chambers between path sections, shaped to fit, joined by arm-bracer couplings or fused joints.
- Inside one jacket: power chambers, prism optical cable with radio, SerDes, DAC and ADC. Superconductor and semiconductor chambers may be mixed. Incoming and outgoing energy share the cable.
- Carrier paths packed full in cup groups, with optical entry and exit ports.
- Optional inflating and constricting sections, material-selected fins or linings, magnet strips run by the control layer, thermal jackets, and fluid, gel or paste fills.
- Joints: frayed or spread ends, split ports, snap-in or screw-on retention, radio priming pin.

Superunit:
- Rack boards, from interposer up to the whole rack, wrap around the cable and chambers. Radial channels reach outer rings.
- Chamber shapes chosen per enclosure; superunits pile into containers, cases, rooms, wall units and flood or gel enclosures.
- Short light and radio links, or solid links, from the board to the parts.

Standalone version (Dec 14): outside AC-to-DC supply, isolated DC, optical and SerDes, and coolant or self-healing chambers, keyed energy door, inside distribution ports and a smart coupler controller.

Display and console use: outside converter, video and power on one cable, dual DC inlets on two-sided screens, freed space used mainly for cooling.

Tiers: commercial, government or fieldable, and private configurations (T/16); C, M and P (T/19); Tier C, M and P with two options each (T/51).

Works with: Cone intake, Multi-lane signal paths, Rack-edge storage, Material regions and rack frame, Control layer, Flood, empty and seal enclosures, Color-coded optical processor core, H-tree superlink, Crystal unit, Hex game console, All-in-one display, Hex-lock wheel and quick-click hub.

## What is in the filed text

- Filing of 11/24/2026 (64/205,358), T/16.txt:82-169: Summary of all eleven elements.
- Filing of 11/24/2026 (64/205,358), T/16.txt:263-338: Full-volume packed paths and optical ports.
- Filing of 11/24/2026 (64/205,358), T/16.txt:339-474: Stripped cable, inflating and constricting sections, chamber chain, fins, linings, strips, fills and joint options.
- Filing of 11/24/2026 (64/205,358), T/16.txt:475-515: All-in-one super cable and control-layer operations.
- Filing of 11/24/2026 (64/205,358), T/16.txt:516-595: Materials, scale, cases, configurations and combinations.
- Filing of 11/24/2026 (64/205,358), T/16.txt:596-747: Superunit, packing table and short light and radio links.
- Filing of 11/24/2026 (64/205,358), T/16.txt:748-997: Claims 1 to 59.
- Filing of 11/23/2026 (64/205,061), T/09.txt:224-246: Earlier cable media and joints, including frayed ends.
- Filing of 11/30/2026 (64/209,170), T/19.txt:1556-1881: Parts table, assembly order and tier labels.
- Filing of 12/14/2026 (64/219,979), T/37.txt:2133-2165: Cable family and dual DC inlets on the display.
- Filing of 12/14/2026 (64/219,979), T/37.txt:3948-4187: Super cable and superunit in the console and display filing.
- Filing of 12/19/2026 (64/224,720), T/42.txt:363-404: Standalone super cable.
- Filing of 12/21/2026 (64/225,569), T/51.txt:678-749: Corrective follow-on parts table, tiers and assembly.


## Missing or altered

- The corrective follow-on (T/51.txt:678-749) uses a generic template: its assembly step 4 connects harnesses to the controller (812), which its own parts table lists as a chamber seal. It leaves out the superunit. 
- T/42.txt:363-404 calls the best mode a four-chamber cable but names only three chambers. 
- The superconducting chamber dropped as LP4E stays in the console filing description only as an option where a cold source exists (T/37.txt:4119-4146). rejected this optional design choice at console size.
- T/19.txt:1556-1881 keeps optional design choice notes and lists unmatched numerals. The Dec 20 corrective follow-on for the parts-list filing (T/51.txt:939-1009) says it resolves 34 unmatched numerals but instead lists a generic set of parts such as a spine, actuator and motion control hub. 
- No measured dimensions for the cable were filed in T/16. 

## Assumed values (not measured)

- Given value: Four carriers with one on top as the starting group; dual DC inlets, one on each side.
- Assumed value: The packing and distance figures and the container table in T/16.txt:596-747, the 13 and 24 dB link figures, the wavelength and radio band examples, the 48 V and 60 V limits and heat figures in T/42, and the modeled console figures in T/37.

## Parts, assembly and drawings

Parts and assembly: T/19.txt:1556-1881, T/42.txt:363-404, T/51.txt:678-749.

## Scope note

Read all 126 rows tagged to this entry in the source map, searched all rows for cable, super cable, superunit, chamber, frayed and rack board, and checked ALL-tagged design changes. Quoted 70 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 519), (row 2406), (row 2407), (row 2408), (row 2777), (row 2780), (row 2781), (row 2784), (row 2785), (row 2788), (row 2795), (row 2797), (row 6884). Rows that only apply the cable inside other products are quoted briefly and left to those dossiers.

## Test inputs

- Intended purpose: Deliver power and data with fewer conversion stages and pack computing equipment more densely around the cable.
- Metric that matters: Power delivery efficiency, data rate and latency, equipment density per cubic meter, cooling capacity and cost.
- Strongest real-world alternative: A hybrid power-over-fiber or active optical cable with a separate DC feed, and a high-density rack such as NVIDIA GB200 NVL72.
- Versions to test separately: Super cable; superunit; standalone super cable.
- Combinations from the full day-one set: A request covered for Syldrun to control flow and to combine the cooling and self-healing. Partner inventions named in the design: Cone intake, Multi-lane signal paths, Rack-edge storage, Material regions and rack frame, Control layer, Flood, empty and seal enclosures, Color-coded optical processor core, H-tree superlink, Crystal unit, Hex game console, All-in-one display, Hex-lock wheel and quick-click hub. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4b_stripath_.py; 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4b_superunit_.py; 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4b_racklink_.py; 09-tests-and-sims/fair-retest-2026-12-29/batch1-reviewed/12-cable/cable2.py
