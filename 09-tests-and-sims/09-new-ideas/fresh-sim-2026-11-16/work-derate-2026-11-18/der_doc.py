# -*- coding: utf-8 -*-
import json, os, datetime
from pathlib import Path
HERE=Path(__file__).resolve.parent; FS=HERE.parent
S=json.load(open(HERE/"results/der_summary.json")); C=json.load(open(HERE/"results/der_comp.json")); CK=json.load(open(HERE/"results/der_checks.json")) if (HERE/"results/der_checks.json").exists else None
import der_params as DP
SETS=S["today_first"]["order"]; CM=S["commercial"]; DS=CM["datasheet"]; ST=CM["strongest"]; WK=CM["weakest"]
SHORT=lambda s:s.replace(" (A)"," (projection)")
def f(v,d=1): return "n/a" if v is None else f"{v:,.{d}f}"
def pc(v): return "n/a" if v is None else f"{100*v:.0f}%"
def sv(sk,c,key="TBs_per_kW",L="P"):
    p=S["sets"][sk][L]["paper"]; x=S["sets"][sk][L][c]; return None if not p or not x else x[key]/p[key]
def val(sk,c,key,L="P"):
    x=S["sets"][sk][L][c]; return None if not x else x[key]
A=[]; W=A.append
now="8:2x AM PT"
W(f"# DERATING AND CORNER STUDY: paper vs worst vs normal vs best (18 Nov 2026) — PRIVATE\n")
# headline numbers
gtoday=("Gen-1|today"); 
wt,mt,bt=sv(gtoday,"worst"),sv(gtoday,"mid"),sv(gtoday,"best")
tiers=S["tiers"]
def trow(gen,tier):
    for t in tiers:
        if t["gen"]==gen and t["tier"]==tier: return t
bt4=trow("Gen-2 best-in-slot","Best T4"); ct4=trow("Gen-2 cheapest","Best T4")
W("> **Simple version**")
W(f"> project asked (7:46 AM): run handicapped (worst) and over-capped (best) sims to see the possible loss and whether there is a counter. The owner then made it a standing rule (7:47 AM): every result shows three cases, **worst, normal/middle and best**, next to the paper number. And (7:52 AM): the baseline is **always the-only builds**; optional-derived options appear only as separate numbered choices.")
W(">")
W(f"> **Build-today first (Gen-1 today, the saved class C1):** paper 110.6 TB/s at 4.1 kW. Worst case keeps **{pc(wt)}** of the paper TB/s per kW, normal keeps **{pc(mt)}**, best gives **{pc(bt)}**. In plain words: on the saved numbers a realistic part delivers about {pc(mt)} of the paper efficiency, and in the worst corner about {pc(wt)} of it. Against today's commercial rack (NVIDIA Vera Rubin NVL72, 1,400 TB/s at 227 kW) the build-today package is still ahead in every case at package level (see table below).")
TL=json.load(open(HERE/"results/tier_labels.json"))
below=[f"{t['gen']} {t['tier']}" for t in tiers if t['worst'] is not None and t['worst']<ST/DS]
torn=S["tornado"]["Gen-2|ceiling"]["rows"][:4]
W(">")
W(f"> **Biggest tier headline (Gen-2 best-in-slot, Best T4):** paper {bt4['paper']}x NVL72 per kW. Worst {bt4['worst']}x, normal {bt4['mid']}x, best {bt4['best']}x. Against the strongest public commercial reading (about {ST/DS:.2f}x the datasheet figure) the worst case still leaves {bt4['worst']/(ST/DS):.1f}x. Across the 13 saved tier cells the worst case keeps {min(S['sets'][k]['P']['worst']['TBs_per_kW']/S['sets'][k]['P']['paper']['TBs_per_kW'] for k in ('Gen-1|near','Gen-2|near','Gen-2|ceiling')):.0%} to {max(S['sets'][k]['P']['worst']['TBs_per_kW']/S['sets'][k]['P']['paper']['TBs_per_kW'] for k in ('Gen-1|near','Gen-2|near','Gen-2|ceiling')):.0%} of the paper edge and the normal case about 81% to 84%. **The edge does not survive in every tier:** in the worst case these cells fall below the strongest commercial reading: {', '.join(below) if below else 'none'}.")
W(">")
W("> **What costs most (honest finding):** not heat. At the saved designs the cooling has headroom, so the heat-path losses (contact, channel, bond gap, pump efficiency, hot spots, inlet) barely move the numbers except for build-today Gen-1 (coolant inlet 11%). The big losses are DRAM energy per bit, the timing and voltage guard-band, post-bond failures and laser/optical loss: each takes 5% to 18%. Counters from the pool win back about half of the worst-case loss together (Section 8). Nothing here was filed, sent, paid or shared; claims were not touched; no catalog was built (the 8:10 AM hold).")
W(">")
W("> **New tier axes (the 8:07 AM ask), internal labels only:** manufacturability (easiest / middle / hardest, with reason), time to build (fastest / middle / slowest), cost (cheapest / middle / most costly, with worst / normal / best ranges), for the 36 saved builds, 28 parts and 4 coolant-layout variants (Section 1c). The catalog itself waits until after drawings and filing.\n")
W("**How to read the three cases.** *Worst* = every loss at its bad end at once (a corner, not a forecast). *Normal / middle* = every loss at its realistic expected value. *Best (over-capped)* = every parameter better than paper. *Paper* = the saved value as drafted. A Monte Carlo (random draws between the three) shows how likely each outcome is. Tags: **the** = the saved value or draft; **A** = assumption; **PUB** = public figure (cited in Section 3); **SIM** = from the saved sims.\n")
# standing rules
W("## Standing rules recorded (project, verbatim, logged with dates)\n")
W("- **:** \"?\"")
W("- **:** \"\" → every result reports three cases beside the paper number.")
W("- **:** \".\" → baseline = the-only builds (the saved classes C1 to C7, the drafted 25 um graphite sheet). Optional-derived options appear only as numbered choices with their delta, never in headline numbers.\n")
# 1 headline tier table
W("## 1. Headline: how much of the edge survives, by tier (build-today first)\n")
W("Package level, the saved classes, Private line. Build-today row first. 'Edge' = package TB/s per kW divided by the NVIDIA Vera Rubin NVL72 datasheet figure 1,400 TB/s / 227 kW = 6.17 TB/s per kW (public). The strongest commercial reading is 6.96 TB/s per kW (HBM at 93% of peak, 187 kW MaxQ); the weakest is 5.24 (85% of peak, 227 kW MaxP). Both are public (Section 3).\n")
W("| Build (the saved class) | Paper TB/s | Paper kW | Paper edge x | Worst edge x | Normal edge x | Best edge x | Worst vs strongest commercial | Share of paper edge kept (worst / normal / best) |")
W("|---|---|---|---|---|---|---|---|---|")
for sk in SETS:
    p=S["sets"][sk]["P"]["paper"]
    if not p: continue
    ex=lambda c:(val(sk,c,"TBs_per_kW") or 0)/DS
    ew=ex("worst"); 
    W(f"| {SHORT(sk)} | {f(p['TBs'])} | {f(p['wall_kW'],2)} | {p['TBs_per_kW']/DS:.2f} | {ex('worst'):.2f} | {ex('mid'):.2f} | {ex('best'):.2f} | {'ahead' if ew>ST/DS else ('level' if ew>WK/DS else 'behind')} ({ew/(ST/DS):.2f}x) | {pc(sv(sk,'worst'))} / {pc(sv(sk,'mid'))} / {pc(sv(sk,'best'))} |")
