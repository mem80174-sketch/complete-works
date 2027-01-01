import json, markdown, subprocess, os, re
FS=".."; R=json.load(open("ck/vsms_results.json")); I=json.load(open("ck/vsms_items.json")); P=json.load(open("ck/vsms_plug_test.json")); CH=json.load(open("ck/vsms_checks.json")); CA=json.load(open(FS+"/COVERAGE-AUDIT-2026-11-19.json"))
def n(k,c,key): return R[k]["cases"][c]["numbers"][key]
def wmb(k,key,fmt="{:g}",mul=1): return " / ".join(fmt.format(n(k,c,key)*mul) for c in("worst","mid","best"))
H={ # id: (plain verdict, headline row text, hook)
"VAC-1":("**Helps, in the mid and best cases.** A sealed air-free panel conducts 1.1 to 5 times less heat than foam or aerogel. Real item scoring (VAC-1b below) shows large gains on the insulated store covers in mid/best; in the worst case it is about even or worse (+7% / -8% / -31% on the three items). A pin-hole ruins it (it then behaves like foam).",
   f"Heat conduction k (W/mK) {wmb('VAC-1','k_vip_eff_WmK')}; leak vs 90 mm foam, same thickness {wmb('VAC-1','leak_vs_pir_same_thickness','{:.2f}')}; thickness that matches 90 mm foam {wmb('VAC-1','thickness_for_same_leak_vs_90mm_pir_mm','{:.0f}')} mm","insul_k (items side)"),
"VAC-2":("**Almost nothing.** Light travels about 30% faster in air-core than in glass, but the lanes are short, so the whole message gets faster by well under 1%.",
   f"Saved per step (ns) {wmb('VAC-2','saved_ns_per_step','{:.0f}')}; share of message time {wmb('VAC-2','saved_share_of_message_time','{:.2f}',100)} %","msg_prop_saving, path DH"),
"VAC-3":("**Do not put a vacuum gap in the cooling path.** It blocks heat about 50 to 80 times better than an air gap, which is great for insulation and bad for cooling.",
   f"Heat flow through gap (W/m2K), air {wmb('VAC-3','h_air_W_m2K','{:.0f}')} vs vacuum {wmb('VAC-3','h_vacuum_radiation_W_m2K','{:.1f}')}","none"),
"SND-1":("**Tiny.** Sound makes the coolant stir only about a millionth as fast as the pump already moves it. Gain at the towers: nothing in the worst case, a couple of percent mid, about 6% if a lab finds the optimistic 15% coolant-side boost.",
   f"Tower heat gain % {wmb('SND-1','tower_heat_gain','{:.1f}',100)}","tower_gain_frac, tower variant S1"),
"SND-2":("**Loses to the flagship chiller.** A sound-wave refrigerator has no moving parts, but delivers only 18% to 55% as much cooling per watt.",
   f"Share of ideal (Carnot) cooling % {wmb('SND-2','thermoacoustic_pct_of_carnot','{:.0f}')} vs flagship 55; relative efficiency {wmb('SND-2','cop_ratio','{:.2f}')}","chiller_cop_mult (not wired: always loses)"),
"SND-3":("**Works only for slow re-routing.** Sound can steer a light beam, but takes 8 to 320 ns per switch and gives only 2 to 16 distinct beam positions. Only the mid and best apertures beat the 45 ns gate window.",
   f"Switch time (ns) {wmb('SND-3','access_time_ns','{:.0f}')}; beam positions {wmb('SND-3','resolvable_spots','{:.1f}')}","none"),
"SND-4":("**Works physically.** Colour (wavelength) can be the matcher: 44 to 176 distinct colours per light lane, carrying 1 to 18 Tb/s per lane.",
   f"Colours {wmb('SND-4','distinct_colours','{:.0f}')}; address bits {wmb('SND-4','address_bits_per_light','{:.1f}')}; Tb/s per lane {wmb('SND-4','aggregate_Tbps_one_lane','{:.1f}')}","none"),
"MAG-1":("**Loses to the flagship chiller** (silent, no gas, but only 40% to 130%... see numbers: 22% to 73% as efficient) and the gadolinium is a costly rare metal.",
   f"Share of ideal cooling % {wmb('MAG-1','pct_of_carnot','{:.0f}')} vs 55; relative efficiency {wmb('MAG-1','cop_ratio','{:.2f}')}; cooling W per cm3 of Gd {wmb('MAG-1','cooling_W_per_cm3_Gd','{:g}')}","chiller_cop_mult (not wired)"),
"MAG-2":("**Easy to shield.** Soft-magnetic (mu-metal) sheet cuts a steady field 50 to 600 times; a thin copper sheet kills fast-changing fields; doubling distance cuts a magnet's field 8 times.",
   f"Steady-field cut (x) {wmb('MAG-2','mu_metal_static_shield_factor','{:.0f}')}; copper sheet at 1 MHz (x) {wmb('MAG-2','copper_shield_factor_1MHz','{:,.0f}')}","none"),
"MAG-3":("**Cannot be the energy source.** A steady magnetic field stores energy only while a current keeps it up. Best practical storage is 0.6 to 22 Wh per litre; a lithium cell stores 400 to 700.",
   f"Practical Wh/L {wmb('MAG-3','practical_Wh_per_L','{:.1f}')} vs Li-ion 400-700","none"),
"MAG-4":("**Moves energy, never makes it.** A spinning magnet used as a heater has efficiency 1 (a heat pump gets 3). A spinning ring stores 43 to 120 Wh/kg, below sodium-ion batteries (110 to 160). A powder-driven ring is one-use and a class-5 safety item.",
   f"Ring Wh/kg {wmb('MAG-4','ring_energy_Wh_per_kg','{:.0f}')} vs sodium-ion {wmb('MAG-4','sodium_ion_pack_Wh_per_kg','{:.0f}')}","none"),
"MAG-5":("**Useful only for orbital builds.** In free fall there is no natural convection; a slow ring spin gives back some of it.",
   f"Pull in g {wmb('MAG-5','pull_g','{:.2f}')}; natural-convection strength vs 1 g {wmb('MAG-5','natural_convection_h_vs_1g','{:.2f}')}","none"),
"SHP-1":("**Hexagons win for flat-tiling cells.** 7% less wall than squares, 18% less than triangles. A golden-ratio rectangle uses 3% more wall than a square: no benefit.",
   "Wall per unit area: circle 3.54, hexagon 3.72, square 4.00, triangle 4.56 (same in every case); honeycomb out-of-plane stiffness = its density: "+wmb('SHP-1','honeycomb_rel_density','{:.3f}'),"none"),
"SHP-2":("**Sphere yes, egg no.** A sphere holds pressure with 25% less wall than a cylinder and leaks least heat per volume. A stretched egg is about the same as a cylinder (-7% to +5%). A sphere in a box fills only 52% of it, so it gains nothing there unless the enclosure is shaped for it.",
   f"Egg vs cylinder wall % {wmb('SHP-2','egg_vs_cylinder_mass_pct','{:+.1f}')}; sphere vs cylinder -25%","none"),
"SHP-3":("**Helix tubes help.** Coiled coolant tubes move 17% to 70% more heat; after paying for the extra pumping, the net gain is 12% to 56%.",
   f"Heat gain % {wmb('SHP-3','heat_transfer_gain_pct','{:.0f}')}; friction penalty % {wmb('SHP-3','friction_penalty_pct','{:.0f}')}; net at equal pump power % {wmb('SHP-3','net_gain_at_equal_pumping_power_pct','{:.0f}')}","none (a tube option for the cold stage)"),
"SHP-4":("**Branching trees work, with one best ratio.** Each branch should be 0.794 times the parent diameter (Murray's law); other ratios need 13% to 5 times more pumping power.",
   f"Best ratio {n('SHP-4','mid','murray_ratio')}; 0.6 ratio costs x{R['SHP-4']['cases']['worst']['numbers']['pumping_power_vs_Murray_at_equal_volume']['0.6']:.1f} / x{R['SHP-4']['cases']['mid']['numbers']['pumping_power_vs_Murray_at_equal_volume']['0.6']:.1f} / x{R['SHP-4']['cases']['best']['numbers']['pumping_power_vs_Murray_at_equal_volume']['0.6']:.1f} pumping power","none"),
"SHP-5":("**Straight (or a gentle S) is best for light lanes.** Letter shapes cost 10% to 200% more length and 0.2 to 2 dB if they have sharp corners.",
   "Length and loss per letter shape are in ck/vsms_results.json","none"),
"SHP-6":("**The golden angle gives no benefit by itself.** A sunflower spiral fits any outline with no rows, but a hexagonal lattice fits about 50% more pins at the same minimum spacing.",
   f"Sunflower spacing {n('SHP-6','mid','sunflower_closest_pair_over_sqrt_area_per_point')} vs hex {n('SHP-6','mid','hex_lattice_ideal')} (81% of hex); hex fits x{n('SHP-6','mid','hex_fits_more_pins_at_same_min_spacing_x')} more","none")}
