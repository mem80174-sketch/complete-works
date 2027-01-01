import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# DIMM outline 133.35 x 31.25 mm; HBM stack about 11 x 11 mm
R={}
for cap in (24,36,48):
    for n in (4,8):
        R[f'{n}x{cap}GB']=dict(capacity_GB=n*cap,vs_128GB=n*cap/128,vs_256GB=n*cap/256)
# idle power: refresh and standby scale with capacity. HBM idle share unknown; report break-even.
R['note']='Stacked DRAM on a DIMM adds capacity only if more die area is stacked than a 3DS RDIMM already carries.'
json.dump(R,open('results.json','w'),indent=1); print(R)
