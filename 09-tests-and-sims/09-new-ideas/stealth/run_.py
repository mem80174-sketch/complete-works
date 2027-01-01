#  sims runner: runs the 9 new library sims + re-runs the whole library test suite (standing rule : run before finishing)
import sys,json,subprocess
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
F=['transparent_airframe_74','adaptive_skin_74','prism_route_74','flameless_ir_74','waste_heat_74','electric_range_74','drone_endurance_74','redundancy_74','ir_decoy_74']
out={f:getattr(S,f)() for f in F}
json.dump(out,open('/workspace/legal/09-new-ideas/stealth-/sims/SIMS--RESULTS.json','w'),indent=1,default=str)
r=subprocess.run([sys.executable,'-m','unittest','test_simlib','-q'],cwd='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY',capture_output=True,text=True)
print(r.stderr.strip().split('\n')[-3:])
