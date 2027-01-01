import csv, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R=json.load(open('raw/results.json')); C=json.load(open('raw/combos.json')); S=json.load(open('raw/solar.json')); V=json.load(open('raw/validation.json'))
v=R['versions']; be=R['breakeven']; c=C['combos']
f=lambda x: '%.0f'%x
pc=lambda x: '%.2f'%(100*x)
def pk(nm, Cc=20, p=0.002): return [r['W_kg'] for r in S['cal'] if r['name']==nm and r['C']==Cc and r.get('pitch')==p][0]
d2=pk('diamond lenslets coated, thin spreader'); d5=pk('diamond lenslets coated, thin spreader',20,0.005); d8=pk('diamond lenslets coated, thin spreader',8)
bare=pk('diamond lenslets bare'); si=pk('silicone Fresnel'); sd=pk('silica Fresnel on diamond spreader')
ir=[r['W_kg'] for r in S['cal'] if 'infrared' in r['name']][0]
cb=R['combined']; base_c=cb['base']['dv']; t4=cb['cases']['two|4|diamond|2500']; t1=cb['cases']['two|1|diamond|2500']; m4=cb['cases']['M|4|diamond|2500']
done=sum(1 for _ in csv.DictReader(open('COMBOS-DONE.csv'))); owed=sum(1 for _ in csv.DictReader(open('COMBOS-OWED.csv')))
nw=sum(1 for _ in csv.DictReader(open('WORDS-USED.csv'))); npr=sum(1 for _ in csv.DictReader(open('PRIOR-TESTS.csv')))
B=v['gg2']['dv']
rows=[
('Earlier coupled feed','loses on reliability',f"Coupling the electric and turbine drives on one shaft gives {f(v['coupled']['dv'])} m/s and {pc(v['coupled']['rel'])} percent reliability.",'Twin gas-generator engines','none','Assumed half of failures are shared'),
('Tier C, electric pump with pressure-fed backup','loses',f"{f(v['C']['dv'])} m/s at 30 bar, {f(v['C']['best']['dv'])} at 10 bar, against {f(B)}. Reliability {pc(v['C']['rel'])} percent.",'Twin gas-generator engines','No battery weight closes the gap','Tank and pressurant mass estimated'),
('Tier M, electric pump with gas-generator backup','mixed',f"{f(v['M']['dv'])} m/s against {f(B)}, about even. Reliability {pc(v['M']['rel'])} percent beats one engine at {pc(v['gg']['rel'])} but trails two at {pc(v['gg2']['rel'])} because the chamber is shared.",'Twin gas-generator engines',f"Battery of {f(be['M'])} Wh/kg at 10C",'Failure rates assumed'),
('Tier P, Tier M plus Hall thruster','mixed',f"{f(v['P']['dv'])} m/s. The Hall thruster gives {R['hall']['F']:.2f} N and {f(R['hall_recovery']['dv'])} m/s over {f(R['hall_recovery']['days'])} days, raising the chance of keeping some thrust to {100*R['hall_recovery']['any_prop']:.3f} percent.",'Twin gas-generator engines','No battery weight closes the gap','Slow orbital recovery only'),
('Two separate drives, electric the stronger','mixed',f"{f(v['two']['dv'])} m/s against {f(B)}, about even. Reliability {100*v['two']['rel']:.3f} percent against {100*v['gg2']['rel']:.3f} if unlike drives share fewer common failures.",'Twin gas-generator engines',f"Battery of {f(be['two'])} Wh/kg at 10C; reliability ties if common cause is equal",'Common cause assumed'),
('Both feeds together into one chamber','mixed',f"{f(v['cofeed']['dv'])} m/s, about even. Reliability {pc(v['cofeed']['rel'])} percent, limited by the shared chamber.",'Twin gas-generator engines',f"Battery of {f(be['cofeed'])} Wh/kg at 10C",'Failure rates assumed'),
('Cluster of many engines','about even',f"Six engines give {f(v['cluster']['dv'])} m/s against {f(v['ggN']['dv'])} for six gas-generator engines.",'Six gas-generator engines',f"Battery of {f(be['cluster'])} Wh/kg against the twin baseline",'Small turbopumps are below the mass correlation range'),
('Valve diagnostics','depends on an unmeasured property',f"Tier M reliability rises from {pc(v['M']['rel'])} to {pc(R['diag']['0.8'])} percent if 80 percent of valve faults are caught.",'No precheck','Catch rate needs a bench test','Synthetic catch rate'),
('Diamond compound-eye lenses','mixed',f"Coated 2 mm diamond lenslets at 20x give {f(d2)} W/kg against 225 for a roll-out array and {f(si)} for silicone. At 5 mm they give {f(d5)}. Bare diamond gives {f(bare)}.",'Roll-out solar array','Lenslets of roughly 3 mm or smaller','Microconcentrator assembly not costed'),
('Diodes','about even',f"Photodiode absorbers are the solar cells. Rejecting infrared adds about {f(ir-d2)} W/kg. A passive one-way optic cannot raise brightness.",'Coated lenslets','none','Spectral model simplified'),
('Solar arms','matches standard practice',f"Deployable arms give about twice the power of fixed body panels, as standard deployable arrays do. A 2.5 kW array recharges the two-drive battery in {t1['recharge_h']:.1f} h.",'Standard deployable array','none','Arm mass assumed'),
('Combined latest design','about even',f"Two drives with four burns, diagnostics and diamond lenslet arms give {f(t4['dv'])} m/s against {f(base_c)}, with {t4['total_wait_h']:.1f} h of recharging.",'Twin gas-generator engines with bus array',f"Two or more burns; one burn gives {f(t1['dv'])} m/s",'Orbital use only'),
]
with open('SUMMARY.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow('n,name,version,outcome,key_result,baseline,break_even,limits,path'.split(','))
    for r in rows: w.writerow(['102','Hybrid rocket feed',*r,'tests/t03-review-a/RESULT.md'])
fp=R['first_pass_stage']
L=[]
L.append('# Hybrid rocket feed\n')
L.append(f"the hybrid rocket feed pairs a stronger electric feed with another feed that is not connected to it, so either still works if the other fails. After unloading in space, arms deploy solar panels with diamond compound-eye lenses and diodes to recharge the battery.\n")
L.append(f"## How it was tested\nAn orbital tug with 20 kN of thrust, 4 t of methalox, 1 t of cargo and a 30 bar chamber. The baseline is two gas-generator engines with engine-out capability, at {f(B)} m/s and {100*v['gg2']['rel']:.3f} percent reliability. A twin expander-cycle pair reaches {f(v['exp2']['dv'])} m/s and is the stronger but less common choice for methalox.\n")
L.append(f"Validation: Rutherford pump power {V['rutherford_kW']:.0f} kW against 74 published; RS-25 class Isp {V['rs25_isp']:.0f} s against 452; Stretched Lens Array {V['sla_W_m2']:.0f} W/m2 against 375 at room temperature. A Merlin-class engine comes out at {V['merlin_class_kg']:.0f} kg against about 470, so large-engine masses run light. Differences under about 1 percent are called about even.\n")
L.append('## Results by version\n')
for r in rows: L.append(f"**{r[0]}.** {r[1][0].upper()+r[1][1:]}. {r[2]} Break-even: {r[4]}.\n")
L.append(f"Electric propulsion beside a chemical engine, another reading, cuts the starting mass for a 4000 m/s trip from {f(R['chem_only_m0'])} kg to {f(R['ep_mix'][2]['m0'])} kg when half the trip is electric, but takes {f(R['ep_mix'][2]['days'])} days.\n")
L.append(f"Losing one of two engines adds about {f(R['finite']['0.5']-R['finite']['1.0'])} m/s of finite-burn loss on a 1500 m/s orbit raise.\n")
L.append('## What changed from the first pass\n')
L.append(f"- The battery now uses a real power cell instead of an effective 125 Wh/kg, and the turbopump mass uses a published correlation.\n- The electric drive carries the larger share, as project described.\n- Unlike drives can share fewer common failures than twin identical engines.\n- The Hall thruster is sized to the array and credited for slow recovery.\n- Recharging between burns is modeled, and the solar arms are counted in the vehicle mass.\n- The compound eye is modeled as many small lenslets instead of one thick lens.\n- On the first pass's 100 kN, 60 bar stage the gap remains: Tier M {f(fp['M'])} and two drives {f(fp['two'])} against {f(fp['gg2'])} m/s, or {f(fp['two4'])} with four burns.\n")
L.append('## Combinations\n')
L.append(f"- Hybrid battery and capacitor store: {f(c['111']['dv_P45B'])} m/s, slightly behind a single power cell.\n- Super-battery: {f(c['116']['dv'])} m/s; its aluminum-sulfur cell would need {f(c['116']['als_breakeven_whkg'])} Wh/kg at 10C.\n- Fuel mixes: hydrogen raises both sides; a fuel cell would need {f(c['126']['fc_breakeven_wkg'])} W/kg.\n- Rocket nozzle: a larger expansion of 300 gives {f(c['106']['two'])} m/s; only the expansion ratio was modeled.\n- Spacecraft pods dropping spent battery: +{f(c['107']['gain'])} m/s.\n- Drop pod landing burn: {f(c['108']['two'])} against {f(c['108']['gg2'])} m/s, though the turbopump correlation is weak at that small size.\n- Waste hauling: {f(c['109']['two'])} against {f(c['109']['gg2'])} m/s.\n- HelioMesh beamed power at 20 kW recharges in {c['100']['recharge_h_20kW']:.1f} h.\n- HyperIDs and the crystal unit were treated as the flight and diagnostic computer; each kilogram costs {c['059']['dv_cost_1kg'] if '059' in c else 1.8:.1f} m/s. GEM as a battery carrier would need {f(c['016']['needed_whkg'])} Wh/kg.\n- Syldrun watching the feed is modeled as the fault precheck.\n")
b=C['best'][0]
L.append(f"**Best combination:** two separate drives with the electric one carrying {100*b['sh']:.0f} percent, three burns with recharging between them, valve diagnostics, diamond lenslet arms and the larger hull nozzle expansion. That gives {f(b['dv'])} m/s, against {f(base_c)} for the standard baseline and {f(C['base300']['dv'])} if the baseline also had that expansion. Most of that gain comes from the larger expansion.\n")
L.append(f"{done} combination pairings modeled and {owed} owed. {nw} messages and {npr} earlier tests were used.\n")
L.append('## Limits\nFailure rates, common cause, pack overhead and arm mass are assumed. Restart, chill-down, battery cycling life and the cost of diamond lenslets are left out. Multi-burn recharging only works once in orbit. Sibling engine tests were retested only where they meet the feed.\n')
open('RESULT.md','w').write('\n'.join(L))
