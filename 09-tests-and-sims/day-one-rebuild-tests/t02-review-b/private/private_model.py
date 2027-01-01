import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from model import *
P=I('rack_kW')*1e3
b=bus(P,TOPBOT)
out=dict(
 conductor_sweep={f:bus(P,TOPBOT,rho=CU*f) for f in (0.5,0.8,1.0)},
 room_temp_superconductor_saving_W=b,
 semiconductor_needed={g:P*(1/I('dcdc_gan')-1/g) for g in (0.98,0.985,0.99)},
 media_store_needed_TB_L=I('drive_TB')/0.105,
 sealed_control_overhead_W=18*400e9*I('cpo_pJb')*1e-12/64)
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'private_results.json'),'w'),indent=1)
