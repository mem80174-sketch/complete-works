# Supplementary density: equipment cross-section per metre of a 2.35 m wide container with a 0.9 m aisle.
import json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W,aisle=2.35,0.9
avail=W-aisle
D=avail; rc=0.1
cyl=(math.pi*((D/2)**2-rc**2))/D   # cylinders touching along the length
sq_side=avail
sq=(sq_side**2-math.pi*rc**2)/sq_side
R={'standard_rack_row_1.0m_deep':1.0,'deeper_rack_row_filling_available_width':avail,'round_wrapped_units':cyl,'square_center_bus_units':sq,
   'round_vs_standard_rack':cyl/1.0,'round_vs_deeper_rack':cyl/avail}
json.dump(R,open('density.json','w'),indent=1); print(R)
