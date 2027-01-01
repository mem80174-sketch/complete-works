# Supplementary: sensitivity of the taller-fin gain to fin material and thickness.
import json, math, os, sys, importlib.util
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode=True
sp=importlib.util.spec_from_file_location('old','/workspace/legal/private-concepts/flipped-hex-airflow-sim-2026-12-12/flipped_hex_sim.py')
m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
def dT(hf,k,t,Q=0.01973,P=300.):
    v=Q/(2*math.pi*0.075*hf*0.70); h,_,_=m.base_nu(v)
    eta=1.0 if k is None else (lambda x:math.tanh(x)/x)(math.sqrt(2*h/(k*t))*hf)
    C=m.RC*Q; eps=1-math.exp(-h*eta*400*math.pi*(0.075**2-0.045**2)*hf/C)
    return P/(C*eps)+P*0.06
R={}
for nm,k,t in (('ideal',None,0),('aluminum_0.5mm',200,0.5e-3),('aluminum_1mm',200,1e-3),('copper_0.5mm',390,0.5e-3)):
    a=dT(0.05674,k,t); b=dT(0.06974,k,t); R[nm]=dict(short=a,tall=b,gain=a-b)
json.dump(R,open('fins2.json','w'),indent=1); print(R)
