# -*- coding: utf-8 -*-
"""SEALED internal file: every optional-derived best design and conclusion. Never shown to project as an answer (the 8:46 AM guardrail)."""
import json, os
from pathlib import Path
HERE=Path(__file__).resolve.parent; FS=HERE.parent
O=json.load(open(HERE/"results/rb_summary.json")); RB=json.load(open(HERE/"results/rb_run.json")); CS=json.load(open(HERE/"results/cs_run.json"))
SF=json.load(open(HERE/"results/sf_study.json")); EF=json.load(open(HERE/"results/ef_study.json"))
SP=json.load(open(HERE/"results/sf_pkg.json")) if (HERE/"results/sf_pkg.json").exists else []
A=[]; W=A.append
W("# optional design CONCLUSIONS (18 Nov 2026) — INTERNAL ONLY")
W("\n> **Do not show to project as an answer.** These are the optional own best designs and conclusions from the 8:22 to 8:50 AM redo. Under the 8:46 AM rule the owner gets only open problems (goal, limits, what has to be beaten). This file is for the parent agent and, if decision open (Q101), for counsel. Nothing here is a claim, a drawing, a filing or a decision. Any of it becomes the only if the owner arrives at it the owner and it is logged in the words.\n")
W("## 1. Re-pick run (the saved classes, saved knob ranges; threshold: keep at least 90% of TB/s, raise TB/s per kW by 2% or more)\n")
W("| Set | Adopted at normal | Adopted at worst | Note |"); W("|---|---|---|---|")
for sk,v in RB.items:
    n="saved design already best for the worst case" if not v['adopt']['mid'] and not v['adopt']['worst'] else f"designs {v['designs']}"
    W(f"| {sk} | {v['adopt']['mid'] or 'none'} | {v['adopt']['worst'] or 'none'} | {n} |")
W("\n## 2. Combo search results (the classes only; objective TB/s per kW with at least 80% of saved TB/s)\n")
W("| Set | Objective | Best design found | Base value | Found value | Gain |"); W("|---|---|---|---|---|---|")
for sk,c in O["cs"].items:
    for ob,o in c.items:
        if ob=="random" or not o: continue
        ok={"cm":"cm","cw":"cw","best":"best","cm_open":"cm","best_open":"best"}[ob]
        b=o["base"].get(ok); f=o["opt"].get(ok)
        gain=None if not b or not f else round(f/b,3)
        W(f"| {sk} | {ob} | {o['design']} | {b} | {f} | {gain} |")
W("\n### Random cross-check (Gen-1, 200 random full-grid combos at the counter-improved normal)\n")
for sk,c in O["cs"].items:
    if c.get("random"): W(f"- {sk}: {c['random']}")
W("\n## 3. Superfluids, supersolids, supergases: optional conclusions\n")
ht=SF["heat_transport"]
W(f"- He-II heat transport: counterflow {ht[1]['q_counterflow_W_cm2']} W/cm2 normal (about {ht[1]['ratio']}x copper at 1.9 K), flux-limited at {ht[1]['max_W_per_cm2_tube']} W/cm2 and boundary-limited; **a Gen-1 package at 1.8 K would cost {SF['package_at_1p8K'][1]['MW_el']} MW of electricity normal ({SF['package_at_1p8K'][2]['MW_el']} to {SF['package_at_1p8K'][0]['MW_el']} best to worst)** for 4.1 kW of heat; The chips cannot sit in He II. Conclusion: no use for package cooling.")
W("- Plausible joins with the parts (leads; none adopted): (a) a cold-running small tower, latch and path (the CONCEPT 11.4) bathed in He II for a cryo-CMOS or qubit-control stage at about 1.8 K, few watts; (b) a fountain-effect pump (no moving parts, about 40 Pa per mK) in a sealed cold loop, joined to the leaf-vein channel idea; (c) fibre-fed cold stage keeping wired heat out (already in the drafts); (d) film creep treated as a leak and heat-short hazard in any sealed case near 2 K.")
W(f"- Film creep: 7.5e-5 cm3/s per cm of rim carries about {[r for r in SF['film'] if r['case']=='mid' and r['rim_cm']==10.0][0]['heat_mW']} mW per 10 cm of rim: a parasitic leak at that scale, not a heat pipe.")
W(f"- He-3: about {SF['he3']['L_per_kg']:,} L per kg; cost per dilution unit about ${SF['he3']['charge_cases'][1]['cost_usd']:,} normal (${SF['he3']['charge_cases'][0]['cost_usd']:,} to ${SF['he3']['charge_cases'][2]['cost_usd']:,}); US output about 1 kg per year, about {SF['he3']['US_output_L_per_yr']:,} L, enough for a few hundred units a year at 10 to 50 L. Export: ECCN 1C232 (NP, AT), 3A904, 3A901, 4A906, 3E901. Conclusion: a standalone He-3 product is not practical for the owner; any He-3 use should be as a licensed part of a third-party fridge.")
for lab,v in SF["sco2_vs_water"].items:
    if lab=="water_ref": continue
    W(f"- sCO2 ({lab}): heat per flow {v['heat_per_flow_ratio']}x water, h {v['h_ratio']}x, pressure drop {v['dp_ratio']}x, at {v['P_MPa']} MPa.")
