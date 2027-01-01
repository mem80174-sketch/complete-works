import numpy as np, json, math, os, importlib.util, sys
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode=True
sp=importlib.util.spec_from_file_location('old','/workspace/legal/private-concepts/flipped-hex-airflow-sim-2026-12-12/flipped_hex_sim.py')
m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
R={}
# Test 1 fin height
def stack(hfin,Q=0.0197,P=300.):
    face=2*math.pi*0.075*hfin*0.70; v=Q/face
    h,Re,Nu=m.base_nu(v)
    # aluminum fin 0.5 mm thick, conduction along height
    t=0.5e-3; mm=math.sqrt(2*h/(200*t)); eta=math.tanh(mm*hfin)/(mm*hfin)
    area=400*math.pi*(0.075**2-0.045**2)*hfin
    C=m.RC*Q; eps=1-math.exp(-h*eta*area/C)
    return dict(eta=eta,dT=P/(C*eps)+P*0.06)
R['fins']={str(x):stack(x/1000) for x in (56.74,59.74,69.74)}
# Test 2 axisymmetric potential flow
def flow(prof,nz=60,nr=50):
    H=150.; Rmax=max(r for _,r in prof); dz=H/nz; dr=Rmax/nr
    zs=(np.arange(nz)+.5)*dz; rs=(np.arange(nr)+.5)*dr
    wall=np.interp(zs,[z for z,_ in prof],[r for _,r in prof])
    mask=rs[None,:]<wall[:,None]
    idx=-np.ones(mask.shape,int); idx[mask]=np.arange(mask.sum())
    A=lil_matrix((mask.sum(),mask.sum())); b=np.zeros(mask.sum())
    for i,j in zip(*np.nonzero(mask)):
        k=idx[i,j]; r=rs[j]
        if i==0: A[k,k]=1; b[k]=1; continue
        if i==nz-1: A[k,k]=1; b[k]=0; continue
        for di,dj,g in ((1,0,r/dz**2),(-1,0,r/dz**2),(0,1,(r+dr/2)/dr**2),(0,-1,(r-dr/2)/dr**2)):
            ii,jj=i+di,j+dj
            if 0<=jj<nr and mask[ii,jj]: A[k,idx[ii,jj]]+=g; A[k,k]-=g
    phi=np.full(mask.shape,np.nan); phi[mask]=spsolve(A.tocsr(),b)
    vz=-np.gradient(phi,dz,axis=0)
    return zs,rs,vz
def ring(prof):
    zs,rs,vz=flow(prof)
    sel=(zs>25.6)&(zs<85.3); rr=(rs>45)&(rs<75)
    v=vz[np.ix_(sel,rr)]
    # normalize by mean inlet flux
    return float(np.nanstd(v)/np.nanmean(v))
eq=lambda a: math.sqrt(2*math.sqrt(3)*a*a/math.pi)
bp=m.profile('bipyramid',50,8)
prof=[(z,eq(a)) for z,a in bp]
vol=sum(math.pi*((prof[i][1]+prof[i+1][1])/2)**2*(prof[i+1][0]-prof[i][0]) for i in range(len(prof)-1))
rb=math.sqrt(vol/150/math.pi)
R['validation_uniform_duct_cv']=ring([(0,150),(150,150)])
R['fin_ring_velocity_cv']=dict(hex_diamond=ring(prof),box=ring([(0,rb),(150,rb)]))
# Test 3 chimney
R['chimney_Pa_at_13K']=1.165*9.81*0.15*13/300
json.dump(R,open('results.json','w'),indent=1); print(json.dumps(R,indent=1))
