# First-principles energy-conversion sims for . Exact SI constants; cited data only; (A) = scan bracket, not data.
import math, json, numpy as np
from scipy import integrate, constants as SC
import pint
U=pint.UnitRegistry
# exact SI 2019
c=299792458.0; h=6.62607015e-34; e=1.602176634e-19; kB=1.380649e-23; NA=6.02214076e23; g0=9.80665
sigma=2*math.pi**5*kB**4/(15*h**3*c**2); F=e*NA
me=9.1093837015e-31; eps0=8.8541878128e-12  # CODATA 2018 (measured)
CIT={
'SI2019':'BIPM SI Brochure 9th ed. (2019): exact c, h, e, k_B, N_A',
'g_n':'3rd CGPM (1901): standard gravity 9.80665 m/s^2 exact',
'CODATA2018':'Tiesinga et al., Rev. Mod. Phys. 93, 025010 (2021), CODATA 2018 (m_e, eps0; cross-check via scipy.constants)',
'Carnot':'Carnot (1824); Clausius entropy statement; any heat-to-work route',
'CA':'Curzon & Ahlborn, Am. J. Phys. 43, 22 (1975): efficiency at max power 1-sqrt(Tc/Th)',
'TE':'Ioffe (1957); Snyder & Toberer, Nature Mater. 7, 105 (2008): eta_max = eta_C (sqrt(1+ZT)-1)/(sqrt(1+ZT)+Tc/Th)',
'SQ':'Shockley & Queisser, J. Appl. Phys. 32, 510 (1961): detailed balance; ultimate efficiency ~44% at 1.1 eV',
'DeVos':'De Vos, J. Phys. D 13, 839 (1980): tandem/split-spectrum detailed balance',
'Sun':'IAU 2015 Resolution B3: nominal solar radius 6.957e8 m, T_eff 5772 K; IAU 2012 B2: au = 1.495978707e11 m exact',
'Ruhle':'Ruhle, Solar Energy 130, 139 (2016): SQ limit 33.7% at 1.34 eV for AM1.5G (different spectrum; sanity only)',
'Ioffe_semi':'Ioffe Institute NSM database: Eg(300K) GaAs 1.424 eV, Si 1.12 eV, In0.53Ga0.47As 0.75 eV',
'Landauer':'Landauer, IBM J. Res. Dev. 5, 183 (1961); Berut et al., Nature 483, 187 (2012)',
'Incropera':'Incropera et al., Fundamentals of Heat and Mass Transfer, 6th ed.: Table 1.1 (h ranges); Tables A.1, A.3, A.4, A.6 (k at 300 K)',
'BAs':'Kang et al., Science 361, 575 (2018): BAs k ~1300 W/m K',
'CRC':'CRC Handbook of Chemistry and Physics: water dHfus 6.01 kJ/mol, dHvap(100 C) 40.65 kJ/mol, cp 75.3 J/mol K, M 18.015 g/mol; Cu resistivity 1.68e-8 ohm m (20 C)',
'NIST':'NIST Chemistry WebBook / CODATA key values: H2 dcH -285.83 kJ/mol, H2O(l) dfG -237.13 kJ/mol; CH4 dcH -890.3 kJ/mol',
'Bard':'Bard, Parsons & Jordan, Standard Potentials in Aqueous Solution (1985): H2/O2 E0 1.229 V',
'Zhu':'Zhu, Long & Ort, Curr. Opin. Biotechnol. 19, 153 (2008): max solar-to-biomass 4.6% (C3), 6.0% (C4)',
'Berg':'Berg, Tymoczko & Stryer, Biochemistry: ATP hydrolysis dG0 -30.5 kJ/mol',
'Raman':'Raman et al., Nature 515, 540 (2014): 40.1 W/m^2 net radiative cooling under direct sun (sanity check)',
'Rydberg':'Bohr/Rydberg: E_H = m_e e^4/(8 eps0^2 h^2) = 13.6057 eV',
}
R={}; CHK=[]
def wmb(name,w,m,b,unit,note='',counter=''): R[name]=dict(worst=w,mid=m,best=b,unit=unit,note=note,his_counter=counter)
def chk(name,a,b,tol=1e-6,kind='re-derivation'):
    ok=abs(a-b)<=tol*max(abs(a),abs(b),1e-300); CHK.append(dict(check=name,kind=kind,a=a,b=b,rel_tol=tol,ok=bool(ok))); return ok
