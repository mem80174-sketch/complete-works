# -*- coding: utf-8 -*-
"""REDO 2 report for project: the-only results + open problems. Optional-derived designs and conclusions go ONLY to the sealed file (rb_sealed.py)."""
import json, os, glob
from pathlib import Path
HERE=Path(__file__).resolve.parent; FS=HERE.parent; DER=FS/"work-derate-2026-11-18"
O=json.load(open(HERE/"results/rb_summary.json")); D=json.load(open(DER/"results/der_summary.json")); TL=json.load(open(DER/"results/tier_labels.json"))
SF=json.load(open(HERE/"results/sf_study.json")); EF=json.load(open(HERE/"results/ef_study.json")); PS=json.load(open(FS/"work-redo-2026-11-18/results/place_sim.json")); PP=json.load(open(FS/"work-redo-2026-11-18/results/place_pack.json"))
DS=O["DS"]; ST=O["ST"]; T=O["tiers"]; SETS=O["sets"]
A=[]; W=A.append
def f1(x): return "n/a" if x is None else (f"{x:.1f}" if abs(x)<100 else f"{x:,.0f}")
def f2(x): return "n/a" if x is None else f"{x:.2f}"
def pc(x): return "n/a" if x is None else f"{x*100:.0f}%"
vast=lambda k: sum(1 for t in T if t.get(k) is not None and t[k]>=3)
n=len(T)
t1=[t for t in T if t["gen"]=="Gen-1 cheapest" and t["tier"]=="T1 Edge"][0]
bt4=[t for t in T if t["gen"]=="Gen-2 best-in-slot" and t["tier"]=="Best T4"][0]
g1t=SETS["Gen-1|today"]
below_w=[f"{t['gen']} {t['tier']}" for t in T if t["worst"]<1]
below_bb=[f"{t['gen']} {t['tier']}" for t in T if t.get("bb_worst") is not None and t["bb_worst"]<1]
W("# REDO 2: every invention, every tier, worst / normal / best, with the counters (18 Nov 2026) (PRIVATE)\n")
W("> **Simple version**")
W(f"> project asked (8:22 AM) for a full redo of everything down to the smallest parts, and (8:23 to 8:41 AM) to add every fix from the pool, superfluids, supersolids, supergases, ionization, electrolysis and the other effects, then a final push toward the ceiling. This report shows **the-only results first** and, for everything that came from the analysis, only **open problems** (goal, limits, what has to be beaten). the optional own best designs and conclusions are sealed in an internal file (the 8:46 AM rule).")
W(">")
W(f"> **Are all your tiers still vastly superior on paper?** On paper (your saved numbers, against the NVIDIA Vera Rubin NVL72 datasheet of 6.17 TB/s per kW): **{vast('paper')} of {n} tier cells are 3x or more; the exception is Gen-1 cheapest Edge at {t1['paper']}x.** After realistic losses (normal case): **{vast('mid')} of {n}** are still 3x or more. In the worst case: **{vast('worst')} of {n}**. Where you apply your own counters to the worst case, **{vast('bb_worst')} of {n}**. 'Vastly' is my test (3x or more), not a legal term, and it is yours to change (Q86).")
W(">")
W(f"> **Worse off, better, or same?** Against the paper numbers: **worse**, because real parts lose some of them (normal about {pc(g1t['s']['mid'])} of paper at build-today Gen-1, worst {pc(g1t['s']['worst'])}). Against today's commercial parts: **still ahead in every tier on the normal case**; in the worst case behind in {len(below_w)} cell: {t1['gen']} Edge at {t1['worst']}x. Against the derating study from this morning: **the same numbers** (the redo reproduces them); what is new is your own counters (they win back about half of the worst-case loss), the gap to the model ceiling, the new tier labels in one view, and the market and export notes. Nothing you filed is affected.")
W(">")
W(f"> **Gap to the model ceiling** (the best any combination the model allows, an upper limit and not a design): the normal case with your counters reaches {min(t['bbmid_pct_of_ceiling'] for t in T if t.get('bbmid_pct_of_ceiling'))}% to {max(t['bbmid_pct_of_ceiling'] for t in T if t.get('bbmid_pct_of_ceiling'))}% of the ceiling across the tiers (Section 4).")
W(">")
W("> **Gen-1 can be sold or rented to restricted places?** Not freely: exports, re-exports, remote access and rentals to China and other restricted destinations fall under US export controls (the EAR advanced-computing rules, including a new remote-access rule in force from 19 Nov 2026). **Counsel must review; classification comes first.** Allies and US competitors are listed as planning paths (Section 9). Nothing was contacted.\n")
W("## Questions that must be answered before filing (top of the list)\n")
W("**F1. Core and qubits.** File the provisional now without the core and qubits, or keep inventing them first? (Nothing was filed; this has been open since the pool pass.)\n")
W("**F2. Q53, new-media picks.** Of the six candidates (TS-M03, TS-M08, TS-M02, TS-M04, TS-M01, TS-M06) which do you want in your drafts, which stay trade secret and which do you drop? None is picked; none is used in any headline here.\n")
W("**F3. Q74, headline case.** Which of worst, normal or best do you want a buyer to see first, and which do you plan on?\n")
W("**F4. Build-today changes.** Goal: keep your build-today Gen-1 package at or above the datasheet in the worst case. Limit: it keeps 47% of paper now (the other losses are in Section 3). To beat: the worst case today, " + f"{t1['worst']}x at the Edge cell. Which of your own counters (spare lanes, known-good tile sort, laser gating, hold-until-change latch, low-loss connector, anything else of yours) go into the first build?\n")
W("**F5. Export classification before any outreach.** Do you want counsel to classify Gen-1 and Gen-2 (memory feed, links, packages) under the EAR before anyone outside is contacted?\n")
W("## 1. The words, logged verbatim, with dates\n")
for ts,q in (("7:46 AM","?"),("7:47 AM",""),("7:52 AM","."),("8:22 AM","."),("8:23 AM",""),("8:36 AM",""),("8:37 AM","Do supersolids and supergases too"),("8:39 AM",""),("8:41 AM",".")):
    W(f"- **{ts} PT:** \"{q}\"")