W("\nPackage TB/s per package kW is not the same as the rack figures in the product ladder (those include rack accounting and vents). Rack-level tier cells follow in Section 1b.\n")
W("### 1b. Tier cells (rack x NVL72 per kW with vents, the saved cells)\n")
W("The saved cells are scaled by the survival of the nearest package run (heat-limited cells use the full derate; power-capped T1 to T3 cells use the non-thermal losses only). This is a transfer, not a full re-climb (A). T2 Workstation fits 0 packages at 2.2 kW in the saved table, so it has no cell.\n")
W("| Build | Tier | Paper x | Worst x | Normal x | Best x | Worst vs strongest commercial (1.13x) |")
W("|---|---|---|---|---|---|---|")
for t in tiers:
    if t["worst"] is None: continue
    W(f"| {t['gen']} | {t['tier']} | {t['paper']} | {t['worst']} | {t['mid']} | {t['best']} | {'ahead' if t['worst']>ST/DS else 'behind'} ({t['worst']/(ST/DS):.2f}x) |")
W("\n![tiers](work-derate-2026-11-18/charts/d4_tiers.png)\n")
W("![survival](work-derate-2026-11-18/charts/d1_survival.png)\n")
W("**Plain words per tier (worst case):** ")
for tier in ("T1 Edge","T3 Datacentre","Value T4","Best T4"):
    rows=[t for t in tiers if t["tier"]==tier and t["worst"] is not None]
    if rows: W(f"- **{tier}:** paper {min(r['paper'] for r in rows)}x to {max(r['paper'] for r in rows)}x, worst {min(r['worst'] for r in rows)}x to {max(r['worst'] for r in rows)}x, normal {min(r['mid'] for r in rows)}x to {max(r['mid'] for r in rows)}x, best {min(r['best'] for r in rows)}x to {max(r['best'] for r in rows)}x (across the builds listed).")