H["MAG-1"]=(H["MAG-1"][0].replace("(silent, no gas, but only 40% to 130%... see numbers: 22% to 73% as efficient)","(silent, no gas, but only 22% to 73% as efficient)"),)+H["MAG-1"][1:]
o=["# SIMS VSMS: vacuum, sound, magnet and shape ideas, first pass","","Private to the project. 19 Nov 2026. Every number is a **textbook-physics estimate (A) with public data, pending measurement**, shown worst / middle / best. Nothing here changes any earlier result: the combine was **not** re-run. Labels: **the** = your idea in your words; **COMMON** = public textbook physics or product. Claims files untouched.","",
"## Plain summary","",
"- **Card answers recorded:** F1 = all five public materials allowed; F2 = all four size options stay open (stay at biggest, 1.25x, 1.5x, as far as room allows after your enclosure size). The 1.5x cap stays a flagged stand-in until you give an enclosure size.",
"- **18 first-pass sims built** for your vacuum (3), sound (4), magnet (5) and shape (6) ideas, each quoting your words.",
"- **What helps:** vacuum insulation panels on the insulated stores (mid/best: large gains in the real item models), hexagon cells, a sphere (not an egg) for pressure, helix coolant tubes (+12% to +56% net), branching trees at the 0.794 ratio, colour as a matcher (44 to 176 colours per lane).",
"- **What does not help the main goal:** sound at the towers (0% to +6%), sound or magnet chillers (they lose to the flagship), magnet energy storage and spinning magnets (they move energy, they cannot make it), vacuum light paths (under 1%), golden ratio on its own.",
f"- **Plug-ins ready for the next loop** (not run): tower variant S1 (sound-assisted), message path DH (D + air-core), and pseudo-materials for vacuum panels. Plug test: {sum(ok for _,ok in P['checks'])}/{len(P['checks'])} pass. Sim sanity checks: {sum(ok for _,ok in CH)}/{len(CH)} pass.",
f"- **Coverage audit:** {len(CA['rows'])} idea classes read from your {1279} messages; {len(CA['gaps'])} classes without a full model, of which **3 have no model at all** (nature-shape layouts, chip split / divide ideas, the eye-glass test) and pulsing has only an earlier screen; {len(CA['unmapped'])} idea-like messages matched nothing (mostly instructions).",
"- **Three cards** for you in CARDS-VSMS-2026-11-19.md (sixth public material; which no-model ideas to build; enclosure size).","",
"## Per-idea results (worst / middle / best)",""]
for k,v in R.items:
    pv,hl,hk=H[k]
    o+=[f"### {k}: {v['title']}","","**Your words:** "+"; ".join(v["words"]),"","**Result:** "+pv,"","**Numbers (worst / middle / best):** "+hl,"",f"**Plug-in hook:** {hk}.",""]
