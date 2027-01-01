#!/usr/bin/env python3
"""US vs foreign supply map and ALL-US variant (project, 16 Nov 2026 ). Every component/material is marked US or foreign (country).
All-US variant = every fab, assembly and test step in the US; raw materials with NO US source today are flagged (GAP) and assumed bought from
stockpile/recycling (A). Asian and other foreign sources are treated as possibly unavailable (geopolitical risk).
Cost/yield/timeline deltas are ASSUMPTIONS (A:) anchored to the public sources listed. Reads fresh cost_supply_v6.json and cpu_sim.json."""
import os, json
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..","results"); W=os.path.join(H,"..","work","prism-concept","base-v6","results")
# (component, used in, main suppliers/fabs with country, US source today?, US status, gap?, invention/process candidate (list only, not started))
MAP=[
 ("Logic dies (GPU/accelerator, CPU)","all tiers, CPU","TSMC (Taiwan); TSMC Arizona (US, N4 in volume); Intel Arizona/Oregon (US, Intel 18A / Intel 3); Intel Ireland (foreign); Samsung Taylor TX (US, ramping)","YES","TSMC Arizona sold out to late 2027; Intel 18A Arizona in production",False,""),
 ("HBM-class DRAM stacks","all GPU tiers","SK hynix, Samsung (Korea); Micron (US company; fabs Japan/Taiwan; HBM packaging Taiwan, Singapore 2027)","NO (not before ~2029)","SK hynix Indiana HBM packaging volume Q3 2029; Micron Idaho ID1 DRAM wafers mid-2027, US HBM packaging only after ID2 (late 2028+)",True,"the towers already replace in-stack wires with light; a candidate is a stacking/attach method that lets a US DRAM fab (Idaho) build towers without foreign TSV-stacking lines"),
 ("DDR5 DIMMs (CPU baseline memory)","CPU","Micron (Japan/Taiwan fabs), SK hynix, Samsung (Korea)","PARTIAL (2027+)","Micron Manassas VA makes DDR4 only; Idaho DDR5-class wafers mid-2027",True,"On-package towers for the CPU (CPU sim option B) would remove the DIMM dependence"),
 ("Bridge-based interposer / 2.5D assembly (B0opt)","Cheapest, In-between","TSMC CoWoS-L (Taiwan); Intel EMIB (Rio Rancho NM, US; Penang, Malaysia); Amkor Peoria AZ (US, Phase 1 early 2028); TSMC Arizona packaging (before 2029)","YES (Intel EMIB now; Amkor 2028)","Intel EMIB in New Mexico is the only US route today",False,""),
 ("Organic package substrate (ABF build-up film)","B0opt tiers, CPU","Ajinomoto ABF film (Japan, >95 %); substrates Ibiden, Shinko (Japan), Unimicron, Nan Ya, Kinsus (Taiwan), SEMCO (Korea), AT&S (Austria/China)","NO","No US company makes or licenses ABF; no US ABF substrate line",True,"A build-up dielectric not based on ABF (US polymer) on a glass core; or a glass base with direct glass routing that needs fewer build-up layers"),
 ("Low-expansion glass cloth (T-glass) in organic cores","B0opt tiers, CPU","Nittobo (Japan); Taiwan weavers qualifying","NO","none found",True,"The glass-core base (B2) removes the woven-glass core"),
 ("Glass-core base (B2)","Best-in-slot","Absolics, Covington GA (US, qualification, mass production target end-2026); Intel Chandler AZ pilot / Rio Rancho NM (~2030); Korean lines 2027-28","YES (qualifying)","One US plant, not yet in volume",False,""),
 ("Glass waveguides / ion-exchange glass","B2","Corning (US, NY/KY)","YES","in production",False,""),
 ("Silicon-photonics light tiles","all tiers, CPU","TSMC COUPE (Taiwan); GlobalFoundries Malta NY (US); Intel Rio Rancho NM (US, open to customers); Tower Newport Beach CA (US fab, Israeli owner); AIM Photonics NY (US)","YES","US foundries exist; a generation behind Taiwan CPO attach",False,""),
 ("Germanium for photodetectors (Ge-on-Si)","light tiles","Ge metal/oxide imports: Belgium, Canada, China, Germany","PARTIAL","No US primary refinery output; >50 % import reliant (USGS MCS 2026); GeCl4 made in Quapaw OK from imports",True,"Detectors that do not need germanium (e.g. all-silicon or other US-sourced absorber); or reclaim Ge from scrap"),
 ("InP laser chips (tray/shelf comb lasers)","all tiers, CPU","Coherent Sherman TX (US, 6-inch InP in production) and Sweden; Lumentum Japan/UK, new US fab ~2028; Broadcom; Chinese makers","YES","Coherent Texas in production; quadrupling",False,""),
 ("InP substrates (wafers)","lasers","AXT (US company, made in Beijing, China); Sumitomo Electric, JX (Japan)","NO","No US InP substrate production found; China export licence since Feb 2025",True,"Fewer laser chips per rack (the gating already cuts laser power); lasers grown on US silicon or GaAs; a laser source that avoids InP"),
 ("Indium (for InP, solders, ITO)","lasers, solder","China ~70 %; imports from Korea, Japan, Canada","NO","US had no indium recovery from ore in 2025; 100 % import reliant (USGS MCS 2026)",True,"Recycling/recovery process; indium-free solders and laser materials"),
 ("Gallium (GaN power, GaAs optics)","power stages, some lasers","China ~99 % of primary; imports Canada, Japan, Germany","NO","No US primary gallium since 1987; 100 % import reliant (USGS MCS 2026); one NY refiner from imports/scrap",True,"Silicon-only power stages at the base (the 800 V chain uses SiC, which is US-made); gallium recovery from scrap"),
 ("SiC power devices (800 VDC chain)","rack","Wolfspeed NC/NY (US); onsemi (US/Czech); Infineon (Germany)","YES","in production",False,""),
 ("VRMs / power stages / controllers","board, base IVR","TI Dallas/Lehi (US); Infineon, MPS (foundry Asia)","YES","TI US fabs",False,""),
 ("Optical fibre, connectors","all tiers","Corning NC (US); US Conec NC (US); Fujikura, Sumitomo (Japan)","YES","in production",False,""),
 ("Silicon wafers / polysilicon","dies, tiles","GlobalWafers Sherman TX (US); Hemlock MI polysilicon (US); Shin-Etsu, SUMCO (Japan); SK Siltron (Korea)","YES","US 300 mm wafer plant ramping",False,""),
 ("EUV / DUV lithography tools","logic dies","ASML (Netherlands); light source Cymer San Diego (US, ASML-owned); Nikon, Canon (Japan)","NO","No US maker of EUV scanners",True,"Not in the field; no candidate from this work"),
 ("Photoresists and wet chemicals","dies, tiles","JSR, TOK, Shin-Etsu (Japan); DuPont, Entegris (US)","PARTIAL","US plants exist for some grades; EUV resists mostly Japan",True,"Not in the field"),
 ("Coolant distribution, pumps, cold plates","rack","Vertiv (US); CoolIT (Canada); Boyd (US); magnets: China dominant, MP Materials TX (US)","YES (magnets partial)","in production",False,""),
]
DELTA=dict(logic=(0.05,0.20),logic_stress=1.40,memory=(0.10,0.30),packaging=(0.10,0.40),subsystem=(0.05,0.20))   # A: US premiums; logic 5-20 % (AMD CEO), ~10 % (TechInsights), stress +140 % (SemiAnalysis incl. new-fab depreciation)
SPLIT=dict(logic=0.45,memory=0.35,subsystem=0.20)  # A: rack COGS split (subsystem 20 % = base-v6 SUB_SHARE); packaging premium applied to half the logic+memory share
Y_DELTA=(0.0,-0.05)    # A: new US packaging lines lose 0-5 points of package yield at start (TSMC Arizona reportedly at parity on logic)
US_READY={"HBM":34,"pkg_B0opt":0,"glass_B2":2,"lasers":0}   # months from Nov 2026: US HBM Q3 2029 (=34); Intel EMIB NM now; Absolics GA end-2026/early-2027; Coherent TX now
def us_months(mixed,base): return max(mixed,US_READY["HBM"]+6,US_READY["pkg_B0opt" if base=="B0opt" else "glass_B2"])   # +6 integration after US HBM (A)
if __name__=="__main__":
    C=json.load(open(os.path.join(W,"cost_supply_v6.json"))); cpu=json.load(open(os.path.join(R,"cpu_sim.json")))
    lo=SPLIT["logic"]*DELTA["logic"][0]+SPLIT["memory"]*DELTA["memory"][0]+0.5*(SPLIT["logic"]+SPLIT["memory"])*DELTA["packaging"][0]+SPLIT["subsystem"]*DELTA["subsystem"][0]
    hi=SPLIT["logic"]*DELTA["logic"][1]+SPLIT["memory"]*DELTA["memory"][1]+0.5*(SPLIT["logic"]+SPLIT["memory"])*DELTA["packaging"][1]+SPLIT["subsystem"]*DELTA["subsystem"][1]
    st=SPLIT["logic"]*DELTA["logic_stress"]+SPLIT["memory"]*DELTA["memory"][1]+0.5*(SPLIT["logic"]+SPLIT["memory"])*DELTA["packaging"][1]+SPLIT["subsystem"]*DELTA["subsystem"][1]
    rows=[]
    for gen,L in C["gens"].items():
        for d in L:
            if d["tier"] not in ("Cheapest/fastest","Best-in-slot") and not d["tier"].startswith("In-between"): continue
            base=d["combo"]["base"]; m=d["months"]; mu=us_months(m,base)
            cogs=d["cogs_rack"]; par=d["price_parity"]
            gm_us=[round(100*(1-cogs[i]*(1+(lo,hi)[i])/par[i]),1) for i in (0,1)]
            rows.append(dict(gen=gen,tier=d["tier"],cell=d["cell"].split("|",1)[1],base=base,mixed_cogs_rack_M=cogs,us_cogs_rack_M=[round(cogs[0]*(1+lo),2),round(cogs[1]*(1+hi),2)],
                 us_cogs_stress_M=round(cogs[1]*(1+st),2),gm_parity_mixed=d["gm_parity"],gm_parity_us=gm_us,yield_mixed=d["yield_"],yield_us=[round(d["yield_"]+Y_DELTA[0],3),round(d["yield_"]+Y_DELTA[1],3)],
                 months_mixed=m,months_us=mu,delta_months=mu-m))
    cc=cpu["cost"]; cpu_rows={}
    for base,v in cc.items():
        bc=v["baseline_cogs_usd"]; add=v["added_cost_per_good_unit_incl_scrapped_dies_usd"]
        cpu_rows[base]=dict(mixed_cogs_usd=[bc[0]+add[0],bc[1]+add[1]],us_cogs_usd=[round((bc[0]+add[0])*(1+DELTA["logic"][0]+0.1*DELTA["packaging"][0])),round((bc[1]+add[1])*(1+DELTA["logic"][1]+0.1*DELTA["packaging"][1]))],
            yield_mixed=v["package_yield"],yield_us=[round(v["package_yield"]+Y_DELTA[0],3),round(v["package_yield"]+Y_DELTA[1],3)],
            months_mixed=v["months_first_unit"],months_us_ddr5=max(v["months_first_unit"],12+6),months_us_towers=max(v["months_first_unit"],US_READY["HBM"]+6))
    out=dict(map=[dict(zip(("component","used_in","suppliers_and_country","us_source_today","us_status","gap","candidate"),m)) for m in MAP],
             deltas=DELTA,split=SPLIT,yield_delta=Y_DELTA,us_ready_months=US_READY,cogs_uplift=dict(low=round(lo,3),high=round(hi,3),stress=round(st,3)),tiers=rows,cpu=cpu_rows,
             gaps=[m[0] for m in MAP if m[5]])
    json.dump(out,open(os.path.join(R,"us_supply.json"),"w"),indent=1)
    print(out["cogs_uplift"]); [print(r) for r in rows]; print(cpu_rows); print("GAPS",out["gaps"])
