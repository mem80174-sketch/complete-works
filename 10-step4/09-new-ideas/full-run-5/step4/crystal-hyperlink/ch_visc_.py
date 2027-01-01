""" SMART-SUBSTANCE viscosity / density walk (the words : by the type of fluid, viscosity or none, closer to superfluid, more jelly / gel, safe gases,
light; denser; thinner may go from slower to super fast and efficient; 'try all my things'). Walk viscosity from paste / gel down through thin liquids and gases to
superfluid; density up (loaded fluids, high-pressure / supercritical gas) and down; light / laser media and safe gases. Each point measured separately: bulk flow and
mixing, ion mobility and diffusion, electrical signal speed, optical signal speed (refractive index), heat transfer, containment (Pascal). Thinner-is-faster tested.
PUBLIC values (property tables: CRC Handbook of Chemistry and Physics; NIST Chemistry WebBook; maker datasheets named in the row; approximate, ~20-25 C, 1 atm unless
stated). Writes CRYSTAL-HYPERLINK-VISC-.json (new). The reserved liquid-metal paste and any secret stay sealed (not modelled here)."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
KB=1.380649e-23; C=2.998e8; T=298.0; d=1e-3; L=0.1; DP=1e5
# name: eta Pa s, rho kg/m3, k W/mK, cp J/kgK, n (optical), er (static), ions?, note/source
F=[('thermal paste / grease (PUBLIC typical)',300,2500,5.0,800,None,None,False,'datasheet class, shear-thinning'),
   ('gel / jelly (PUBLIC typical silicone gel)',100,1000,0.2,1500,1.40,2.8,False,'yield-stress solid-like'),
   ('MR fluid, field off (LORD MRF-132DG datasheet)',0.09,2980,1.0,800,None,None,False,'field on: yield ~50-100 kPa, ms (Olabi & Grunwald)'),
   ('glycerol (CRC)',1.41,1261,0.29,2430,1.474,42.5,True,''),
   ('silicone oil 50 cSt (PUBLIC datasheet)',0.048,960,0.15,1500,1.402,2.7,False,'ER base oil class; giant ER 130 kPa (Wen 2003)'),
   ('galinstan (PUBLIC)',2.4e-3,6440,16.5,296,None,None,False,'metal: sigma 3.46e6 S/m'),
   ('water (CRC / NIST)',8.9e-4,997,0.607,4181,1.333,78.4,True,''),
   ('Novec 7100 HFE (3M datasheet)',5.8e-4,1510,0.069,1183,1.27,7.4,False,'dielectric coolant'),
   ('acetone (CRC) - low-viscosity room-temperature liquid',3.1e-4,784,0.16,2160,1.359,20.7,False,'flammable'),
   ('supercritical CO2, 10 MPa 40 C (NIST)',4.8e-5,630,0.08,4000,1.12,1.5,False,'dense gas; needs 10 MPa containment'),
   ('helium gas 10 MPa (NIST)',2.0e-5,15.7,0.16,5190,1.0003,1.0,False,'safe gas, pressurised'),
   ('SF6 1 atm (NIST)',1.5e-5,6.1,0.013,665,1.0008,1.002,False,'dense safe gas; strong greenhouse gas (PUBLIC)'),
   ('air 1 atm (NIST)',1.85e-5,1.18,0.026,1005,1.0003,1.0006,False,''),
   ('helium gas 1 atm (NIST)',1.99e-5,0.164,0.155,5193,1.000035,1.00007,False,'safe gas'),
   ('superfluid helium-4 (He II), 1.8 K (PUBLIC)',0.0,145,None,None,1.028,1.057,False,'superfluid only below 2.172 K; effective heat transport by counterflow, far above copper in narrow channels; no room-temperature superfluid exists')]
def flow(eta,rho):
    if eta==0: return dict(v_m_s=None,Re=None,regime='superflow below a critical velocity (~cm/s in wide channels, PUBLIC); not a room-temperature option')
    v=d*d*DP/(32*eta*L); Re=rho*v*d/eta; reg='laminar'
    if Re>2300:   # Blasius turbulent: dp = 0.316 Re^-0.25 (L/d) rho v^2 / 2  -> solve for v
        v=(DP/(0.316*(L/d)*0.5*rho*(rho*d/eta)**-0.25))**(1/1.75); Re=rho*v*d/eta; reg='turbulent (velocity now set mostly by density, ~eta^-1/7)'
    return dict(v_m_s=float('%.4g'%v),Re=float('%.4g'%Re),regime=reg)
def heat(eta,rho,k,cp,v):
    if k is None: return dict(h_W_m2K='He II: counterflow transport, effective conductivity up to ~1000x copper in mm channels (PUBLIC); needs 1.8 K',cooling_capacity_per_m3K=None)
    if v is None: return {}
    Re=rho*v*d/eta; Pr=cp*eta/k
    h=0.023*Re**0.8*Pr**0.4*k/d if Re>2300 else 3.66*k/d
    return dict(h_W_m2K=float('%.4g'%h),Pr=float('%.3g'%Pr),volumetric_heat_capacity_MJ_m3K=round(rho*cp/1e6,3),heat_carried_W_per_mm2_channel_10K=float('%.4g'%(rho*cp*v*10*1e-6)))
def point(f):
    nm,eta,rho,k,cp,n,er,ions,note=f
    fl=flow(eta,rho)
    r=dict(fluid=nm,eta_Pa_s=eta,rho=rho,note=note,flow=fl)
    r['mixing_diffusion_1nm_solute_m2_s']=float('%.3g'%(KB*T/(6*math.pi*eta*1e-9))) if eta>0 else None
    r['mix_time_100um_s']=float('%.3g'%((1e-4)**2/(2*r['mixing_diffusion_1nm_solute_m2_s']))) if eta>0 else None
    r['ion_mobility_m2_Vs']=(float('%.3g'%(7.6e-8*8.9e-4/eta)) if (ions and eta>0) else ('none: no free ions (insulator) unless seeded / ionised' if eta>0 else 'He II ions: special low-T physics; not used'))
    r['electrical_signal']=('EM wave along a line in this medium: %.3g c (1/sqrt(er)); viscosity does not enter'%(1/math.sqrt(er))) if er else 'metal / paste: the conductor itself; signal speed set by the line dielectric'
    r['optical_signal_ns_per_m']=round(n/C*1e9,3) if n else 'opaque'
    r['heat']=heat(eta,rho,k,cp,fl['v_m_s'])
    r['containment_pascal']=dict(hydrostatic_kPa_per_m=round(rho*9.81/1e3,3),viscous_leak_vs_water_x=(float('%.3g'%(8.9e-4/eta)) if eta>0 else 'superleak: passes sub-um gaps (PUBLIC)'),
        gas_or_pressure=('10 MPa: steel sphere t/r = 0.025 at 200 MPa' if '10 MPa' in nm else None))
    r['cryo_penalty']=('PUBLIC (CERN-class): ~1 kW of wall power per W removed at 1.8-1.9 K (ideal Carnot 166 W/W)' if eta==0 else None)
    return r
pts=[point(f) for f in F]
METHODS=['ions','polarization','magnet edges','magnet combos','couplers (HoldGate, gel fill, flexible wrap)','meta shaping','stretch / flex / breathe','trapping ions / electrons','superlink','orb / light','Pascal pressure','ER / MR switching (PUBLIC)']
def applies(m,f):
    nm,eta,rho,k,cp,n,er,ions,note=f
    if m=='ions': return 'yes' if ions else 'only if seeded / ionised'
    if m=='polarization': return 'yes (er %.3g)'%er if er else 'no (conductor)'
    if m.startswith('magnet'): return 'strong (MR fluid)' if 'MR' in nm else ('MHD pumping (metal)' if 'galinstan' in nm else 'through embedded magnetic parts only')
    if m.startswith('couplers'): return 'yes' if eta>0 else 'cryogenic only'
    if m=='meta shaping': return 'yes (laminate bounds: ACTIVE2)'
    if m.startswith('stretch'): return 'yes - breathing pumps the gap (ACTIVE2)'
    if m.startswith('trapping'): return 'yes' if (ions or er) else 'limited'
    if m=='superlink': return 'light through it if clear (%s)'%('n %.4g'%n if n else 'opaque: fibre / conductor')
    if m=='orb / light': return 'clear' if n else 'opaque'
    if m=='Pascal pressure': return 'yes (%.3g kPa per m)'%(rho*9.81/1e3)
    if m.startswith('ER'): return 'MR on / off' if 'MR' in nm else ('ER base' if 'silicone' in nm else '-')
matrix={f[0]:{m:applies(m,f) for m in METHODS} for f in F}
thin=dict(holds=['bulk laminar flow: velocity ~ 1/viscosity (glycerol 0.0022 m/s -> water 3.5 m/s) until turbulence','molecular mixing / diffusion ~ 1/viscosity (Stokes-Einstein)','ion mobility ~ 1/viscosity (Walden rule) in ionic liquids / electrolytes',
              'pump power for the same flow ~ viscosity (laminar)'],
          stops=['turbulence: past Re ~2300 the flow speed is set by density and pressure, ~viscosity^-1/7 - water, acetone, Novec and gases all land within a few x of each other',
                 'electrical signal speed: set by the dielectric (c / sqrt(er)), not viscosity; electrolytes are slow as wires (charge relaxation ns, RC lines slow); liquid metal = metal',
                 'optical signal speed: set by refractive index (gases ~3.34 ns/m, water 4.45 ns/m); viscosity does not enter',
                 'heat: thin gases are fast but carry little heat (air volumetric heat capacity ~0.0012 vs water 4.17 MJ/m3K); the best heat movers are water and liquid metal, not the thinnest fluid',
                 'containment: thinner fluids and small molecules leak more (viscous leak ~1/viscosity; helium and superfluid He II leak through the smallest gaps)',
                 'superfluid: zero viscosity and huge heat transport only below 2.17 K; ~1 kW of wall power per W removed (CERN-class) - a large net loss for any room-temperature unit; no room-temperature superfluid exists'],
          light_fluids='PUBLIC: room-temperature polariton superfluidity (Lerario et al., Nature Physics 13, 837 (2017)); photon BEC (Klaers et al., Nature 468, 545 (2010)). These are light-matter / photon fluids with ps lifetimes in microcavities: useful for optical logic / links research, not a bulk coolant or holder',
          switchable='PUBLIC: ER (2-5 kPa conventional, 130 kPa giant, <10 ms) and MR (50-100 kPa, ms; coils 10-100 ms): thick on command for hold / lock, thin for flow - the thick-thin switch the words point to exists for holding and flow, not for faster signals',
          best_mix='a thin, high-heat-capacity liquid for flow and heat (water-glycol or dielectric HFE where electrics are exposed; galinstan where conduction is wanted), an MR / ER fraction or region for hold-on-command, gel at joints, gas only where weight matters, light links in clear regions; superfluid only in a cryogenic unit where the 1 kW/W penalty is accepted')
a=dict(points=pts,methods_matrix=matrix,thinner_faster=thin)
b=dict(points=[point(f) for f in F])
out=dict(what=__doc__,**a,pass2=('unchanged' if json.dumps(a['points'])==json.dumps(b['points']) else 'moved')+' (deterministic re-run of every point)')
fd=os.open(H+'CRYSTAL-HYPERLINK-VISC-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
for p in pts: print(p['fluid'][:28],p['flow'],p['ion_mobility_m2_Vs'] if not isinstance(p['ion_mobility_m2_Vs'],str) else '-',p['heat'].get('h_W_m2K') if isinstance(p['heat'],dict) else '',p['optical_signal_ns_per_m'])
print(out['pass2'])
