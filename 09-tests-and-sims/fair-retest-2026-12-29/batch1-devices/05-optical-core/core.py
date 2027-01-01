import numpy as np, json, math, os, itertools
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R={'validation_C16_2':math.comb(16,2)}
def binom_pmf(n,p,k): return math.comb(n,k)*p**k*(1-p)**(n-k)
cod={}
for M in (16,43):
  for p in (1e-3,1e-6,1e-9):
    for k in (2,3,4,M//2):
      bits=math.log2(math.comb(M,k))
      # undetected: equal number of 1->0 and 0->1 flips
      und=sum(binom_pmf(k,p,j)*binom_pmf(M-k,p,j) for j in range(1,min(k,M-k)+1))
      ok=(1-p)**M
      cod[f'M{M}_k{k}_p{p}']=dict(bits=bits,lit_fraction=k/M,undetected=und,detected=1-ok-und,lit_per_bit=k/bits)
    # binary with parity on M channels
    und=sum(binom_pmf(M,p,j) for j in range(2,M+1,2))
    cod[f'M{M}_binary_parity_p{p}']=dict(bits=M-1,lit_fraction=0.5,undetected=und,lit_per_bit=M/2/(M-1))
    # SECDED: r parity + 1
    r=math.ceil(math.log2(M)); d=M-r-1
    und=sum(binom_pmf(M,p,j) for j in range(3,M+1))
    cod[f'M{M}_secded_p{p}']=dict(bits=d,lit_fraction=0.5,undetected_upper=und,lit_per_bit=M/2/d)
R['coding']=cod
# validation Hamming(7,4) single error correction
G=np.array([[1,0,0,0,1,1,0],[0,1,0,0,1,0,1],[0,0,1,0,0,1,1],[0,0,0,1,1,1,1]])
H=np.hstack([G[:,4:].T,np.eye(3,dtype=int)])
fixed=0
for m in itertools.product([0,1],repeat=4):
    c=(np.array(m)@G)%2
    for i in range(7):
        e=c.copy(); e[i]^=1; s=(H@e)%2
        j=[q for q in range(7) if (H[:,q]==s).all()][0]; e[j]^=1; fixed+=int((e==c).all())
R['validation_hamming']=f'{fixed}/112'

# 5b broadcast energy
# Electrical: on-chip wire. Use published-class 0.1 to 0.2 pJ/bit/mm? We'll sweep wire length and report break-even.
# Horowitz 2014: 8KB SRAM read 10 pJ per 64 bits ~0.16 pJ/bit. Use 0.2 pJ/bit/mm as a stated sweep point.
bc={}
for N in (1,4,16,64,256,1024):
  for Lmm in (0.1,1,10):
    # electrical tree: each receiver reached by a branch of length Lmm/sqrt(N) plus trunk
    e_el=0.2*(Lmm + N*Lmm/math.sqrt(N))
    for opt in (3.07,0.1):
      # optical: one transmitter, N receivers; laser power must scale with N
      e_op=opt*N
      bc[f'N{N}_L{Lmm}mm_opt{opt}']=dict(electrical_pJ=e_el,optical_pJ=e_op,ratio=e_op/e_el)
R['broadcast']=bc
# break-even optical energy per bit per receiver
R['broadcast_breakeven_pJ']={f'N{N}_L{Lmm}':0.2*(Lmm+N*Lmm/math.sqrt(N))/N for N in (1,16,256) for Lmm in (0.1,1,10)}
json.dump(R,open('results.json','w'),indent=1)
for k,v in cod.items():
  if 'p0.001' in k: print(k,v)
for k,v in bc.items(): print(k,round(v['ratio'],2))
print(R['validation_hamming'],R['broadcast_breakeven_pJ'])
