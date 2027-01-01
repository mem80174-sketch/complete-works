# -*- coding: utf-8 -*-
import json, subprocess
from pathlib import Path
HERE=Path(__file__).resolve.parent; FS=HERE.parent
B=json.load(open(HERE/"results/bio_sim.json")); BC=json.load(open(HERE/"results/bio_checks.json"))
import bio_lib as L
TS=subprocess.run(["date","+%-I:%M %p"],capture_output=True,text=True).stdout.strip+" PT 18 Nov 2026"
def T(h,rows):
    s="| "+" | ".join(h)+" |\n|"+"|".join("---" for _ in h)+"|\n"
    for r in rows: s+="| "+" | ".join(str(x).replace("|","/") for x in r)+" |\n"
    return s+"\n"
APP={"STR":"structure","FLU":"fluid","BIT":"bits","LIG":"light","PWR":"power","HC":"heat and cooling"}
SIMNAME={"B1":"B1 Murray tree","B2":"B2 power and light tree","B3":"B3 vein loops","B4":"B4 phyllotaxis","B5":"B5 ground roots and mycelium","B6":"B6 magic angle, fillet, banyan","B7":"B7 fibre angle and rope","B8":"B8 fire wall","B9":"B9 wick and valve","B10":"B10 bimetal, hose, swirl","B11":"B11 spring","B12":"B12 DNA numbers","B13":"B13 cable and tether","B14":"B14 helix mirror, Dean, Tesla","B15":"B15 spiral delay, log spiral, cochlea","B16":"B16 helical swim and screw","M":"mapped only","H-spiral":"B15","H-keratin":"M","B14b":"B14"}
def sid(s): 
    r=SIMNAME.get(s,s); return SIMNAME.get(r,r) if r in SIMNAME else r
def libtable(lib):
    rows=[]
    for e in lib:
        m=eval(e["maps"]); mm="; ".join(f"**{APP[a]}**: {t} [{sid(s) if s not in('M',) else 'mapped'}]" for a,t,s in m)
        rows.append((e["id"],e["name"],e["examples"],e["facts"],mm))
    return T(["ID","Entry","Representative species or examples","Key facts (public, A)","Mapped to your applications [test]"],rows)
