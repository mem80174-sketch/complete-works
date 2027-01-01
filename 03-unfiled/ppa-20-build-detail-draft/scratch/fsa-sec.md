### 8. Optical memory package, rack and cooling system (application 64/205,038)

The drawings of application 64/205,038 (FIG. 1 to FIG. 56, FIG. 58 and FIG. 60 as filed) use one reference numeral per part, the same on every sheet. The parts lists below are keyed to those numerals. A reference such as "038 FIG. 7, part 102" means part 102 shown in FIG. 7 of application 64/205,038. The words Commercial, Military and Private name lines of one family (parts 500, 502 and 504); Military content is named only and is not described here.

#### 8.1 System, rack, tray and light supply

| Ref | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 10 | Computing system | Whole installation (038 FIG. 1) | Holds the facility, racks and coolant distribution | Assembly of the parts below |
| 12 | Facility | Building or enclosure around the racks | Supplies power and coolant to rack 14 | Facility power and coolant plant |
| 14 | Rack | In facility 12 | Holds sites 16, trays 18 and coolant unit 244 | Multi-site rack enclosure; frame may also carry power, heat or a short path |
| 16 | Sites | Positions in rack 14 | Each site takes one tray 18 or package 20; an example arrangement has 12 sites, with a range of 12 to 24 | Standard rack positions |
| 18 | Tray | Slides into a site 16 | Carries packages 20, tray lasers 40 and backup laser 42 | Tray with fibre and coolant connections |
| 20 | Package | On tray 18 | Carries the processor 30 and memory towers 32 with the optical paths | Substrate 26 or 28 with dies and towers bonded on |
| 22 | T3 package outline | Package 20 on a bridge substrate 26 | Example outline 120 x 150 mm | Bridge-type substrate |
| 24 | T4 package outline | Package 20 on a panel 28 | Example outline 150 x 180 mm; not placed on a bridge substrate of today's maximum size | Glass panel or other large substrate |
| 26 | Bridge substrate | Under package 22 | Embedded bridges join dies side by side | Organic substrate with embedded silicon bridges |
| 28 | Panel | Under package 24 | Large base carrying more tower sites | Glass panel (example 300 x 400 mm sheet before cutting) |
| 30 | Processor die | Centre of package 20 | Computes; towers 32 sit on or beside it | Logic die from a logic foundry |
| 32 | Memory tower | On or beside processor 30 | Stack of memory dies 34 with per-layer prism 106 and latch 122 | Stacked dies, 8 to 16 high in the example class |
| 34 | Memory die | Layers of tower 32 | Stores bits; each die has a light-receive area for colour drop 120 | Memory wafer die with power and ground through-vias only (no data through-vias) |
| 36 | Optical pillar | Through the cooling layer of tower 32 | Carries light vertically past the coolant | Sealed glass or silicon pillar with anti-reflection coated ends |
| 38 | Comb / multi-wavelength source | Tray 18 | Supplies several wavelengths | Laser source; line count not stated here |
| 40 | Tray laser | Tray 18 | Main light source for the packages on the tray | Indium phosphide laser chip in a pluggable module |
| 42 | Backup laser | Rack 14 | Takes over when a tray laser 40 fails | Same kind as 40 |
| 44 | Fibre to the base | From tray 18 to the base of package 20 | Brings light only as far as the package base | Glass optical fibre and connectors |
| 46 | Fabric | Between packages (038 FIG. 27) | Package-to-package link; may be kept, shrunk or dropped in small builds | Optical or electrical link |
| 48 | Tray processor | Tray 18 | Tray housekeeping | Standard processor |

#### 8.2 Optical paths, turning element and hold-until-change latch

