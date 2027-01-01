import numpy as np, pandas as pd, re, glob, os
W='/workspace/ratio-rig-work'
rng=np.random.default_rng(41)
G=4.300917270e-6  # kpc (km/s)^2 / Msun ; derived from CODATA G (6.67430e-11) with IAU nominal M_sun and kpc; standard conversion
rows=[]
# ---------------- SPARC ----------------
lines=open(f'{W}/dl/SPARC_Lelli2016c.mrt').read().splitlines()
start=[i for i,l in enumerate(lines) if l.startswith('-----')][-1]+1
tab={}
for l in lines[start:]:
    p=l.split()
    if len(p)<18: continue
    name=p[0]
    tab[name]=dict(T=int(p[1]),D=float(p[2]),eD=float(p[3]),Inc=float(p[5]),eInc=float(p[6]),L=float(p[7]),Reff=float(p[9]),MHI=float(p[13]),Q=int(p[17]))
UpsD,UpsB=0.5,0.7
for f in sorted(glob.glob(f'{W}/dl/rotmod/*_rotmod.dat')):
    name=os.path.basename(f).replace('_rotmod.dat','')
    t=tab.get(name)
    if t is None: continue
    d=np.loadtxt(f,comments='#')
    if d.ndim==1: d=d[None,:]
    R,V,eV,Vg,Vd,Vb=d[-1,:6]
    if t['Q']==3 or t['Inc']<30: continue
    def sq(v): return v*abs(v)
    N=20000
    # Monte Carlo: errV, inclination error, stellar M/L scatter 0.11 dex (Lelli+2016), independent disk/bulge
    ud=UpsD*10**(rng.normal(0,0.11,N)); ub=UpsB*10**(rng.normal(0,0.11,N))
    inc=np.radians(t['Inc']); di=np.radians(t['eInc'])*rng.normal(0,1,N)
    Vs=(V+eV*rng.normal(0,1,N))*np.sin(inc)/np.sin(np.clip(inc+di,np.radians(5),np.radians(90)))
    Vbar2=sq(Vg)+ud*sq(Vd)+ub*sq(Vb)
    ok=Vbar2>0
    rat=(Vs[ok]**2/Vbar2[ok])-1
    Vbar2_0=sq(Vg)+UpsD*sq(Vd)+UpsB*sq(Vb)
    if Vbar2_0<=0: continue
    r0=V**2/Vbar2_0-1
    rows.append(dict(name=name,cls='spiral/irregular (SPARC)',M_total_Msun=V**2*R/G,R_kpc=R,
        M_baryon_Msun=Vbar2_0*R/G,ratio=r0,ratio_err_lo=r0-np.percentile(rat,16),ratio_err_hi=np.percentile(rat,84)-r0,
        radius_def='last measured rotation-curve point',
        source='SPARC, Lelli, McGaugh & Schombert 2016 (AJ 152, 157), astroweb.case.edu/SPARC Rotmod_LTG + Table1; Upsilon_disk=0.5, Upsilon_bul=0.7 at 3.6um; Q<3, Inc>=30 deg',
        upper_limit=False))
# ---------------- Local Group dwarfs (McConnachie 2012) ----------------
tex=open(f'{W}/arxiv/src/1204.1562/AJ_MCCONNACHIE_V3.tex').read().splitlines()
def norm(n): return re.sub(r'\\tablenotemark\{.*?\}','',n).replace('(I)','').replace('dSph','').replace('~',' ').strip().lower().replace(' ','')
def cells(l):
    l=re.sub(r'\\tablenotemark\{.*?\}','',l.split('\\\\')[0])
    return [c.strip() for c in l.split('&')]
def num(c):
    c=c.replace('$','').replace(':','').strip()
    m=re.match(r'^\^\{\+([\d.]+)\}_\{-([\d.]+)\}$',c)
    if m: return (float(m.group(1))+float(m.group(2)))/2
    try: return float(c)
    except: return np.nan
# structural table lines 3973-4115 ; mass table 4116-4259
struct={}
for l in tex[3990:4115]:
    if '&' not in l: continue
    c=cells(l)
    if len(c)<15: continue
    struct[norm(c[0])]=(num(c[13]),num(c[14]))
for l in tex[4133:4245]:
    if '&' not in l: continue
    c=cells(l)
    if len(c)<12: continue
    Ms,sig,esig,Mdyn=num(c[1]),num(c[2]),num(c[3]),num(c[11])
    k=norm(c[0]); rh=struct.get(k,(np.nan,np.nan))[0]
    if not(np.isfinite(Ms) and np.isfinite(Mdyn) and np.isfinite(sig) and np.isfinite(rh)): continue
    Mb=0.5*Ms*1e6; Md=Mdyn*1e6
    r0=(Md-Mb)/Mb
    frac=2*esig/sig if np.isfinite(esig) else np.nan
    err=(Md/Mb)*frac
    rows.append(dict(name=c[0].replace('$','').strip(),cls='dwarf (Local Group, McConnachie 2012)',M_total_Msun=Md,R_kpc=rh/1000.,
        M_baryon_Msun=Mb,ratio=r0,ratio_err_lo=err,ratio_err_hi=err,radius_def='half-light radius r_h (M_dyn<=r_h as tabulated; baryons=M_star/2, M/L_V=1 as in source, HI excluded)',
        source='McConnachie 2012, AJ 144, 4, arXiv:1204.1562 Tables 3 and 4 (arXiv source); error from sigma only',upper_limit=False))