W("- ** (guardrail):** anything optional-derived stays sealed; the owner gets only open problems (goal, limits, what has to be beaten); the-only results are the headline.\n")
W("Standing rules in force: every result shows worst, normal and best beside the paper number; the baseline is always the-only builds; nuclear stays separate; military stays generic and held for counsel; nothing sent, filed, paid or shared; no claims or drawings touched; no catalog until all things are complete.\n")
W("## 2. Method in plain words\n")
W("Every tier cell is the saved paper number times the survival of the nearest saved package run (a transfer, not a re-climb). Package runs use the same saved model as the headline (it reproduces the saved TB/s within 0.6%) with the saved cooling classes only. **Worst** = every loss at its bad end at once. **Normal** = realistic expected loss. **Best** = over-capped. **With the counters** = the counters from the pool applied: low-loss connector (0.35 dB), normal contact values, 40 C inlet, pump at paper, 3% hot-spot margin, timing guard-band 0.95, post-bond repair 0.98 (spare lanes plus known-good tile sort), DRAM energy x1.10 (hold-until-change latch), laser efficiency 0.92 (gating). The counter-improved normal also takes connector 0.30 dB, DRAM energy x1.00, repair 1.00 and laser 0.95 (assumptions (A)). Public comparison: NVL72 datasheet 1,400 TB/s per 227 kW = 6.17 TB/s per kW; strongest reading 6.96; weakest 5.24 (Section 3 of the derating study lists the sources). Caveat: this compares the memory TB/s per package kW with the whole-rack power of a commercial rack, so the datasheet 'x' is a fair rule-of-thumb and not a lab-grade equivalence.\n")
W("## 3. Tiers: paper, worst, normal, best, with the counters (the-only)\n")
W("'x' means TB/s per kW divided by the NVL72 datasheet 6.17. Counter columns show the counters applied to the worst corner and to the normal case. Ceiling = the model's upper limit (best any combination the model allows), shown only as a limit.\n")
W("| Build (the saved cell) | Paper x | Worst x | Normal x | Best x | The counters on worst x | The counters on normal x | Model ceiling x | Worst vs 3x test | Counters on worst vs 3x |")
W("|---|---|---|---|---|---|---|---|---|---|")
for t in T: W(f"| {t['gen']} {t['tier']} | {t['paper']} | {t['worst']} | {t['mid']} | {t['best']} | {f2(t['bb_worst'])} | {f2(t['bb_mid'])} | {f2(t['ceiling'])} | {t['verdict_worst']} | {t['verdict_bbworst']} |")
W("\n![Chart R1](work-redo2-2026-11-18/charts/r1_tiers.png)\n")
W("**Plain words per tier (worst / normal / best, with the counters on the worst case):**\n")
import collections
for tier in ("T1 Edge","T3 Datacentre","Value T4","Best T4"):
    rr=[t for t in T if t["tier"]==tier]
    if not rr: continue
    W(f"- **{tier}:** paper {min(r['paper'] for r in rr)}x to {max(r['paper'] for r in rr)}x; worst {min(r['worst'] for r in rr)}x to {max(r['worst'] for r in rr)}x; normal {min(r['mid'] for r in rr)}x to {max(r['mid'] for r in rr)}x; best {min(r['best'] for r in rr)}x to {max(r['best'] for r in rr)}x; with the counters on the worst case {min(r['bb_worst'] for r in rr)}x to {max(r['bb_worst'] for r in rr)}x.")
W("- **T2 Workstation:** no saved cell (0 packages at its power class), so there is nothing to derate.\n")
W("### 3a. C / M / P lines by generation (TB/s per kW, package level)\n")
W("| Set (the saved class) | Line | Paper | Worst | Normal | Best | The counters on worst | The counters on normal |")
W("|---|---|---|---|---|---|---|---|")
for sk,d in SETS.items:
    s=D["sets"][sk]
    for L,nm in (("C","Commercial"),("M","Military (generic)"),("P","Private")):
        r=s[L]
        if not r.get("paper"): continue
        line=f"| {sk.replace(chr(124),' ')} | {nm} | {f1(r['paper']['TBs_per_kW'])} | {f1(r['worst']['TBs_per_kW']) if r.get('worst') else 'n/a'} | {f1(r['mid']['TBs_per_kW']) if r.get('mid') else 'n/a'} | {f1(r['best']['TBs_per_kW']) if r.get('best') else 'n/a'} | "
        line+=(f"{f1(d['cw'])} | {f1(d['cm'])} |" if L=="P" else "not run | not run |")
        W(line)