W("- **T2 Workstation:** no saved cell (0 packages at its power class), so no edge to derate.\n")
# 1c tier labels
W("### 1c. Three new tier axes: manufacturability, time to build, cost (internal labels only)\n")
W("These are labels, not designs. The saved tier table is the baseline (the-only). The easiest / middle / hardest rubric is the optional (A) and is the to change: base core (bridge 1, glass core 3), tray lasers + hub + gated fibre (+2), optics (Gen-1 1, Gen-2 2), cooling (Gen-1 1, Gen-2 2 to 3), package size (0 to 3), hollow core (+2); 6 or less Easiest, 7 to 10 Middle, 11 or more Hardest. Military line adds +1 (ceramic, hermetic, two-way latch). **Time to build** uses the saved months to first unit (18 Fastest, 21 Middle, 30 Slowest); worst / normal / best add 18 / 6 / 0 months (a public example: Samsung's 12-high HBM3E needed about 18 months in Nvidia qualification, per SemiHub/KED Global). **Cost** is the saved cost per TB/s ($, A) times package TB/s = package cost in dollars (saved package cost in dollars, A; terciles of cost) with the worst / normal / best range from the yield cost multiplier in Section 7; US-only adds about 1% to 46% (saved range) and about 10 months; global saves about 3%.\n")
W("| Build (the saved cell) | Make | Main reasons | Time | Months W / N / B | Cost tier | Package cost $ W / N / B | $ per TB/s tier |")
W("|---|---|---|---|---|---|---|---|")
for r in TL["rows"]:
    mc=r["months_case"]; pi=r["price_idx"]
    W(f"| {r['gen'].replace('Gen-','G')} {r['ver'].split('/')[0].replace('Best-in-slot','Best slot')} {r['cell'].replace('|',' ').replace(' Edge','').replace(' Workstation','').replace(' Datacentre','').replace(' Hyperscale','')} | {r['make']} ({r['make_score']}) | {r['make_why']} | {r['time']} | {mc['worst']} / {mc['mid']} / {mc['best']} | {r['price_tier']} | {pi['worst']:,} / {pi['mid']:,} / {pi['best']:,} (paper {pi['paper']:,}) | {r['value_tier']} |")
W("\n**Parts and levels (rubric labels; no dollar figure unless it was saved):**\n")
W("| Part | Make | Why | Time | Why | Cost tier | Why |"); W("|---|---|---|---|---|---|---|")
for c in TL["components"]: W(f"| {c[0]} | {c[1]} | {c[2]} | {c[3]} | {c[4]} | {c[5]} | {c[6]} |")
W("\n**Coolant-path layout (tree and veins):**\n")
W("| Layout | Make | Why | Time | Cost tier |"); W("|---|---|---|---|---|")
for v in TL["variants"]: W(f"| {v[0]} | {v[1]} | {v[2]} | {v[3]} | {v[5]} |")
W("\nThe Murray tree manifold is an optional-found choice (not the-only), listed here only to show where it would sit: hardest to make because graded channels need etching or 3-D printing. The leaf-vein layout is from the words. **No catalog document was built** (the 8:10 AM hold); these labels will go into it after drawings and filing are complete. C / M / P, US / allies / global and place classes stay as the existing axes.\n")
# 2 the-only vs choices
W("## 2. The-only results vs with the un-picked choices (always-mine table)\n")
W("Headline numbers everywhere else use the-only. The choices below are separate and numbered; none is adopted. 'Delta' = choice TB/s per kW minus the-only, in percent. C1 to C3 are optional-derived; C4 is the un-picked placement (light source off the package).\n")
W("| Choice | Build | Case | The-only TB/s per kW | With choice TB/s per kW | Delta |")
W("|---|---|---|---|---|---|")
NAMES={"C1":"C-1 thicker graphite side wrap and named media (optional-derived)","C2":"C-2 water in the cavity and thicker wrap (optional-derived)","C4":"C-4 light source off the package (the un-picked placement K05)"}
for key,row in S["choices"].items:
    cid,sk=key.split("|",1)
    for c in ("paper","worst","mid","best"):
        h=row[c]["the"]; x=row[c]["choice"]
        if not h or not x: continue
        W(f"| {NAMES[cid]} | {SHORT(sk)} | {c if c!='mid' else 'normal'} | {f(h['TBs_per_kW'],2)} | {f(x['TBs_per_kW'],2)} | {100*(x['TBs_per_kW']/h['TBs_per_kW']-1):+.0f}% |")