| Ref | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 100 | Path pair (TwinPath) | Base lanes 134 and tower 32 (038 FIG. 5, FIG. 7) | A short path and a long path between the same two ends | Waveguides as below |
| 102 | Short path | Part of 100 | Carries the more frequent value | Silicon nitride or silicon waveguide on silicon or glass; glass waveguide in the glass-core base |
| 104 | Long folded path | Part of 100 | Carries the less frequent value | Same as 102, folded through prism 106 |
| 106 | Per-layer prism / turning element | Each layer of tower 32 | Turns light into and out of the layer | Turning element with face 108 or 110 primary |
| 108 | Silicon face | Primary face of 106 | Reflecting face that holds total internal reflection against air, water or underfill backings | Silicon |
| 110 | Mirror-coated face | Alternate primary face of 106 | Reflects regardless of backing | Mirror coating on the turning element |
| 112 | Glass face | Limited alternate | Used only against air or vacuum backings | Glass |
| 114 | Lithium niobate face | Limited alternate | Used only where the backing and angle allow | Lithium niobate (thin film on the base or interposer die only, when electro-optic use is wanted) |
| 116 | In-prism waist | Inside 106 | Beam waist of the light in the turn (example 5.0 um at this interface only) | Optical feature |
| 118 | Coupling interface | Where fibre or source meets a lane | One mode field per interface (example mode radius 2.6 um at this interface only) | Coupler on the base die |
| 120 | Colour drop | On each memory die 34 | Takes one wavelength off pillar 36 for that die | Photodetector area on the die |
| 122 | Hold-until-change latch | Top of tower 32, preferably at the receive-end hub | Holds a value until an incoming bit differs | Top latch die with photodetector and latch circuit |
| 124 | Detector | At latch 122 | Receives the incoming bit | Germanium photodetector of a public class |
| 126 | Assignment function | Controller side of latch 122 | Sends the more frequent value down short path 102 | Logic on the latch or base die |
| 128 | Polarization rotator | Alternate selector (038 FIG. 13) | Chooses a path by polarization | Rotator element |
| 130 | Polarizing beam splitter | After 128 | Splits by polarization onto 102 or 104 | Beam splitter |
| 132 | Endpoint tile | Ends of the lanes in the base (038 FIG. 5, FIG. 12, FIG. 30) | Light-to-electrical end of a lane; pitch range 20 to 40 um | Silicon-photonics light tile |
| 134 | Base lane | In the package base | Carries path pair 100 across the package | Glass or silicon waveguide in the base |
| 136 | Glass core | Core of the package base | Stiff low-expansion base; hosts glass waveguides | Glass-core substrate (preferred base) |
| 138 | Shaft-to-edge route | Die top (038 FIG. 12) | Runs from the central shaft to edge rows 140 | Waveguide route |
| 140 | Edge lane row | Edges of the die | Exit rows for routes 138 | Waveguide row at the die edge |
| 142 | Source / emitter | Base die | Emits into coupling interface 118 | Emitter and coupler array on the base die |
| 850 | Extra path pairs | Package 20 (038 FIG. 58) | More pairs 100 side by side | Same as 100 |
| 852 | Stacked paths | Package 20 | Pairs stacked in layers | Same as 100 |
| 854 | Rotated stack | Alternate to 852 | Stack turned on its side | Same as 100 |
| 856 | Tall lane | Package 20 | Thick or tall single lane | Waveguide or lane |
| 858 | Stacked-bridge lane | Package 20 | Lane carried over a stack of bridges | Waveguide on stacked bridges |
| 872 | Wavelength split | Before the lanes (038 FIG. 60) | Sends different wavelengths onto different lanes | Multiplex / demultiplex block |
| 874 | Wavelength lanes | After 872 | One lane per wavelength group | Waveguides |
| 876 | Slower wide lane | One of 874 | Wide lane for slower traffic | Wide waveguide |
| 878 | Boost | On lane 876 | Boosts the slower wide lane | Optical amplifier block |

#### 8.3 Cooling, heat and coolant drive