# --- constants cross-checks vs CODATA (scipy)
for nm,a,b in [('c',c,SC.c),('h',h,SC.h),('e',e,SC.e),('k_B',kB,SC.k),('N_A',NA,SC.N_A),('sigma',sigma,SC.Stefan_Boltzmann),('Faraday',F,SC.physical_constants['Faraday constant'][0]),('g_n',g0,SC.g)]:
    chk('const '+nm,a,b,1e-9,'constants cross-check')
EH=me*e**4/(8*eps0**2*h**2)/e
chk('Rydberg energy (eV) derived vs CODATA',EH,SC.physical_constants['Rydberg constant times hc in eV'][0],1e-6,'constants cross-check')
# sigma by direct Planck integral (independent)
def planck_int(T):
    f=lambda x: x**3/math.expm1(x)
    I,_=integrate.quad(f,1e-9,200)
    return 2*math.pi*(kB*T)**4/(h**3*c**2)*I
chk('sigma*T^4 vs Planck integral at 300 K',sigma*300**4,planck_int(300),1e-7)
# --- E1 Carnot, two ways (formula vs entropy balance)
def carnot(Th,Tc): return 1-Tc/Th
def carnot_entropy(Th,Tc,Qh=1.0):
    Qc=Qh*Tc/Th   # reversible: Qh/Th = Qc/Tc
    return (Qh-Qc)/Qh
Tc0=298.15
cases=[(318.15,'45 C'),(333.15,'60 C'),(358.15,'85 C')]  # (A) waste-heat outlet scan
for Th,_ in cases: chk(f'Carnot formula vs entropy balance Th={Th}',carnot(Th,Tc0),carnot_entropy(Th,Tc0),1e-12)
wmb('E1_carnot_waste_heat_to_work',carnot(318.15,Tc0),carnot(333.15,Tc0),carnot(358.15,Tc0),'fraction of waste heat (max, reversible)',
    'outlet 45/60/85 C (A) to 25 C ambient','hotter collection (#0715 heat up + feed storage), colder sink (#0062 deep water,  refreeze), cold path')
wmb('E1_carnot_to_77K_sink',carnot(318.15,77),carnot(333.15,77),carnot(358.15,77),'fraction','only if a 77 K sink already exists; making it costs work (E9)','supers inner door ')
# E2 Curzon-Ahlborn
ca=lambda Th,Tc:1-math.sqrt(Tc/Th)
wmb('E2_curzon_ahlborn_max_power',ca(318.15,Tc0),ca(333.15,Tc0),ca(358.15,Tc0),'fraction','efficiency at max power, endoreversible','Syldrun schedules harvest at max-power point ()')
# E3 thermoelectric
def te(Th,Tc,ZT):
    s=math.sqrt(1+ZT); return carnot(Th,Tc)*(s-1)/(s+Tc/Th)
wmb('E3_TE_eta_ZT_0.5_1_2_at_60C',te(333.15,Tc0,0.5),te(333.15,Tc0,1.0),te(333.15,Tc0,2.0),'fraction','ZT 0.5/1/2 (A); Tm-based form','the new semis / BAs (), function-placed mats (FS-E)')
chk('TE ZT->inf approaches Carnot',te(333.15,Tc0,1e12),carnot(333.15,Tc0),1e-5,'limit check')
chk('TE ZT=0 gives 0',te(333.15,Tc0,0.0),0.0,1e-12,'limit check')
# E4 Shockley-Queisser detailed balance (blackbody sun, 1 sun), two quadratures
Ts=5772.0; Rsun=6.957e8; AU=1.495978707e11; fs=(Rsun/AU)**2; Tcell=300.0
def nflux(E1,E2,T,fac):  # photons /m^2/s, hemispherical BB scaled
    f=lambda E: E**2/math.expm1(E/(kB*T)) if E/(kB*T)<700 else 0.0
    I,_=integrate.quad(f,E1,E2,limit=200); return fac*2*math.pi/(h**3*c**2)*I