# ---------------- Clusters ----------------
gz=[('Abell 0122',0.120,0.013,2.35,.20,0.93),('Abell 1651',0.151,0.013,5.37,.43,1.23),('Abell 2401',0.121,0.014,0.99,.11,0.71),
('Abell 2721',0.150,0.021,3.60,.33,1.07),('Abell 2811',0.145,0.012,3.73,.29,1.08),('Abell 2955',0.103,0.011,1.03,.12,0.71),
('Abell 2984',0.159,0.016,0.99,.10,0.70),('Abell 3112',0.163,0.010,3.37,.20,1.06),('Abell 3693',0.141,0.014,2.36,.24,0.93),
('Abell 4010',0.150,0.012,2.51,.19,0.95),('Abell S0084',0.118,0.011,2.47,.25,0.94),('Abell S0296',0.101,0.014,1.51,.21,0.81)]
for n,fb,efb,M,eM,r in gz:
    rows.append(dict(name=n,cls='galaxy cluster (gas+stars)',M_total_Msun=M*1e14,R_kpc=r*1000,M_baryon_Msun=fb*M*1e14,ratio=(1-fb)/fb,
        ratio_err_lo=efb/fb**2,ratio_err_hi=efb/fb**2,radius_def='r500',source='Gonzalez et al. 2013, ApJ 778, 14, arXiv:1309.3565, Planck-cosmology tables (f_baryons, M500, r500)',upper_limit=False))
for n,fg,efg,M,eM,r in [('Abell 0478 (gas only)',0.185,0.017,6.80,0.39,1.33),('Abell 2029 (gas only)',0.139,0.010,9.01,0.57,1.47),('Abell 2390 (gas only)',0.153,0.025,12.1,1.8,1.53)]:
    rows.append(dict(name=n,cls='galaxy cluster (gas only, stars missing)',M_total_Msun=M*1e14,R_kpc=r*1000,M_baryon_Msun=fg*M*1e14,ratio=(1-fg)/fg,
        ratio_err_lo=efg/fg**2,ratio_err_hi=efg/fg**2,radius_def='r500',source='Gonzalez et al. 2013, arXiv:1309.3565, Planck-cosmology table (gas only; ratio is an upper bound)',upper_limit=True))
vk=[('A133',0.084,0.006,3.14,998),('A383',0.122,0.007,3.10,956),('A478',0.118,0.011,7.83,1359),('A907',0.121,0.005,4.71,1117),
('A1413',0.104,0.007,7.78,1339),('A1795',0.098,0.007,6.57,1283),('A1991',0.099,0.009,1.28,753),('A2029',0.121,0.007,8.29,1380),
('A2390',0.138,0.008,10.88,1448),('MKW4',0.063,0.005,0.74,635)]
for n,fg,efg,M,r in vk:
    rows.append(dict(name=n+' (Vikhlinin, gas only)',cls='galaxy cluster/group (gas only, stars missing)',M_total_Msun=M*1e14,R_kpc=r,M_baryon_Msun=fg*M*1e14,ratio=(1-fg)/fg,
        ratio_err_lo=efg/fg**2,ratio_err_hi=efg/fg**2,radius_def='r500 (h=0.72)',source='Vikhlinin et al. 2006, ApJ 640, 691, arXiv:astro-ph/0507092 Table 3 (f_g,500; gas only, ratio is an upper bound)',upper_limit=True))
# ---------------- DM-poor UDGs ----------------
N=200000
Md=rng.normal(1.3,0.8,N); Ms=rng.normal(1.0,0.2,N); rr=(Md-Ms)/Ms
rows.append(dict(name='NGC1052-DF2',cls='dark-matter-poor UDG',M_total_Msun=1.3e8,R_kpc=2.7,M_baryon_Msun=1.0e8,ratio=0.3,
    ratio_err_lo=0.3-np.percentile(rr,16),ratio_err_hi=np.percentile(rr,84)-0.3,radius_def='r_1/2 = 2.7 kpc',
    source='Danieli et al. 2019, ApJL 874, L12, arXiv:1901.03711 abstract: M_dyn=(1.3+/-0.8)e8, M_star=(1.0+/-0.2)e8 within r1/2 (earlier: van Dokkum+2018 arXiv:1803.10237 M<3.4e8 within 7.6 kpc, 90%)',upper_limit=False))
rows.append(dict(name='NGC1052-DF4',cls='dark-matter-poor UDG',M_total_Msun=0.4e8,R_kpc=7.0,M_baryon_Msun=1.5e8,ratio=0.0,
    ratio_err_lo=0.0,ratio_err_hi=(1.6-1.5)/1.5,radius_def='7 kpc (tracer mass estimator)',
    source='van Dokkum et al. 2019, ApJL 874, L5, arXiv:1901.05973 source: M_TME=0.4(+1.2,-0.3)e8 within 7 kpc, M_star=(1.5+/-0.4)e8; formal (M-M*)/M*=-0.733 (unphysical) -> set 0, 1-sigma upper bound 0.0667',upper_limit=True))