W("\nThe M and C lines are lower than P by design (design rule), and their counters follow the same percentages as P.\n")
W("### 3b. Where the loss comes from (the saved designs)\n")
W("DRAM energy per bit, the timing and voltage guard-band, post-bond failures and laser or optical loss take 5% to 18% each; heat-path losses matter mainly at build-today Gen-1 (coolant inlet 11%). the counters together win back about half of the worst-case loss. The full table of single-loss effects is in the derating study (Section 6).\n")
W("## 4. Gap to the model ceiling (open problems, no designs)\n")
W("The ceiling is the highest TB/s per kW the model reaches when every knob the saved ranges allow is searched (the saved knob ranges and cooling classes only; structured search that combines the best single moves, up to four rounds, five objectives per set, plus 200 random full-range samples at each Gen-1 set) with every parameter at its best value. The full search covers Gen-1 and Gen-2 (the saved tier cells). Gen-2.5, Gen-3 low and Gen-3 mid (assumption sets, marked (A)) had a shorter single-objective search (normal case with counters, two rounds); Gen-3 high and both Gen-4 sets had the re-pick pass only because their search was stopped for time (they are not tier cells, so no tier number depends on them). It is an **upper limit**, not a build. The designs behind it are sealed.\n")
W("| Tier cell | Normal x | Normal with the counters x | Model ceiling x | The counters as % of ceiling | Gap: ceiling / normal |")
W("|---|---|---|---|---|---|")
for t in T: W(f"| {t['gen']} {t['tier']} | {t['mid']} | {f2(t['bb_mid'])} | {f2(t['ceiling'])} | {str(t['bbmid_pct_of_ceiling'])+'%' if t.get('bbmid_pct_of_ceiling') else 'n/a'} | {f2(t['gap_mid_to_ceiling'])} |")
W("\n![Chart R2](work-redo2-2026-11-18/charts/r2_gap.png)\n")
W("**Problem G1 (goal, limits, to beat).** *Goal:* close as much of the gap as the pool can. *Limits:* DRAM energy per bit, lane timing margin, optical link loss, laser efficiency, the 1.0 W/mm2 heat rule, pitch floor, pad count. *To beat:* the normal-with-counters column above. No route is suggested here.\n")
W("## 5. Best at every level: the-only baseline and open problems\n")
W("| Level | The-only baseline (saved) | Open problem (goal / limit / to beat) |")
W("|---|---|---|")
LV=[("0 Part (latch cell, path pair, prism, laser, detector, colour)","HoldGate cell 0.005 pJ/b; TwinPath pair; 8.54 dB loss budget; 32 to 128 colours","Goal: lower loss per mated lane. Limit: 0.1 dB typical / 0.35 dB max public connector figures. To beat: 8.54 dB budget; worst case adds 1.0 dB (laser power x1.26)."),
("1 Lane (path pair plus latch)","1 latch per lane, spare lanes 5% (the pick A6)","Goal: keep the tower whole after post-bond failures. Limit: failure rate (assumed 4% / 1% / 0.1%). To beat: 5% spares repair about 96% in the worst case."),
("2 Tile (endpoint, hub)","1.0 W/mm2 rule; 40 / 30 / 20 um pitch today / near / ceiling","Goal: more lanes per tile. Limit: pitch floor and heat rule. To beat: the saved lanes per tile."),
("3 Column (tower)","16 layers, 121 mm2 column, hollow core, saved shapes","Goal: higher TB/s per tower at the same heat. Limit: hot-spot flux and bond-gap resistance. To beat: saved tower TB/s per set."),
("4 Package","the saved sets Gen-1 today to Gen-4 (Section 3a)","Goal: raise normal toward the ceiling (Section 4). Limit: Section 4 list. To beat: normal with the counters."),
("5 Cooling, power, heat loop","the classes C1 to C7; reverse mode; heat store; radiator","Goal: hold the heat limit when the inlet or the pump is worse. Limit: pump efficiency, channel tolerance, inlet 45 C (public commercial). To beat: saved class per set."),
("6 Tray, rack, campus","saved rack x per kW with vents; 7 packages per MW","Goal: rack TB/s per kW closer to package TB/s per kW. Limit: fibre count, vents, loop. To beat: rack column in Section 3."),
("7 Enclosure and place","18 places, saved loop picks and speed changes (Section 8)","Goal: keep the edge in the harshest place. Limit: inlet, radiator area, dust, salt, vacuum. To beat: place table.")]
for a,b,c in LV: W(f"| {a} | {b} | {c} |")
W("\nHis-only versus the un-picked choices: the numbered choices C-1 to C-4 (thicker graphite wrap, optional media classes, off-package laser) stay separate with their deltas in the derating study (Section 2); none is picked. the analysis-derived options from the pool are in OPTIONS-AS-PROBLEMS as open problems.\n")
# Superfluids etc : facts only
W("## 6. Superfluids, supersolids, supergases: facts and open problems\n")
W("Superfluid helium, Bose-Einstein condensates, supersolids and supercritical fluids are known science (prior art). Only a new use joined to the parts could be the. This section gives public facts, the limits and what has to be beaten. It does not say which use to pick.\n")
W("| Item | Real lab science or speculative | Temperature limit | Maturity |"); W("|---|---|---|---|")
for r in (("He-4 superfluid (He II)","real, established","below 2.17 K","industrial (accelerator magnets, satellites); demonstrated with a superconducting qubit by immersion (Nat. Commun. 2023)"),
 ("He-3 liquid and superfluid He-3","real","superfluid below about 1 mK; dilution refrigerators reach about 10 mK","industrial but scarce"),
 ("Bose-Einstein condensate, Fermi condensate","real","nanokelvin to microkelvin","lab only"),
 ("Dipolar supersolid gas (dysprosium), 1D and 2D","real, lab","nanokelvin","lab only"),
 ("Supersolid helium (Kim and Chan)","debated; not confirmed in solid helium","below 1 K","not established"),
 ("Light-based supersolid (polariton condensate, Nature 2025)","real, lab demonstration","cryogenic in the sources I opened (A)","lab only"),
 ("Exciton-polariton condensate at room temperature","real in inorganic perovskites (CsPbCl3, CsPbBr3); not in 2D hybrid perovskites","about 300 K, optically pumped; short lifetimes; relaxation bottleneck","lab only"),
 ("Supercritical CO2 and other supercritical fluids","real, industrial","CO2 above 31.0 C and 7.38 MPa; ethane 32 C 4.87 MPa; N2O 36.4 C 7.24 MPa; xenon 16.6 C 5.84 MPa","power cycles and refrigeration in use")):
    W("| "+" | ".join(r)+" |")