W("\nC-3 (ammonia or propane boiling) is hazard-reviewed and not derated here; its paper delta is +48% to +51% on the saved ceiling builds (media pass), as a choice only.\n")
W("*Reading:* a choice that looks big on paper can lose some or all of its advantage in the worst case; the per-case deltas above show that directly.\n")
# 3 method
W("## 3. Method, parameters and public figures\n")
W("Real re-runs of the saved package model (the same model that gives the saved headline: Gen-1 today 110.6 TB/s, Gen-2 ceiling 14,942 TB/s, and so on), with the saved cooling class for each set (C1, C4, C5, C6a, C6b, C7; the C4 to C7 cavity values are assumed numbers (A), not built from named materials, and are the saved ones). Each loss is applied to the model's own knobs: optical loss reduces the saved loss cut, laser efficiency and DRAM energy are scaled, thermal contact, channel and bond resistances are scaled in the cooling class, hot spots add to the thermal margin, coolant inlet is changed, the pitch floor is widened, and timing margin and post-bond loss scale delivered TB/s (power held at paper, which is pessimistic).\n")
W("| Loss | Worst | Normal | Best | Unit | Tag | Basis |"); W("|---|---|---|---|---|---|---|")
for k,lab,w,m,b,u,tg,bs in DP.PARAMS: W(f"| {lab} | {w} | {m} | {b} | {u} | {tg} | {bs} |")
W("\n**Public figures used (all opened 18 Nov 2026):**")
W("- NVIDIA Vera Rubin NVL72 datasheet: 1,400 TB/s HBM4 bandwidth, 19.2 TB/s per GPU, 45 C inlet (nvidia.com/en-us/data-center/vera-rubin-nvl72); rack power 227 kW MaxP, 187 kW MaxQ, 156 kW MaxLPS, up to 240 kW per Gigabyte (QuantaCloud; TechTimes 18 Nov 2026 citing Lenovo). NVIDIA's blog says up to 22 TB/s per GPU peak.")
W("- Sustained HBM bandwidth: STREAM Triad on H200 4.10 to 4.23 TB/s of 4.92 peak (85 to 86%); H100 93% of 3.35 TB/s (Kempner Institute); H100 3.4 of 4 TB/s (HPCwire, July 2024). So commercial parts also run below their datasheets; the strict comparison here leaves the commercial figure at its datasheet (the harder test for the edge), and the commercial range 5.24 to 6.96 TB/s per kW shows the fair band.")
W("- HBM stack yield: 12-high HBM3E about 70% (Micron) and about 80% (SK hynix) (TrendForce, Business Post, SemiHub); reported hybrid-bonded 16-high HBM4 prototype about 10% (Samsung, per SemiHub, unconfirmed). Compounding: 99% per die gives 88.6% for 12 dies; 95% gives 54% (Data Gravity).")
W("- Optical connectors: TIA-568 maximum 0.75 dB per mated pair, typical field 0.3 dB (0.2 to 0.5); MTP Elite 0.1 dB typical, 0.35 dB maximum (FS.com, Sumitomo, Nordix).")
W("- Lasers: external CPO lasers about 0.30 wall-plug efficiency with cooler (Springer, Frontiers of Optoelectronics 2022); life falls 1.9 to 4.5x per +20 K, derate to 50 to 80% of rated current (Photonica); 85 C vs 25 C can fail ten times sooner (Stanford JLT paper).")
W("- Microsoft microfluidics (in the Ignite comparison already on file): up to 3x better than a cold plate. Pump efficiency 0.25: the saved sweep (water class drops 15 to 18%).")
W("- No public number is cited for contact-resistance drift, channel tolerance, hot-spot margin, DRAM energy drift or timing guard-band; those are assumptions (A) and are the first lab tests (Section 10).\n")
# 4 package results by set, three tables by line
W("## 4. Package results, set by set (the saved classes), three cases for every result\n")
for L,nm in (("P","Private (best line)"),("M","Military (generic)"),("C","Commercial")):
    W(f"### 4{'abc'['PMC'.index(L)]}. {nm} line\n")
    W("| Set (the class) | Towers | Paper TB/s | Worst TB/s | Normal TB/s | Best TB/s | Paper kW | Worst kW | Normal kW | Best kW | TB/s per kW kept (worst / normal / best) |")
    W("|---|---|---|---|---|---|---|---|---|---|---|")
    for sk in SETS:
        p=S["sets"][sk][L]["paper"]
        if not p: continue
        g=lambda c,k,d=1:f(val(sk,c,k,L),d)
        W(f"| {SHORT(sk)} | {p['n']} | {f(p['TBs'])} | {g('worst','TBs')} | {g('mid','TBs')} | {g('best','TBs')} | {f(p['wall_kW'],2)} | {g('worst','wall_kW',2)} | {g('mid','wall_kW',2)} | {g('best','wall_kW',2)} | {pc(sv(sk,'worst','TBs_per_kW',L))} / {pc(sv(sk,'mid','TBs_per_kW',L))} / {pc(sv(sk,'best','TBs_per_kW',L))} |")
    W("")
W("Reading: where a build is heat-bound, the worst case also narrows the width the stack can run (the model drops the bit width until it fits), so TB/s falls faster than power. The best case is over-capped and may exceed paper where paper left margin.\n")
# 5 MC
W("## 5. Monte Carlo spread (random draws between worst, normal and best for every loss)\n")
W("| Set | Draws | 5th / median / 95th percentile, TB/s per kW | Paper TB/s per kW | Chance still ahead of the NVL72 datasheet | Chance ahead of the strongest commercial reading | Chance infeasible |"); W("|---|---|---|---|---|---|---|")
for sk in SETS:
    m=S["sets"][sk].get("mc"); p=S["sets"][sk]["P"]["paper"]
    if not m or not p: continue
    W(f"| {SHORT(sk)} | {S['sets'][sk]['mc_n']} | {m['perkW'][0]} / {m['perkW'][1]} / {m['perkW'][2]} | {p['TBs_per_kW']} | {pc(m['p_beats_datasheet_perkW'])} | {pc(m['p_beats_strongest'])} | {pc(m['p_infeasible'])} |")