# ---------------- SLACS early-type lenses (Auger et al. 2010) ----------------
def pm(c):
    c=c.replace('$','').replace('\\phantom{0}','').replace('\\phantom{-}','').strip()
    a,b=c.split('\\pm'); return float(a),float(b)
for l in open(f'{W}/arxiv/src/1007.2880/T_lens_data.tex'):
    if '&' not in l: continue
    c=[x.strip() for x in l.split('\\\\')[0].split('&')]
    name=c[0].replace('$-$','-').replace('$+$','+').replace('$\\dagger$','').strip()
    re_=float(c[1].replace('\\phantom{0}','')); lMe,elMe=pm(c[5]); f,ef=pm(c[6])
    if not (0<f<1): continue
    rows.append(dict(name=name,cls='elliptical (SLACS strong lens)',M_total_Msun=10**lMe,R_kpc=re_/2,M_baryon_Msun=(1-f)*10**lMe,ratio=f/(1-f),
        ratio_err_lo=ef/(1-f)**2,ratio_err_hi=ef/(1-f)**2,radius_def='projected R_e/2 (lensing+dynamics), Chabrier IMF',
        source='Auger et al. 2010, ApJ 724, 511, arXiv:1007.2880 Table (T_lens_data.tex): f_DM(Chab) within R_e/2, log M_e/2',upper_limit=False))
# ---------------- Groups (Sun et al. 2009), gas only ----------------
import re as _re
def val(c):
    c=c.replace('$','').replace('*','').strip()
    m=_re.match(r'^([\d.]+)\^\{\+([\d.]+)\}_\{-([\d.]+)\}$',c)
    if m: return float(m.group(1)),(float(m.group(2))+float(m.group(3)))/2
    m=_re.match(r'^([\d.]+)\\pm([\d.]+)$',c)
    if m: return float(m.group(1)),float(m.group(2))
    try: return float(c),np.nan
    except: return np.nan,np.nan
tx=open(f'{W}/arxiv/src/0805.2320/ms.tex').read().splitlines()
i0=[i for i,l in enumerate(tx) if 'Derived properties of groups (I' in l][0]
for l in tx[i0:i0+80]:
    if '\\end{tabular}' in l: break
    if '&' not in l or 'Group' in l: continue
    c=[x.strip() for x in l.split('\\\\')[0].split('&')]
    if len(c)<7 or not c[5].strip(): continue
    r5,_=val(c[3]); M5,eM5=val(c[5]); fg,efg=val(c[6])
    if not np.isfinite(fg): continue
    rows.append(dict(name=c[0].replace('~',' ')+' (Sun+09, gas only)',cls='galaxy group (gas only, stars missing)',M_total_Msun=M5*1e13,R_kpc=r5,M_baryon_Msun=fg*M5*1e13,ratio=(1-fg)/fg,
        ratio_err_lo=efg/fg**2,ratio_err_hi=efg/fg**2,radius_def='r500',source='Sun et al. 2009, ApJ 693, 1142, arXiv:0805.2320 Table (derived properties I): M500, f_gas,500 (gas only; ratio is an upper bound)',upper_limit=True))

# ---------------- ellipticals: sample-level only ----------------
fdm=0.13
rows.append(dict(name='ATLAS3D early-type galaxies (median of 260)',cls='elliptical/lenticular (sample median, not per object)',M_total_Msun=np.nan,R_kpc=np.nan,M_baryon_Msun=np.nan,
    ratio=fdm/(1-fdm),ratio_err_lo=np.nan,ratio_err_hi=np.nan,radius_def='sphere r=Re',source='Cappellari et al. 2013 (ATLAS3D XV), MNRAS 432, 1709, arXiv:1208.3522 abstract: median f_DM=13% within Re; per-galaxy f_DM not in arXiv source and VizieR was unavailable',upper_limit=False))
# ---------------- cosmic mean ----------------
wc,ewc,wb,ewb=0.1200,0.0012,0.02237,0.00015
R=wc/wb; eR=R*np.sqrt((ewc/wc)**2+(ewb/wb)**2)
rows.append(dict(name='Cosmic mean (Planck 2018)',cls='cosmic mean',M_total_Msun=np.nan,R_kpc=np.nan,M_baryon_Msun=np.nan,ratio=R,ratio_err_lo=eR,ratio_err_hi=eR,
    radius_def='whole universe',source='Planck 2018 VI, arXiv:1807.06209 Table 2 (TT,TE,EE+lowE+lensing): Omega_c h^2=0.1200+/-0.0012, Omega_b h^2=0.02237+/-0.00015; error assumes no correlation',upper_limit=False))
df=pd.DataFrame(rows)
df.to_csv(f'{W}/objects.csv',index=False,float_format='%.8g')
print(df.groupby('cls').size()); print(R,eR)
print(df[['name','M_total_Msun','R_kpc','ratio','ratio_err_lo']].sort_values('ratio').to_string())
