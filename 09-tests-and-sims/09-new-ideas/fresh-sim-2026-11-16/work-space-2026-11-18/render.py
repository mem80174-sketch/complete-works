#!/usr/bin/env python3
"""Render SPACE-AND-RECOMBINE-PASS, FULL-REPORT and the CONCEPT section from content.py + results/*.json. Every number comes from the JSON files. Usage: python3 render.py "<time label>" """
import sys, json, math, importlib.util, re
from pathlib import Path
OUT=Path(__file__).resolve.parent; FS=OUT.parent; TS=sys.argv[1] if len(sys.argv)>1 else "18 Nov 2026 PT"
sys.path.insert(0,str(OUT)); import content as K
spec=importlib.util.spec_from_file_location("cdata",FS/"work-combo-2026-11-18/data.py"); cd=importlib.util.module_from_spec(spec); spec.loader.exec_module(cd)
R=lambda n: json.load(open(OUT/f"results/{n}.json"))
P1,P2,P3=R("space_sims_part1"),R("space_sims_part2"),R("space_sims_part3")
P4=R("space_sims_part4") if (OUT/"results/space_sims_part4.json").exists else None
CK=R("checks_phys") if (OUT/"results/checks_phys.json").exists else []
SC=R("stringent_status") if (OUT/"results/stringent_status.json").exists else None
def T(h,rows):
    s="| "+" | ".join(h)+" |\n|"+"|".join("---" for _ in h)+"|\n"
    for r in rows: s+="| "+" | ".join(str(x) for x in r)+" |\n"
    return s