def nflux_trap(E1,E2,T,fac,n=40000):
    E=np.linspace(E1,E2,n); x=E/(kB*T); y=np.where(x<700,E**2/np.expm1(np.minimum(x,700)),0.0)
    return fac*2*math.pi/(h**3*c**2)*np.trapezoid(y,E)
Pin=fs*sigma*Ts**4
Emax=12*e
def sq(Eg,band=None,meth=nflux):
    Ehi=band if band else Emax
    Jsc=e*meth(Eg,Ehi,Ts,fs); J0=e*meth(Eg,Emax,Tcell,1.0)
    Vs=np.linspace(0,Eg/e,4000); J=Jsc-J0*(np.exp(np.minimum(e*Vs/(kB*Tcell),700))-1)
    return float(np.max(J*Vs))
def ultimate(Eg):
    return Eg*nflux(Eg,Emax,Ts,fs)/Pin
gs=np.arange(0.5,2.51,0.02)*e
effs=[sq(E)/Pin for E in gs]; i=int(np.argmax(effs))
Egbest=gs[i]/e; SQbest=effs[i]
chk('SQ max: quad vs trapezoid at best Eg',sq(gs[i]),sq(gs[i],meth=nflux_trap),2e-3)
ul=[ultimate(E) for E in gs]; j=int(np.argmax(ul))
CHK.append(dict(check='SQ ultimate efficiency vs SQ1961 (~44% near 1.1 eV)',kind='literature cross-check',a=ul[j],b=0.44,rel_tol=0.03,ok=bool(abs(ul[j]-0.44)<0.015 and 1.0<gs[j]/e<1.2)))
CHK.append(dict(check='Pin vs 1361 W/m^2 solar constant order',kind='literature cross-check',a=Pin,b=1361.0,rel_tol=0.02,ok=bool(abs(Pin-1361)/1361<0.02)))
effSi=sq(1.12*e)/Pin; effGaAs=sq(1.424*e)/Pin
wmb('E4_SQ_single_junction_1sun',effGaAs if effGaAs<effSi else effSi,max(effSi,effGaAs),SQbest,'fraction of sunlight (detailed-balance max)',
    f'worst/mid = Si 1.12 eV / GaAs 1.424 eV, best = optimum {Egbest:.2f} eV; BB 5772 K sun','prism split of light (#0316) -> E5 split-spectrum')
# E5 prism split-spectrum two gaps (the prism split)
best2=(0,0,0)
for E1 in np.arange(0.8,1.4,0.04):
    for E2 in np.arange(1.4,2.2,0.04):
        p=sq(E2*e)+sq(E1*e,band=E2*e)
        if p>best2[0]: best2=(p,E1,E2)