W("\n**Public numbers for the problems (opened 18 Nov 2026):**\n")
ht=SF["heat_transport"]
W("| He II heat transport | Worst | Normal | Best |"); W("|---|---|---|---|")
W("| Heat flux limit per cm2 of tube cross-section (NIST TN 675, +-30%) | "+" | ".join(f"{r['max_W_per_cm2_tube']} W/cm2" for r in ht)+" |")
W("| Counterflow flux over 1 m, 1.9 to 1.8 K (CERN: 1.2 W/cm2, 'three orders above copper') | "+" | ".join(f"{r['q_counterflow_W_cm2']} W/cm2" for r in ht)+" |")
W("| Copper bar of the same size (A) | "+" | ".join(f"{r['copper_W_cm2']} W/cm2" for r in ht)+" |")
W("| Boundary (Kapitza) temperature drop at 0.1 W/cm2 (A) | "+" | ".join(f"{r['kapitza_dT_K_at_0p1W_cm2']} K" for r in ht)+" |")
W("| Electrical watts per cold watt at 1.8 K (Carnot x efficiency 0.10 / 0.18 / 0.30, A) | "+" | ".join(f"{r['W_el_per_W_cold']}" for r in SF["fridge_cost"])+" |")
fl=SF["film"]
W("| Film creep rate per cm of rim (Daunt-Mendelssohn 7.5e-5 near 1.4 K; zero-head 5e-5) | 5e-5 cm3/s | 7.5e-5 cm3/s | 1.0e-4 cm3/s |")
fo=SF["fountain"]
W("| Fountain pressure per mK at 1.8 K (public: 2 mm head per mK at 1.2 K to 47 mm at 2.0 K; s in A) | "+" | ".join(f"{[r for r in fo if r['case']==c][0]['dP_Pa_per_mK']} Pa" for c in ("worst","mid","best"))+" |")
h3=SF["he3"]
W(f"| He-3 price (public: about $2,500 per liter STP, about $20M per kg; US output about 1 kg per year = {h3['L_per_kg']:,} L) | $3,500 per L | $2,700 per L | $2,500 per L |")
W(f"| He-3 charge and cost per dilution unit (charge 50 / 30 / 10 L STP, A) | ${h3['charge_cases'][2]['cost_usd']:,} | ${h3['charge_cases'][1]['cost_usd']:,} | ${h3['charge_cases'][0]['cost_usd']:,} |")
W("\n**Supercritical fluid properties at the coolant temperatures (30 to 45 C, CoolProp 8.0), the baseline water at 3 atm:**\n")
W("| Fluid and condition | Volumetric heat capacity MJ/m3K | Lowest thermal conductivity W/mK | Mean viscosity Pa s | Pressure needed |"); W("|---|---|---|---|---|")
import CoolProp.CoolProp as C
def row(fl,P,T1,T2,lab):
    N=11; Ts=[T1+273.15+(T2-T1)*i/10 for i in range(N)]
    h1=C.PropsSI('H','T',Ts[0],'P',P,fl); h2=C.PropsSI('H','T',Ts[-1],'P',P,fl); cpe=(h2-h1)/(Ts[-1]-Ts[0])
    rho=sum(C.PropsSI('D','T',t,'P',P,fl) for t in Ts)/N; 
    try: k=f"{min(C.PropsSI('L','T',t,'P',P,fl) for t in Ts):.3f}"
    except Exception: k="n/a (no public model)"
    try: mu=f"{sum(C.PropsSI('V','T',t,'P',P,fl) for t in Ts)/N:.1e}"
    except Exception: mu="n/a"
    return f"| {lab} | {rho*cpe/1e6:.2f} | {k} | {mu} | {P/1e6:.2f} MPa |"
W(row('Water',3*101325,30,45,"water (the baseline loop and cavity fluid)"))
for fl_,P,lab in (("CO2",7.6e6,"CO2, 28 to 43 C"),("CO2",8e6,"CO2, 30 to 45 C"),("CO2",12e6,"CO2, 35 to 50 C"),("Ethane",5.5e6,"ethane, 30 to 45 C"),("N2O",8e6,"nitrous oxide, 30 to 45 C"),("Xenon",6.5e6,"xenon, 30 to 45 C")):
    T1,T2=map(int,lab.split(", ")[1].replace(" C","").split(" to ")); W(row(fl_,P,T1,T2,lab))
