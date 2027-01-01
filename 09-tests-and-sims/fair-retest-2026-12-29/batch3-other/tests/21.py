import json, math
o={}
# Per 1 unit of electricity returned from storage
for share,rte in ((0.14,0.56),(0.19,0.56),(0.22,0.70)):
    dis=0.6
    stored=1/dis
    heat=share*stored
    elec_in=1/rte
    # baseline: ORC turns same heat into electricity, battery stores
    for orc in (0.10,0.20):
        base_in=1/0.9-orc*heat
        print(share,rte,orc,'heat',round(heat,2),'split in',round(elec_in,2),'ORC+battery in',round(base_in,2))
# share of exhaust heat above 400 C
for T in (450,600,800,1000): print(T,'share of heat above 400C',round((T-400)/(T-100),2))
print(json.dumps(o,default=float))
