import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','common'))
from model import *
P=I('rack','power_kW')*1e3; V=I('rack','bus_V'); A=I('power','bus_mm2'); L=I('power','bus_len_m')
out={}
cu=bus_loss(P,V,A,L)
out['low_cost_conductor']={f:bus_loss(P,V,A,L,rho=I('power','cu_rho')*f) for f in (0.5,0.8,1.0,1.6)}
out['new_superconductor']=dict(max_saving_W=cu,cryo_budget_W=cu)
# diamond replacement film: thermal interface
out['interface_film']={k:20e-6/(k*8e-4) for k in (5,10,20,50)}
# coated channel radiation share
out['coated_channel_radiation_W_cm2']=5.67e-8*((273+85)**4-(273+35)**4)/1e4
lm=dict(k=16.5,rho=6440,cp=296,nu=3.7e-7)
Pe=0.5*0.005*lm['rho']*lm['cp']/lm['k']; out['media_a_h']=(5+0.025*Pe**0.8)*lm['k']/0.005
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'private_results.json'),'w'),indent=1)
