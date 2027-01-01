#!/usr/bin/env python3
# B2 two-note trumpet runs, Thu Dec 10, 2026 (America/Los_Angeles). MODELED plane-wave transmission-line model; all dimensions ASSUMED typical values (not measured on an instrument).
import numpy as np, json, math
rho=1.2041; c=343.21  # PUBLIC air at 20 C
def cyl(L,a,f):
    w=2*np.pi*f; alpha=3e-5*np.sqrt(f)/a  # Benade-type visco-thermal loss approximation (PUBLIC form)
    k=w/c-1j*alpha; S=np.pi*a*a; Zc=rho*c/S
    return np.array([[np.cos(k*L),1j*Zc*np.sin(k*L)],[1j*np.sin(k*L)/Zc,np.cos(k*L)]])
def chain(segs,f):
    M=np.eye(2,dtype=complex)
    for L,a in segs: M=M@cyl(L,a,f)
    return M
def bell(a0,aB,Lb,n=30):
    m=math.log(aB/a0)/Lb; return [(Lb/n, a0*math.exp(m*(i+0.5)*Lb/n)) for i in range(n)]
def zrad(a,f):
    k=2*np.pi*f/c; Zc=rho*c/(np.pi*a*a); return Zc*(0.25*(k*a)**2+1j*0.6133*k*a)
def branch_in(segs,f):
    M=chain(segs,f); aend=segs[-1][1]; Zr=zrad(aend,f)
    return M, Zr, (M[0,0]*Zr+M[0,1])/(M[1,0]*Zr+M[1,1])
def system(lead, branches, f):
    # returns Zin and radiated power per branch for unit input volume velocity
    M0=chain(lead,f); Ys=[]; info=[]
    for b in branches:
        M,Zr,Zb=branch_in(b,f); Ys.append(1/Zb); info.append((M,Zr))
    Zj=1/sum(Ys)
    Zin=(M0[0,0]*Zj+M0[0,1])/(M0[1,0]*Zj+M0[1,1])
    Uj=1/(M0[1,0]*Zj+M0[1,1]); pj=Zj*Uj
    P=[]
    for (M,Zr),Y in zip(info,Ys):
        Ui=pj*Y; Uo=Ui/(M[1,0]*Zr+M[1,1]); P.append(float(abs(Uo)**2*Zr.real))
    return Zin,P
a=0.0058293  # 0.459 in bore radius, ASSUMED typical
def peaks(lead,branches,fmin=60,fmax=1300,df=0.5):
    fs=np.arange(fmin,fmax,df); Z=np.array([abs(system(lead,branches,f)[0]) for f in fs])
    pk=[i for i in range(1,len(fs)-1) if Z[i]>Z[i-1] and Z[i]>Z[i+1] and Z[i]>0.15*Z.max]
    return [(float(fs[i]),float(Z[i])) for i in pk]
std_lead=[(0.98,a)]; std_bell=bell(a,0.0619,0.50)
std=peaks(std_lead,[std_bell])
def dyad(lead,branches,fp):
    # flat lip source: equal volume velocity at harmonics 1..4 of the played peak (ASSUMED); which harmonic dominates each bell
    out=[]
    for bi in range(len(branches)):
        pw=[system(lead,branches,n*fp)[1][bi] for n in (1,2,3,4)]
        out.append(pw)
    return out
res={'standard_peaks_Hz':[round(p[0],1) for p in std]}
# the split: lead to the opening point, then long branch (rest of the standard) and short branch walked
rows=[]
for split_at in (0.30,0.49):
    for L2 in np.arange(0.10,0.80,0.02):
        for nar in (1.0,0.75,0.5):
            lead=[(split_at,a)]
            b1=[(0.98-split_at,a)]+std_bell
            b2=[(float(L2),a*nar)]+bell(a*nar,0.045,0.30)
            pk=peaks(lead,[b1,b2])
            if len(pk)<3: continue
            # score: played notes where bell 1 is led by harmonic 1 and bell 2 by harmonic 2 (octave, the 2:1)
            good=0; det=[]
            for fp,_ in pk[1:6]:
                d=dyad(lead,[b1,b2],fp)
                h1=int(np.argmax(d[0]))+1; h2=int(np.argmax(d[1]))+1
                lead2=d[1][1]/max(d[1][0],1e-30)
                det.append((round(fp,1),h1,h2,round(lead2,3)))
                if h1==1 and h2==2: good+=1
            rows.append(dict(split_at_m=split_at,short_branch_cyl_m=round(float(L2),2),narrowing=nar,peaks_Hz=[round(p[0],1) for p in pk[:8]],notes_checked=len(det),notes_with_octave_pair=good,detail=det))
import itertools
grid=[]
for sa in (0.30,0.49):
    for nar in (1.0,0.75,0.5):
        rr=[r for r in rows if r['split_at_m']==sa and r['narrowing']==nar]
        if rr:
            b=max(rr,key=lambda r:(r['notes_with_octave_pair'],-r['short_branch_cyl_m']))
            grid.append(dict(split_at_m=sa,narrowing=nar,best_short_branch_cyl_m=b['short_branch_cyl_m'],notes_with_octave_pair=b['notes_with_octave_pair'],rows_walked=len(rr)))
json.dump(grid,open('/workspace/legal/09-new-ideas/batch2-B2-work/RUNS-TRUMPET-GRID.json','w'),indent=1)
res['grid']=grid
best=sorted(rows,key=lambda r:(-r['notes_with_octave_pair'],r['short_branch_cyl_m']))[:8]
res['walk_rows']=len(rows); res['best']=best
# Brooks-type comparison: split right before two bells, bell tubes differ by 0.05 m
lead=[(0.98,a)]; b1=std_bell; b2=[(0.05,a)]+bell(a,0.045,0.45)
pk=peaks(lead,[b1,b2]); det=[]
for fp,_ in pk[1:6]:
    d=dyad(lead,[b1,b2],fp); det.append((round(fp,1),int(np.argmax(d[0]))+1,int(np.argmax(d[1]))+1))
res['bell_end_split_comparison']=dict(peaks_Hz=[round(p[0],1) for p in pk[:8]],detail=det)
json.dump(res,open('/workspace/legal/09-new-ideas/batch2-B2-work/RUNS-TRUMPET.json','w'),indent=1)
print(res['standard_peaks_Hz']); print(res['walk_rows']); 
for b in best: print(b['split_at_m'],b['short_branch_cyl_m'],b['narrowing'],b['notes_with_octave_pair'],b['peaks_Hz'],b['detail'])
print(res['bell_end_split_comparison'])
