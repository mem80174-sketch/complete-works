# -*- coding: utf-8 -*-
# PHASE 1 (CONTENT ONLY), 18 Nov 2026 PT. No numbers are computed here. Every row is an OPTION taken from the words or the drafts.
# "how" says what decides the optimum later: SIM-xx / MATH-xx (this pass), SAVED (an existing saved sim, reused), OPEN (no model: an open question).
# Basis: W the words; D the draft files (counsel decides inventorship); P the pick. A = assumption (not from the files).

LEVELS = {
 0: "Part (a single piece)",
 1: "Lane (a path pair plus its latch)",
 2: "Tile (endpoint tile, hub tile)",
 3: "Column (one memory tower)",
 4: "Package (processor plus towers, base)",
 5: "Cooling, power and heat loop",
 6: "Tray, rack, campus",
 7: "Enclosure and place (climate, vacuum, water, ground)",
}

# id, level, name, pieces, count, size, shape, material, position, how, note
COMP = [
("K01",0,"HoldGate latch cell","HG LP PF","1 per lane (receiving end) / 2 per lane (both ends, 'two-way') / k per lane inside the tower / 1 per group of g lanes / 1 per tile (hub)","cell area per latch (not in the drafts: A); energy 0.005 pJ/b (D); hold time = until the value changes","electronic hold-until-change cell is what the sims model; optical latch, photonic SRAM, photoswitchable cell, phase-change cell named, not modelled","silicon (modelled); optical or phase-change materials (named only)","top of stack, along the sides, receiving end, sending end, both ends, hub tile, inside the tower every m layers, per layer","SIM-L1 SIM-L2 SIM-L3 SAVED:base_v6 choice 3","selected all placements as versions (5:24 PM 16 Nov) and 'more latches, the two-way thingy, all the other skipped options' (12:51 AM 17 Nov). Preferred: receiving end plus hub tile (6:18 PM 16 Nov)."),
("K02",0,"TwinPath path pair (short path for the common value, long path for the other)","TP BN FS","1 pair per lane; pair on the base lane only / inside the tile only / both (continues to the latch)","long-path extra length sets the delay (CONCEPT §6.2); bounces add delay without more length","straight, folded, bounced; flip variant","glass ion-exchange waveguide, silicon nitride, polymer (named)","base lane, inside tile, in the tower layers","SAVED:base_v6 choice 2 (lane+tile best) SIM-T1","The 'long path bounces more' (6:53 PM 12 Nov) and 'faster-firing light on the short path' (8:07 PM 12 Nov) are separate options."),
("K03",0,"Path selector / switch","PR NP AN","1 per layer per colour (prism) / 1 per lane (gate) / none (non-prism steering)","prism split angle and face; TFLN thickness (CONCEPT §11.1)","prism; polarization; movable lens; path length; sound","lithium niobate, silicon nitride, mirror coat, silicon face","in the layer, in the shaft, at the edge, mid-elevator then edges","SAVED:location_screen (3.4% to +3.8%) SAVED:angle_screen","Switch genus 'any switching element' (claim 101) is the words; species are options."),
("K04",0,"Modulator and receiver pair","TP LP","1 per lane","ring or EAM size sets the lane pitch (40/30/20 µm today/near/ceiling)","ring, EAM, Mach-Zehnder (named)","silicon photonics","in the endpoint tile (receive-and-send)","SIM-E1 SAVED:base_v6","Pitch is limited by the tile and the heat limit 1.0 W/mm² (D)."),
("K05",0,"Light source","LG LS FI","1 shared comb per tray/rack plus 1 SOA booster per lane; or LED base; gas laser or pure light named","laser W per lane follows the loss budget (8.54 dB, D)","comb, LED, gas laser (named), fibre to the base","III-V comb, GaN LED (Ga import risk), QD laser (named)","off-stack (tray/rack shelf), at the base edge by fibre, in the stack (not preferred)","SAVED:led_screen SAVED:base_v6 SIM-G1","LED costs -18% (Gen-1) and -85% (Gen-2 near) on file."),
("K06",0,"Laser gate (change-only light)","LG W1 SC","1 per lane (SOA) or 1 per group of g lanes (shared) or whole-comb gate when the stack is idle","gate window 32 bits at ~1 ns (D); one window early (claim 21)","SOA, EOM, MEMS shutter, source modulation","SOA, TFLN, MEMS","at the lane, at the comb, at the tray","SIM-G1 SAVED:gating.py (§23.15)","requested for gating driven by the latch (13 Nov 12:19 AM). Gate group size is the new count question."),
("K07",0,"Shutters and the cycling element (eye-test machine)","SC","1 cycler per tower / per tile / per package; N lens strengths","not given in the words or drafts","wheel of lenses/filters; MEMS; flip mirrors (A)","glass, MEMS silicon","at the base lane, at the layer, at the edge","OPEN (no model, no sizes in drafts)","The words 17 Nov 11:52 AM: 'something like eye doctors use... cycles different lenses strengths'. Counts and sizes are a problem for the owner."),
("K08",0,"Waveguide","HC TW","shaft: ceil(bits per tower / colours) waveguides; edge: same; 1 lane up to 16,384 bits","shaft pitch 25 µm; edge pitch no tighter than 69.4 µm (D)","straight, serpentine, hollow-core vertical (published art K1)","glass ion-exchange 0.034 dB/cm, SiN, polymer, hollow core","central shaft, edge ring, in the base glass","MATH-F1 MATH-F2","Edge pitch rule from the headline family (CONCEPT §23.14)."),
("K09",0,"Prism and angles","PR AN","1 per layer (split) plus 1 transition prism shaft-to-edge","split angle, TIR margin, turn angle","wedge, two-reflection turn","LN, SiN, mirror-coated","in the layer, in the shaft, at the edge","SAVED:angle_screen SAVED:location_screen","Hunch 11:08 PM 16 Nov: change angles in places."),
("K10",0,"Colour (wavelength) per layer","WD","16 / 32 / 64 / 128 colours (family uses 16 to 128)","100 GHz grid; 32 colours per waveguide in §23.14","per-layer colour tap","comb lines","per layer","SAVED:ceiling_v4 (lam 128 base_lam) MATH-F1","Known art on per-layer taps (Samsung US9449653B2, D)."),
("K11",3,"Tower height (layers)","TW SZ","4 / 8 / 12 / 16 layers (16 is the model); taller = Gen-3 'in-tower latches'","layer 50-100 µm class (A)","stack","DRAM dies, hybrid bond","vertical","SIM-L3 SAVED:gen34_cmp_projection","Taller stacks need re-timing latches inside the tower (s31 item 9)."),
("K12",3,"Tower column footprint and width","TW SZ SH","1 to 48 towers; 1 lane to 16,384 bits per tower","121 mm² column inside a 12.8×11 mm (140.8 mm²) HBM4-class top","square, 4:1 rectangle, golden 1.618, golden², hexagon / honeycomb, egg 2:1 and 1.3:1, nautilus, hollow 4:1 c20, ribbed core","silicon DRAM, glass, ceramic carrier (named)","beside the GPU, on top over a cooling die, around","MATH-F2 SAVED:shapes (ranked tower planforms) SAVED:a7 a13","The shapes list: alphabet, keyboard, honeycomb, leaf veins, golden ratio, egg and shell, nautilus."),
("K13",3,"Hollow core","HC","0 or 1 core per tower; up to 5 uses at once","bore fraction of the 121 mm² column (A)","core with axial ribs, not pins; oval","glass, ceramic, copper wires/filaments","center of the column; shaft inside","SAVED:shapes (hollow 4:1 c20 14,794.8 TB/s) MATH-F3","Hollow uses: light shaft, coolant, wires, sensor or store (claims 125-126)."),
("K14",3,"Heat parts inside the tower","MA SH","TIM 1 layer; side foil 2 sides; microchannels in the top die; interlayer cavities every 4 dies; thermal vias","pins 30% silicon; cavity 150 µm (D)","pin-fin in-line circular, egg micropillars, leaf-vein channels, oval pins","liquid-metal TIM, graphite or diamond foil, cubic BAs, BN or AlN filler, copper, PCM","top, sides, between dies, base","SAVED:prism_materials (C1 278 W, C2 425 W, C3 658 W)","Radiation at chip temperature is negligible (0.055 W on 141 mm²)."),
("K15",2,"Endpoint tile","LP TW","tiles of about 50 mm²; 15% to 50% of the GPU underside","pitch 40 / 30 / 20 µm","square site grid; hex lattice (0% gain on file)","silicon photonic, known-good-tested","under the GPU and under each memory die","SIM-E1 SAVED:upgrade_pitch20","Heat limit 1.0 W/mm² on this layer (D)."),
("K16",2,"Hub tile (activity signal)","AS LP","1 per tile group; sends the latch-change count to power and cooling","0.5 to 2 W per package (D)","small tile","silicon","with the receiving-end latches","SAVED:base_v6 choice 3","Rack signal in three levels, full control preferred (5:28 PM 16 Nov)."),
("K17",4,"Base core","PK","glass core B2 (recommended); bridge B0opt; big silicon B1","panel 510×515 mm; 10-15 cm routes","flat panel","glass, glass-ceramic, ceramic","under the package","SAVED:base_v6 options","Claim wording 'glass, glass-ceramic or ceramic core' (s31 item 19)."),
("K18",4,"Package: towers around / on top / sites","PK TW","around 8 / 12 / 16 sites; on top 0 / 4 / 8 / 12 (needs a cooling die)","tower edge 11 mm (12.8 mm other way); GPU die about 800 mm²","tower orientation along the die edge","n/a","around the GPU, over a microfluidic cooling die","MATH-P1 SAVED:placement (§23.16)","0 towers on top at full GPU power without a cooling die."),
("K19",5,"Pump (heat plus electric hybrid)","PU NA","1 per package / per tray / per rack; 0 to 2 assist pumps","flow set by W per tower","nautilus coolant path; magnetic-bearing or MHD (named)","copper, ceramic, magnetic fluid","at the loop, at the radiator, at the base","SAVED:hot_tower_screen nautilus_pd_and_gate_bounds MATH-H1","Pump from heat plus regular power (12:13 PM 17 Nov)."),
("K20",5,"Flood gate (gravity valve; gas, liquid, solid, powder)","FG","1 per loop branch / per tower / none","not given","gravity gate; nautilus bound on file","copper, ceramic; fluids: water, glycol, dielectric, powders","at the manifold, at the tower inlet","SAVED:nautilus_pd_and_gate_bounds OPEN (counts)","Words 17 Nov 11:52 AM."),
("K21",5,"Coolant path, cold plate, manifold","SH NA","1 loop per package; leaf-vein / Murray manifold; cross-loops","oval pin aspect ladder (D)","leaf vein (pumping 0.744 vs H-tree), H-tree, nautilus","copper, silicon, glass","base cold plate, in-tower channels","SAVED:shapes nature","Longer oval pins go in the base cold plate, not in the hollow core (D)."),
("K22",5,"Heat store, battery, heat reuse","ST HR RS","0 to N stores; reverse mode (run hot, store the heat)","not given","tallow Earth store, fibre-ice cold store (A9 concept only), PCM pocket","paraffin, metal PCM, water, tallow","at the top piece, at the loop, at the rack","SAVED:reverse_cover_screen SAVED:prism_heatreuse","Heat to power at chip temperature is tiny (D)."),
("K23",5,"Magnets, shielding, spinning parts","MG","4 uses; shielding layers 0 to 3","not given","ring, plate","mu-metal, ferrite, copper","around lasers, around pumps","SAVED:magnets screen OPEN (sizes)","Words 17 Nov 1:25 to 1:43 AM."),
("K24",5,"Sound and vibration helpers","SV","0 or 1 per tower or tray","not given","piezo part (adopted species)","piezo ceramic","at the cold plate, at the tower","SAVED:acoustic_screen","Claims 68, 135, 160."),
("K25",5,"Covers, insulation, foil, powders","MA RD","0 to 3 layers","blanket thickness (A)","blanket, foil, powder fill, shell powder","space foil, aerogel, volcanic glass, crushed shell, graphite foil","outside the tower, outside the enclosure","SAVED:reverse_cover_screen","Words 16 Nov (afternoon) and 17 Nov 12:51 AM."),
("K26",5,"Power parts (IVR, bus, outlets)","CC","800 V DC to 12 V to core; IVR in the base","IVR 5x vertical power density (D)","n/a","GaN or SiC power stages (Ga export risk)","next to the package, in the base","SAVED:base_v6 power","Hook-up caps: USB, jack, outlet, dryer outlet at the small end (CONCEPT §28)."),
("K27",5,"Fan and the freed space","FN","0 fans; freed volume used for other parts","freed volume (A)","n/a","n/a","where the fan was","MATH-V1 OPEN","The words 17 Nov 2:47 PM: use that space for other stuff."),
("K28",6,"Tray, rack, campus","SZ CC AS","12 to 24 sites per rack; tray combs plus rack backup laser; CDU","1 MW rack example","n/a","n/a","rack, tray, campus loop","SAVED:cmp_rack_x","Rack signal levels L1 to L3."),
("K29",7,"Radiator and vacuum parts","RD","area per package; variable emissivity; heat pump to a hotter radiator","area from Stefan-Boltzmann","flat panel, two-sided","high-emissivity ceramic, coatings","space-facing","SIM-R1 SAVED:radiator_screen","Words 16 Nov 10:43 and 10:44 PM."),
("K30",7,"Enclosure","CL RD","sealed dry N2, vacuum, hermetic ceramic, immersion (single-phase)","wall load 0.1 MPa class under vacuum","box, sphere (A)","ceramic, metal, glass","at the site","SAVED:vacuum_screen","Two-phase immersion conflicts with claim C6 (non-fluorinated)."),
("K31",1,"Spare lanes and reroute","RR","0% / 5% / 20% spare lanes (Military 20%)","spare area comes out of the tile","partly-failed tower as a lower tier (A6 pick)","n/a","in the tile and the column","SIM-E1 SAVED:a7","Pick A6: adopt as a tier route."),
("K32",1,"Special variants (cryo, rad-hard, tamper)","CT RH TM","1 variant each","not given","n/a","n/a","tile, path","OPEN (D-basis only; export flags)","Military stays generic and held."),
]