W("\n![mc](work-derate-2026-11-18/charts/d3_mc.png)\n")
# 6 tornado
W("## 6. Which loss costs the most (one loss at a time, worst value, everything else at paper)\n")
LAB={"loss_db":"Optical loss","wpe":"Laser efficiency","Rtop":"Top contact","gside":"Side wrap contact","Rif":"Bond gap","Rcav":"Channel","pump_drop":"Pump efficiency","hotspot":"Hot spot","inlet":"Coolant inlet 45 C","E":"DRAM energy","rate":"Timing margin","deliver":"Post-bond loss","pitch":"Pitch tolerance"}
W("| Loss | "+" | ".join(SHORT(k) for k in S["tornado"])+" |"); W("|---|"+"---|"*len(S["tornado"]))
keys=[r["key"] for r in S["tornado"]["Gen-1|today"]["rows"]]
for k in sorted(keys,key=lambda k:sum(next(r["surv"] for r in S["tornado"][sk]["rows"] if r["key"]==k) for sk in S["tornado"])):
    W(f"| {LAB[k]} | "+" | ".join(f"{pc(next(r['surv'] for r in S['tornado'][sk]['rows'] if r['key']==k))} kept" for sk in S["tornado"])+" |")
W("\n![tornado](work-derate-2026-11-18/charts/d2_tornado.png)\n")
# 7 components
rd=C["radiator"]
W("## 7. Component rows with a saved paper number\n")
W("**Radiator (K29 / PPA-5, the radiator stack):**\n")
W("| Case | Area m2 per MW at 45 C loop | Versus paper (960) |"); W("|---|---|---|")
for c,nm in (("paper","Paper (saved)"),("worst","Worst"),("mid","Normal"),("best","Best")): W(f"| {nm} | {rd[c]['area_m2_per_MW']:,.0f} | {rd[c]['area_m2_per_MW']/960*100:.0f}% |")
W(f"\nSaved plain panel is 1,605 m2 per MW; the stack's edge over a plain panel ({1-960/1605:.0%} less area on paper) falls to {1-rd['worst']['area_m2_per_MW']/(1605*rd['worst']['area_m2_per_MW']/960):.0%} only if the plain panel degrades the same way (ratio method); in the worst case the stack needs {rd['worst']['area_m2_per_MW']:,.0f} m2 per MW, still below the plain panel's saved paper area {1605:,}. {rd['note']}\n")
W("**Spare lanes and repair (K31, the pick A6):** probability a 1,080-lane tower is fully repaired (per-lane defect probability after test: worst 4%, normal 1%, best 0.1%, A):\n")
W("| Spare lanes | Worst | Normal | Best |"); W("|---|---|---|---|")
for r in C["spare_lanes"]["rows"]:
    if r["lanes"]==1080: W(f"| {int(r['spare']*100)}% | {r['worst']:.1%} | {r['mid']:.1%} | {r['best']:.1%} |")
W("\nWith no spares the tower is lost or binned down in every case except the best. This is the strongest single counter in the pool for yield.\n")
W("**Optical loss to laser power:** worst +1.0 dB = laser power x%.2f, normal +0.4 dB = x%.2f, best -0.3 dB = x%.2f (at fixed received power).\n"%(C["optical"]["worst"]["laser_power_x"],C["optical"]["mid"]["laser_power_x"],C["optical"]["best"]["laser_power_x"]))
W("**Yield and cost per good TB/s (saved yields are assumptions (A); public stack yields 70 to 80%):**\n")
W("| Build | Paper yield | Worst yield / cost x | Normal yield / cost x | Best yield / cost x |"); W("|---|---|---|---|---|")
paperY={"Gen-2 Best T4 best-in-slot":0.638,"Gen-2 cheapest T4":0.878,"Gen-1 cheapest T1":0.965}
for k,v in C["yield"].items:
    if k=="note": continue
    W(f"| {k} | {paperY[k]:.1%} | {v['worst']['yield_']:.1%} / {v['worst']['cost_x']:.2f}x | {v['mid']['yield_']:.1%} / {v['mid']['cost_x']:.2f}x | {v['best']['yield_']:.1%} / {v['best']['cost_x']:.2f}x |")