M1=B["B1_murray_tree"]; V=B["B3_venation"]; P4=B["B4_phyllotaxis"]
md=[]; A=md.append
A(f"# Nature's libraries: trees, plants, roots, fungi and helices from all life, mapped to your parts and simmed ({TS})\n")
A("""> **Simple version (main point first)**
> **Your words (, 18 Nov 2026, verbatim):** ""
> 1. **Built:** a plants-roots-fungi library (51 entries: 13 root types, branch and crown types, grasses, vines, succulents, mosses, ferns, special trees, transport networks, scaling laws, fungi) and a helix library (41 entries: molecules, microbes, plants, shells and horns, insects and animals, people). "All known" can't be listed species by species (hundreds of thousands of plant species), so each entry is an architecture class with representative species; another species is one more line.
> 2. **Tested:** 16 sims, each against a plain baseline, at five size tiers (cell 1 mm, tower 10 mm, tray 0.1 m, rack 1 m, campus 30 m). 24 of 24 checks pass.
> 3. **Best six**, in order: (1) **Murray's-law tree manifold**: 12 to 42x lower pressure drop than a uniform tree, 8 to 28x lower than straight parallel channels, same channel volume; (2) **leaf-vein loops**: +22 percent channel length keeps 99 percent of terminals served at 5 percent random failures (a plain tree: 55 percent), which is your "reroute around a failed column"; (3) **golden-angle (phyllotaxis) placement**: no grating lobes (peak sidelobe 0.24 to 0.38 against about 1.0 for square and hex grids) for emitter and aperture arrays, but **no packing gain**; (4) **spiral delay line** for TwinPath: 1 bit at 64 Gb/s is 3.2 mm of waveguide, 0.03 mm2; (5) **54.7-degree winding**: wound pressure walls are thinnest there (up to 5.7x thicker at 20 degrees); (6) **helical bimetal gate**: a zero-power switch (26 degrees per 40 K) for your reverse mode or a louvre.
> 4. **Honest limit: nature's designs are prior art, and so is most of the engineering built on them** (bio-inspired heat sinks, Murray's-law networks, spiral delay lines, bimetal coils, filament winding are all published). Nothing here is claimable as nature, or as a plain copy. What can be yours are **new applications joined to your own parts** (for example the tree manifold with your flood gate and reroute; the spiral delay as your TwinPath long path; an aperiodic aperture stack in your optical layers; the bimetal helix as a passive reverse-mode trigger). Those go to counsel as candidates; none is filed, and no recipe or ratio is written in any draft.
> 5. **Negative results (just as useful):** golden-angle packing doesn't cover a disk better than a grid; coiled channels and Tesla valves do nothing at micro scale (Reynolds number about 50); mycelium, bark and cork don't beat aerogel for fire or insulation; DNA stores 4.6e20 bytes per gram but is about a billion times too slow for a memory tower; bearings and rotating joints still carry no heat.
""")
A("Public knowledge only. Values are public-typical ranges (A), spot-checkable; none is a lab measurement of yours. Nothing was filed, sent or shared. Tags: **the** = your words; **A** = assumption; sim ids B1 to B16 are in `bio_sim.py`.\n")
A("## 1. Plants, roots, branches and fungi library (51 entries)\n")
A(libtable(L.LIB_PLANTS))
A("## 2. Helices across all life (41 entries)\n")
A(libtable(L.LIB_HELIX))
A("## 3. Sims by size tier\n")
A("Tiers: **T0 cell** 1 mm, **T1 tower** 10 mm, **T2 tray** 0.1 m, **T3 rack** 1 m, **T4 campus** 30 m. Baselines are plain engineering choices, not straw men.\n")
A("### B1. Murray's law branching (fluid): H-tree manifold, 256 end channels, same total channel volume, 100 W/cm2, 10 K coolant rise, water\n")
A(T(["Tier","Heat, W","Flow, mL/s","Tree n=3, Pa","n=2, Pa","Uniform tree, Pa","Straight parallel, Pa","Best n","Gain vs uniform","Gain vs parallel","Pump power / heat"],[(r["tier"],f'{r["heat_W"]:,.0f}',f'{r["flow_mL_s"]:,.2f}',f'{r["dp_n3.0"]:,.0f}',f'{r["dp_n2.0"]:,.0f}',f'{r["dp_uniform_tree"]:,.0f}',f'{r["dp_straight_parallel"]:,.0f}',r["best_n"],f'{r["gain_vs_uniform_tree"]:.0f}x',f'{r["gain_vs_parallel"]:.0f}x',f'{r["pump_fraction_of_heat"]:.1e}') for r in M1]))
A("![murray](work-pool-2026-11-18/charts/b1_murray.png)\n")
A("""**Result:** Murray's law holds in the sim: with the same channel volume, a tree with branch diameters set by exponent 3 (laminar) gives the lowest pressure drop at the small tiers, 2.3 to 2.5 once the flow is turbulent (tray and up). It beats a uniform-diameter tree 12 to 42x and straight parallel channels 8 to 28x. **Limit:** this is the *distribution* manifold only (the end channels are the last level; the 50 by 150 um cavity heat transfer is modelled separately in the tower model). Pump power is under 0.1 percent of the heat at every tier, so the gain is pressure (thinner walls, smaller pump, less leakage), not watts. Plants sit near n=2 to 2.5 because their pipes also carry load. **Prior art:** Murray's law and bio-inspired tree heat sinks are well published.
""")
A("### B2. Power tree and light splitter\n")
A(T(["Tier","Joule loss, constant-current-density tree, W (1,000 A)","Same copper, one size for all branches, W","Ratio"],[(r["tier"],r["loss_W_area_preserving"],r["loss_W_same_copper_one_size"],f'{r["loss_ratio"]}x') for r in B["B2_current_tree"]]))
A(T(["Ways","Ideal loss, dB","With 0.1 dB per Y, dB"],[(r["N"],r["loss_dB_ideal"],r["loss_dB_with_0p1dB_Y"]) for r in B["B2_light_splitter"]]))
A("**Result:** for power, a tree whose branch area follows the current (constant current density, area-preserving) cuts Joule loss 5.5x at the same copper (known as a tapered busbar). For light, a Y-splitter tree equals the ideal 10 log N plus 0.1 dB per level: no gain over a star coupler, but equal path lengths (the H-tree) give zero skew by symmetry, which is useful for bit distribution.\n")
A("### B3. Leaf venation: loops against random channel failure (17 by 17 lattice, 300 trials per point)\n")
A(T(["Design","Length vs tree","Served at 1%","2%","5%","10% failed"],[(r["design"],f'x{r["length_vs_tree"]}',f'{r["served_p0.01"]*100:.0f}%',f'{r["served_p0.02"]*100:.0f}%',f'{r["served_p0.05"]*100:.0f}%',f'{r["served_p0.1"]*100:.0f}%') for r in V]))
A("![veins](work-pool-2026-11-18/charts/b2_veins.png)\n")
A("**Result:** an open tree (ginkgo, fern type) loses a branch of its terminals at every cut: 55 percent served at 5 percent failures. Adding loops costs: marginal loops +6 percent length for 69 percent; **cross-veins every fourth column (reticulate, as in oak and maple) +22 percent length for 99.4 percent**. A full grid costs +89 percent for 100 percent. This is the cheapest redundancy found and is exactly your reroute-around-a-failed-column idea (claims 94, 96 area) in a leaf's form; it also covers clog and biofouling in channels. **Prior art:** redundant meshes are standard; leaf-inspired channel networks are published.\n")
A("### B4. Phyllotaxis (golden angle 137.5 degrees): placement and far field\n")
A(T(["N points","Pattern","Covering radius / ideal","Min spacing / ideal","Peak sidelobe (1 = grating lobe)"],[(r["N"],k,r[k]["covering_over_ideal"],r[k]["min_spacing_over_ideal"],r[k]["peak_sidelobe"]) for r in P4 for k in ("sunflower (137.5 deg)","square grid","hex grid")]))
A("![phyllo](work-pool-2026-11-18/charts/b3_phyllo.png)\n")
A("**Result (one positive, one negative):** an aperiodic golden-angle array has no grating lobes (peak sidelobe 0.24 to 0.38; square and hex grids reach 0.98 to 1.0 at this spacing), so it is a good layout for emitter, aperture or via arrays where repeated spacing would diffract. **It does not pack or cover a disk better than a hex grid** (covering radius 0.91 to 0.98 of ideal against 0.81 to 0.96, min spacing 0.87 vs 1.0 to 1.1). Use it for optics, not for density. N=800 far field was not computed. **Prior art:** Vogel and sunflower arrays are known in antennas and photonics.\n")
A("### B5. Roots as ground sinks, and mycelium\n")
A(T(["Tier","Root length, m","One deep line (taproot), W","4 spokes, W","10 spokes, W","40 spokes, W","Best"],[(r["tier"],r["root_length_total_m"],f'{r["taproot_single_line_W"]:,.0f}',f'{r["fibrous_4_lines_W"]:,.0f}',f'{r["fibrous_10_lines_W"]:,.0f}',f'{r["fibrous_40_lines_W"]:,.0f}',r["best"].replace("_W","").replace("_"," ")) for r in B["B5_ground_roots"]]))
A(B["B5_note"]+" Zeros mean the model is invalid (line shorter than 10 radii). Mycelium board: "+B["B5_mycelium"]["k_W_mK"]+"; "+B["B5_mycelium"]["verdict"]+".\n")
A("### B6. Magic angle, buttress fillet, banyan span\n")
A(T(["Winding angle, deg","Wall thickness vs best"],[(k,v) for k,v in B["B6_magic_angle"]["pressure_vessel_wall_thickness_vs_best"].items]))
A(B["B6_magic_angle"]["note"]+f" Buttress fillet (simple Kt, A): r/d 0.02 gives Kt {B['B6_buttress_fillet'][0]['Kt']}, 0.5 gives {B['B6_buttress_fillet'][-1]['Kt']}. Banyan drop columns: span 30 m over 1, 3, 8 supports gives uniform-load beam deflection of 1, 1/81 and 1/4096 (deflection goes as span to the fourth power).\n")
A("![angles](work-pool-2026-11-18/charts/b4_helix_angles.png)\n")
A("### B7 to B16 in short\n")
A(T(["Sim","Tested","Result (A)"],[
("B7 fibre angle","cellulose and carbon ply stiffness and heat vs angle","stiffness falls 100 to 16 GPa (cellulose) from 0 to 20 degrees; axial heat in fibre-ice falls with cos2. 20 to 35 degrees if heat matters, 54.7 if pressure matters; collagen-type stranded rope keeps 97 percent strength at 10 degrees lay"),
("B8 fire wall","depth to stay under 85 C after 30 min at 800 C (conduction only)",", ".join(f'{x["material"]} {x["min_thickness_mm"]:.0f} mm' for x in B["B8_fire"])+". No natural advantage over aerogel; combustibles fail in practice"),
("B9 wick and valve","capillary lift by pore size","0.1 um pores: 147 m; 1 um: 14.7 m; a pit-membrane check valve isolates a failed branch (passive flood-gate cousin)"),
("B10 bimetal helix","passive rotation, 40 K",f'{B["B10_bimetal_helix"][0]["rotation_deg_per_40K"]} degrees at length/thickness 500 at every tier (51.6 at 1000); zero power'),
("B10 taenidia hose","spiral rib vs smooth thin tube (same wall)",f'collapse pressure {B["B10_taenidia"][0]["gain"]}x (scale-free)'),
("B11 tendril spring","stiffness and resonance by tier",", ".join(f'{r["tier"]}: k {r["k_N_m"]} N/m, {r["f0_Hz"]} Hz' for r in B["B11_spring"])),
("B12 DNA","bits per gram",f'{B["B12_dna"]["EB_per_g"]} EB per gram theory; archival only'),
("B13 stranded tether","bending stiffness of 7 wires vs one wire of the same copper","8.6 percent; each wire sees 1/3 the bending strain; lay angle 10 degrees keeps 97 percent strength"),
("B14 helix mirror, Dean, Tesla","cholesteric pitch; coil friction; one-way flow",f'pitch {B["B14_cholesteric"]["pitch_nm_for_1310nm"]:.0f} nm reflects 1,310 nm (one circular polarisation); coil friction 1.0 at 50 um, 1.4x at 0.5 mm, 4.5x at 5 mm; Tesla diodicity 1.0 at Re 50, 1.5 at 0.5 mm, about 2 above Re 2,000 (class values, A)'),
("B15 spiral delay","delay per area, bit times",", ".join(f'{r["pitch_um"]} um pitch: {r["delay_ps_per_mm2"]:.0f} ps per mm2' for r in B["B15_spiral_delay"])+f'; 1 bit at 64 Gb/s = {B["B15_spiral_bits"][1]["delay_length_mm_for_1_bit_n1p45"]} mm, loss {B["B15_spiral_bits"][1]["loss_dB_at_0p5dB_cm"]} dB at 0.5 dB/cm. Cochlea map: {B["B15_cochlea"]["octaves"]} octaves in 35 mm ({B["B15_cochlea"]["mm_per_octave"]} mm per octave)'),
("B16 helical swim and screw","resistive-force theory; screw conveyor",f'best pitch angle {list(B["B16_helix_swim"]["optimal_pitch_angle_deg"].values)[2]:.0f} degrees; screw flow ml/s by tier: '+", ".join(f'{r["tier"]} {r["flow_mL_s"]}' for r in B["B16_screw"]))]))
A("## 4. The best ones, with prior art and what could be yours\n")
A(T(["Rank","Idea (nature source)","Evidence (A)","Prior art","Your parts it joins","Could be yours?"],[
(1,"Murray tree manifold (trees, vessels, lungs: L1, T2, T4, X1)","12 to 42x lower manifold pressure drop than uniform; 8 to 28x than parallel (B1)","high: Murray's law, bio-inspired heat sinks","hollow core, flood gate, tray manifold, your reroute","only the specific joint (tree + flood gate + reroute at tower or tray); ratios as trade secret"),
(2,"Reticulate loop veins (X3)","+22 percent length: 99 percent served at 5 percent failures vs 55 (B3)","medium: redundant meshes, leaf-inspired channels","your reroute around a failed column (claims 94, 96 area)","already in your drafts as reroute; the leaf-loop layout adds a cheap form"),
(3,"Golden-angle aperiodic arrays (L2)","no grating lobes (0.24 to 0.38 vs 1.0); no packing gain (B4)","high: Vogel arrays in antennas and photonics","aperture stack, prism layers, via and pillar sites, emitters","only as an aperiodic aperture stack in your optical layers"),
(4,"Spiral delay line (H13, H24, H29, H33)","3.2 mm and 0.03 mm2 per bit time at 64 Gb/s (B15)","high: spiral waveguide delay lines","TwinPath long path (unequal-delay paths)","the tie to bit encoding is yours; the spiral is not"),
(5,"54.7-degree winding (H30, H31, H34)","thinnest wall at the angle; 5.7x at 20 degrees (B6)","high: filament winding, McKibben muscles","fibre-ice pipe wall, cavity hoses, wringing pump","as a fibre-ice pressure wall or a wringing flexure pump, a candidate"),
(6,"Helical bimetal passive gate (H21)","26 degrees per 40 K, zero power (B10)","high: bimetal coils","your reverse mode, flood gate, louvres","passive trigger for reverse mode is a candidate"),
(7,"Constant-current-density power tree (L1)","5.5x less loss at same copper (B2)","high: tapered busbars","tower power lines","low"),
(8,"Spiral-rib hose (H28)","2.8x collapse pressure for the same wall (B10)","high: spiral-wound hose","coolant hoses in the freed fan volume","low"),
(9,"Stranded or umbilical tether (H5, H35)","8.6 percent bending stiffness (B13)","high: stranded cable, umbilicals","space radiator joints, tray tethers","low"),
(10,"Helical screw conveyor and corkscrew (H15, H16)","35-degree pitch best in gel; screw flow by tier (B16)","high: Archimedes screws, helical micro-swimmers","your powder, paste and solid heat-carrier pockets","a screw that moves a solid heat carrier in your freed volume is a candidate"),
(11,"Cholesteric helical mirror (H9)","1,310 nm needs about 873 nm pitch (B14)","high: cholesteric filters","optical layers, colour per layer","as one of your layers, a candidate"),
(12,"Mycelium, bark, cork covers (F1, W1, W2)","fire depth 35 to 67 mm; k 0.03 to 0.06; no gain over aerogel (B5, B8)","medium","covers, shells","grown, shaped, bio-based cover: trade secret recipes only")]))
A("""**Honest negatives:** golden-angle packing is not denser than a hex grid; helical channels and Tesla valves don't act at micro Reynolds numbers; DNA is a cold archive (about a billion times slower than your tower); the heat path through a bearing or gear mesh is still weak (earlier pass); bark, cork and mycelium don't beat aerogel; the Archimedes screw only moves a few millilitres per second at 10 mm; nature gives no free heat. Tree-based water lift (tension in xylem) is limited to about 120 to 130 m, so a pump-free wick lift is real only at small heads.
""")
A("""## 5. What is yours and what is not

- **Not yours and not claimable:** any natural structure, any species, any helix, Murray's law, the golden angle, the 54.7-degree angle, cochlear and DNA numbers.
- **Not yours:** the engineering uses that are already published (bio-inspired heat sinks, spiral delay lines, filament winding, bimetal coils, spiral hoses, Archimedes screws, cholesteric filters).
- **Possibly yours:** new joins to your own parts (see the table). Counsel decides; the optional contributions (the sims and the pairings) raise the same inventorship question as the graphite wrap.
- **Your nature words already in the pool:** your nautilus coolant path (17 Nov 11:52 AM), fibre-ice (fibre in ice), foam-glass hull, organic and animal materials (down, fats, skins, crustacean shells), reverse mode, hollow core. These are the hosts the joins attach to.
""")
A(f"## 6. Checks\n\n**{BC['passed']} of {BC['n']} pass:** library sizes and ids; Murray exponent 3 from an independent two-level derivation; magic angle analytic vs numeric (54.74 degrees); golden angle 137.508 degrees; Fibonacci ratio; DNA length and bit ceiling; Greenwood 10 octaves; resistive-force optimum by a second grid; spiral delay arithmetic; splitter loss; vein monotonicity; phyllotaxis sidelobe and the honest coverage negative; stiffness fall with angle; capillary lift; stranded stiffness; tapered power tree. **Not checked:** all handbook-class values (A). **Corrected during the pass:** (1) the current-tree comparison was unfair (different copper) and was redone at equal copper; (2) root-array lines shorter than 10 radii gave negative power and are now marked invalid; (3) the helical-swim note said 40 to 50 degrees but the sim gives 30 to 40 (35); (4) the fire note was reworded to say depth follows diffusivity; (5) coil friction above Dean 2,000 is marked outside the model range.\n")
A("## 7. New questions (problems for you), from Q67\n")
A("""**67. Which nature sources do you want pooled first?** Roots, branches, veins, helices in animals, or helices in plants? (They are all in; this sets the order for the next pass.)
**68. Tree manifold.** Where should a tree-shaped coolant manifold go in your stack: tower, tray, or both, and should it join your flood gate and reroute?
**69. Vein loops.** How much extra channel length (22 percent gives 99 percent served) are you willing to spend for redundancy against clogs or failed columns?
**70. Aperiodic arrays.** Would your aperture stack or emitter array be better as a golden-angle layout, to kill repeated spacing?
**71. Spiral delay.** For TwinPath, do you want the long path as a spiral, and what extra delay (in bit times) should it add?
**72. Passive reverse mode.** Could a bimetal or humidity-bending helix trigger your reverse mode with no power? What temperature should it switch at?
**73. Which animal or plant helices did we miss?** Add any species or structure you know in one line; each becomes a library entry and is mapped and tested.
""")
A(f"\nPrivate; not a filing; not legal advice. Files: `work-pool-2026-11-18/bio_lib.py`, `bio_sim.py`, `bio_checks.py`, `charts_bio.py`, `doc_bio.py`. Written {TS}.\n")
out=FS/"BIOMIMETIC-LIBRARIES-2026-11-18.md"; out.write_text("\n".join(md),encoding="utf-8"); print(out,out.stat.st_size)