W("\n*Hazards (public):* ethane is flammable; nitrous oxide decomposes exothermically and supports combustion; xenon is expensive; 7 to 12 MPa is about 70 to 120 times atmospheric pressure, applied inside a 150 um cavity between thin dies (the hazard-review rule applies).\n")
W("**Problem S1 (He-II / He-3 and the cold stage, open Q).** *Goal:* a cold stage or qubit fridge piece that is the. *Limits:* He II works only below 2.17 K and is flux-limited (about 1 W/cm2); the boundary resistance dominates below 2 K; helium-4 conducts poorly below about 10 mK; He-3 costs about $2,500 per liter and the US makes about 1 kg a year; dilution refrigerators and He-3 are export-controlled (Section 9). *To beat:* the saved cold-stage status: still open. No route is suggested.\n")
W("**Problem S2 (heat transport with a liquid that has no viscosity).** *Goal:* move heat in any of the parts with very high effective conductivity. *Limits:* film creep (about 7.5e-5 cm3/s per cm of rim) leaks out of any non-closed container and evaporates at warm ends; the fountain effect needs a heater and a porous plug (about 40 Pa per mK at 1.8 K). *To beat:* the saved pump and cavity classes at 30 to 45 C.\n")
W("**Problem S3 (supercritical fluids as coolant or in reverse mode).** *Goal:* a fluid for the cavities or the reverse-mode loop that uses a 31 to 80 C window. *Limits:* table above (pressure, hazards, the narrow heat-capacity peak); a low-temperature power cycle is limited by Carnot (about 16% at 80 C against 25 C, real cycles a fraction of that). *To beat:* water in the cavity (4.15 MJ/m3K) and the heat store.\n")
W("**Problem S4 (supersolids, condensates).** *Goal:* any joined use with the light-path parts (prism, colour per layer, latch). *Limits:* nanokelvin to cryogenic for atomic and helium systems; polariton condensates are optically pumped with picosecond lifetimes at room temperature; no demonstrated wall-plug efficiency. *To beat:* the saved laser or LED source efficiency (0.20 to 0.30).\n")
W("## 7. Ionization, electrolysis, dissociation, thermochemical and field effects: facts and open problems\n")
W("All of these are known science; only new uses joined to the parts could be the. Numbers are public unless marked (A); no pick is made here.\n")
ho=EF["h2_store"]["rows"]
W("| Effect | What it does | Public figure (worst / normal / best) | Hazard | Maturity |"); W("|---|---|---|---|---|")
iw=EF["ionic_wind"]["rows"]
W(f"| Ionic wind / EHD (corona) | moves air with no moving parts | local heat-transfer gain {iw[0]['enh']}x / {iw[1]['enh']}x / {iw[2]['enh']}x over natural convection (public range 30 to 320%) | high voltage, ozone about 10 ppm, breakdown | lab to niche |")
W(f"| Electrolysis plus fuel cell | stores energy as hydrogen | round trip {pc(ho[0]['round_trip'])} / {pc(ho[1]['round_trip'])} / {pc(ho[2]['round_trip'])} (Li-ion 75 to 90%) | hydrogen flammable 4 to 75% in air | industrial |")
hf=EF["hfcvd"]["rows"]
W(f"| Hot-filament / catalytic dissociation (diamond films) | atomic hydrogen for film growth | film conductivity {hf[0]['k_W_mK']} / {hf[1]['k_W_mK']} / {hf[2]['k_W_mK']} W/mK (A) against copper 400 | filament about 2,000 C, hydrogen | industrial for tools; the ceiling class already lists a diamond-like bond fill |")
tc={r["name"]:r for r in EF["thermochem"]}
def g3(k): r=[v for kk,v in tc.items if kk.startswith(k)][0]; return f"{r['GJ_m3']['worst']} / {r['GJ_m3']['mid']} / {r['GJ_m3']['best']} GJ/m3"
W(f"| Thermochemical store: the sodium acetate | latent heat at 58 C | {g3('the baseline: sodium')} | none | in the drafts |")
W(f"| Salt hydrate (MgSO4 7H2O, A) | stores heat as bound water | {g3('salt hydrate')} at 150 C charge | slow kinetics | lab to pilot |")
W(f"| Zeolite 13X plus water (A) | adsorption heat store | {g3('zeolite')} at 180 C | vacuum loop | pilot |")
W(f"| Metal hydride LaNi5 / MgH2 | stores heat as hydrogen | {g3('LaNi5')} (20 to 80 C) / {g3('MgH2')} (450 C, 40 to 100 bar) | hydrogen flammable | pilot |")
W(f"| Ammonia cracking / synthesis (A) | stores heat as chemical energy | {g3('ammonia')} at 400 to 500 C | toxic, 150 to 300 bar | industrial |")
ca=EF["caloric"]
def cg(e,c): r=[x for x in ca if x["effect"].startswith(e) and x["case"]==c][0]; return f"{r['W_per_cm3']} W/cm3 (dT {r['dTad_K']} K, {r['freq_Hz']} Hz)"
W(f"| Elastocaloric (NiTi) | cooling by stress cycling | {cg('elastocaloric','worst')} / {cg('elastocaloric','mid')} / {cg('elastocaloric','best')}; public device COP 1.4 to 1.8, kW-scale device 1,284 W (Nature 2025) | fatigue, 10^5 to 10^7 cycles | lab to pilot |")
W(f"| Magnetocaloric (Gd, A) | cooling by field cycling | {cg('magnetocaloric','worst')} / {cg('magnetocaloric','best')} | rare earth, magnets | niche |")
W(f"| Electrocaloric (A) | cooling by field on a film | {cg('electrocaloric','worst')} / {cg('electrocaloric','best')} | high field | lab |")
te=EF["thermoelectric"]
W(f"| Thermoelectric cooling and power | Peltier and Seebeck | cooling COP at 20 K lift {te[0]['cop_lift20K']} / {te[1]['cop_lift20K']} / {te[2]['cop_lift20K']} (ZT 0.5 / 1 / 2); generation efficiency 70 vs 30 C {pc(te[0]['eta_gen_70_vs_30C'])} / {pc(te[1]['eta_gen_70_vs_30C'])} / {pc(te[2]['eta_gen_70_vs_30C'])} | none | industrial niche |")
ph=EF["photochem"]
W(f"| Photochemical splitting | sunlight to hydrogen | solar-to-hydrogen {ph[0]['STH']*100:.1f}% / {ph[1]['STH']*100:.0f}% / {ph[2]['STH']*100:.1f}% | hydrogen | lab to pilot |")
W(f"\nHis own reference numbers for these problems: one Gen-1 tower dissipates about {EF['ref']['tower_W']} W through a {1.21} cm2 column ({EF['ref']['tower_flux_W_cm2']} W/cm2 at the top; the heat rule 1.0 W/mm2 = 100 W/cm2); the liquid cold plate class is about 11,000 W/m2K; the reverse-mode store is 45 to 120 C; the latch cell uses 0.005 pJ/bit.\n")
W("**Problem X1 (field or chemistry effects for cooling).** *Goal:* take heat off a 512 W tower through 1.21 cm2 without exceeding the heat rule. *Limits:* flux per effect and the table above, plus COP and Carnot at the lift needed. *To beat:* the saved cavity classes C4 to C7.\n")
W("**Problem X2 (power from heat or storage).** *Goal:* return power from the reverse-mode heat at 45 to 120 C, or store energy for a burst or a cold start. *Limits:* Carnot, the efficiencies above, hydrogen safety. *To beat:* the heat store (no conversion) and a battery buffer (75 to 90% round trip).\n")
W("**Problem X3 (speed, bits, light).** *Goal:* any effect that raises lane rate, lowers energy per bit or improves the light source. *Limits:* ion-based memory and plasma bonding are public art. *To beat:* the lane rate, 0.005 pJ/bit latch, laser efficiency 0.20 to 0.30.\n")
# places
W("## 8. Places (the saved loop picks), three cases\n")
W("Place speed and efficiency come from the saved place study (saved class per set), times the set's survival (transfer). 'x' = per kW against the datasheet 6.17. Gen-1 today and Gen-2 ceiling shown; the other sets are in the saved place files.\n")
W("| Place | Gen-1 today paper x | worst x | normal x | best x | Gen-2 ceiling paper x | worst x | normal x | best x |"); W("|---|---|---|---|---|---|---|---|---|")
def placerow(pid):
    nm=PP[pid]["name"]; cells=[]
    for sk in ("Gen-1|today","Gen-2|ceiling"):
        p=PS["env"][sk]["saved"]["places"][pid]
        if not p.get("feasible"): cells+=["not a target"]*4; continue
        v=p["lines"]["P"]["TBs_per_kW"]; s=SETS[sk]["s"]
        cells+=[f"{v/DS:.1f}"]+[f"{v*s[c]/DS:.1f}" for c in ("worst","mid","best")]
    return f"| {pid} {nm} | "+" | ".join(cells)+" |"