W("- **sCO2 in the 150 um cavities is worse than water on both heat capacity (0.6 to 0.9x) and heat-transfer coefficient (0.06 to 0.11x) in a laminar micro-gap; the narrow cp peak averages out over 15 K; 7 to 12 MPa is a burst hazard in thin dies.** Where it could still matter: large turbulent channels in a rack loop, and a low-temperature power cycle on reverse-mode heat (about 8 to 12% from 80 to 120 C at best).")
if SP:
    W("\nPackage-level run of sCO2 in the cavity classes (Rcav scaled by 1/h ratio; numbered choice S-1, not adopted):\n")
    W("| Set | Case | Rcav x | TB/s per kW (paper) | TB/s per kW (normal) |"); W("|---|---|---|---|---|")
    by={}
    for r in SP:
        t=r["tid"].split("|"); by.setdefault((r["set"],t[4]),{})[t[3]]=r
    for (sk,lab),d in by.items:
        p=d.get("paper"); m=d.get("mid")
        W(f"| {sk} | {lab} | {p['par']['Rcav']:.1f} | {p['P']['TBs_per_kW'] if p and p.get('P') else 'infeasible'} | {m['P']['TBs_per_kW'] if m and m.get('P') else 'infeasible'} |")
W("- Supersolids, BEC, Fermi condensates: no joined use with the parts that survives the temperature limit; polariton condensates at room temperature are optically pumped with picosecond lifetimes and no demonstrated wall-plug efficiency, so no gain over the laser (0.20 to 0.30). Lead only: a polariton condensate as a coherent source tied to the colour-per-layer prism, as a research question.")
W("\n## 4. Ionization, electrolysis, dissociation, thermochemical, caloric, thermoelectric: optional conclusions\n")
ca=EF["caloric"]; el=[r for r in ca if r["effect"].startswith("elastocaloric") and r["case"]=="mid"][0]
W(f"- One tower: {EF['ref']['tower_W']} W through 1.21 cm2 = {EF['ref']['tower_flux_W_cm2']} W/cm2. Elastocaloric NiTi normal {el['W_per_cm3']} W/cm3 would need about {el['cm3_to_cool_one_tower']} cm3 of active material per tower against a tower volume of about {el['tower_volume_cm3']} cm3: **cannot fit in the stack**; a rack-level solid-state heat pump (COP 1.4 to 1.8 public) is the only fit and competes with vapour compression (COP 3 to 5).")
W("- Ionic wind: local h gain 1.3x to 4.2x on a natural-convection h of about 10 W/m2K = 13 to 42 W/m2K, three orders below the cold plate (11,000 W/m2K). Use only for a hot-spot or fan-space airflow; ozone about 10 ppm. Not for package cooling.")
ho=EF["h2_store"]["rows"]
W(f"- Electrolysis plus fuel cell: round trip {ho[0]['round_trip']*100:.0f}% / {ho[1]['round_trip']*100:.0f}% / {ho[2]['round_trip']*100:.0f}% against a battery's 75 to 90%: only for places with no grid or very long storage; hydrogen flammable. No speed or bit use.")
W("- Hot-filament dissociation: HFCVD diamond for the bond fill or spreader. The ceiling class C5 already assumes a diamond-like bond fill, so there is no new gain in the model; the lead is a process route to it (a material question for the bond-fill slot).")
tc=EF["thermochem"]
W("- Thermochemical stores (GJ/m3 normal): "+"; ".join(f"{r['name'].split(' (')[0]} {r['GJ_m3']['mid']}" for r in tc)+". Within the 45 to 120 C band only latent stores and a salt hydrate reach it; metal hydride and ammonia need 400 C or more. A salt hydrate is about 1.4 GJ/m3 against the sodium acetate store at about 0.3: **a possible denser store at the cost of a vapour loop and slow kinetics.**")
te=EF["thermoelectric"]
W(f"- Thermoelectric: COP at 20 K lift {te[1]['cop_lift20K']} at ZT 1; generation about {te[1]['eta_gen_70_vs_30C']*100:.1f}% (70 vs 30 C): a trickle. Possible only as a spot cooler for a hot place or as a sensor power tap, not as the main path.")
W("- Photochemical splitting: STH 0.4% to 9.2% (record concentrated light): no use except a speculative sunlit-place store.")
W("\n## 5. Counter order (optional conclusion)\n")
W("Rank by recovered share of worst-case loss (derating study): known-good tile sort plus spare lanes (post-bond), hold-until-change latch (DRAM energy), timing guard-band shrink, low-loss connector, laser gating; heat-path counters only for build-today Gen-1 (inlet).")
W("\n## 6. Market-path conclusions\n")
W("Treat every Gen-1 cell as potentially controlled until classified; the 19 Nov 2026 remote-access rule makes a rental to a D:5 customer a licensed event above 12,000,000 TPP; ally and US-competitor paths need counsel on exceptions and deemed exports. Order I would suggest: classification, then US domestic sale or lease, then US competitor licence under NDA after filing, then allies; China and other restricted destinations held.")
W("\n## 7. Guardrail record\n")
W("Rule logged 18 Nov 2026  (via the parent). The derating study delivered at 8:20 AM (before the rule) contains optional-derived sections (counter ordering, lab-test order, some conclusions in Sections 6 to 10); the parent has been told so the user can decide whether to reseal them.")
SP_=FS/"SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md"; old=SP_.read_text(encoding="utf-8") if SP_.exists else ""
MARK="# optional design CONCLUSIONS (18 Nov 2026) — INTERNAL ONLY"
if MARK in old: old=old[:old.index(MARK)].rstrip+"\n"   # idempotent: replace only our own earlier section, keep software entries
SP_.write_text((old+"\n\n---\n\n" if old.strip else "")+"\n".join(A)+"\n",encoding="utf-8"); print("sealed appended")