eff2=best2[0]/Pin
wmb('E5_prism_split_two_gap_1sun',SQbest,(SQbest+eff2)/2,eff2,'fraction (ideal, lossless prism)',f'best gaps {best2[1]:.2f}/{best2[2]:.2f} eV; mid = halfway (A); prism loss OPEN','the prism splits light on entry (#0316), reverse prism (#0973)')
CHK.append(dict(check='two-gap > one-gap (physics sense)',kind='sanity',a=eff2,b=SQbest,rel_tol=0,ok=bool(eff2>SQbest)))
# E6 monochromatic light->diode bound (laser over the light paths)
Eph=lambda lam: h*c/lam/e
b1=0.75/Eph(1550e-9); b2=1.424/Eph(808e-9); b3=1.12/Eph(1064e-9)
wmb('E6_laser_to_diode_photon_bound',min(b1,b2,b3),sorted([b1,b2,b3])[1],max(b1,b2,b3),'fraction (Eg/hv upper bound; real OPEN)','InGaAs@1550, GaAs@808, Si@1064 nm (pairs (A))','light cable #261, diodes everywhere')
# E7 radiative cooling
def rad(T,Ts,eps): return eps*sigma*(T**4-Ts**4)
wmb('E7_radiative_cooling_net_Wm2',rad(300,280,0.90),rad(300,260,0.95),rad(300,240,0.97),'W/m^2 (night, no convection gain)','sky effective 280/260/240 K, emissivity 0.90/0.95/0.97 (A)','night refreeze store , Syldrun timing, radiative film (mats row 9)')
CHK.append(dict(check='Raman 2014 day value 40.1 W/m2 below night upper bound',kind='literature cross-check',a=40.1,b=rad(300,260,0.95),rel_tol=0,ok=bool(40.1<rad(300,260,0.95))))
# E8 Joule loss per metre, 1 mm^2 Cu
rho=1.68e-8; A=1e-6
wmb('E8_joule_W_per_m_1mm2_Cu',rho/A*1000**2,rho/A*100**2,rho/A*10**2,'W/m','1000/100/10 A (A); superconductor DC = 0','supers at correct spots /, wide paths , light instead of wires #0306')
# E9 cryo cooling cost (Carnot COP)
cop=lambda Tc,Th: Tc/(Th-Tc)
wmb('E9_min_work_per_W_removed',1/cop(4.2,300),1/cop(20,300),1/cop(77,300),'W input per W removed (Carnot minimum)','at 4.2/20/77 K','supers only at inner door ; cold sinks (deep water #0062, space )')
chk('cryo COP via entropy balance at 77 K',1/cop(77,300),(300/77)-1,1e-12)
# E10 Landauer vs photon
wmb('E10_landauer_J_per_bit',kB*350*math.log(2),kB*300*math.log(2),kB*77*math.log(2),'J (erasure floor)','350/300/77 K','reversible rules / HoldGate fire-on-change (FS-A)')
R['E10_photon_1550_over_landauer_300K']=dict(value=h*c/1550e-9/(kB*300*math.log(2)),unit='ratio',note='one 1550 nm photon vs kT ln2')
# E11 conduction
k={'copper':401,'aluminum':237,'diamond(IIa)':2300,'BAs':1300,'fused silica':1.38,'water':0.613,'air':0.0263,'helium':0.152}
R['E11_conduction_W_per_m2_per_K_over_1mm']={m:v/1e-3 for m,v in k.items}
R['E11_note']='q = k dT / L; values Incropera 300 K, BAs Kang 2018'
# E12 convection ranges (Incropera Table 1.1)
H={'free conv gas':(2,25),'free conv liquid':(50,1000),'forced conv gas':(25,250),'forced conv liquid':(100,20000),'boiling/condensation':(2500,100000)}
R['E12_convection_h_W_m2K']=H
wmb('E12_heat_removed_W_per_cm2_at_dT40K',25*40/1e4,1000*40/1e4,100000*40/1e4,'W/cm^2','forced gas top / free liquid top / phase-change top (Incropera ranges), dT 40 K (A)','immersion/gel/water , coolant pump #0808, boiling/refreeze')
# E13 phase change vs sensible (water)
M=18.015e-3; Lf=6.01e3/M; Lv=40.65e3/M; cp=75.3/M
R['E13_water_J_per_kg']=dict(fusion=Lf,vaporization=Lv,sensible_per_K=cp,fusion_equiv_K=Lf/cp,vapor_equiv_K=Lv/cp)
wmb('E13_storage_kJ_per_kg_water',cp*10/1e3,Lf/1e3,Lv/1e3,'kJ/kg','10 K sensible / melt ice / boil water','pykrete/ice store #0082, refreeze , boil-condense loops')
# E14 chemical: H2 / CH4, Gibbs limit, E0
M_H2=2.016e-3; M_CH4=16.043e-3
HHV_H2=285.83e3/M_H2; HHV_CH4=890.3e3/M_CH4; gfc=237.13/285.83
E0=237.13e3/(2*F)
chk('E0 H2/O2 from dG/(nF) vs tabulated 1.229 V',E0,1.229,1e-3,'literature cross-check')
R['E14_chemical']=dict(HHV_H2_MJ_per_kg=HHV_H2/1e6,HHV_CH4_MJ_per_kg=HHV_CH4/1e6,fuelcell_max_dG_over_dH=gfc,E0_V=E0)
wmb('E14_fuel_to_work_max',carnot(900,Tc0),carnot(1500,Tc0),gfc,'fraction','worst/mid = heat engine with 900/1500 K source (A) under Carnot; best = H2 fuel cell Gibbs limit','catalytic converter body , battery box #0275, electrolysis #0926')
# E15 gravity & kinetic
wmb('E15_gravity_kJ_per_tonne',1000*g0*10/1e3,1000*g0*100/1e3,1000*g0*1000/1e3,'kJ per tonne lifted','10/100/1000 m (A)','gravity flood gates #0808, water holes #0062')
chk('mgh = 1/2 m v^2 with v=sqrt(2gh)',1000*g0*100,0.5*1000*(math.sqrt(2*g0*100))**2,1e-12)
R['E15_energy_density_ratio_H2_HHV_over_100m_lift']=HHV_H2/(g0*100)
wmb('E16_kinetic_kJ_per_tonne',0.5*1000*5**2/1e3,0.5*1000*15**2/1e3,0.5*1000*30**2/1e3,'kJ per tonne (recoverable by regen braking, minus losses OPEN)','5/15/30 m/s (A)','Starhitch #1 vehicles, generators , magnets spin #0738')
# E17 photosynthesis and metabolism
wmb('E17_photosynthesis_max',0.046,0.053,0.060,'fraction sunlight->biomass (theoretical max)','C3 / mid / C4 (Zhu 2008)','plants used for heat absorption/structure  #0911 - power route ranks low')
R['E18_ATP_dG0_kJ_per_mol']=dict(value=-30.5,note='Berg; metabolism route: biology only, no device number')
# E19 plasma: ionization energy H (derived) vs semi bandgap
R['E19_ionization_H_eV']=EH; R['E19_note']='free-atom ionization 13.6 eV vs solid-state photoconduction needs only > Eg (0.75-1.42 eV): the ionizing semi core uses the cheap one'
# E20 magnetic stored energy
wmb('E20_magnetic_J_per_m3',(0.1)**2/(2*SC.mu_0),(1.0)**2/(2*SC.mu_0),(10.0)**2/(2*SC.mu_0),'J/m^3 (B^2/2mu0)','B 0.1/1/10 T (A)','store/convert magnetic fields #0737, magnets #0734')
# ---- Monte Carlo sensitivity: waste-heat cascade (Th, Tc, ZT, eps)
rng=np.random.default_rng(2796)
N=200000
Th=rng.uniform(318.15,358.15,N); Tc=rng.uniform(278.15,303.15,N); ZT=rng.uniform(0.5,2.0,N)
s=np.sqrt(1+ZT); eta=(1-Tc/Th)*(s-1)/(s+Tc/Th)
q=np.percentile(eta,[5,50,95])
R['MC_TE_harvest_fraction_p5_p50_p95']=dict(values=q.tolist,inputs='Th U(45,85 C), Tc U(5,30 C), ZT U(0.5,2) (A)',
   corr={k:float(np.corrcoef(v,eta)[0,1]) for k,v in [('Th',Th),('Tc',Tc),('ZT',ZT)]})