for pid in PP: W(placerow(pid))
W("\nPlaces with a not-a-target flag (Venus surface) are stated honestly and not derated.\n")
# axes
W("## 9. Gen-1 market paths (planning only; counsel decides)\n")
W("**Plain facts from public sources (opened 18 Nov 2026):**\n")
W("- Exports, re-exports and in-country transfers of advanced computing items (ECCN 3A090, 4A090 and related) to entities headquartered in China, Macau or other Country Group D:5 destinations need a BIS license, even when the entity sits outside those countries (BIS guidance 31 May 2026; FAQ 17 Jun 2026). https://www.bis.gov/media/documents/bis-guidance-may-31-2026.pdf")
W("- High-bandwidth memory is controlled as ECCN 3A090.c (Dec 2024 rule); a narrow License Exception HBM exists for qualifying US and allied exporters below 3.3 GB/s per mm2, with strict conditions, and does not cover distributors. https://www.bis.gov/regulations/ear/part-740/section-740.25/license-exception-high-bandwidth-memory-hbm")
W("- **Renting is covered too.** A BIS interim final rule (announced 15-16 Nov 2026, effective on Federal Register publication 19 Nov 2026, comments to 19 Jan 2027) requires a license when a supplier knows chips will go to a data center giving more than 12,000,000 aggregate TPP of remote compute to or for D:5 or Macau-headquartered companies; it also adds licensing for Indonesia, Malaysia, Singapore, Thailand and Brazil (US-headquartered end users excepted with reporting) and for D:1, D:4, D:5 and the UAE; it formally rescinds the AI Diffusion Rule. https://www.fenwick.com/insights/publications/bis-announces-new-export-controls-remote-access-ai-chips ; https://www.wilmerhale.com/en/insights/client-alerts/20261117-us-government-restricts-remote-access-to-advanced-ai-chips-and-formally-rescinds-the-ai-diffusion-rule")
W("- Cryogenic items are also controlled: ECCN 3A904 (dilution refrigerators, 600 uW at 0.1 K or less), 3A901 (cryo-CMOS), 4A906 (quantum computers) and ECCN 1C232 (helium-3 and products containing it; reasons NP and AT). https://shelton.law/ccl/e/3A904 ; https://eccnfinder.com/eccn/1c232/")
W("- Technology and software are controlled separately; licensing or sharing drawings with a foreign person can itself be an export (deemed export). Counsel to confirm.")
W("- Whether the Gen-1 package or its memory feed falls under 3A090 at all is **not known**; classification (a BIS classification request or counsel's self-classification) is the first step. A weaker Gen-1 is not exempt just because it is weaker: classification follows the performance thresholds.\n")
W("| Path | Who | Status for planning | What it needs |"); W("|---|---|---|---|")
for r in (("P1","US data centers and hyperscalers (sale, lease, rent)","planning path; no export license for a domestic sale","NDA, filed patents first, field-of-use limits"),
 ("P2","US competitors (chip or memory makers): licence or sale","planning path; domestic","NDA; counsel on deemed-export rules for foreign staff; filed patents first"),
 ("P3","Allies (Country Group A:5 and A:6 destinations)","planning path; license exceptions may exist; not assumed","classification first; counsel on exceptions"),
 ("P4","Rental or cloud service run in the US","planning path; remote-access rule applies if D:5 end users exceed 12,000,000 TPP or the buyer is D:5-headquartered","customer due diligence; license check"),
 ("P5","China, Macau and other D:5 destinations (sale, rental, licence)","HELD: license required; case-by-case review; may not be granted","counsel review first; no contact"),
 ("P6","Diversion-risk third countries (Indonesia, Malaysia, Singapore, Thailand, Brazil, UAE, D:1/D:4)","licensed for advanced chips from 19 Nov 2026","license; reporting")):
    W("| "+" | ".join(r)+" |")