W("\n"+C["yield"]["note"]+"\n")
W("**Pump:** at a 10 W electrical cap the hydraulic power is 2.5 W at efficiency 0.25, 4 W at 0.4, 6 W at 0.6 (the saved sweep: water class drops 15 to 18% at 0.25). A manifold with 12x lower pressure drop (nature sim B1, optional-found) shrinks the hydraulic power need by the manifold's share of the total: to 77% / 62% / 47% of before if the manifold is 30% / 50% / 70% of the pressure drop (share not measured, A).\n")
W("![components](work-derate-2026-11-18/charts/d6_components.png)\n")
# 8 counters
W("## 8. Counters: the possible options for each loss (framed as options and questions)\n")
W("Every counter below is an open question, not a recommendation. Counters from the pool are tagged **the**; any optional-found counter is tagged **optional (choice)** and is not in any headline.\n")
CTR=S["counters"]
def rec(key):
    v=[]
    for sk in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
        r=next((x for x in CTR.get(sk,{}).get("rows",[]) if x["key"]==key),None)
        if r and r["recovered"] is not None: v.append(f"{SHORT(sk)} {100*r['recovered']:.0f}%")
    return "; ".join(v) if v else "not run"
W("| Loss | What it costs (worst, share of paper kept alone) | The options from the pool (the words, parts) | Counter run alone on the worst case (share of lost TB/s per kW won back) | an open question |")
W("|---|---|---|---|---|")
def keptalone(k): return " / ".join(f"{pc(next(r['surv'] for r in S['tornado'][sk]['rows'] if r['key']==k))}" for sk in S["tornado"])
rowsC=[
 ("DRAM energy per bit","E",["hold-until-change latch cuts switching (0.005 pJ/bit, the draft)","latch-activity gating of the whole comb"],rec("E"),"Do you want the energy per bit measured on a real part at temperature before it is used in a headline?"),
 ("Coolant inlet 45 C instead of 30 C","inlet",["reverse mode: run hot and store the heat in a heat store (K22, the words 16 Nov)","places with cold water: sea, lake, fjord sites (the 'places' words; saved +30% package speed)","hot-water-tolerant parts: in-stack cooling class (K14)"],rec("inlet40"),"Which inlet do you want a buyer to run on: 30 C chilled, 40 C, or 45 C warm water like the commercial rack?"),
 ("Heat-path contact (top contact, side wrap, bond gap, channel)","Rtop",["liquid-metal TIM and graphite foil as drafted (K14: the 25 um sheet; liquid metal TIM)","filled bond between dies and pillars (K14, saved L3 0.5x)","leaf-vein channels and oval pins (K21, the words 'leaf veins')","known-good tile test before bonding (claim 96, the)"],rec("contact"),"Which contact would you test first on a bench: the top film, the side foil, or the bond gap?"),
 ("Channel tolerance and fouling","Rcav",["gravity flood gate (K20, the 11:52 AM 17 Nov words)","cross-loops so one blocked channel is bypassed (K21)","optional choice: reticulate leaf-vein layout and Murray manifold"],"not run alone (inside 'contact')","If one channel blocks or runs narrow, how should the loop route around it?"),
 ("Pump efficiency","pump_drop",["hybrid pump from heat plus electric power (K19, the 12:13 PM 17 Nov words)","nautilus-shaped coolant path to lower pressure drop (K19/K21, the shapes list)","optional choice: Murray manifold lowers the pressure the pump must make"],rec("pump"),"Do you want to set a pump efficiency for the near-term numbers (0.25, 0.4 or 0.6), or add a way to need less pump?"),
 ("Hot spots","hotspot",["activity signal from the hub tile to power and cooling (K16, the words)","hold-until-change latches (HoldGate) so idle lanes stay quiet (K01, the)","latch-timed controller and rack signal levels L1 to L3","heat store as a burst buffer (K22, the reverse mode)"],rec("hot"),"Which of your own signals would you trust to cut power where a hot spot forms?"),
 ("Optical loss","loss_db",["laser per lane with a booster (SOA) so loss is made up in power (K05, the)","laser at the base edge by fibre instead of at the stack (K05 placement, the)","spare lanes and reroute for a bad path (K31, the)","prism angles and shaft-to-edge turn tuned per place (K09, the hunch 11:08 PM 16 Nov)"],rec("lowloss"),"Where would you spend a dB of margin: a better connector, a bigger source, or a spare path?"),
 ("Laser efficiency and aging","wpe",["LED base instead of a laser (K05; saved cost -18% Gen-1, -85% Gen-2 near)","gate the light off when the stack is idle (K06, the laser gate) so it runs cooler and ages slower","shared comb per tray with a rack backup laser (K05, K28)"],rec("wpe"),"Is a laser that is gated off most of the time acceptable for a life of years?"),
 ("Timing and voltage margin","rate",["one-window-early gate (claim 21, design rule)","re-timing latches inside taller towers (the s31 item 9)","TwinPath path pair: short path for the common value, long path for the other","optional choice: spiral delay line for the long path"],rec("rate"),"How much timing margin would you want to carry before a lane is called good?"),
 ("Post-bond loss and yield","deliver",["spare lanes 5% or 20% (K31, the pick A6: partly failed tower as a lower tier)","known-good tile sort (claim 96, the)","Commercial / Military / Private lines as bins (the, 13 Nov to 17 Nov)"],rec("deliver"),"If a tower fails after bonding, do you want it sold as a lower line, repaired with spares, or discarded?"),
 ("Pitch tolerance","pitch",["lane pitch rules 40 / 30 / 20 um by horizon (K04, the draft)","bounce and flip path variants that absorb misalignment (K02, the)"],"not run alone","How much alignment error should the pitch rule tolerate?"),
]
for lab,key,opts,rc,q in rowsC:
    W(f"| {lab} | {keptalone(key)} (columns: "+" / ".join(SHORT(sk) for sk in S['tornado'])+") | "+"; ".join(opts)+f" | {rc} | {q} |")
