import json, math, os, sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(H))
from core import *
from console_model import run
V=json.load(open(os.path.dirname(H)+'/raw/versions.json')); b=V['optimized']['flagship_hp']
skin=V['shells']['diamond_flagship']['skin']
def shed(k):
    m=math.sqrt(8/(k*0.002)); x=m*0.15; return skin*8*20*math.tanh(x)/x
O={'mats_shell_W':{str(k):shed(k) for k in (1,5,20,50,100,200,400)}}
O['mats_breakeven_k_for_90pct_of_Al']=bisect(lambda k:shed(k)-0.9*shed(200),1,200)
O['spreader_film']={str(x):run('G',gap=b['gap'],t=b['t'],heatpipe=True,Rdie=0.06-x)['W'] for x in (0.002,0.005)}
R=2*2.0*1.72e-8/1.31e-6; I2=(b['W']/48)**2
O['conductor']={str(f):I2*R*f for f in (0.5,0.8,1.0,1.5)}
# superconducting levitation: cooler power for a 1 W cryostat load
O['sc_levitation_cooler_W']={str(T):(298-T)/T/0.1 for T in (20,77,151)}
O['craft_buoyancy_m3_helium']=4.0/(1.2-0.18)
json.dump(O,open(H+'/private_results.json','w'),indent=1); print(O)
