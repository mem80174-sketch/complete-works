import json, math
o={}
# shuttle: 1 TB media, 60 s cycle, 500 MB/s copy each side
for gb,cyc in ((100,30),(1000,60)):
    t=cyc+2*gb/0.5
    print(gb,'GB per cycle, effective Gbps',round(gb*8/t,2))
print('data diode 1-10 Gbps continuous')
print(json.dumps(o,default=float))
