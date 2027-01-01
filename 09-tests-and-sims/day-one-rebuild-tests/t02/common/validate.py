import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from model import *
out={}
# HBM4 bandwidth
bw=I('memory','bits_per_stack')*I('memory','pin_Gbps')/8
out['hbm4_GBps']=bw; assert abs(bw-2048)<1e-9
# busbar: uniform distributed load approaches 1/3 of end-loaded
P,V,A,L=1e5,50,1000,2.0
full=2*I('power','cu_rho')/(A*1e-6)*L*(P/V)**2
d=bus_loss(P,V,A,L,nload=2000); out['bus_ratio']=d/full; assert abs(d/full-1/3)<0.01
# taper equals uniform when equal areas
R1=taper_R(1.72e-8,1,1e-3,1e-3); out['taper_uniform']=R1; assert abs(R1-1.72e-5)<1e-9
# random bits activity 0.5
tr,o=activity(traffic(5000)['random_bits']); out['random_activity']=[tr,o]; assert abs(tr-0.5)<0.01 and abs(o-0.5)<0.01
# DBI AC reduces transitions on random data
b=traffic(3000)['random_bits']; x=dbi_ac(b); tr2,_=activity(x); out['dbi_ac_random']=tr2*x.shape[1]/b.shape[1]
assert tr2*x.shape[1]/b.shape[1]<0.5
# Carnot 45C to 20C
c=carnot(318.15,293.15); out['carnot_45_20']=c; assert abs(c-0.0786)<0.001
# laminar channel Nu near 3.66 for long pipe
h,dp,Re=channel_h(**WATER,v=0.01,D=0.005,L=100); out['Nu_long']=h*0.005/0.62; assert abs(out['Nu_long']-3.66)<0.05
# optical link in published range
l=opt_link(); out['opt_link']=l; assert 0.3<l['total']<4
# queue conservation
q=lane_sim(T=3000,load=0.5,burst=False); out['queue']=q; assert q['arrived']-q['served']<50
# stack conduction: one die
s=stack_rise(10,1e-4,1); exp=10*(40e-6/130+10e-6/1.5)/1e-4; out['stack1']=s; assert abs(s-exp)<1e-9
save('validation',out); print(json.dumps(out,indent=0))