# Climates and places: the words, what covers it today.
CLIM = [
("E01","Baseline data centre (temperate, chiller to 30 C)","env_screen: Baseline","W 16 Nov 10:55 PM 'all climates'"),
("E02","Hot desert (dry, little water)","env_screen: Hot desert","W 10:55 PM"),
("E03","Hot desert with evaporative water","env_screen: evaporative","W 10:55 PM"),
("E04","Hot humid / tropical","env_screen: tropical","W 10:55 PM"),
("E05","Temperate","env_screen: Temperate","W 10:55 PM"),
("E06","Cold / arctic","env_screen: Cold / arctic","W 10:55 PM"),
("E07","High altitude 3,000 m","env_screen: High altitude","W 10:55 PM (adds air density)"),
("E08","Underground, dry rock","env_screen: Underground dry","W 10:55 PM 'underground'"),
("E09","Underground with fjord or aquifer water","env_screen: aquifer","W 'deep holes under data centers filled with water' (earlier chat)"),
("E10","Underwater, seawater subsea module","env_screen: seawater","W 10:55 PM ''"),
("E11","Underwater, deep lake","env_screen: deep lake","W 10:55 PM"),
("E12","Space / orbit (radiator only, vacuum)","env_screen: Space; vacuum_screen; radiator_screen","W 10:43 PM 'vacuums like in outer space'; 10:44 PM radiator"),
("E13","Vacuum enclosure on Earth","vacuum_screen sealed_enclosure_ground","W 10:43 PM"),
("E14","Pools, lakes, rivers (open water, non-subsea)","env text 'sea, lakes, pools'","W 10:55 PM 'pool of water'"),
]
# Places that appear in the words or drafts but are NOT a screen row today: checked in the coverage test.
CLIM_EXTRA = [
("X01","Humid corrosion / salt air (coastal)","claims 81-84 enclosure text; no screen row"),
("X02","Dust, sand storms","enclosure text; no screen row"),
("X03","Deep sea pressure (beyond a subsea module)","no screen row"),
("X04","Planet or moon surface (not orbit)","no screen row; no words on record"),
("X05","Radiation environment (orbit, high altitude)","RH latches D-basis §11.3; no screen row"),
("X06","Vibration, shock, seismic","SV is the sound piece; no shock screen"),
("X07","Polar night and extreme cold start-up (below 0 C)","env_screen has cold/arctic at 20 C summer design only"),
]
LINES = {"C":"Commercial (lowest)","M":"Military (middle, generic, held for counsel)","P":"Private (best)"}
GENS = ["Gen-1","Gen-2","Gen-2.5","Gen-3","Gen-4","Gen-5 (concept only)"]
LEVELS_V = ["Value (cheapest/fastest)","Middle","Best-in-slot"]
TIER_NAMES = ["T1 Edge","T2 Workstation","T3 Datacentre","T4 Hyperscale"]
