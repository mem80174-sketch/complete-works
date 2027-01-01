import json, math
o={}
# color code d=7: number of checks roughly (3d^2+1)/4 - 1
for d in (5,7,9):
    n=(3*d*d+1)//4; c=(n-1)
    print(d,'data qubits',n,'syndrome bits',c,'patterns',f'{2**c:.1e}')
print('4K vs 1.7K demonstrated SnV')
print(json.dumps(o,default=float))
