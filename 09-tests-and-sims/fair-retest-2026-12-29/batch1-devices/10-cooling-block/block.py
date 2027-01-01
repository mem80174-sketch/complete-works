import numpy as np, json, math, os, itertools
from scipy.optimize import brentq
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FL={'water':dict(k=0.61,rho=995,mu=8.0e-4,cp=4180),
    'dielectric':dict(k=0.065,rho=1700,mu=1700*7e-7,cp=1100),
    'oil':dict(k=0.13,rho=850,mu=850*1e-5,cp=1900)}
kcu=390.0; L=0.063; Wd=0.063
def sl(a):
    fre=96*(1-1.3553*a+1.9467*a**2-1.7012*a**3+0.9564*a**4-0.2537*a**5)
    nu=7.541*(1-2.610*a+4.970*a**2-5.119*a**3+2.702*a**4-0.548*a**5)
    return fre,nu
R={'validation_square':dict(zip(('fRe','Nu'),sl(1.0)))}
def perf(shape,f,S,t,H,v,l=3e-3):
    rho,mu,k,cp=f['rho'],f['mu'],f['k'],f['cp']; Pr=mu*cp/k
    Dh=2*S*H/(S+H)
    if shape=='plain':
        Re=rho*v*Dh/mu; fre,nu0=sl(min(S,H)/max(S,H))
        Gz=Dh/L*Re*Pr; Nu=nu0+0.03*Gz/(1+0.016*Gz**(2/3))
        if Re>2300:
            fr=(0.79*math.log(Re)-1.64)**-2
            Nu=(fr/8)*(Re-1000)*Pr/(1+12.7*math.sqrt(fr/8)*(Pr**(2/3)-1))
            dp=fr*L/Dh*0.5*rho*v*v
        else:
            dp=fre/Re*L/Dh*0.5*rho*v*v
        h=Nu*k/Dh
    elif shape=='offset':
        Dh=4*S*H*l/(2*(S*l+H*l+t*H)+t*S)
        Re=rho*v*Dh/mu; a=S/H; d=t/l; g=t/S
        j=0.6522*Re**-0.5403*a**-0.1541*d**0.1499*g**-0.0678*(1+5.269e-5*Re**1.340*a**0.504*d**0.456*g**-1.055)**0.1
        ff=9.6243*Re**-0.7422*a**-0.1856*d**0.3053*g**-0.2659*(1+7.669e-8*Re**4.429*a**0.920*d**3.767*g**0.236)**0.1
        h=j*rho*v*cp/Pr**(2/3); dp=4*ff*L/Dh*0.5*rho*v*v
    elif shape=='louver':
        # Chang-Wang 1997 j and Chang 2000 f, louver pitch lp=1.5 mm, angle 27 deg
        lp=1.5e-3; th=27.0; Fp=S+t
        Re=rho*v*lp/mu
        j=Re**-0.49*(th/90)**0.27*(Fp/lp)**-0.14*(H/lp)**-0.29*(0.002/lp)**-0.23*(0.9*H/lp)**0.68*(0.02/lp)**-0.28*(t/lp)**-0.05
        if Re<150: ff=14.39*Re**(-0.805*Fp/H)*(math.log(1+Fp/lp))**3.04
        else: ff=4.97*Re**(0.6049-1.064/th**0.2)*(math.log((t/Fp)**0.5+0.9))**-0.527
        h=j*rho*v*cp/Pr**(2/3); dp=4*ff*L/Dh*0.5*rho*v*v
    m=math.sqrt(2*h/(kcu*t)); eta=math.tanh(m*H)/(m*H)
    n=Wd/(S+t)
    Ah=n*L*(S+2*H*eta)
    Q=v*n*S*H; C=Q*rho*cp
    UA=h*Ah; eps=1-math.exp(-UA/C)
    Rth=1/(C*eps)
    return Rth,dp,Q
def at_dp(shape,f,S,t,H,dp):
    g=lambda lv: perf(shape,f,S,t,H,math.exp(lv))[1]-dp
    try: lv=brentq(g,math.log(1e-5),math.log(50))
    except ValueError: return None
    return perf(shape,f,S,t,H,math.exp(lv))
def at_pw(shape,f,S,t,H,P):
    def g(lv):
        _,dp,Q=perf(shape,f,S,t,H,math.exp(lv)); return dp*Q-P
    try: lv=brentq(g,math.log(1e-5),math.log(50))
    except ValueError: return None
    return perf(shape,f,S,t,H,math.exp(lv))
geo=list(itertools.product((0.2e-3,0.3e-3,0.5e-3,0.8e-3,1.2e-3,2e-3),(0.2e-3,0.3e-3,0.5e-3,1e-3),(2e-3,4e-3,8e-3,15e-3)))
out={}
for fn,f in FL.items():
  for mode,vals,fun in (('dp',(2e3,1e4,5e4),at_dp),('pumpW',(0.1,1.0,10.0),at_pw)):
    for val in vals:
      row={}
      for sh in ('plain','offset','louver'):
        best=None
        for S,t,H in geo:
          try: r=fun(sh,f,S,t,H,val)
          except (OverflowError,ZeroDivisionError,ValueError): r=None
          if r and (best is None or r[0]<best[0]): best=(r[0],S,t,H,r[1],r[2])
        row[sh]=dict(R_KW=best[0],gap_mm=best[1]*1e3,t_mm=best[2]*1e3,H_mm=best[3]*1e3,dp=best[4],Lpm=best[5]*6e4)
      for sh in ('offset','louver'): row[sh]['vs_plain']=row[sh]['R_KW']/row['plain']['R_KW']
      out[f'{fn}_{mode}{val:g}']=row
      print(fn,mode,val,{s:(round(r['R_KW'],4),round(r.get('vs_plain',1),2)) for s,r in row.items()},flush=True)
R['cases']=out
json.dump(R,open('results.json','w'),indent=1); print(R['validation_square'])