W("\nThe numbers behind 'is Gen-1 attractive': on the saved designs Gen-1 is 1.4x to 5.0x on paper and 0.9x to 3.2x in the worst case against the datasheet (Section 3), so every Gen-1 cell should be treated as potentially controlled until counsel classifies it. Nothing was contacted; no outreach was made.\n")
W("## 10. Three new tier axes (internal labels; catalog on hold)\n")
cnt=collections.Counter(r["make"] for r in TL["rows"]); ct=collections.Counter(r["time"] for r in TL["rows"]); cc=collections.Counter(r["price_tier"] for r in TL["rows"])
W(f"36 saved builds: manufacturability {dict(cnt)}; time to build {dict(ct)}; cost {dict(cc)}. The rubric is the optional (A) and the to change (Q83 to Q85 of the derating study). The full table with worst / normal / best months and package dollars is in DERATING-2026-11-18 Section 1c. The existing axes (size tiers, gens, C/M/P, US / allies / global, places) are unchanged. Sourcing (saved, FRESH-SIM section 18.4): US-only adds about 1% to 46% cost and about 10 months; global saves about 3% with high export risk; headline build $102 to $107 per TB/s (allies), $108 to $143 (US-only), $99 to $106 (global). **No catalog was built** (the 8:10 AM hold); the labels wait for it.\n")
W("| Tier cell | Make | Time | Cost tier |"); W("|---|---|---|---|")
def tl(t):
    ver="Cheap" if "cheapest" in t["gen"] else ("Best-in" if "best-in-slot" in t["gen"] else "In-between")
    g="Gen-1" if t["gen"].startswith("Gen-1") else "Gen-2"
    cell={"T1 Edge":"Value|T1 Edge","T3 Datacentre":"Value|T3 Datacentre","Value T4":"Value|T4 Hyperscale","Best T4":"Best|T4 Hyperscale"}[t["tier"]]
    for r in TL["rows"]:
        if r["gen"]==g and r["ver"].startswith(ver) and r["cell"]==cell: return r
for t in T:
    r=tl(t)
    W(f"| {t['gen']} {t['tier']} | {r['make']} | {r['time']} ({r['months']} months) | {r['price_tier']} |" if r else f"| {t['gen']} {t['tier']} | n/a | n/a | n/a |")
