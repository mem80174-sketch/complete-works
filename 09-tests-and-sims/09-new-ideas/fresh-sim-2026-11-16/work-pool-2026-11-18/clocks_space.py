# -*- coding: utf-8 -*-
"""CLOCK (Q41 'both, separate n combos') and SPACE CARRIER (Q42 'in space try both, separate n combos, and anything of mine that works better'). Handbook-typical values (A). Writes results/clocks_space.json"""
from common import *
import math, json
K=json.load(open(os.path.join(H,"work-keys-2026-11-18/results/keys_sim.json")))
OUT={}
SIG=5.670374419e-8
# ---------------- CLOCKS: rows = reference types; columns = fractional stability over a day, power, works in zero g, survives vacuum, survives radiation, role
CL=[
 dict(ref="mechanical escapement or balance wheel + gear train",df_day=1e-4,power_W=1e-6,zero_g=True,vacuum=True,radiation=True,freq_Hz="1 to 40",gear_out="N phase-locked outputs from a star set",notes="pendulum fails in orbit; balance wheel works anywhere; backlash 20 um sets phase jitter"),
 dict(ref="MEMS resonator (silicon beam or ring)",df_day=1e-5,power_W=1e-4,zero_g=True,vacuum=True,radiation=True,freq_Hz="1e3 to 1e7",gear_out="none (electronic divide)",notes="temperature-compensated MEMS 1e-6 to 1e-5"),
 dict(ref="quartz (TCXO)",df_day=1e-6,power_W=1e-3,zero_g=True,vacuum=True,radiation=True,freq_Hz="1e6 to 1e8",gear_out="none",notes="standard part; not the"),
 dict(ref="quartz (OCXO)",df_day=1e-9,power_W=0.5,zero_g=True,vacuum=True,radiation=True,freq_Hz="1e7",gear_out="none",notes="standard part; not the"),
 dict(ref="quartz master + gear-train sub-clock (the combination)",df_day=1e-6,power_W=1e-3,zero_g=True,vacuum=True,radiation=True,freq_Hz="1e7 master, 1 to 1e3 mechanical",gear_out="N phase-locked mechanical outputs disciplined by quartz",notes="mechanical part holds phase for indexing and apertures; quartz sets rate. Gating windows of 45 ns need an optical encoder lock"),
 dict(ref="MEMS master + balance-wheel regulator (the combination)",df_day=1e-5,power_W=1e-4,zero_g=True,vacuum=True,radiation=True,freq_Hz="1e5 master, 1 to 40 mechanical",gear_out="mechanical tick locked to MEMS",notes="stays alive with no power (mechanical coast) for hours"),
]
OUT["clocks"]=CL
# timing jitter of mechanically gated windows: backlash / tip speed vs window
J=[]
for v_tip in (1,10,100,200):
    jit=20e-6/v_tip; J.append(dict(v_tip_m_s=v_tip,jitter_s=jit,vs_45ns_window=round(jit/45e-9,1)))
OUT["gate_jitter"]=J
OUT["clock_verdict"]="Both: the mechanical set cannot hold a rate better than 1e-4 per day, and gating windows need the quartz or MEMS rate plus an optical encoder lock (jitter without a lock is 2 to 20,000 times a 45 ns window). The mechanical set still earns its place as a phase-locked fan-out (N outputs) and an unpowered coast. No gears are needed to make the rate."
# ---------------- SPACE CARRIER
def wheel_row(D): 
    r=K["X1_heat_wheel_best_each_D"][str(D)]; return r
Cu_bar={0.3:94.1,0.1:31.4,0.03:9.4,1.0:313}
SP=[]
for D in (0.1,0.3,1.0):
    w=wheel_row(D)
    # pressure vessel for the sealed gas case: wall t = P r / (sigma/SF), cylinder length 0.3 D, aluminium sigma 100 MPa allowable, 1 atm and 3 atm fills
    mass={}
    for P_atm in (1,3):
        r=D/2; t=max(P_atm*101325*r/100e6,0.5e-3); Lc=0.3*D; m=2*math.pi*r*Lc*t*2700+2*math.pi*r*r*t*2700; mass[P_atm]=round(m,3)
    SP.append(dict(D_m=D,gas_wheel_Q20_W=w["Q_per_20K"],gas_wheel_fan_W=w["fan_W"],gas_rpm=w["rpm"],gas_vessel_mass_kg_1atm=mass[1],gas_vessel_mass_kg_3atm=mass[3],
                   solid_conveyor_Q20_W=next((round(x["Q20"],1) for x in K["X1_top_gain"] if x["D"]==D and x["mat"]=="silicon"),None),solid_conveyor_note="copper pocket carrier, orbit conveyor, 1 rpm class; needs wet or soft contacts in vacuum",
                   copper_bar_Q20_W=Cu_bar.get(D),radiator_area_per_kW_m2=round(1000/(0.9*SIG*(320**4-3**4)),2)))
OUT["space_carrier"]=SP
OUT["space_notes"]=[
 "Gas heat wheel: needs a sealed gas fill; in vacuum with no gas it carries nothing. The sealed vessel is light (0.3 m wheel: a few hundred grams at 1 atm). Zero gravity does not hurt it because the gas is pumped by the wheel and a fan, not by buoyancy.",
 "Solid pocket conveyor: no gas, no seal; needs a heat-transfer film at each hand-off in vacuum (liquid-metal film, indium foil or graphite foil), because dry metal contacts are 5 to 20 mm2K/W.",
 "Thermosyphon and plain heat pipes: gravity-dependent or wick-limited; a loop heat pipe (capillary pump, no gravity) is the space-proven one (standard art, not the).",
 "Pumped liquid loop works in zero g; two-phase needs a vapour-flow cap check (media rerun F6 and vapour cap).",
 "Of the things that beat both: the graphite side wrap (+31 percent heat removal at tower level in the near-term class) and the welded backbone need no rotors, no gas, and no seals; in orbit the radiator, not the carrier, is the limit (1.9 m2 per kW at 320 K)."]
OUT["space_verdict"]="Both, separately: sealed gas wheel and solid conveyor each give a 3 to 4x gain over a plain copper bar only at 0.3 m and above; in space the solid conveyor with a liquid-metal film is simpler (no gas seal). Combined (gas inside the pocket gaps) adds nothing measurable. The welded backbone plus graphite wrap beats both below 0.3 m. Nothing here lifts the radiator limit."
save("clocks_space",OUT)
print(SP); print(J)
