import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from model import *
P=I('rack_kW')*1e3
b=bus(P,I('bus_V'),I('bus_mm2'),2,[0])
out=dict(
 low_cost_conductor={f:bus(P,I('bus_V'),I('bus_mm2'),2,[0],rho=CU*f) for f in (0.5,0.8,1.0)},
 superconductor_max_saving_W=b,
 diamond_film_KW=20e-6/(10*8e-4),
 coated_channel_W_cm2=5.67e-8*((358)**4-(308)**4)/1e4,
 graphite_wrap_spread_W=1500*50e-6*0.011*20/0.005,
 waveguide_loss_sweep={w:E(duty=0.42,latch=5,extra=w*10) for w in (0.01,0.034,0.3)},
 sealed_control='Sealed Syldrun layers: gating overhead of one check per 64-bit window is about 1/64 of link energy',
 sealed_overhead_pJ=0.67/64)
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'private_results.json'),'w'),indent=1)
