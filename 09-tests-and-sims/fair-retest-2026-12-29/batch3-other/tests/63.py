import json, math
o={}
# uptime = MTBF/(MTBF+MTTR)
def up(mtbf,mttr): return mtbf/(mtbf+mttr)
print('repair 24h',round(up(500,24),3),'swap 1h',round(up(500,1),3))
# tool storage: carrying 20% less mass
print('energy saved by 20% lighter unit',0.2)
print(json.dumps(o,default=float))
