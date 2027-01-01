import numpy as np, json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
eps=12.9*8.8541878128e-12; C=eps*math.pi*(2.5e-6)**2/0.5e-6; A=math.pi*2.5e-4**2
R={}
for N in (1,4,16):
  for Cp in (0.1e-15,1e-15):
    Rc=2e-6/A
    # ladder of series R-C stages with shunt parasitic Cp
    f=np.logspace(8,13,400); g=[]
    for fr in f:
        w=2*math.pi*fr; Zs=Rc+1/(1j*w*C); Yp=1j*w*Cp
        # ABCD
        M=np.eye(2,dtype=complex)
        S=np.array([[1,Zs],[0,1]])@np.array([[1,0],[Yp,1]])
        for _ in range(N): M=M@S
        g.append(abs(1/M[0,0]))
    g=np.array(g); rel=g/g[0]
    idx=np.where(rel<1/math.sqrt(2))[0]
    R[f'N{N}_Cp{Cp*1e15}fF']=dict(dc_gain=float(g[0]),cutoff_Hz=float(f[idx[0]]) if len(idx) else None)
json.dump(R,open('d2_series.json','w'),indent=1); print(R)
