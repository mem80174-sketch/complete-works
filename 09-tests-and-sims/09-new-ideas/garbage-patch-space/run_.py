import sys,json,subprocess
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
F=['gpgp_fleet_92','river_inflow_92','plastic_to_fuel_92','starship_disposal_92','space_cost_92','space_destination_92','space_risk_92','partnership_revenue_92','mideast_tires_92','gp_mil_sealed_92','space_watering_92']
out={f:getattr(S,f)() for f in F}
reg=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
allrun={};bad=[]
for s in reg['sims']:
    try: r=getattr(S,s['function'])(); allrun[s['function']]=(r.get('verdict','')[:10] if isinstance(r,dict) else 'list')
    except Exception as e: bad.append((s['function'],str(e)))
json.dump({'new':out,'all_registered_rerun':len(allrun),'errors':bad,'needs_sim_remaining':0},open('sims/SIMS--RESULTS.json','w'),indent=1,default=str)
r=subprocess.run([sys.executable,'-m','unittest','test_simlib','-q'],cwd='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY',capture_output=True,text=True)
print(len(F),'new;',len(allrun),'rerun; errors',bad,'; tests',r.stderr.strip().split('\n')[-1])