W("\n![counters](work-derate-2026-11-18/charts/d5_counters.png)\n")
W(f"Counters applied alone to the worst case (low-loss connector 0.35 dB, normal contact values, 40 C inlet, pump at paper, 3% hot-spot margin, timing 0.95, post-bond 0.98, DRAM energy x1.10, laser efficiency 0.92). **All counters together** win back: {rec('all')} of the lost TB/s per kW (this is the 'normal' case reached from the worst). A small negative number is rounding noise from the model's 512-bit width steps, not a real loss. Where a loss is not heat-limited at the saved design (contact, channel, pump, hot spot, inlet), its counter shows about 0% because that loss did not bind in the first place.\n")
W("**Is there a counter?** Yes, but only a partial one: no single counter wins back more than about 14% of the worst-case loss; all of them together win back about half to 60%. The counters that do the most are the timing guard-band, DRAM energy, post-bond repair (spare lanes, known-good tiles) and optical loss, because those are the losses that bind. Heat-path counters matter only at build-today Gen-1 and for any build that is pushed to the thermal limit. Whether a counter is worth its parts is the call.\n")
# 9 coverage
W("## 9. Coverage: every invention and every tier\n")
W("Quantitative = derated by a re-run or a closed form from a saved paper number. Qualitative = no saved paper edge number exists, so only a loss list and counters are given (no number invented).\n")
W("| Item | How it is covered here | Worst-case result (normal and best cases are in the section cited) |"); W("|---|---|---|")
cov=[("K01 to K10 optics, latches, gates, prism, colour","Quantitative through the package runs (optical loss, laser efficiency, timing, pitch)","Light-path losses cost about "+pc(1-next(r['surv'] for r in S['tornado']['Gen-1|today']['rows'] if r['key']=='loss_db'))+" of build-today TB/s per kW alone"),
 ("K11 to K14 tower, footprint, hollow core, heat parts","Quantitative through the package thermal parameters","see Section 6"),
 ("K15 to K16 endpoint tile, hub tile","Qualitative (1.0 W/mm2 rule is a limit, not an edge number); hot-spot parameter covers it","limit rule unchanged"),
 ("K17 to K18 base core, package","Quantitative (package runs); yield and cost row","yield and cost x in Section 7"),
 ("K19 to K21 pump, flood gate, coolant path","Quantitative (pump efficiency, channel); counters in Section 8","see Section 6"),
 ("K22 heat store, K23 magnets, K24 sound, K25 covers, K26 power, K27 fan space, K30 enclosure, K32 variants","Qualitative: no saved paper edge number","no number; losses are store cycling, magnet stray field, cover aging, IVR efficiency, seal leaks"),
 ("K28 tray, rack, campus","Quantitative through the tier cells","Section 1b"),
 ("K29 radiator and vacuum parts","Quantitative closed form","worst "+f"{rd['worst']['area_m2_per_MW']:,.0f}"+" m2 per MW vs paper 960"),
 ("K31 spare lanes and reroute","Quantitative closed form (binomial)","5% spares repair about "+f"{[r for r in C['spare_lanes']['rows'] if r['lanes']==1080 and r['spare']==0.05][0]['worst']:.0%}"+" of towers in the worst case"),
 ("K33 to K40 rotating, key, lock and clock parts (optional design choices)","Not in the baseline; appear only as problems (OPTIONS-AS-PROBLEMS)","not derated"),
 ("CPU package pieces 0 to 8","Pieces 3 to 4 quantitative through the package runs; 5 to 8 qualitative (no saved edge number)","pieces 5 to 8: no number"),
 ("PPA-1 Starhitch / Lifehaven","Qualitative: draft only, no saved quantitative edge","no number; main losses: battery fade, seal wear"),
 ("PPA-2 Cold-Core / Warmcrete","Qualitative: draft only","no number; main losses: insulation aging, thermosyphon dry-out"),
 ("PPA-3 lightweight hull","Qualitative: draft only","no number; main losses: weld defects, foam water uptake"),
 ("PPA-4 Wellspring","Qualitative: draft only","no number; main losses: heat-pump lift, skid efficiency"),
 ("PPA-5 Sunreach","Radiator row is the only quantitative number","see radiator"),
 ("PPA-6 Swiftforge","Qualitative: draft only","no number")]
