import json, math
o={}
# fixed volumetric flow Q: dp ~ Q/w^3, h ~ 1/w
# Load profile: 80% of time at 30% load, 20% at 100%
def pump(w,Q): return Q*Q/w**3
# Fixed thin channel sized for peak; at low load reduce flow to 0.3
fixed=0.8*pump(1,0.3)+0.2*pump(1,1)
for w in (1.5,2,3):
    sw=0.8*pump(w,0.3)+0.2*pump(1,1)
    print(w,'saving vs variable pump',round(1-sw/fixed,3))
const=pump(1,1)
print('variable pump vs constant',round(1-fixed/const,3))
# if low-load flow cannot drop below 0.7 (minimum flow)
f2=0.8*pump(1,0.7)+0.2*pump(1,1); s2=0.8*pump(2,0.7)+0.2*pump(1,1)
print('min flow 0.7 saving',round(1-s2/f2,3))
print(json.dumps(o,default=float))
