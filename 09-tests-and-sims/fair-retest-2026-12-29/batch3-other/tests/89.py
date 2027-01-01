import json, math
o={}
import numpy as np
g=9.81
def lam(T): return g*T*T/(2*math.pi)
# Ursell-like thin barrier transmission approximated from the filed exact points
pts=np.array([[0.0,0.0],[0.1,0.418],[0.159,0.896],[0.2,0.973],[0.5,1.0]])
def R1(d,L): return np.interp(d/L,pts[:,0],pts[:,1])
def spec(Tp):
    f=np.linspace(0.04,0.5,400); fp=1/Tp
    S=f**-5*np.exp(-1.25*(fp/f)**4); return f,S/S.sum()
def rows(d,Tp,sp):
    f,S=spec(Tp); tot=0
    for fi,si in zip(f,S):
        L=lam(1/fi); r=R1(d,L); t=1-r
        # transfer matrix for energy with phase
        k=2*math.pi/L; rr=math.sqrt(r); tt=math.sqrt(t)
        A=np.eye(2,dtype=complex)
        for j,s in enumerate([0]+list(sp)):
            P=np.diag([np.exp(1j*k*s),np.exp(-1j*k*s)])
            Mx=np.array([[1,-1j*rr],[1j*rr,1]])/max(tt,1e-6)
            A=Mx@P@A
        tot+=si/abs(A[0,0])**2
    return 1-tot
for Tp in (6,8,10,12):
    L=lam(Tp)
    bs=max((rows(10,Tp,[x*L]),x) for x in np.linspace(0.1,1.0,19))[1]
    o[f'T{Tp}']=dict(one=round(rows(10,Tp,[]),3),two=round(rows(10,Tp,[bs*L]),3),
      three_even=round(rows(10,Tp,[bs*L]*2),3),three_golden=round(rows(10,Tp,[bs*L,bs*L/1.618]),3),
      one_deeper=round(rows(10*1.5,Tp,[]),3))
# compare golden ratio against other unequal ratios
for Tp in (8,10,12):
    L=lam(Tp); bs=max((rows(10,Tp,[x*L]),x) for x in np.linspace(0.1,1.0,19))[1]
    vals={r:round(rows(10,Tp,[bs*L,bs*L/r]),3) for r in (1.0,1.2,1.4,1.618,1.8,2.0,2.5)}
    o[f'ratio_scan_T{Tp}']=vals
# bow splitter drag on a moving ship
o['bow_splitter_drag_kN_10ms_10m2']=0.5*1025*100*10*1.0/1000
o['wave_power_kW_per_m_Hs2_T8']=0.49*4*8
# counter-wave path length
o['half_wavelength_10s']=lam(10)/2
print(json.dumps(o,default=float))