| Ref | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 200 | Cooling layer | Between and around tower layers | Removes heat from towers and processor | Silicon microchannel or pin-fin die with power through-vias through the fins |
| 202 | Two-phase in-stack cooling (primary) | Inside tower 32 (038 FIG. 17A) | Boils coolant in the stack | Microchannel die with two-phase coolant |
| 204 | Single-phase fallback | Alternate to 202 (038 FIG. 17B) | Liquid cooling without boiling | Cold plate or microchannel die |
| 206 | Side-wall cooling | Sides of tower 32 | Takes heat out the tower walls | Side cold plates or channels |
| 208 | Hollow tower core | Centre of a hollow tower 406 | Coolant core (examples 20 % or 30 % of the footprint) | Open channel |
| 210 | Vented equipment case | Around tray or package (038 FIG. 19) | Encloses the parts; vents open ahead of heat | Aluminium skin (example 2 mm) with EMI shielding; aluminium nitride or ceramic matrix composite where heat or fire resistance is needed |
| 212 | Vents / valves | In case 210 | Open just before heat arrives, on the latch activity signal | Flaps or coolant valves with motors |
| 214 | Pin fins | Over the processor | Spreads and removes heat | Copper or silicon pin fins |
| 216 | Graded pin fins | Over the processor hot spot | Denser fins where the heat is highest | Same as 214 |
| 218 | Leaf-vein channel network | Cooling layer (038 FIG. 16) | Branching coolant feed | Etched or co-fired channels |
| 220 | Ribbed wall | Side option | Stiffens and adds area | Ribs in the channel wall |
| 222 | Earth radiator | Outside the rack loop | Rejects heat to air | Radiator with variable-emissivity louvres |
| 224 | Space radiator | Space version | Rejects heat by radiation | Radiator panel |
| 226 | Sunshade | Over 224 | Shades the radiator | Shade panel |
| 228 | OSR / solar-selective coating | On 224 | Reflects sunlight, emits heat | Optical solar reflector or solar-selective coating |
| 230 | Phase-change store | In the heat loop | Stores heat ahead of predicted peaks | Phase-change material store |
| 232 | Energy store | In the heat and power loop | Stores electrical energy | Battery or other store |
| 234 | Heat and power loop | Between package, stores and radiator | Carries heat and power | Piping and cabling |
| 236 | MHD pump option | In loop 234 | Pumps a conducting coolant without moving parts | Magnetohydrodynamic pump |
| 238 | Magnetic-bearing pump option | In loop 234 | Pumps with low wear | Pump with magnetic bearings; magnets of NdFeB class |
| 240 | Dry-gas fill | Inside case 210 | Keeps moisture out | Dry nitrogen |
| 242 | Vacuum environment | Space version | Operating environment | — |
| 244 | Coolant distribution unit | Rack 14 | Pumps and distributes coolant | Pumps, cold plates and quick-connects; coolants of non-PFAS kinds such as water-glycol, synthetic esters or mineral oil |
| 560 | Heat drive | Loop (038 FIG. 35) | Drives coolant by excess power or heat | Heat-driven drive |
| 562 | Pump | In the heat-driven loop | Moves coolant | Pump |
| 564 | Flow gauge | In the loop | Reads flow | Flow sensor |
| 566 | Pocket trap | In the loop | Traps gas or debris pockets | Trap fitting |
| 568 | Nautilus channel | Cooling layer | Spiral coolant channel | Etched or co-fired channel |
| 570 | Flood gate | Path or coolant line (038 FIG. 36, FIG. 39) | Redirects by gravity or flooding with gas, liquid, solid or powder | Gate valve |
| 572 | Gate medium | Behind 570 | The flooding medium | Gas, liquid, solid or powder |
| 576 | Hybrid pump | Package, base, tray or rack coolant unit (038 FIG. 38) | Pumps by heat plus electrical power | Hybrid heat-and-electric pump |
| 578 | Heat input path | To 576 | Feeds heat to the pump | Heat pipe or channel |
| 580 | Electrical input path | To 576 | Feeds electrical power to the pump | Cable |
| 582 | Pump location | Package, base, tray or rack coolant unit | Where 576 is mounted | — |
| 584 | Micro-assist | Hollow core 208, side option if space permits | Small extra pump | Micro pump |
| 586 | Flood-gate cooling valve | Coolant line | Flow control use of 570 | Valve |
| 588 | Flood-gate shielding | Enclosure | Shielding use of 570 | Fillable shield space |
| 590 | Flood-gate climate use | Enclosure | Adapts to space, underwater, underground or climate | Fillable space |
| 592 | Tall heat-driven loop | Outside tower 32, taller than the tower (038 FIG. 40) | Heat-driven coolant flow | Loop piping |
| 594 | Riser | Part of 592 | Warm leg | Pipe |
| 596 | Return | Part of 592 | Cool leg | Pipe |
| 598 | Loop heat exchanger | Top of 592 | Gives up heat | Heat exchanger |
| 688 | Fanless package | Whole package (038 FIG. 48) | No air fan | All of the cooling above without a fan |
| 690 | Spare volume | Where a fan would be | Used for other parts | — |

A heat spreader over the processor may be copper with an indium interface material; a diamond-class spreader is an alternate that trades efficiency for peak package rate; silicon carbide is a further alternate. Ceramic carriers of aluminium nitride or low-temperature co-fired ceramic may be used for rugged and space versions, with cavities, vents and coolant channels co-fired in one firing.

#### 8.4 Control, test and timing

| Ref | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 300 | Latch activity signal | From latches 122 | Change counts used to predict heat | Signal line |
| 302 | Controller | Package, tray or rack | Runs predictive control (038 FIG. 23) | Controller |
| 304 | Laser gate | At lasers 40 | Fires the laser only when a bit changes | Gate driver |
| 306 | Cooling actuator | Vents 212, pumps | Acts ahead of heat | Actuator |
| 308 | Route actuator | Paths 100 | Changes routes | Actuator |
| 310 | Latch built-in self-test | Each tile before attach (038 FIG. 25) | Writes a pattern, reads it back through short and long paths, compares change counts | Logic in latch 122 |
| 312 | Sort | After 310 | Removes bad tiles before attach | Test step |
| 314 | Loopback | During 310 | Returns light for the test | Loopback path |
| 316 | Thermal feed-forward | Test handler | Uses signal 300 to steer the handler's thermal head | Signal to handler |
| 318 | Replace | Tower seat | Swaps a failed tower or tile | Replaceable optically coupled tower on a light-coupled seat |
| 540 | Variable shutter | Path (038 FIG. 33) | Varies speed, length, size or shape of an opening | Mechanical shutter; electro-optic alternate |
| 542 | Cycler | Path | Cycles lens strengths or apertures | Mechanical cycler |
| 544 | Lens set | On 542 | Lenses of different strengths | Lenses |
| 546 | Aperture set | On 542 | Openings of different sizes | Apertures |
| 760-774 | Tower-swap interlock chain | Tower seat (038 FIG. 53) | Check, channel, AND, release, emergency stop and inhibit steps before a tower is swapped; an advisory input cannot override | Interlock channels |
| 780-792 | Local fallback | Package (038 FIG. 54) | Keeps local operation when upstream or downstream links are lost | Fallback logic and monitor |
| 800-812 | Sandwich-panel wall core passage | Case or carrier wall (038 FIG. 55) | Passage through the core between top and bottom skins | Sandwich panel |
| 820-830 | Six standard ratings | Product range (038 FIG. 56) | Six standard ratings by default and a distinct option | — |