o+=["## VAC-1b: vacuum panels inside the real item models","","Same room, chip and wear limits as the group-2 runs. Higher score is better. Compared with the flagship pick (best aerogel/foam choice) for the same case. Estimate (A); VIP also limited to the 750 mm cap where the flagship is.","","| Item | Case | Flagship score | With vacuum panel | Change |","|---|---|---|---|---|"]
for kk,v in I.items:
    it,c=kk.split("|"); o.append(f"| {it} | {c} | {v['flagship_J']:.4g} | {v['vip_J']:.4g} | {100*v['gain']:+.1f}% |")
o+=["","Reading: the vacuum panel wins on the store covers (M3 cover, ice-module envelope PPA-2) in mid/best and loses on the battery wall item PPA-1 in worst/mid because it is heavier and costlier there. Not adopted: needs card V1 and a maker's real panel data.","",
"## How to plug the sims into the next combine (not run)","","1. `vsms_plugin.attach(C)` after importing `ultra_combine` adds tower variants S1 and S1-flat (zero-gain control) and message path DH.","2. `vsms_items.py` injects vip_w / vip_m / vip_b into the group-2 material library at run time.","3. Neutral control: S1-flat equals the saved tower exactly (tested). S1 lies between the saved tower and the W1-C variant (tested).","4. Where it matters in the combine: S1 changes only the energy cells (+0.1% to +0.6% best case); DH adds +0.07% to +0.26% to decode speed. The headline x4.96 / x5.80 / x6.76 would not move.","5. Not wired (they only lose): chiller_cop_mult from SND-2 and MAG-1.","",
"## Coverage audit: gaps (the words record vs models)","","Run with `python3 coverage_audit.py --out COVERAGE-AUDIT-2026-11-19.md` (rules live in coverage_lexicon.json; extend the lexicon, not the code). Keyword triage; a human should confirm.","","| Gap class | Messages | Status | Where it stands |","|---|---|---|---|"]
for a,b,c,d in CA["gaps"]: o.append(f"| {a} | {b} | {c} | {d} |")
o+=["","Status key: **VSMS** = now has a first-pass sim (estimate, not in the combine); **earlier-screen** = screened earlier, no knob in the combine; **no-model** = true gap. Full table and the unmatched messages: COVERAGE-AUDIT-2026-11-19.md.","",
"## Needs real-world data (before any number is trusted)","","- A vacuum-panel maker's effective k at the real size and edge loss, plus pin-hole life.","- A lab test of ultrasonic boost in the actual coolant loop (the only number that could change SND-1).","- Real Gd magnet-assembly or thermoacoustic stack data, only if you want those as chiller options.","- Your enclosure size (card V3).","",
"## Lawyer flags","","optional-engineering items are in SEALED-VSMS-2026-11-19.md (no new invention; four listed choices/combinations). Nothing sent. The powder-driven ring is your idea and a class-5 safety item: not a build suggestion.","",
"## Files","","- SIMS-VSMS-2026-11-19.md / .pdf (this), COVERAGE-AUDIT-2026-11-19.md/.json, coverage_audit.py + coverage_lexicon.json + msgs.py (in the main folder), CARDS-VSMS-2026-11-19.md, SEALED-VSMS-2026-11-19.md","- work-vsms-2026-11-19/: vsms.py, vsms_items.py, vsms_plugin.py, test_plug.py, vsms_checks.py, ck/*.json, PROGRESS-VSMS.txt",""]
md="\n".join(o); open(FS+"/SIMS-VSMS-2026-11-19.md","w").write(md)
html='<html><head><meta charset="utf-8"><style>body{font-family:Helvetica,Arial,sans-serif;font-size:10.5px;line-height:1.35;margin:18px} table{border-collapse:collapse;margin:6px 0;font-size:9.5px} td,th{border:1px solid #999;padding:2px 4px;vertical-align:top}</style></head><body>'+markdown.markdown(md,extensions=["tables"])+"</body></html>"
open(FS+"/SIMS-VSMS-2026-11-19.html","w").write(html)
subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--print-to-pdf="+os.path.abspath(FS)+"/SIMS-VSMS-2026-11-19.pdf","--no-pdf-header-footer","file://"+os.path.abspath(FS)+"/SIMS-VSMS-2026-11-19.html"],capture_output=True,timeout=170)
for f in os.listdir(FS):
    if f.startswith("SIMS-VSMS"): os.chmod(FS+"/"+f,0o600)