for a,b,c in cov: W(f"| {a} | {b} | {c} |")
W("\nTiers: T1 Edge, T3 Datacentre, Value T4, Best T4 quantitative (Section 1b); T2 Workstation has no saved cell; Gen-3 and Gen-4 are projections (A) and are marked so everywhere.\n")
# 10 checks
W("## 10. What the worst case says to test first (lab, not done)\n")
W("In the order the numbers say they matter: 1. DRAM energy per bit at temperature on a real part. 2. Timing and voltage guard-band on a real lane. 3. Post-bond failure rate and what spares repair. 4. Optical loss per mated lane with real alignment, and laser output after a 1,000-hour hot soak. 5. Then, only if a build is pushed to its heat limit: top and side contact resistance after 1,000 thermal cycles, pump flow at the real efficiency, bond-gap voids by acoustic scan. These replace the (A) assumptions that move the numbers most.\n")
W("## 11. Checks\n")
if CK:
    W(f"**{CK['passed']} of {CK['total']} checks pass.** "+"; ".join(f"{c['id']} {c['title']}" for c in CK['checks'])+".\n")
    if CK.get("claims"): W("Claims and spec files: md5 of every claims draft, nonprovisional and provisional text file compared before and after: **"+CK["claims"]+"**.\n")
W("## 12. Corrections made during this pass\n")
W("- The first reading of the 7:52 AM rule: the headline uses the saved classes (C1, C4, C5, C6a, C6b, C7), not the optional media classes (MA, MB, MC); the earlier 'best without toxic or flammable' numbers (for example 147.5 TB/s at Gen-1 today) are now Choice C-1 only.")
W("- Spare-lane defect rates were first set too low to show any effect; they were raised to 4% / 1% / 0.1% (A).")
W("- Radiator best case first came out worse than paper (fin factor); best now uses fin efficiency 1.0.")
W("- The tier cells are scaled by package runs (transfer), not re-climbed; this is stated, not hidden.")
W("- The first draft text said heat losses were the biggest and that the edge survives in every tier. The data say otherwise (DRAM energy, timing guard-band, post-bond loss and laser loss dominate; Gen-1 cheapest T1 falls below the strongest commercial reading in the worst case). The text was rewritten from the data.")
W("- The first draft said a realistic part delivers about half the paper efficiency; the normal case is about 74% (worst 47%). Corrected.")
W("- Tier-label tables: the saved cost-per-TB/s index is in dollars per TB/s, so the label table shows package cost in dollars; tables whose cells contained a pipe character did not render and were fixed.\n")
W("## 13. New questions (from Q74), written as problems\n")
Q=[("Which case is the headline.","You now have worst, normal and best beside every paper number. Which one do you want a buyer to see first, and which one do you want to plan on?"),
("The big losses are not heat.","DRAM energy per bit, the timing guard-band, post-bond failures and laser loss take the most. Which of these would you attack first with your own parts?"),
("Coolant inlet.","Your paper numbers use 30 C coolant; the public commercial rack runs 45 C. It matters most for build-today. Which inlet do you want your first product built for?"),
("Timing guard-band.","A 12 percent guard-band costs 12 percent of speed. How would you shrink the margin you need on a lane without losing the bit?"),
("Yield rule.","A tower that fails after bonding could be repaired with spares, sold as a lower line, or discarded. Which rule do you want?"),
("Comparator.","The strict test leaves the commercial rack at its datasheet; the fair test also derates it. Which comparison do you want in your files?"),
("First lab test.","Which measurement do you want to replace first: DRAM energy at temperature, lane timing margin, post-bond failure rate, optical loss per lane, or laser aging?"),
("Radiator.","In the worst case the radiator needs about 1.6x the paper area. What would you do about the area, the surface, or the temperature?"),
("Three-case rule.","Do you want the three-case table (worst, normal, best) to appear in every future report by default, including reports with no sim?"),
("Tier labels.","The rubric for easiest, middle and hardest is the optional. Which features do you consider hard to make: the glass core, the hollow core, the in-tower cavities, the tree or leaf-vein coolant layout, or something else?"),
("Time labels.","Do you want 'time to build' to count from your decision, from filing, or from the first funded build?"),
("Cost labels.","Do you want the cost tier to be price per unit, price per TB/s, or both, and should US-only, US-and-allies and global each get their own label?")]
for i,(t,b) in enumerate(Q): W(f"**{74+i}. {t}** {b}\n")
W("Private; not a filing; not legal advice. Public figures cited above were opened 18 Nov 2026. Files: `work-derate-2026-11-18/` (scripts, results, charts).\n")
import re as _re
A=[_re.sub(r"(Gen-[0-9.]+)\|(today|near|ceiling)",r"\1 \2",a) for a in A]
(FS/"DERATING-2026-11-18.md").write_text("\n".join(A),encoding="utf-8"); print("doc written",sum(len(a) for a in A))
