import json, math
o={}
# 1000 actions/day, 5% irreversible, 1% of actions wrong
for miss in (0.0,0.1,0.3):
    # irreversible actions misclassified as reversible
    print('misclassified',miss,'harmful irreversible per day',round(1000*0.05*0.01*miss,3))
print('approvals per day',50)
print(json.dumps(o,default=float))