CHK.append(dict(check='MC: no sample exceeds Carnot',kind='2nd-law audit',a=float(np.max(eta-(1-Tc/Th))),b=0.0,rel_tol=0,ok=bool(np.all(eta<=1-Tc/Th+1e-15))))
# OAT sensitivities (finite difference) on Carnot & radiative
R['OAT']=dict(dCarnot_dTh_per_K=(carnot(334.15,Tc0)-carnot(332.15,Tc0))/2, dCarnot_dTc_per_K=(carnot(333.15,Tc0+1)-carnot(333.15,Tc0-1))/2,
              drad_dTsky_W_m2_per_K=(rad(300,261,0.95)-rad(300,259,0.95))/2)
# ---- dimensional analysis with pint
dims=[('carnot',(1*U.kelvin/(1*U.kelvin)).to_base_units,'dimensionless'),
 ('sigma T^4',(sigma*U.watt/U.meter**2/U.kelvin**4*(300*U.kelvin)**4).to_base_units,'kilogram / second ** 3'),
 ('mgh',(1*U.kilogram*g0*U.meter/U.second**2*1*U.meter).to(U.joule),'joule'),
 ('kT ln2',(kB*U.joule/U.kelvin*300*U.kelvin).to(U.joule),'joule'),
 ('I^2R',((10*U.ampere)**2*(1*U.ohm)).to(U.watt),'watt'),
 ('dG/(nF)',(237.13e3*U.joule/U.mol/(2*F*U.coulomb/U.mol)).to(U.volt),'volt'),
 ('B^2/2mu0',((1*U.tesla)**2/(2*SC.mu_0*U.henry/U.meter)).to(U.joule/U.meter**3),'joule / meter ** 3'),
 ('k dT/L',(401*U.watt/U.meter/U.kelvin*1*U.kelvin/(1e-3*U.meter)).to(U.watt/U.meter**2),'watt / meter ** 2'),
 ('hc/lambda',(h*U.joule*U.second*c*U.meter/U.second/(1550e-9*U.meter)).to(U.joule),'joule'),
 ('E_H',(me*U.kilogram*(e*U.coulomb)**4/(8*(eps0*U.farad/U.meter)**2*(h*U.joule*U.second)**2)).to(U.joule),'joule')]
