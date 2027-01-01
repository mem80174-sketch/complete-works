import json, math
o={}
import math
def frac(NA): return (1-math.sqrt(1-NA**2))/2
print('NA 0.6',round(frac(0.6),3),'NA 0.8',round(frac(0.8),3))
# cycle: gates ~100-200 us, readout
for gate in (100,500):
    base=gate+50; new=gate+5
    print(gate,'cycle speedup',round(base/new,3))
print('collection gain vs 54.8% if 86.8%',round(0.868/0.548,2))
print(json.dumps(o,default=float))
