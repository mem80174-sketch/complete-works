from model import *
v={}
h,dp,Re=channel(WATER,0.01,1e-3,10)
v['laminar_Nu']=h*1e-3/WATER['k']; assert 3.6<v['laminar_Nu']<3.8
v['bus_end_W']=bus(132e3,[(0,1)]); It=132e3/50
v['bus_analytic']=2*CU*2/1.4e-3*It**2/3; assert abs(v['bus_end_W']/v['bus_analytic']-1)<0.05
v['gpu_full_W']=float(gpu_power(1.0,60)); assert abs(v['gpu_full_W']-I('gpu_W'))<1
v['teg_55_20']=teg(328,293); assert v['teg_55_20']<1-293/328
ph,m,d,u=workload(); v['phase_share']=[float((ph==i).mean()) for i in range(4)]
save('validation',v); print(v)