for nm,q,exp in dims:
    CHK.append(dict(check='units '+nm,kind='dimensional analysis',a=str(q.units),b=exp,rel_tol=0,ok=bool(str(q.units)==exp or q.dimensionless and exp=='dimensionless')))
# ---- over-unity / 2nd-law audit across every sim fraction
bad=[k for k,v in R.items if isinstance(v,dict) and v.get('unit','').startswith('fraction') and max(v['worst'],v['mid'],v['best'])>1]
CHK.append(dict(check='no fraction > 1 in any sim',kind='conservation audit',a=len(bad),b=0,rel_tol=0,ok=len(bad)==0))
heatfr=['E2_curzon_ahlborn_max_power','E3_TE_eta_ZT_0.5_1_2_at_60C']
CHK.append(dict(check='CA and TE below Carnot (same temps)',kind='2nd-law audit',a=0,b=0,rel_tol=0,ok=bool(R[heatfr[0]]['mid']<R['E1_carnot_waste_heat_to_work']['mid'] and R[heatfr[1]]['best']<R['E1_carnot_waste_heat_to_work']['mid'])))
json.dump(dict(results=R,checks=CHK,citations=CIT,sq_best_Eg_eV=Egbest,two_gap=dict(eff=eff2,E1=best2[1],E2=best2[2]),ultimate_best=dict(eff=ul[j],Eg=gs[j]/e)),open('SIMS-ENERGY.json','w'),indent=1,default=float)
print('checks',sum(c['ok'] for c in CHK),'/',len(CHK)); [print('FAIL',c) for c in CHK if not c['ok']]
for k,v in R.items:
    if isinstance(v,dict) and 'worst' in v: print(k, f"{v['worst']:.4g} / {v['mid']:.4g} / {v['best']:.4g}", v['unit'])
print('SQ best',Egbest,SQbest,'2gap',best2,eff2,'ult',ul[j],gs[j]/e,'Pin',Pin)
print(R['MC_TE_harvest_fraction_p5_p50_p95']); print(R['OAT'])
