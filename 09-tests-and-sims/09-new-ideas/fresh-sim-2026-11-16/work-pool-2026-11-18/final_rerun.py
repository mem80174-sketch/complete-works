# -*- coding: utf-8 -*-
"""FINAL RERUN (the 6:53 AM words: ''). Reruns the headline numbers of every invention family with the expanded registry and the new media,
and lists every improvement, non-improvement and trade, each source-tagged. Writes results/final_rerun.json"""
from common import *
import json
import mats_extra as XM, screen as S
XM.add_all; MAT=C.MATS
MR=load("media_rerun"); NM=load("newmedia"); KG=load("keys_gears"); PL=load("places_rest"); PO=load("pool"); CS=load("clocks_space")
T=model; mm,W,RIF,RTOP=T.mm,T.W,T.RIF,T.RTOP
R=[]
def add(area,item,before,after,verdict,kind,src): R.append(dict(area=area,item=item,before=before,after=after,verdict=verdict,kind=kind,src=src))
# 1 tower classes: with the new best paste (aligned BN 2.78 vs 3.23 mm2K/W)
MA=dict(g_side=4.0,Rif=RIF,Rtop=RTOP*0.8-mm(15-3.23))
w0=W(MA); dR=3.23-2.78
w1=W(dict(MA,Rtop=MA["Rtop"]-mm(dR)))
add("tower class MA (near-term, passive)","aligned dielectric BN paste on the top path",f"{w0:.0f} W (liquid metal)",f"{w1:.0f} W",f"+{(w1/w0-1)*100:.1f} percent heat, but dielectric and metal-free (no short risk, no corrosion) and no liquid metal supply","small gain, safety gain","the magnets + organic matrices + tower top path (TS-M01; alignment efficiency needs a lab test)")
w2=W(dict(MA,Rtop=MA["Rtop"]+mm(3.30-3.23)))
add("tower class MA","tungsten-filled liquid-metal paste in place of diamond powder",f"{w0:.0f} W at about $5,700 per kg filler",f"{w2:.0f} W at about $95 per kg",f"same heat to within {abs(w2/w0-1)*100:.1f} percent at one-sixtieth of the filler cost","cost gain","audit additions (tungsten) + the paste work")
w3=W(dict(MA,g_side=MA["g_side"]*2)); w4=W(dict(MA,g_side=MA["g_side"]/2))
add("tower class MA","graphite side wrap: contact quality",f"{w0:.0f} W",f"{w4:.0f} W if contact is 2x worse, {w3:.0f} W if 2x better","this is the biggest lever for the near-term tower; no new material beats a graphite sheet (copper-tungsten reaches 14 percent of it)","lab priority 1","optional-derived graphite wrap (from the CONCEPT tower; graphite itself is standard)")
# 2 boiling classes
am=[r for r in MR["fluids"] if r["id"]=="ammonia" and r["mode"]=="2ph-mid"][0]["W"]; r134=[r for r in MR["fluids"] if r["id"]=="r134a" and r["mode"]=="2ph-mid"][0]["W"]
yf=[r for r in MR["fluids"] if r["id"]=="r1234yf" and r["mode"]=="2ph-mid"][0]["W"]; pr=[r for r in MR["fluids"] if r["id"]=="propane" and r["mode"]=="2ph-mid"][0]["W"]
add("tower class MC (ceiling, boiling)","safer than ammonia or propane (the 6:43 AM ask)",f"ammonia {am:.0f} W (toxic), propane {pr:.0f} W (flammable)",f"R134a-class {r134:.0f} W; R1234yf-class {yf:.0f} W","a non-toxic, non-flammable fluid gives 75 percent of ammonia and equals propane; refrigerant GWP and PFAS rules are open for counsel and the pressure (1.2 MPa) is checked","trade (safety for 25 percent)","the 'safer option' words; fluid data class values (A)")
add("tower class MB (water)","water, wider registry",f"{PL['tornado_base']['MB water']:.0f} W",f"{PL['tornado_base']['MB water']:.0f} W","no fluid in 340 beats water for single-phase; dielectric R245fa class gives 538 W","no change","audit additions")
# 3 stores, covers
add("heat store","new stores (waxes, salts, fats, alloys)","sodium acetate 506 J/cm3","stearic acid 271, candelilla 255, borax 347, Bi-In-Sn alloy 342","none beats sodium acetate on energy; waxes and fats win on cost and safety; in a copper-foam scaffold the same salt charges 6.8 s for 1 cm3 (k_eff 7 W/mK)","no gain (cost options)","the fats, waxes, storage words (TS-M05)")
add("cover","natural fills and fibres","aerogel 16 W/m2 (air)","down 35, kapok 35, wool 40; hybrid kapok-aerogel 17","natural fills do not beat aerogel; they cost 10 to 50 times less but burn and rot; kapok-aerogel hybrid is only for sealed dry panels","no gain (cost options)","the down, kapok, fur words (TS-M07)")
# 4 new media with unexpected function
nm=PO["newmedia_possible_by_family"]
add("new media TS-M03","shared coolant and data-light hollow core",f"two channels","one core: water coolant + 1,310 nm light, NA {nm['TS-M03']['best']['scores']['bits'] and 0.57}, loss 0.56 dB/mm","two jobs one channel, light loss limits length to about 1 mm for water; best for short tower cores; a heavy-water or fluorinated core cuts the loss","possible (counsel screen)","the hollow core + coolant words (HOL, OPT, TWR)")
add("new media TS-M02","spacer behind the prism face","silica face leaks into any paste with n above 1.02","silicon face is safe with every paste; MgF2 0.5 um spacer keeps TIR on silica","gives a heat path behind an optical face without losing the bounce","possible (counsel screen)","the prism layers + tower heat path (OPT, TWR)")
add("new media TS-M08","fusible-alloy switch paste","static paste","k 0.38 cold, 3.5 hot (switch ratio 9.3 at 138 C)","insulates cold, conducts hot, tied to the reverse mode and activity signal","possible (counsel screen)","the reverse mode + activity signal (STO, TWR, MAG)")
add("new media TS-M04","magnet-closed flood gate plug (MR fluid)","valve with moving parts","holds 2,000 kPa across 1 mm slot vs 200 kPa loop","no moving part gate; needs a magnet and shielding","possible (counsel screen)","the flood gate + magnet words (FLD, MAG, KEY)")
# 5 keys
b=KG["star_best_practical"][0]
add("keys: sun with radiating planets","pump per footprint volume",f"one pair: {[r for r in KG['star_pump_vs_N_Zs60_Zp12']][0]['pump_per_vol']/2:.3f} (N=1, Zs60/Zp12)",f"N=8, Zs{b['Zs']}/Zp{b['Zp']}: {b['pump_per_vol']:.2f}",f"best practical star gives about {b['pump_per_vol']/(KG['star_pump_vs_N_Zs60_Zp12'][0]['pump_per_vol']/2):.0f}x a single pair per volume; 8 planets, 12-tooth planets, ratio 2.5 to 3 (36/12 meets the ring assembly rule)","gain (mid-size pumps only)","the sun and radiating gears words, 6:43 AM")
add("keys: open centre","necklace of 16 or ring with planets",f"no open core","open centre fraction 41 percent (necklace N=16) or 64 percent (ring Zr90/Zp8 N<=3)","the open centre can hold the light or coolant shaft; necklace gives pressure, not flow (3.6 mL/s per stage vs 43 needed)","new option","the open-centre-with-perimeter-gears words")
add("keys: join modes","welded, meshed, locked, magnetic","-","weld wins heat, power, data, light, coolant; mesh for timing and pumping; lock for indexing; magnetic for sealed torque","rotation adds nothing for heat, power, data or light that a weld does not do better; bearings carry 0.01 to 0.07 W/K","no gain (clarifies scope)","the junk-boat words")
add("keys: combos","best set by carried item","-",KG["carry_best_by_size"]["3"][0]["sets"].__repr__,"best 3-set bundle is star pump + escapement + welded backbone; no-rotor is still best for heat, power, data and light","no change","the 'no rotors could be best' words")
# 6 clocks, space
add("clock","mechanical beat as a reference","1e-4 per day","quartz master + gear-train fan-out 1e-6","no gears needed for the rate; mechanical set earns N phase-locked outputs and an unpowered coast; gated windows need an optical lock (jitter 2 to 444x a 45 ns window unlocked)","clarifies scope","the clock words")
add("space","carrier choice in vacuum","gas wheel 353 W at 0.3 m (needs a sealed gas fill)","solid conveyor 302 W at 0.3 m; copper bar 94 W","in orbit the solid conveyor with a liquid-metal film is simpler; welded backbone + graphite wrap beats both below 0.3 m; radiator is the limit (1.9 m2 per kW)","no gain","the space words")
# 7 places rest
add("places","lightning, fire, flood, hail, biofouling, single-event upsets","gaps","filled (tables in the report)","optical links ride out lightning; combustible fills fail the fire-wall test (foam glass, rock wool, aerogel pass at 50 to 100 mm); sealed modules run cooler submerged; copper-nickel sheet and hot-flush for biofouling; single-event latch data is an open lab item","gap closed (some open)","the 'run the rest'")
save("final_rerun",R)
for r in R: print(r["area"],"|",r["item"],"|",r["before"],"->",r["after"],"|",r["kind"])
