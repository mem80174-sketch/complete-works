import numpy as np, json, os, math
os.chdir(os.path.dirname(os.path.abspath(__file__)))
rng=np.random.default_rng(1)
r=np.sqrt(rng.random(10**6))
R={'validation_disk_mean':float(r.mean()),'analytic':2/3}
# Same equipment cross-section area A = 0.6 x 1.0 m rack footprint
A=0.6*1.0
# rack with rear busbar along the back edge: distance to the back edge
rack=0.5*1.0
# rack with busbar at center of back edge: distance to a point
x=rng.uniform(-0.3,0.3,10**6); y=rng.uniform(0,1.0,10**6)
rack_pt=float(np.hypot(x,y).mean())
# wrapped around central cable of radius rc
out={}
for rc in (0.05,0.1,0.15):
    Ro=math.sqrt(A/math.pi+rc**2)
    rr=np.sqrt(rng.uniform(rc**2,Ro**2,10**6))
    out[str(rc)]=dict(outer_radius=Ro,mean_dist_to_cable=float((rr-rc).mean()),mean_dist_to_axis=float(rr.mean()))
R['rack_mean_to_back_edge']=rack; R['rack_mean_to_back_center']=rack_pt; R['wrapped']=out
# density in a 2.35 m wide container with 0.9 m aisle
W=2.35; aisle=0.9
R['container_width_use']=dict(rack_row=(1.0)/W, wrapped_max_diameter=W-aisle)
json.dump(R,open('results.json','w'),indent=1); print(json.dumps(R,indent=1))
