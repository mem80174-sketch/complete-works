import numpy as np, json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R={'validation_C16_2':math.comb(16,2)}
cod={}
for M in (16,43):
    r=math.ceil(math.log2(M))
    schemes={f'k{k}':(math.log2(math.comb(M,k)),k) for k in (1,2,3,4,M//2)}
    schemes['binary_parity']=(M-1,M/2)
    schemes['secded']=(M-r-1,M/2)
    # bus inversion on the data bits with an invert flag
    n=M-2; inv=sum(math.comb(n,i)*min(i,n-i) for i in range(n+1))/2**n+1.0
    schemes['binary_inverted_parity']=(n,inv)
    for nm,(bits,lit) in schemes.items():
        cod[f'M{M}_{nm}']=dict(bits=bits,lit_per_bit=lit/bits,cw_channels_per_bit=M/bits)
R['coding']=cod
# asymmetric: only 1->0 errors. k-of-M detects all; Berger code also detects all unidirectional errors.
M=16; b=math.ceil(math.log2(M)); 
R['unidirectional']=dict(kofM_2of16_bits=math.log2(120), berger_bits=M-b, berger_check_bits=b)
# broadcast
wire=0.2*0.8**2/2  # pJ/bit/mm
R['wire_pJ_bit_mm']=wire
bc={}
for N in (1,4,16,64,256):
  for Lmm in (1,10,100,1000):
    el=wire*(Lmm+N*Lmm/math.sqrt(N))
    for nm,tx,rx in (('today',0.78,1.2),('optimistic',0.1,0.05)):
        op=tx+N*rx
        bc[f'N{N}_L{Lmm}_{nm}']=op/el
R['broadcast_ratio']=bc
R['breakeven_length_mm']={f'N{N}_{nm}':(tx+N*rx)/(wire*(1+math.sqrt(N))) for N in (1,16,256) for nm,tx,rx in (('today',0.78,1.2),('optimistic',0.1,0.05))}
json.dump(R,open('results.json','w'),indent=1)
for k,v in cod.items(): print(k,{a:round(b,3) for a,b in v.items()})
print(wire,R['breakeven_length_mm'],R['unidirectional'])