#### 8.5 Tower shapes, placements, lines and sizes

| Ref | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 400 | Square footprint | Tower 32 | Base shape | — |
| 402 | 4:1 rectangle footprint (primary) | Tower 32 | Buildable primary shape (example long side 55 mm) | — |
| 404 | 8:1 rectangle | Alternate | Longer footprint | — |
| 406 | Hollow tower | Alternate | Footprint with coolant core 208 | — |
| 408 | Sunburst arrangement | Towers about processor 30 | More towers against the processor edge | — |
| 410 | Egg / shell form | Alternate | Nature shape | — |
| 412 | Golden-ratio form | Alternate | Nature shape | — |
| 520, 522, 574 | Letter, character and symbol shapes | Paths, pillars and planforms | Shape examples | — |
| 530 | Material-composition classes | Any part | Genus and species classes of material | — |
| 550-556 | Endpoint placements | Interior or hollow, edges, top, tiers | Where endpoint tiles 132 go | — |
| 500 / 502 / 504 | Commercial / Military / Private lines | Product family | Same family in three lines | — |
| 506 / 508 / 510 | Laptop / workstation / edge builds | Small stacks | Fewer or smaller towers | — |
| 512-518 | Power hook-ups | Small builds | USB-C, barrel, 120 V AC or 240 V AC supply | Standard connectors |
| 602-624 | Settings | Phones, vehicles, telecom, medical computers, robot controllers, aircraft, instruments, wearables, hospital computers, civilian drones, civilian ships, quantum-control racks | Uses of package 20 | No new hardware |
| 660-674 | Scale ladder | Handheld to orbital | Same package at every scale | — |
| 676-686 | Cooling, power and assembly scales | Element, lane or tile, tower, package, rack | Order of assembly scales | — |
| 698 / 700 / 702 | Cheapest / in-between / best tiers | Product range | Tier variants | See 8.6 |

#### 8.6 Tier variants

C (cheapest): bridge substrate 26 with tiles on the bridge base; package-level vents 212 only. M (in-between): package-level and rack-level vents. P (best): glass-core base 136 on panel 28 with more tiles; whole system enclosed with vents at package, board, tray and rack under one controller 302 using signal 300. Rugged and space builds may use ceramic carriers as stated in 8.3.

#### 8.7 Making and assembly order (one package)

(1) Make memory dies 34 with power and ground through-vias only and a light-receive area 120 on each die. (2) Make the optical layers: waveguide and prism layers (102, 104, 106) on silicon or glass; where electro-optic use is wanted, bond thin-film lithium niobate on the base or interposer die only, at room temperature. (3) Make the base die with emitter and coupler array 142. (4) Make top latch die 122 with detector 124. (5) Make cooling dies 200 with power through-vias through the fins, sealed optical pillars 36 and anti-reflection coatings. (6) Test every die before stacking, including an optical test at the photodetector, and run latch self-test 310 so bad tiles are sorted out (312) before attach. (7) Stack dies by die-to-wafer copper-to-copper hybrid bonding, 8 to 16 high. (8) Place towers 32 on or beside processor 30 on substrate 26 or base 136 by 2.5D or 3D assembly; preferably seat towers on a light-coupled seat so a failed tower can be replaced (318). (9) Fit pluggable laser modules at the package edge with fibre 44 to the couplers; glass waveguides with glass fibre attach allow passive alignment. (10) Final test: link margin, spare-channel remap, burn-in and thermal cycling, with signal 300 fed forward to the test handler (316) and lasers gated by 304 during test. (11) Mount packages 20 on trays 18, fit case 210, vents 212 and dry-gas fill 240, connect trays to rack 14 and coolant unit 244, and connect tray lasers 40 and backup laser 42.