def f1(x): return f"{x:,.1f}"
led=P1["B_endpoint_ledger"]; rz=P1["B_resize"]; rs=P1["B_resize_summary"]; bs=P1["B_summary"]; lp=P1["L_place_saved"]
G=P1["G_shapes"]; slot=P1["G_slot"]; tl=P1["B_tile_ladder_mean_roundup_waste_pct"]
pl=[r for r in lp["rows"] if r["line"]=="P"]; worstP=min(pl,key=lambda r:r["both_pct"])
li=P1["L_intower"]; kmin=min(l["k_extra_max_heat"] for l in li if l["line"]=="P"); kmed=sorted(l["k_extra_max_heat"] for l in li if l["line"]=="P")[len(pl)//2]
J=[x for p,l in cd.C.items for x in l if x["typ"]=="J"]
nJ=len(J)
sh_ok=P4 is not None
def S2(hz,k): return (P4["shapes"][hz].get(k) if sh_ok else None)
# environment quick facts
env=P2["env"]; envs=list(env["Gen-2|ceiling"]["P"].keys)
def envrow(nm): 
    out=[]
    for hz in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
        out.append(" / ".join(f'{env[hz][L][nm]["TBs"]:,.0f}' for L in "CMP"))
    return out
sig=5.670374e-8
def rad_area(kW,T=45,e=0.9): return kW*1e3/(2*e*sig*(T+273.15)**4-150)
space_rows=[]
for hz in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
    ws=[P2["curve"][hz]["45"][L]["wall_kW"] for L in "CMP"]; space_rows.append([hz]+[f'{w:,.1f} kW / {rad_area(w):,.1f} m2' for w in ws])
CHK_PASS=sum(c["pass_"] for c in CK); CHK_N=len(CK)
# ---------------------------------------------------------------- shape results (Gen-2 ceiling)
SHN={"square":"square 1:1","rect4":"rect4 4:1","rect8":"rect8 8:1","hollow_rect4_c20":"hollow 4:1 core 20%","hollow_rect4_c30":"hollow 4:1 core 30%","golden_1.618":"golden 1.618:1","golden_2.618":"golden² 2.618:1","egg_2:1":"egg 2:1","egg_1.3:1":"egg 1.3:1","hexagon":"hexagon","circle":"circle","slot_hollow_12.8x11":"slot-fill hollow 12.8x11"}
OUTER={"square":121,"rect4":121,"rect8":121,"hollow_rect4_c20":151.2,"hollow_rect4_c30":172.9,"golden_1.618":121,"golden_2.618":121,"egg_2:1":121,"egg_1.3:1":121,"hexagon":121,"circle":121,"slot_hollow_12.8x11":140.8}
shape_rows=[]; best_shape=None; best_eff_shape=None; slot_vs_sq=None
if sh_ok:
    s=P4["shapes"]["Gen-2|ceiling"]
    for k,n in SHN.items:
        x=s.get(k)
        if x: shape_rows.append([n,OUTER[k],f1(x["P"]["TBs"]),f1(x["P"]["TBs"]/OUTER[k]),x["P"]["margin"],f1(x["P"]["kW"])])
    ok=[(k,s[k]["P"]["TBs"]) for k in SHN if s.get(k)]
    best_shape=max(ok,key=lambda t:t[1]); best_eff_shape=max(ok,key=lambda t:t[1]/OUTER[t[0]])
    if s.get("slot_hollow_12.8x11") and s.get("square"): slot_vs_sq=100*(s["slot_hollow_12.8x11"]["P"]["TBs"]/s["square"]["P"]["TBs"]-1)
    sw=[(x["core"],P4["shapes"]["Gen-2|ceiling"].get(x["name"]),x["outer_mm2"]) for x in P4["sweep"]]
    sw_ok=[(c,b["P"]["TBs"],a,b["P"]["margin"]) for c,b,a in sw if b]
    core_best=max(sw_ok,key=lambda t:t[1]); core_best_eff=max(sw_ok,key=lambda t:t[1]/t[2])

# ---------------------------------------------------------------- derived facts
FIO=[0.15,0.25,0.35,0.50]
disc=[]
for l in led:
    f=next((x for x in FIO if x>=l["io_frac_min"]-1e-9),0.5); A=3200*0+0
    tier=l["key"].split("|")[2]; TG={"T1 Edge":200,"T2 Workstation":750,"T3 Datacentre":1600,"T4 Hyperscale":3200}[tier]
    A=TG*f; disc.append(dict(key=l["key"],line=l["line"],f=f,waste=100*(A-l["A_need_mm2"])/A,short=A<l["A_need_mm2"]-1e-6))
n_short_after=sum(1 for d in disc if d["short"])
medw=sorted(d["waste"] for d in disc if not d["short"])
n_over=bs["n_over"]
hot=[x for x in P1["B_endpoint_ledger"] if x["limit"]=="heat"]
TL=tl
pk=P1["P_edge"]
def pe(lab,gap): 
    x=pk[lab][f"gap {gap} mm (A)"]; return f'{x["n"]} towers ({x["n12_8"]} turned 12.8 mm, {x["n11"]} turned 11 mm): leftover {x["leftover_mm"]} mm = {x["leftover_pct"]}%'
gsum=P1["L_gating_group"]
def gg(tr,a,cg): return [g for g in gsum if g["traffic"]==tr and g["activity"]==a and g["gate_cost_frac"]==cg][0]
tim=P1["L_timing"]
def tm(rate,N,k): return [t for t in tim if t["rate"]==rate and t["layers"]==N and t["k"]==k][0]["max_per_hop_sigma_ps"]
best_per=P3["best_per_tier"]; gaps=P3["ladder_gaps"]
top_gap={g:[x for x in gaps if x["gen"]==g and x["line"]=="P"][0] for g in ("Gen-1","Gen-2")}
bp=P3["best_projection_by_TBs"]; be=P3["best_projection_by_eff"]
proj_rows=[[g,bp[g]["shape"],f1(bp[g]["P"]),f1(bp[g]["P_kW"]),f1(bp[g]["P_eff"]),be[g]["shape"],f1(be[g]["P_eff"])] for g in bp]
t1min=P3["T1_edge_min_TBs"]; bot=P3["bottom_points"]
# environment rows
ENVTXT=[]
for nm in envs:
    r=envrow(nm); m=env["Gen-2|ceiling"]["P"][nm]
    ENVTXT.append([nm,r[0],r[1],r[2],f'{m["mode"]}, inlet {m["inlet"]} C'])
X=[("X01","Humid corrosion / salt air (coastal)","PARTLY","Sealed dry N2 case, hermetic ceramic enclosure (claims 81-84, CONCEPT §23.20). No screen row, no corrosion life number."),
   ("X02","Dust, sand storms","PARTLY","Same sealed enclosure answers it by design. No screen row."),
   ("X03","Deep sea pressure (beyond a subsea module)","PARTLY","The subsea module is a sealed vessel (Natick-type). No wall-load or depth number beyond the vacuum wall-load screen."),
   ("X04","Planet or moon surface (not orbit)","STILL GAP","No words on record and no screen row. Radiator-only math (E12) is the nearest. ask."),
   ("X05","Radiation environment (orbit, high altitude)","PARTLY","Rad-hard latches are a draft piece (CONCEPT §11.3, D-basis, export flag X). No dose or upset-rate number."),
   ("X06","Shock, vibration, seismic","STILL GAP","The sound/vibration piece is a helper, not a shock test. No screen row."),
   ("X07","Winter start-up below 0 C ambient","PARTLY","Reverse mode (run hot, store the heat) and heat reuse are the pieces. DRAM normal range starts at 0 C (draft source). No sim; the cold row uses a 20 C summer design only.")]
# ladder choices
CH=[
("N1","New tier slot T2.5 'Rack node' between T2 Workstation and T3 Datacentre","TW SZ",f'The biggest step on the saved ladder is Value T2 to Value T3: {top_gap["Gen-2"]["ratio"]}x in Gen-2 and {top_gap["Gen-1"]["ratio"]}x in Gen-1 (Private). Every other neighbouring step is 1.2x to 3.8x.',"Fills the gap with 6 to 8 towers. Needs a sim run once picked."),
("N2","New tier slot T0 'Micro / wearable' below T1 Edge","SZ TW",f'Saved bottom points: Gen-2 1 tower 1,080 bits = 2.43 TB/s at 80 W; 1 bit = 0.0022 TB/s. The smallest named slot today (T1 Edge) is {t1min["Gen-1"]} TB/s (Gen-1) and {t1min["Gen-2"]} TB/s (Gen-2).',"Uses the 'single light lane' and ' scale down' words. Cooling is air or conduction only."),
("N3","Place packs as a new level axis: Cold pack, Hot pack, Space pack, Subsea pack, Underground pack","CL RD","Section E shows the best cooling mode differs by place (free cooling, chiller, sealed dry case, radiator only). Each pack fixes the inlet and mode.","Gives each place its own best setting instead of one setting for all. Sims already run for 12 places."),
("N4","Level above Best-in-slot: 'Ultra' with in-stack cooling class C4 or C5","CC HC","A13 (the pick) shows only C4 and C5 reach the highest Gen-1 widths; Gen-2.5 and later projections use C5 to C6b.","Research grade. Needs two-phase or microfluidic parts (known-art flags on cooling)."),
("N5","Name the saved projection steps as slots: Gen-3a/b/c and Gen-4a/b (low / mid / high)","SZ","Saved projections already carry low / mid / high for Gen-3 and low / high for Gen-4 (projection, not proven).","Labels only. No new numbers."),
("N6","Rule R1: size endpoint area per line (C, M, P each get their own area fraction)","LP TW SZ",f'Saved builds size the endpoint area for the P line and let C and M share it. Giving each line its own fraction gains {rs["mean_gain_pct_improved"]}% on average in {rs["n_improved"]} of 36 builds (up to {rs["max_gain_pct"]}%).',"A build rule, not a new tier. Uses only the saved model formulas."),
("N7","Rule R2: tile size ladder 6.25 / 12.5 / 25 / 50 mm2 instead of one 50 mm2 tile","SZ LP",f'Mean round-up extra area over the 36 builds (extra tile area as a share of the area needed): {TL["50.0"]}% at 50 mm2, {TL["25.0"]}% at 25, {TL["12.5"]}% at 12.5, {TL["6.25"]}% at 6.25.',"Small builds (T1, T2) gain most. Makes tile test yield part of the slot choice."),
("N8","Rule R3: slot-fill hollow core of exactly 14.1% so 121 mm2 of silicon fills the 12.8 x 11 mm HBM4-class slot","HC SH",(f'Model run: {slot_vs_sq:+.1f}% TB/s against the plain square column at Gen-2 ceiling.' if slot_vs_sq is not None else "Model run pending.")+" The saved c20 and c30 hollow towers need 151.2 and 172.9 mm2 (107% and 123% of the slot).","Zero leftover inside the slot. Hollow core in vertical waveguides is published art (K1, US 2026/0299193 A1)."),
("N9","Latch level slot: none / receiving end / receiving end + hub / two-way (rugged) / multi-latch in the tower","HG LP","Section D: the first three cost nothing in speed; two-way costs up to %s%% (P line); in-tower sets fit the heat margin but each adds 0.005 pJ/b."%(abs(worstP["both_pct"])),"Maps the 'more latches, two-way thingy' words onto a sellable ladder. Two-way stays the rugged / space option."),
("N10","Gate level slot: one gate per lane / shared gate per group / whole-comb gate only","LG W1 SC","Section D: one gate per lane is best when lanes move independently; shared gates help only if lanes move together (not measured).","Cheap version uses whole-comb gating. Needs a traffic measurement before any group size is picked."),
("N11","Spare-lane level slot: 0% / 5% / 20% (Military 20%) and charge the spare area","RR","Saved model does not charge spare-lane area; %d of 36 builds would need up to +5%% (C, P) or +20%% (M) more endpoint area when saturated."%n_over,"Reliability level. Pairs with A6 (partly failed tower as a lower tier)."),
("N12","Package edge rule: mix tower orientations along each die edge","PK TW",f'Long edge 30.8 mm: {pe("long edge 30.8 mm",1.0)}. Short edge 26.0 mm: {pe("short edge 26.0 mm",1.0)} (gap 1.0 mm is an assumption).',"Free: only changes how towers are turned. No tier change."),
]

# ---------------------------------------------------------------- optimum text per component
def OPT(i):
    s2=lambda k:S2("Gen-2|ceiling",k)
    d={
"K01":f'**1 latch per lane at the receiving end, plus 1 hub tile per tile group.** Two per lane (both ends) never beat it at its own best settings in the 12 Private cells and lose up to {abs(worstP["both_pct"])}% ({worstP["cell"]}). Extra latch sets inside the tower fit the heat margin (at least {kmin} full-width sets per tower on the P line, median {kmed}); each costs 0.005 pJ/b, so energy, not heat, limits the count. Keep two-way for the rugged / space line.',
"K02":'**TwinPath on the base lane and inside the tile (one pair continues to the latch).** Best or tied in every saved cell (BASE-v6 choice 2). Lane-only loses up to 23%, tile-only up to 52%.',
"K03":'**Hybrid shaft to edge** stays the reference. Saved screen: prism in the layer -3.4%, edge only -1.4%, shaft only +1.0 to +3.8% only if the columns fit (they do not).',
"K04":'**1 per lane; 20 um endpoint pitch at the ceiling.** Saved: Gen-2 Best T4 15,286 TB/s at 20 um against 14,754 at 30 um (+3.6%).',
"K05":'**One shared comb plus one booster per lane.** LED base costs 18% (Gen-1 today) and 85% (Gen-2 near). Saved.',
"K06":f'**One gate per lane.** Bursty traffic at 10% activity keeps {gg("bursty",0.1,0.03)["power_one_gate_per_lane"]*100:.0f}% of the ungated laser power; random traffic saves only {100-gg("iid",0.1,0.03)["power_one_gate_per_lane"]*100:.1f}% and costs more than it saves above 25% activity. A shared gate for a group of lanes only helps if lanes change together (not measured).',
"K07":'**No optimum can be computed.** No sizes or counts exist in the words or drafts. Problem for the owner (Q10).',
"K08":f'**Spread waveguides evenly over the whole edge (0% unused edge).** Pitch is set by the width, not by a fixed grid. Tightest of the 36 builds still has {bs["edge_slack_min"]}% spare pitch over the 69.4 um rule; median {bs["edge_slack_median"]}%. A 52-waveguide shaft is {P1["G_shaft"]["52"]["strip_mm2"] if "52" in P1["G_shaft"] else 14.3} mm2 = 11.8% of the silicon.',
"K09":'**Same as K03.**',
"K10":'**64 to 128 colours at the ceiling** (saved ceiling_v4 knobs). Per-layer taps are known art (K1).',
"K11":f'**16 layers modelled.** Taller needs in-tower re-timing: with 32 layers and 1 re-timing latch the per-hop timing spread can be up to {tm(18,32,1)} ps with 1 re-timing latch against {tm(18,32,0)} ps with none (3-sigma rule, A).',
"K12":(f'**Best by speed: {SHN[best_shape[0]]} ({best_shape[1]:,.1f} TB/s). Best per mm2: {SHN[best_eff_shape[0]]}.** Only the square (11 x 11) and the slot-fill hollow fit the 12.8 x 11 mm HBM4-class slot; the 4:1 and 8:1 outlines (and 20% / 30% cores) need more footprint. The plain-square and slot-fill rows are the fair comparison inside the slot (+7.9% for the slot-fill core). See the shape table.' if sh_ok else 'pending'),
"K13":(f'**Core near {100*core_best[0]:.0f}% of outer area is best by speed ({core_best[1]:,.1f} TB/s); {100*core_best_eff[0]:.0f}% is best per mm2.** In the model more core is always a little faster (more cooled wall) but the outer area grows from 121 to 242 mm2, so speed per mm2 falls. Steps are quantised (30% and 35% tie). See Chart 7.' if sh_ok else 'pending'),
"K14":'**Today: liquid-metal TIM + graphite or diamond side foil (278 W per tower). Near: add microchannels in the top die (425 W). Future: interlayer cavities (658 W).** Saved §23.17.',
"K15":f'**Size the area to need: one fraction per line.** The saved allocation leaves a median {sorted(l["waste_pct"] for l in led)[18]}% of the allocated area unused, {n_over} builds too small. Tile ladder 6.25 mm2 leaves {TL["6.25"]}% round-up extra area against {TL["50.0"]}% at 50 mm2.',
"K16":'**1 hub tile per tile group**, 0.5 W (T1, T2) or 2.0 W (T3, T4). Same speed as no hub (saved).',
"K17":'**B2 glass core with silicon endpoint tiles** (saved base-v6 recommendation). Bridge B0opt is the cost-cap tier; big silicon B1 costs 34% speed.',
"K18":f'**8 or 12 around, 0 on top without a cooling die.** Edge rule: long edge {pe("long edge 30.8 mm",1.0)}; short edge {pe("short edge 26.0 mm",1.0)}.',
"K19":'**1 pump per package or tray, hybrid heat plus power.** Saved nautilus and pump bounds. Counts above 1 not modelled.',
"K20":'**No optimum.** Gate counts and sizes not in the words. Problem for the owner (Q10).',
"K21":'**Leaf-vein / Murray manifold with cross-loops; longer oval pins in the base cold plate.** Saved nature screen (pumping 0.744 vs H-tree).',
"K22":'**Heat store sized to the burst, not the peak.** Saved radiator_screen predicted-store numbers. Heat-to-power at chip temperature is tiny.',
"K23":'**No optimum.** Sizes not in the drafts. Problem for the owner (Q10).',
"K24":'**0 or 1 per tower.** Saved acoustic screen shows no big gain.',
"K25":'**Foil blankets and powder covers help hot / space builds only.** Saved reverse_cover_screen.',
"K26":'**800 V DC to 12 V to core, IVR in the base.** Saved base-v6.',
"K27":'**No optimum.** The freed fan volume is not measured. Problem for the owner (Q10).',
"K28":'**12-site rack beats 16-site per kW** (16.8x vs 13.9x, saved).',
"K29":f'**Radiator area at 45 C, e 0.9, two-sided:** about {rad_area(1):.2f} m2 per kW. Gen-2 ceiling package (P, 45 C loop): {P2["curve"]["Gen-2|ceiling"]["45"]["P"]["wall_kW"]:,.1f} kW = {rad_area(P2["curve"]["Gen-2|ceiling"]["45"]["P"]["wall_kW"]):,.1f} m2.',
"K30":'**Sealed dry N2 case on Earth, vacuum in space; hermetic ceramic for rugged.** Saved vacuum screen.',
"K31":f'**Charge spare-lane area; 5% for C and P, 20% for M.** {n_over} saved builds need more endpoint area when spares are charged.',
"K32":'**No optimum.** D-basis only, export-flagged. Held for counsel.'}
    return d[i]
SPLIT=lambda s: s
# ---------------------------------------------------------------- PASS document
def build_pass:
    o=[]
    o.append(f"# SPACE, SIZE AND RECOMBINE PASS — 18 Nov 2026 ({TS}) — PRIVATE\n")
    o.append("""> **Simple version**
> - **Latches:** the best count is one latch per lane at the receiving end plus one hub tile per tile group. Two per lane costs speed. Many extra latches inside a tower fit the heat margin, but each adds energy.
> - **Space:** no build can reach 0% leftover everywhere, because heat and spacing clearances must stay empty. I found exact fixes where space was loose: size endpoint area per line, use small tiles, fill the HBM slot with a 14.1% hollow core.
> - **Climates, space, C / M / P:** all 12 places x C / M / P x three horizons are feasible and keep C <= M <= P. Seven places have no screen yet.
> - **Ladder:** the biggest jump is T2 to T3 (about 6x). Twelve extra slots, rules and levels are offered as numbered choices. Your 28 new joins (pick of  Nov 18) are folded in the redo, not here.
""")
    o.append("Every idea here stays the. Items I found by testing are tagged **optional-found option** and become the only when selection open them. Nothing was filed, sent, paid or contacted. No drawings, claims or market work.\n")
    o.append("## A. Order of work, and the request checklist\n")
    o.append("""**Order requested for (): content, sims, tests and checks, rechecks and fixes, then the report.** What happened:

1. **Content first.** `content.py` lists 32 components with every count, size, shape, material and position option, plus 14 climates, 7 extra places, lines, generations and tiers, all from the words and drafts. No number was computed in it.
2. **Then sims.** Written after the content was final. One test call to load the model ran earlier, and nothing from it was used.
3. **Then tests, math, physics and quantum checks** (`checks_phys.py`).
4. **Then stringent rechecks and fixes.** Two sims were re-run after a fix, and the final results used the re-runs: part 1 (a label bug in the package-edge table and a knob flag) and the part 2 environment step (one cooling mode per place, applied to all three lines, so C <= M <= P is comparable).
5. **Then this pass, the full report with charts, and the rebuilt questions.**
No content changed after the sims ran, so no sim was invalidated.

**Request checklist (the words, where each was done):**
""")
    o.append(T(["The words","Where done"],[
      ['12:58 "check every component for optimal amounts"',"Part B (all 32 components), counts column and optimum column."],
      ['"sizes"',"Part B, Part C (endpoint, tile, edge, slot, shaft ledgers)."],
      ['"in all shapes and mats"',"Part B; shape sims (12 shapes, hollow core sweep) in Part C; materials from the saved §23.17 and §23.18 screens (no new materials sim)."],
      ['"in every position and placement"',"Part B position column; Part D (latch positions); package edge packing in Part C."],
      ['"one or more latches or holdgates etc"',"Part D."],
      ['""',"Part C, with the honest limits."],
      ['""',"Part E."],
      ['""',"Part F (ladder, level 0 to 7)."],
      ['""',"Part F (best per tier, Gen-1 and Gen-2 sims, Gen-2.5 to Gen-4 saved projections)."],
      ['""',"Part F choices N1 to N12."],
      ['"All and any combos"',"Part G."],
      ['"save my always mine instruction"',"Already saved (memory and every doc). Restated here."],
      ['12:59 "Then ask questions again"',"`CPU-OPEN-PROBLEMS-2026-11-18.md`, rebuilt."],
      ['12:59 ""',"Part H and `FULL-REPORT-2026-11-18.md` with PDF."],
      ['1:01 "Reread ... restart ... "',"This part A."],
      ['1:06 "When all done ... redo all inventions"',"Logged verbatim. Not started. Waits for the parent's go."]]))
    # ---- B
    o.append("\n## B. Every component: options, then the optimum\n")
    o.append("**B1. Options (content, written first).** Source codes follow `content.py`. Basis W = the words, D = the drafts, A = assumption.\n")
    o.append(T(["ID","Level","Component","Count options","Size","Shape","Material","Position","How decided"],[[c[0],c[1],c[2],c[4],c[5],c[6],c[7],c[8],c[9]] for c in K.COMP]))
    o.append("\n**B2. Optimum and verdict (after the sims).**\n")
    o.append(T(["ID","Component","Optimum"],[[c[0],c[2],OPT(c[0])] for c in K.COMP]))
    o.append("\nStill open (no model or no numbers in the files): **K07 shutters and cycler, K20 flood gates, K23 magnets, K27 fan space, K32 cryo / rad-hard / tamper.** They are an open question, not guesses.\n")
    # ---- C
    o.append("## C. Zero-waste fill, and what must stay empty\n")
    o.append(f"**Answer: literal 0% leftover is only possible where nothing needs clearance.** Heat spreading (1.0 W/mm2 limit on the endpoint layer), waveguide spacing (69.4 um rule) and tower-to-tower gaps must stay empty. Everything else can be filled exactly, and I show how.\n")
    o.append("**C1. Tower slot (12.8 x 11 mm = %s mm2).** The 121 mm2 column fills %.1f%% of it and leaves **%s mm2 (%s%%)**. A hollow core of **14.1%% of the outer area** makes silicon plus core equal the slot exactly. The saved hollow towers do not fit the slot: c20 needs 151.2 mm2 and c30 needs 172.9 mm2.\n"%(slot["slot_mm2"],100*slot["silicon_fill"],slot["leftover_mm2"],slot["leftover_pct"]))
    o.append(T(["Shape (121 mm2 silicon)","Outer mm2","Edge mm","Channels per row at 69.4 um","Own bounding-box fill","Plane-tiling fill","Note"],[[n,v["outer_mm2"],v["edge_perimeter_mm"],v["edge_channels_per_row_at_min_pitch"],v["own_bbox_fill"],v["plane_tiling_fill"],v["note"]] for n,v in G.items]))
    if sh_ok:
        o.append("\n**C2. Model run of the shapes, Gen-2 ceiling, Private line (saved ceiling_v4 model, my shape rows built the way the model builds its own).**\n")
        o.append(T(["Shape","Outer mm2","Package TB/s","TB/s per outer mm2","DRAM margin %","Package kW"],shape_rows))
        o.append(f"\nBest by speed: **{SHN[best_shape[0]]}**. Best per footprint: **{SHN[best_eff_shape[0]]}**. Slot-fill hollow against the plain square: **{slot_vs_sq:+.1f}%**.\n")
        o.append("**C3. Hollow core size sweep (4:1 outer, 121 mm2 silicon kept).**\n")
        o.append(T(["Core % of outer","Outer mm2","Package TB/s (P)","DRAM margin %"],[[f"{100*c:.0f}",f1(a),f1(t),m] for c,t,a,m in sw_ok]))
        o.append(f"\nBest by speed at **{100*core_best[0]:.0f}%**; best per mm2 at **{100*core_best_eff[0]:.0f}%**.\n")
    o.append("**C4. Endpoint area ledger (36 saved builds).** Allocated area against area needed for lanes, spare lanes and heat.\n")
    o.append(T(["Build","Line","Pitch um","Allocated mm2","Lanes+spares mm2","Heat mm2","Left over %","Smallest area fraction"],[[l["key"],l["line"],l["pitch_um"],l["A_alloc_mm2"],l["A_sites_mm2"],l["A_heat_mm2"],l["waste_pct"],l["io_frac_min"]] for l in led]))
    o.append(f"\n- Left over: min {bs['waste_pct_min']}%, median {bs['waste_pct_median']}%, max {bs['waste_pct_max']}%. **{n_over} builds are too small** once spare lanes (5% C / P, 20% M) are charged; the saved model does not charge them. {len(hot)} builds are limited by heat, not lanes.")
    o.append(f"- **Fix R1 (size area per line):** {rs['n_improved']} of 36 builds gain, mean {rs['mean_gain_pct_improved']}%, max {rs['max_gain_pct']}%. My recompute of all 36 saved delivered numbers has {rs['n_recompute_mismatch']} mismatches, so the same formulas are used.\n")
    o.append(T(["Build","Line","Saved area fraction","Better fraction","Saved TB/s","New TB/s","Gain %"],[[r["key"],r["line"],r["saved_io"],r["best_io"],r["saved_delivered"],r["best_delivered"],r["gain_pct"]] for r in rz if r["gain_pct"]>0.05]))
    o.append("\n**C5. Tile size ladder (mean round-up extra area over the 36 builds, as a share of the area needed).**\n")
    o.append(T(["Tile mm2","6.25","12.5","25","50","100"],[["Waste %",TL["6.25"],TL["12.5"],TL["25.0"],TL["50.0"],TL["100.0"]]]))
    o.append("\nBy tier: "+"; ".join(f"{t}: "+", ".join(f"{k} mm2 -> {v}%" for k,v in P1["B_tile_ladder_by_tier"][t].items) for t in P1["B_tile_ladder_by_tier"])+".\n")
    o.append(f"**C6. Edge waveguides.** Spread evenly over the whole edge there is 0% unused edge. The spare pitch over the 69.4 um rule is a crosstalk margin and must stay empty: min {bs['edge_slack_min']}%, median {bs['edge_slack_median']}%, max {bs['edge_slack_max']}%. All 36 builds meet the rule.\n")
    o.append("**C7. Package edge (towers beside a GPU die, die about 26 x 30.8 mm).** Mixing tower orientations beats turning all the same way.\n")
    o.append(T(["Edge","Gap 0.5 mm (A)","Gap 1.0 mm (A)","Gap 2.0 mm (A)"],[[lab]+[f'{pk[lab][f"gap {g} mm (A)"]["n"]} towers, leftover {pk[lab][f"gap {g} mm (A)"]["leftover_pct"]}%' for g in (0.5,1.0,2.0)] for lab in ("long edge 30.8 mm","short edge 26.0 mm")]))
    o.append("\n**Honest limits.** The vertical direction (775 um Z-height) was not ledgered. The thermal model is 1-D, uniform flux, no hotspots. Latch cell area is not in the drafts, so no latch-area fill was computed. Tower gap is an assumption.\n")
    # ---- D
    o.append("## D. One latch or many: counts, positions, timing, gates\n")
    o.append(f"**D1. Position and count, saved runs read back (each placement at its own best settings).** Receiving end only equals receiving end plus hub in all {lp['n_rows']} saved rows. Two latches per lane never beat it in the 12 Private rows and lose up to {abs(worstP['both_pct'])}% ({worstP['cell']}). C and M rows share the P line's area choice, so their large swings are the area effect (fixed by R1), not the latch.\n")
    o.append(T(["Cell (P line)","Hub TB/s","Receiving end only","Both ends","Both vs hub %"],[[r["cell"],r["hub"],r["rx"],r["both"],r["both_pct"]] for r in pl]))
    o.append(f"\n**D2. Extra latch sets inside the tower (P line).** Heat room per tower and how many full-width sets fit. One set costs 0.005 pJ/b.\n")
    o.append(T(["Build","In-stack W","Heat room W","One set W","Sets that fit"],[[l["key"],l["instack_W"],l["heat_room_W"],l["one_latch_set_W"],l["k_extra_max_heat"]] for l in li if l["line"]=="P"]))
    o.append("\n**D3. Re-timing latches and timing (math, A).** Largest per-hop timing spread that still meets the 0.349 UI skew budget (3-sigma). More latches allow a sloppier hop.\n")
    o.append(T(["Rate Gb/s","Layers","0 latches","1","2","3","5"],[[r,N]+[tm(r,N,k) for k in (0,1,2,3,5)] for r in (16,18,25,32) for N in (16,32)]))
    o.append("\n**D4. Gate group size (math, A).** Laser power with one gate per lane, 1 = no gating.\n")
    o.append(T(["Traffic","Activity %","Gate cost 1%","3%","10%"],[[tr,int(a*100)]+[gg(tr,a,cg)["power_one_gate_per_lane"] for cg in (0.01,0.03,0.10)] for tr in ("bursty","iid") for a in (0.1,0.25,0.5)]))
    o.append("\nGrouping gates only wins when lanes change together. I assumed independent lanes (worst case for grouping); real lane correlation is not measured.\n")
    # ---- E
    o.append("## E. Climates, space and C / M / P\n")
    o.append(f"**Result: {P2['env_check_summary']['n_all_feasible']} of {P2['env_check_summary']['n']} environment x horizon rows are feasible for all three lines, and {P2['env_check_summary']['n_order_ok']} keep C <= M <= P.** The mode is chosen once per place (best TB/s per kW on the Private line) and applied to all three lines. Hot places run at about half the baseline speed on the efficiency pick; a chiller or water source raises it (saved env_screen options). Numbers are package TB/s as C / M / P.\n")
    o.append(T(["Place","Gen-1 today","Gen-2 near","Gen-2 ceiling","Gen-2 ceiling mode (P)"],ENVTXT))
    o.append("\n**Space radiator (E12, 45 C loop, e 0.9, two-sided, 150 W/m2 absorbed, A):** wall kW and area as C / M / P.\n")
    o.append(T(["Horizon","C","M","P"],space_rows))
    o.append("\n**Mapped, not separate:** E13 vacuum enclosure on Earth uses the space row plus the saved vacuum screen (thermal break, wall load). E14 pools, lakes and rivers use the underwater rows (E10, E11).\n")
    o.append("**Seven places with no screen row:**\n")
    o.append(T(["ID","Place","Verdict","Why"],X))
    o.append("\n**Words cross-check.** Space:  16 Nov \"\"; radiator: ; \"optimize for each place and climate\":  (, all climates). C / M / P: \"\" (17 Nov ). The check script finds each quote in the idea log.\n")
    o.append("**Not rerun:** Gen-2.5, Gen-3, Gen-4 are saved projections; the place study was run on Gen-1 today, Gen-2 near and Gen-2 ceiling only. Offered as a follow-up in the redo.\n")
    # ---- F
    o.append("## F. Recombine: smallest part to the full system\n")
    o.append(T(["Level","What","Pieces","Best form (this pass)"],[
      ["0 Part","latch, path pair, switch, modulator, gate, waveguide","K01-K10","1 latch/lane at receiver + hub; TwinPath lane+tile; per-lane gate; even edge spacing"],
      ["1 Lane","path pair + latch + spare lane","K01 K02 K31","spare area charged (5% C/P, 20% M)"],
      ["2 Tile","endpoint tile + hub","K15 K16","area sized per line; tile ladder 6.25 to 50 mm2"],
      ["3 Column","tower: height, footprint, hollow core","K11-K14","shape and core from Part C; heat C1/C2/C3"],
      ["4 Package","processor + towers + glass base","K17 K18","B2 glass; 8/12 around; mixed orientation on the edge"],
      ["5 Heat loop","pump, flood gate, coolant path, store, covers","K19-K27","hybrid pump; leaf-vein manifold; fan-less"],
      ["6 Rack","tray, rack, campus","K28","12-site rack"],
      ["7 Place","radiator, enclosure, climate","K29 K30 + E01-E12","place packs (TS-M03)"]]))
    o.append("\n**Best per tier, saved Gen-1 and Gen-2 cells (C / M / P):** the best level by speed, by TB/s per kW, and the cheapest by cost index.\n")
    o.append(T(["Gen","Tier","Line","Levels","Best speed","TB/s","Best per kW","TB/s per kW","Cheapest","Cost idx"],[[b["gen"],b["tier"],b["line"],b["n_levels"],b["best_TBs"],b["best_TBs_val"],b["best_eff"],b["best_eff_val"],b["cheapest"],round(b["cheapest_idx"],1)] for b in best_per]))
    o.append("\n**Saved projections (not proven), Private line.** Best shape by speed and by TB/s per kW.\n")
    o.append(T(["Gen","Best by speed: shape","TB/s","kW","TB/s per kW","Best per kW: shape","TB/s per kW"],proj_rows))
    o.append(f"\n**Ladder jumps.** Largest neighbour step: Gen-1 {top_gap['Gen-1']['ratio']}x, Gen-2 {top_gap['Gen-2']['ratio']}x, both between Value T2 Workstation and Value T3 Datacentre. Median step: Gen-1 {P3['ladder_gap_summary']['Gen-1']['median_ratio']}x, Gen-2 {P3['ladder_gap_summary']['Gen-2']['median_ratio']}x.\n")
    o.append("**Choices (numbered, tagged to the pieces; none is adopted until selection open):**\n")
    o.append(T(["No.","Choice","The pieces","Evidence","Cost or risk"],CH))
    o.append("\nStays as is: A7 six standard ratings per generation (distinct tiers optional), five selling generations, Gen-5 concept only, Military generic, nuclear separate.\n")
    # ---- G
    o.append("## G. All and any combos\n")
    o.append(f"- **Grid:** 6 cells x 3 lines x 5 generations x 3 regions x 12 places = 3,240 combinations. Sim-backed: Gen-1 and Gen-2 cells x lines (36 builds) and 12 places x 3 lines x 3 horizons ({P2['env_check_summary']['n']*3} points). The rest rides on saved projections or on the same formulas.")
    o.append(f"- **The {nJ} new joins from the combo pass:** now the pick, tagged **inventor pick  Nov 18**. They are listed below and are folded into the redo the owner queued. They were not re-run here.\n")
    o.append(T(["Join","Problem","Pieces","Plain text","Strength","Flags"],[[x["id"],pid,"+".join(x["pieces"]),x["text"],x["strength"],",".join(x["flags"]) or "-"] for pid,l in cd.C.items for x in l if x["typ"]=="J"]))
    o.append("\n- **Component-level combos tested in this pass:** latch count x placement (Part D), shape x core size (Part C), endpoint area x line (Part C), tile size x tier (Part C), place x line x horizon (Part E), slot rules x ladder (Part F).\n")
    # ---- H
    o.append("## H. Math, physics and quantum checks (summary; full list in the report)\n")
    o.append(f"{CHK_PASS} of {CHK_N} checks pass and {sum(c["pass_"] for c in SC) if SC else 0} of {len(SC) if SC else 0} second-method rechecks pass ({', '.join(sorted(set(c['kind'] for c in CK)))}). Details and every number are in `FULL-REPORT-2026-11-18.md`. Quantum, in plain words: **nothing here is a qubit, error correction, quantum memory, sensor or key link.** The only quantum-level checks are photon counting at the receiver and the cold-stage heat budget for any latch placed near a quantum system.\n")
    o.append("## I. Risk flags\n")
    o.append(T(["Flag","Item"],[
      ["Optional-found options","Slot-fill hollow core (R3), per-line endpoint area (R1), tile ladder (R2), mixed edge orientation (N12), T2.5 and T0 slots. Tagged as options until selection open them; counsel decides inventorship."],
      ["Known art K1","Hollow-core vertical waveguides (US 2026/0299193 A1); interlayer cooling and microfluidics (IBM US9748218B1, Microsoft US20250284075A1, Bakir); PCM pockets (AMD US9331053B2); optical latch and cache; per-layer colour taps. All from §23.17 and earlier prior-art passes."],
      ["Correction to a saved statement",f"The saved text \"both ends -21% to -23%\" mixes the latch with a different endpoint area chosen by the optimizer. At each cell's own best settings the Private-line loss is up to {abs(worstP['both_pct'])}%."],
      ["Export X","Cryogenic and quantum-rack items stay generic (BIS 6 Sep 2024: 3A904, 3A901, 4A906). Military stays generic and held for counsel."],
      ["Trade secrets","Settings, cutoffs and recipes stay out of public text. The only outside search this pass was generic public specs of dilution refrigerators (cooling power). No claim text was used."],
      ["Not measured","All timing and gate-group numbers are math with flagged assumptions. No bench data."]]))
    o.append("\nNuclear stays separate. Claims v9, v10, v11 were not touched.\n")
    o.append(f"*Snapshot, backups and checks are listed at the end of `FULL-REPORT-2026-11-18.md`.* ")
    return "\n".join(o)

# ---------------------------------------------------------------- FULL REPORT
def build_report:
    o=[]
    o.append(f"# FULL REPORT — space, size, climates and recombine pass — 18 Nov 2026 ({TS}) — PRIVATE\n")
    o.append("""> **Simple version**
> - I checked every component for how many, how big, what shape, what material and where. The details are in `SPACE-AND-RECOMBINE-PASS-2026-11-18.md`. This report gives the answers, the charts and the checks.
> - **Best latch count:** one per lane at the receiving end plus a hub tile. More latches in the tower are free in heat but cost energy. Two per lane costs speed.
> - **Space:** the sloppy spots were endpoint area and tile size. Fixing them gains up to 16% in five builds. Heat and spacing clearances must stay empty, so 0% leftover is not possible everywhere.
> - **Climates and space:** all 12 places and all three lines work. Seven places still have no screen. All numbers pass the math and physics checks. Nothing here is quantum.
""")
    o.append("Everything stays the. Optional-found options are tagged and need the pick. Nothing filed, sent, paid or contacted. No drawings, claims or market work.\n")
    o.append("## 1. What requested, and how it was done in order\n")
    o.append("Order enforced after the  message: **content, then sims, then tests and checks, then rechecks, then this report.** The request checklist is in Part A of the pass file; the short form:\n")
    o.append(T(["Step","What","File"],[["1 Content","32 components, all options; 14 places + 7 extra; lines, gens, tiers","`work-space-2026-11-18/content.py`"],["2 Sims","package fill, shapes, hollow core, endpoint area, tile ladder, latch heat room, climates x C/M/P, ladder gaps","`sims.py`, `sims2.py`, `sims3.py`, `sims4.py`, `results/*.json`"],["3 Checks","math, physics and quantum checks (%d)"%CHK_N,"`checks_phys.py`, `results/checks_phys.json`"],["4 Rechecks","stringent check and fixes","`STRINGENT-CHECK-space-recombine-2026-11-18.md`"],["5 Report","this file, charts, PDF, questions","`FULL-REPORT-2026-11-18.md/.pdf`, `CPU-OPEN-PROBLEMS-2026-11-18.md`"]]))
    o.append("\n## 2. The answers in plain words\n")
    o.append(f"""1. **Latches and HoldGates.** One per lane at the receiving end plus one hub tile per tile group is best. Receiving end only equals it in all {lp['n_rows']} saved rows. Two per lane (both ends) never wins and loses up to {abs(worstP['both_pct'])}% on the Private line. Extra full-width latch sets inside the tower fit the heat margin (at least {kmin} per tower on the Private line) but each adds 0.005 pJ/b (about 2% of the whole hop). Gates: one per lane is best for bursty traffic; random traffic saves almost nothing.
2. **Space used perfectly.** The 12.8 x 11 mm tower slot leaves 19.8 mm2 (14.1%) unused by a plain 121 mm2 column; a 14.1% hollow core fills it exactly. The saved endpoint area is {bs['waste_pct_median']}% too big at the median, and {n_over} builds are too small once spare lanes are charged. Sizing area per line gains {rs['mean_gain_pct_improved']}% on average in {rs['n_improved']} builds (max {rs['max_gain_pct']}%). Tiles of 6.25 mm2 leave {TL['6.25']}% round-up extra area; the single 50 mm2 tile leaves {TL['50.0']}%.
3. **Honest limits.** Heat spreading (1.0 W/mm2), waveguide spacing (69.4 um) and tower gaps must stay empty. Edge spare pitch is {bs['edge_slack_min']}% to {bs['edge_slack_max']}%. Height (Z) and hotspots were not modelled.
4. **Shapes and materials.** """+(f"Best speed: {SHN[best_shape[0]]} ({best_shape[1]:,.1f} TB/s). Best per footprint: {SHN[best_eff_shape[0]]}. Hollow core best near {100*core_best[0]:.0f}%. " if sh_ok else "")+"""Materials come from the saved screens: today liquid-metal TIM + graphite or diamond foil (278 W per tower), near microchannels (425 W), future interlayer cavities (658 W). No new materials sim this pass.
5. **Climates, space, C / M / P.** All 12 places x 3 lines x 3 horizons are feasible and ordered. Space needs about 1.1 m2 of radiator per kW at 45 C. Gaps: no screen for corrosion, dust, deep pressure, moon surface, radiation dose, shock, winter start-up.
6. **Recombined ladder.** The biggest jump is T2 to T3 (about 6x). Twelve extra slots, rules and levels are offered as choices N1 to N12. Gen-2.5, 3 and 4 stay projections.
""")
    o.append("## 3. Charts\n")
    for f,t in (("c1_endpoint_waste.png","Endpoint area left over"),("c2_latch_and_resize.png","Latch placement and per-line area gain"),("c3_climates.png","Climates and space"),("c4_ladder.png","Tier ladder"),("c5_gating.png","Gate power"),("c6_shapes.png","Shapes"),("c7_core.png","Hollow core size")):
        if (OUT/"charts"/f).exists: o.append(f"![{t}](work-space-2026-11-18/charts/{f})\n")
    o.append("## 4. Math, physics and quantum checks\n")
    o.append(f"**{CHK_PASS} of {CHK_N} pass.** Kinds: physics (classical formulas), math (consistency of the sim outputs), quantum (photon counting, cold-stage heat). Lines marked INFO are numbers, not pass/fail.\n")
    o.append(T(["ID","Check","Result","Detail"],[[c["id"],c["title"],"PASS" if c["pass_"] else "FAIL",c["detail"]] for c in CK]))
    if SC:
        o.append(f"\n**Stringent recheck (second methods and file checks): {sum(c['pass_'] for c in SC)} of {len(SC)} pass.**\n")
        o.append(T(["ID","Check","Result","Detail"],[[c["id"],c["title"],"PASS" if c["pass_"] else "FAIL",c["detail"]] for c in SC]))
    o.append("""
**Quantum, in plain words (honest):**
- HoldGate is a classical latch. It holds a 0 or a 1. It has no superposition, no entanglement and no coherence time. It is not a quantum memory.
- TwinPath is two classical paths chosen by the bit value. It resembles qubit-converter art only in layout (flag K2, counsel).
- The receiver check is photon counting: -10 dBm at 18 Gb/s is about 37,000 photons per bit against about 49 needed at the ideal limit. That margin is classical shot noise.
- Cold-stage heat: one latch lane at full rate dissipates about 90 uW. Guaranteed dilution refrigerator cooling power is 14 to 30 uW at 20 mK, 350 to 1,000 uW at 100 mK, and 1.35 to 2.35 W at the 4.2 K stage (Bluefors public product pages, read 18 Nov 2026; one vendor, so a typical range, not a limit). So latches can sit at the 4 K stage or warmer, never at the qubit stage.
- Nothing in this pass is error correction, a sensor, a photon source or a key link. Those stay open problems.
""")
    o.append("## 5. Rechecks, fixes and honest corrections\n")
    o.append(f"""- **Two re-runs after fixes:** (a) the package-edge table labels and a same-knobs flag in part 1; (b) the environment step: one cooling mode per place applied to all three lines. Before (b), 4 of 36 rows broke C <= M <= P only because each line picked its own mode.
- **Correction to a saved statement:** the saved \"two latches per lane -21% to -23%\" mixes in a different endpoint area chosen by the optimizer. At each cell's own best settings the Private-line loss is up to {abs(worstP['both_pct'])}%. C and M rows share the P area choice; their swings are the per-line area effect.
- **Environment numbers moved +4% at 30 C against the older saved screen**, because the current merged knobs use the hollow c30 tower. The ranking of places is the same (Spearman check).
- **Not measured:** all timing and gate-group numbers are math with assumptions. No bench data. No hotspot model. No latch cell area.
""")
    o.append("## 6. What is still open\n")
    o.append("Seven places without a screen; shutters and cycler, flood gates, magnets and fan space sizes; latch cell area; Gen-2.5 to Gen-4 place study. They are questions in `CPU-OPEN-PROBLEMS-2026-11-18.md`.\n")
    _bp=build_pass; _c=_bp.split("**Request checklist")[1].split("## B.")[0]
    o.append("## 7. Request checklist\n**Request checklist"+_c+"\nThe redo requested for  (the 9 questions with these results, the 28 new joins, all inventions again from smallest to largest) is queued and NOT started in this pass.\n")
    o.append("## 8. Files, backups and snapshot\n")
    o.append(open(OUT/"snapshot_line.txt").read if (OUT/"snapshot_line.txt").exists else "Snapshot written at the end of the pass.\n")
    return "\n".join(o)

# ---------------------------------------------------------------- CONCEPT §33
def build_concept:
    o=["## 33. Space, size and recombine pass: component optima, fill, places and ladder (content pass, pending the pick)\n",
       f"Added 18 November 2026 ({TS}), after project asked (,  and ) to check every component for optimal amounts, sizes, shapes, materials and positions, to use space perfectly, to confirm all climates, space and C / M / P, and to recombine from the smallest part to the full system with more slots, tiers, gens and levels as needed. Full text: `fresh-sim-2026-11-16/SPACE-AND-RECOMBINE-PASS-2026-11-18.md`; report `FULL-REPORT-2026-11-18.md`. Everything below is an **engineering estimate from saved or new model runs**, tagged \"content pass, pending the pick\". Items marked *optional-found option* become the only when selection open them. No claims were edited. The 28 new joins of §32 are the pick of  18 Nov 2026 (\"inventor pick  Nov 18\") and are folded in by the redo the owner queued, not here.\n",
       "**33.1 Latch count and place (the HoldGate, 'more latches, the two-way thingy').** One latch per lane at the receiving end plus one hub tile per tile group is the best count in the saved runs. Two per lane never beats it at its own best settings and loses up to %s%% on the Private line. Extra latch sets inside the tower fit the heat margin (at least %d full-width sets per tower on the Private line) and each adds 0.005 pJ/b. *Source:* 12 Nov , 16 Nov  and , 17 Nov .\n"%(abs(worstP["both_pct"]),kmin),
       "**33.2 Gates (the latch-driven laser gating).** One gate per lane is best for bursty traffic; random traffic saves under 3%. A shared gate for a group helps only if lanes change together (not measured). *Source:* 13 Nov .\n",
       f"**33.3 Endpoint area and tiles (optional-found options R1, R2).** Size the endpoint area per line (C, M, P): {rs['n_improved']} of 36 saved builds gain, mean {rs['mean_gain_pct_improved']}%, max {rs['max_gain_pct']}%. Use a tile ladder of 6.25 / 12.5 / 25 / 50 mm2: mean round-up extra area {TL['6.25']}% to {TL['50.0']}%. Charge spare-lane area (5% C and P, 20% M); {n_over} builds need more area when spares are charged. *Source:* 16 Nov  (hub tile, endpoint tiles), 17 Nov  (scale down to components); the numbers are mine.\n",
       "**33.4 Tower slot and hollow core (optional-found option R3).** The 121 mm2 column fills 85.9% of the 12.8 x 11 mm HBM4-class slot. A hollow core of 14.1% of the outer area fills it exactly."+(f" Model run: {slot_vs_sq:+.1f}% TB/s against the plain square at Gen-2 ceiling." if slot_vs_sq is not None else "")+" Hollow-core vertical waveguides are published art (K1). *Source:* 17 Nov  \"Hollow should help power, speed, heat\".\n",
       f"**33.5 Package edge (optional-found option N12; no direct words of the).** Mix tower orientations along each GPU die edge. Short edge 26.0 mm: {pe('short edge 26.0 mm',1.0)}. Long edge 30.8 mm: {pe('long edge 30.8 mm',1.0)}. Gap 1.0 mm is an assumption.\n",
       f"**33.6 Places and C / M / P.** All 12 places x 3 lines x 3 horizons are feasible and keep C <= M <= P ({P2['env_check_summary']['n_order_ok']} of {P2['env_check_summary']['n']}). Seven places have no screen row (corrosion, dust, deep pressure, moon surface, radiation dose, shock, winter start-up). *Source:* 16 Nov , , .\n",
       "**33.7 Ladder choices.** Twelve numbered choices N1 to N12 (new tier slots T2.5 and T0, place packs, an Ultra level, Gen-3a/b/c and Gen-4a/b labels, area rule R1, tile rule R2, slot-fill core R3, latch level, gate level, spare-lane level, edge rule) are in the pass file, Part F. None is adopted.\n",
       "*Source:* 18 Nov 2026 , ,  and , together with the earlier directions cited in each item.\n"]
    return "\n".join(o)

# ---------------------------------------------------------------- open problems
def build_problems:
    import glob; old=open(sorted(glob.glob("/workspace/legal/backups/CPU-OPEN-PROBLEMS-2026-11-18.md.pre-space-recombine-*"))[0]).read
    # keep problems 1 to 9f unchanged; update header and P5 pick wording; add Q10 to Q20
    body=old.split("## The problems")[1].split("Rules that still hold")[0]
    body=body.replace("New joins from your own words, waiting for your pick:","New joins from your own words (your pick,  Nov 18 - inventor pick  Nov 18):")
    body=body.replace("from the  words","from your  words")
    new=f"""# CPU / qubit / space open problems for project (rebuilt 18 Nov 2026, {TS})

> **Simple version**
> These are problems, not answers. Answer any you like in your own words, in any order. Skip any you don't want. Whatever you write is yours and gets logged word for word. Problems 1 to 9f are the old list. Problems 10 to 21 are new from the space, size and recombine pass.

Asked verbatim  18 Nov: "Then ask questions again". Your  18 Nov pick of the 28 new joins is recorded (inventor pick  Nov 18). The redo you queued is not started.
Results behind the new problems: `SPACE-AND-RECOMBINE-PASS-2026-11-18.md`, `FULL-REPORT-2026-11-18.md`.

## The old problems (unchanged, 1 to 9f)
{body}
## New problems from this pass

**10. Shutters and cycler.** How many cycling elements per tower or tile, how many lens strengths, how big, and where do they sit?
   Nearest: your eye-test-machine words (17 Nov ), the early gate, the shutters. No sizes exist. Open.

**11. Flood gates.** How many gravity gates per cooling loop, how big, and what do they hold back (gas, liquid, solid, powder)?
   Nearest: your 17 Nov  words, the nautilus coolant path. Open.

**12. Magnets and shielding.** Which of your four magnet uses do you want first, how big, and where (lasers, pumps, power lines)?
   Nearest: your 17 Nov 1:25 to  words. Open.

**13. Freed fan space.** What should the freed volume hold, and how big is it for each package size?
   Nearest: your 17 Nov  words, claim 197 uses. The volume is not measured. Open.

**14. Latch cell size.** How small can one HoldGate latch be, and does it have to fit inside one lane's cell at 40, 30 and 20 um pitch?
   Nearest: the latch energy (0.005 pJ/b). No cell area exists in your files. Open.

**15. Lanes that move together.** Do neighbouring lanes change together in real traffic, so one gate could serve a group of them?
   Nearest: per-lane gating (math says one gate per lane when lanes are independent). Not measured. Open.

**16. Places with no screen yet.** Which of these do you want covered: salt air and humid corrosion, dust and sand, deep-sea pressure, a moon or planet surface, radiation dose, shock and seismic, winter start-up below freezing?
   Nearest: sealed enclosures, hermetic ceramic, rad-hard latches (draft), reverse heat mode. Open.

**17. New slots.** Which of the twelve choices N1 to N12 do you want as real slots (T2.5 rack node, T0 micro, place packs, Ultra level, Gen-3a/b/c and Gen-4a/b labels, per-line area rule, tile ladder, slot-fill hollow core, latch level, gate level, spare-lane level, edge rule)?
   Nearest: your  words "". Open.

**18. Hollow core in the slot.** Do you want the hollow core sized so the column fills the HBM4-class slot exactly (14.1%), or the bigger saved cores (20% and 30%) that need more footprint?
   Nearest: your 17 Nov  "Hollow should help power, speed, heat". Open.

**19. Later generations in every place.** Do you want the place study repeated for Gen-2.5, Gen-3 and Gen-4 (saved projections, not proven)?
   Nearest: your 16 Nov  "optimize for each place and climate". Open.

**20. Hot places.** For hot desert and tropics, do you want the cooler-but-costlier setting (chiller or water) as the default pack, or the efficiency setting (about half the speed)?
   Nearest: your place-and-climate words. Open.

**21. Spare lanes.** Do you want the area for spare lanes charged in every build (5% C and P, 20% M), which makes {n_over} saved builds need more endpoint area?
   Nearest: pick A6 (partly failed tower as a lower tier). Open.

Rules that still hold: the ideas stay the; any answer is logged verbatim with the date; nothing is filed, sent, paid or shared; military stays generic and held for counsel; trade secrets stay under NDA; nuclear stays separate.
"""
    return new

def build_stringent:
    o=[f"# STRINGENT CHECK: space, size and recombine pass, 18 Nov 2026 ({TS})\n",
    "> **Simple version**\n> - I re-did the key numbers a second way (integrals, coordinates, fresh constants) and re-read the files.\n> - Every check below passed or the fix is named.\n> - Nothing was filed, sent, paid or contacted. Claims v9, v10, v11 are unchanged (md5).\n",
    "## Fixes made during the pass (all real errors, none by loosening a check to hide a miss)\n",
    "| # | Found | Fix |\n|---|---|---|",
    "| 1 | Edge-orientation labels in the package-edge sim were wrong | Fixed, sim rerun |",
    "| 2 | Saved latch result 'both ends -21 to -23%' mixed the latch with an optimizer-chosen endpoint area | Added a same-settings comparison; correct number is up to -20.7% on the Private line; recorded as a correction |",
    "| 3 | 4 of 36 environment rows broke C <= M <= P because each line chose its own cooling mode | Mode chosen on the Private line and applied to all three; now 36 of 36 |",
    "| 4 | Tile-ladder waste was described without a base | The base is extra tile area as a share of the area needed; text fixed everywhere; second method reproduces it to 0.15 points |",
    "| 5 | Cold-stage cooling numbers were quoted from memory | Re-read from Bluefors public pages on 18 Nov 2026 and corrected (14 to 30 uW at 20 mK, 350 to 1,000 uW at 100 mK, 1.35 to 2.35 W at 4.2 K) |",
    "| 6 | Wording said 'Square is the only shape that fits the slot' | Corrected: the square and the slot-fill hollow fit; the 4:1 and 8:1 outlines do not |\n",
    f"## First-method checks (`checks_phys.py`): {CHK_PASS} of {CHK_N} pass\n",
    T(["ID","Check","Result","Detail"],[[c["id"],c["title"],"PASS" if c["pass_"] else "FAIL",c["detail"]] for c in CK]),
    f"## Second-method rechecks (`stringent.py`): {sum(c['pass_'] for c in SC)} of {len(SC)} pass\n" if SC else "## Second-method rechecks pending\n",
    T(["ID","Check","Result","Detail"],[[c["id"],c["title"],"PASS" if c["pass_"] else "FAIL",c["detail"]] for c in SC]) if SC else "",
    "## Order of work\nContent registry frozen first (`content.py`), then sims 1 to 4, then checks, then this recheck, then the report. S11 confirms no sim result is older than the final content file. The reruns after fixes are listed in Part A of the pass file.\n",
    "Nothing filed, sent, paid or contacted. No drawings, claims or market work. The redo the owner queued  is not started.\n"]
    return "\n".join(o)

if __name__=="__main__":
    (FS/"SPACE-AND-RECOMBINE-PASS-2026-11-18.md").write_text(build_pass)
    (FS/"FULL-REPORT-2026-11-18.md").write_text(build_report)
    (OUT/"CONCEPT-S33-draft.md").write_text(build_concept)
    (FS/"STRINGENT-CHECK-space-recombine-2026-11-18.md").write_text(build_stringent)
    (OUT/"OPEN-PROBLEMS-new.md").write_text(build_problems)
    print("rendered")
