import json, math
o={}
# availability of at least one stop path
for n in (1,2,3,5):
    print(n,'paths at 95% each, independent',round(1-0.05**n,5))
print('with 1% common-cause',round((1-0.01)*(1-0.05**3),4))
print(json.dumps(o,default=float))
