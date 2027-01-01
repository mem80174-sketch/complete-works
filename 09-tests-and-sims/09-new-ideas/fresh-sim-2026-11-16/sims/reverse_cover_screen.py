#!/usr/bin/env python3
"""project 12:51 AM: (1) 'reverse' mode: run hot on purpose and feed heat into storage / recovery; (2) covers & blankets from plentiful materials.
Closed-form screen on top of the fixed-seed hot_combo_screen.json (work-merged ceiling-v4 model). Material properties are typical handbook /
textbook values (A, rounded, not from one source); recovery efficiencies are stated fractions of Carnot (A). No prices invented."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..","results")
hc=json.load(open(os.path.join(R,"hot_combo_screen.json")))
best="best (all: ribbed the shapes + predictive + tray)"; out={"reverse":{},"storage":{},"covers":[]}
T0=25.0  # ambient for recovery (A)
for key in ("Gen-1|today","Gen-2|ceiling"):
    rows={}; base=hc["sim"][key][best]["30"]
    for t,v in hc["sim"][key][best].items:
        if not v: rows[t]=dict(feasible=False); continue
        Th=float(t)+10+273.15; Tc=T0+273.15; carnot=1-Tc/Th
        r=dict(TBs=v["TBs"],wall_kW=v["wall_kW"],TBs_per_kW=v["TBs_per_kW"],speed_vs_30C_pct=round(100*(v["TBs"]/base["TBs"]-1),1),carnot_pct=round(100*carnot,1))
        for nm,f in (("heat engine / ORC (40-50 % of Carnot, A)",(0.40,0.50)),("thermoelectric (10-20 % of Carnot, A)",(0.10,0.20))):
            eta=[carnot*x for x in f]; rec=[v["wall_kW"]*e for e in eta]
            r[nm]=dict(eta_pct=[round(100*e,1) for e in eta],net_TBs_per_kW=[round(v["TBs"]/(v["wall_kW"]-x),2) for x in rec])
        r["net_vs_30C_no_recovery_pct (best ORC)"]=round(100*(r["heat engine / ORC (40-50 % of Carnot, A)"]["net_TBs_per_kW"][1]/base["TBs_per_kW"]-1),1)
        rows[t]=r
    out["reverse"][key]=rows
# storage: mass and volume to hold 1 MWh of chip heat (A: textbook cp / latent / density)
MED={"water (ΔT 30 K)":dict(e=4.18*30,rho=1000,T="<100 °C",us="all"),
     "paraffin wax PCM (latent ~200 kJ/kg, melts 40–70 °C)":dict(e=200,rho=800,T="40–70 °C",us="US / allies / global"),
     "salt hydrate PCM (~150–250 kJ/kg, 30–90 °C)":dict(e=200,rho=1500,T="30–90 °C",us="US / allies / global"),
     "sand (cp ~0.8, ΔT 30 K)":dict(e=0.8*30,rho=1600,T="any",us="everywhere"),
     "basalt / volcanic rock (cp ~0.84, ΔT 30 K)":dict(e=0.84*30,rho=2900,T="any",us="US (Pacific NW, HI) / allies / global"),
     "molten nitrate salt":dict(e=None,rho=None,T="freezes ~220 °C: does NOT work with ≤105 °C chip loops",us="—")}
for nm,m in MED.items:
    if m["e"]: kg=3.6e6/m["e"]; out["storage"][nm]=dict(t_per_MWh=round(kg/1000,1),m3_per_MWh=round(kg/m["rho"],1),range=m["T"],supply=m["us"])
    else: out["storage"][nm]=dict(note=m["T"])
# covers: conductivity k (W/mK) and emissivity eps (A, typical)
C=[("MLI space blanket (vacuum)","~0.0001 effective","0.03 outer","space: sunshield for radiator backs, battery / storage blankets","hurts if wrapped on chips or radiator faces"),
   ("aluminium foil (low-ε)","—","0.03–0.05","Earth: wrap hot storage tanks (cuts radiant loss); space: back of panels","hurts on any surface meant to shed heat"),
   ("black coating / paint","—","0.90–0.95","radiator faces (raise ε); solar absorber for heating mode in arctic start-up","hurts in sun-facing spots in the desert (absorbs sun)"),
   ("white ceramic coat (Z-93 / AZ-93 type)","—","0.90–0.92 IR, low solar α","space radiator (the ceramic coat); desert roof / enclosure skin","none found"),
   ("mineral wool / fibreglass","0.035–0.045","—","storage tank insulation (Earth)","on chips: traps heat"),
   ("perlite / volcanic ash / pumice powder","0.04–0.06","—","cheap loose-fill insulation for sand / rock / water stores; plentiful (US: NM, OR)","on chips: traps heat"),
   ("basalt fibre / basalt powder","0.03–0.04 (fibre)","—","high-temperature store insulation; fire-safe","on chips: traps heat"),
   ("silica aerogel blanket","0.013–0.02","—","thin insulation where space is short (pods, space)","cost; on chips: traps heat"),
   ("organic: cork / wool / cellulose / straw","0.04–0.05","—","low-cost store insulation (Earth, dry)","fire / moisture risk near electronics"),
   ("still air / dry N₂ / argon gap","0.026 / 0.026 / 0.018","—","the dry-N₂ case; double-wall store","none (already used)"),
   ("vacuum gap (Dewar)","~0","—","space; best Earth store insulation (vacuum panels)","walls must carry 101 kN/m² on Earth"),
   ("water jacket","0.6 (but it carries heat away)","—","heat CAPTURE around the case (reverse mode feed)","raises nothing; it is a coolant, not a cover"),
   ("solar-assisted (collector + store)","—","—","arctic / space: add heat to stores; desert: no","adds heat you then must reject in hot sites"),
   ("combos (MLI + Al foil + perlite, etc.)","layered","—","storage tanks and space hardware","same rule: never on surfaces that must shed chip heat")]
for c in C: out["covers"].append(dict(zip(("material","k_W_per_mK","emissivity","helps","hurts"),c)))
# cover on a chip: speed loss per K from the merged model (Gen-2 ceiling best combo, 30 -> 45 C)
s=hc["sim"]["Gen-2|ceiling"][best]; d=100*(s["45"]["TBs"]/s["30"]["TBs"]-1)/15
out["cover_on_chip_speed_pct_per_K"]=round(d,2)
# storage tank loss: 1 MWh water tank (28.7 m3 cube), 60 C inside, 20 C outside, 24 h
A=6*(28.7**(2/3)); lo={}
for nm,k,t in (("bare (h~10 W/m2K)",None,0),("10 cm mineral wool",0.04,0.10),("10 cm perlite",0.05,0.10),("2 cm aerogel",0.015,0.02)):
    U=10.0 if k is None else 1/(1/10+t/k); lo[nm]=dict(W=round(U*A*40),pct_per_day=round(100*U*A*40*86400/3.6e9,1))
out["store_loss_1MWh_water_60C"]=lo
json.dump(out,open(os.path.join(R,"reverse_cover_screen.json"),"w"),indent=1,ensure_ascii=False)
print(json.dumps(out["reverse"],indent=0,ensure_ascii=False)[:2500]); print(out["storage"]); print(out["cover_on_chip_speed_pct_per_K"], lo)