CHK=HERE/"results/rb_checks.json"
W("\n## 11. What changed versus the derating study\n")
W("- Reproduced: paper and the three cases match the derating study (within 0.6% of saved paper numbers).")
W("- Added: the counters applied (worst and normal), the model ceiling and gap per tier, place table with three cases, market paths and export flags, facts and open problems for superfluids, supersolids, supergases, ionization, electrolysis and the other effects.")
W("- Not changed: the saved designs, the claims, the drawings, the words. Optional-derived designs and conclusions are sealed.")
W("\n## 12. Checks, corrections, snapshot\n")
_ck=json.load(open(CHK)) if CHK.exists else []
_ts=open("/tmp/redo2_snap_ts").read.strip
W(f"Automated checks: **{sum(1 for c in _ck if c['ok'])} of {len(_ck)} pass** (physics reference values, case ordering, combo search never below its start, random cross-check, claims files unchanged by checksum, no catalog or drawing file touched, report rules, the words logged).\n")
W("| Check | What it tests | Result |\n|---|---|---|")
for c in _ck: W(f"| {c['id']} | {c['name']} | {'pass' if c['ok'] else 'FAIL'} |")
W("\nCorrections found in this pass are logged as row 50 of CORRECTIONS-LOG.md (backup of the log from before this pass: backups/CORRECTIONS-LOG.md.pre-redo2-20261118-082335). Claims v9 to v11: checksum list from before the pass, all 77 files unchanged. Nothing was filed, sent, paid, published or shared; no drawings or claims were refreshed; no catalog was built.\n")
W(f"Snapshot: `/workspace/legal/backups/REDO2-pass-{_ts}.tar.gz` (SHA-256 in the file beside it).\n")
W("\n## 13. Question lists\n")
W("### A. MUST-ANSWER before filing (open problems; the-only)\n")
W("**F1. Core and qubits.** File the provisional now without the core and qubits, or keep inventing them first?\n")
W("**F2. Q53, new-media picks.** Of the six candidates (TS-M03, TS-M08, TS-M02, TS-M04, TS-M01, TS-M06) which do you want in your drafts, which stay trade secret and which do you drop? None is picked.\n")
W("**F3. Q74, headline case.** Which of worst, normal or best does a buyer see first, and which do you plan on?\n")
W("**F4. Build-today changes.** Goal: build-today Gen-1 at or above the datasheet in the worst case. Limit: it keeps 47% of paper now. To beat: "+f"{t1['worst']}x at the Edge cell. Which of your own counters go into the first build?\n")
W("**F5. Export classification before any outreach.** Do you want counsel to classify Gen-1 and Gen-2 under the EAR before anyone outside is contacted?\n")
W("### B. OPTIONAL / DO LATER\n")
W("**B1. New open problems from this redo (Q86 onward).**\n")
Q=[("Vastly.","What multiple counts as 'vastly superior' to you (3x, 5x, 10x), and against which comparator: the datasheet, the strongest public reading, or the weakest?"),
("Edge worst case.","Goal: Gen-1 cheapest Edge at or above the datasheet in the worst case. Limit: the worst case today is "+f"{t1['worst']}x. To beat: that number. Do you want that cell sold as is, improved by your own counters, or left out of a buyer's view?"),
("Gap to ceiling.","Goal: raise normal toward the ceiling in Section 4. Limits: DRAM energy per bit, lane timing margin, link loss, laser efficiency, the heat rule. To beat: normal with your counters. Which tier do you want attacked first?"),
("Counters to fund.","Your own counters together win back about half of the worst-case loss. Which are worth their parts and test time for the first build, and in what order?"),
("Cold stage.","Goal: a cold stage or qubit-fridge piece that is yours. Limits: superfluid helium works only below 2.17 K and carries about 1 W/cm2; helium-3 costs about $2,500 per liter and is export-controlled. To beat: the open status. What would you want it to do first?"),
("Superfluid film and fountain.","Goal: a joined use of film creep or the fountain effect with one of your parts. Limits: creep escapes any open container; the fountain needs a heater and a porous plug. To beat: your saved pump and cavity classes. Worth a lab test?"),
("Supercritical fluids.","Goal: a fluid for your cavities or reverse mode in the 31 to 80 C window. Limits: 7 to 12 MPa inside a 150 um cavity, narrow heat-capacity peak, hazards. To beat: water in your cavity and your heat store. Studied or dropped?"),
("Condensates and supersolids.","Goal: a joined use with your light-path parts. Limits: nanokelvin to cryogenic, or optically pumped with picosecond life at room temperature. To beat: your laser or LED efficiency. Keep, test or drop?"),
("Ionization and plasma.","Goal: any use for cooling, bonding or speed. Limits: ozone about 10 ppm, high voltage, local gain only. To beat: your cold plate and your pitch rule. Which job, if any?"),
("Electrolysis and hydrogen.","Goal: storage or power for a burst, a cold start or a place with no grid. Limits: round trip 27 to 45% against a battery's 75 to 90%; hydrogen is flammable. To beat: your battery buffer and heat store. Kept for places only?"),
("Thermochemical stores and pumps.","Goal: more heat per liter in the 45 to 120 C band. Limits: 0.2 to 2 GJ/m3 across candidates, slow kinetics, gas loops. To beat: 0.3 GJ/m3 for your sodium acetate store. Is a denser store worth a gas loop?"),
("Caloric and thermoelectric.","Goal: remove 512 W from a 1.21 cm2 column or return power from 45 to 120 C. Limits: W/cm3, COP, ZT, Carnot (Section 7). To beat: your cavity classes and your heat store. Any job for these?"),
("Gen-1 first market path.","Which first: sale, licence or rental, and to whom among P1 to P4? China and other restricted destinations stay held for counsel."),
("Rental model.","Do you want a US-only rental (remote access) as a first path, given the 19 Nov 2026 rule?"),
("Places to lead with.","Which two or three of the 18 places do you want promoted first?"),
("Sealed file.","Do you want the optional sealed conclusions opened to counsel only, to you after you have answered, or never?")]
for i,(a_,b_) in enumerate(Q): W(f"**{86+i}. {a_}** {b_}\n")
W("**B2. The 70 options as open problems (P-001 to P-070; each is yours to solve, no answers given).**\n")
OP=(FS/"OPTIONS-AS-PROBLEMS-2026-11-18.md").read_text(encoding="utf-8").split("\n")
body=[l for l in OP[11:174]]
for l in body:
    if l.startswith("## "): W("\n#### "+l[3:]+"\n")
    elif l.startswith("**P-"): W(l+"\n")
W("**B3. Earlier lists still open.** Q1 to Q73 (pool pass and before) and Q74 to Q85 (derating study) remain open unless answered; they are in the earlier reports and are not repeated here.\n")
W("Private; not a filing; not legal advice. Public figures cited above were opened 18 Nov 2026. Files: `work-redo2-2026-11-18/` (scripts, results, charts).\n")
txt="\n".join(A)
(FS/"FULL-REPORT-REDO2-2026-11-18.md").write_text(txt,encoding="utf-8"); print("doc",len(txt))
