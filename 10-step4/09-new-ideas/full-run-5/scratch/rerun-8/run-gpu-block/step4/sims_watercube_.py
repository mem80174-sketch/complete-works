""": tubes/channels/tunnels + gelled 'water cube' + non-stick water. MODEL-ONLY, needs bench.
Duct values: Shah & London 1978 (laminar fully developed, H1 boundary, Darcy fRe). Water props: standard (cp 4.18 J/gK, latent 2257 J/g, k 0.6 W/mK).
Gel k 0.27-0.70 W/mK (PolyU review 2024; 0.484 Hot Disk, PMC12401836). Hydrogel MTB: 27 kW/m2, ~720-1230 W/m2K (Cell Rep Phys Sci 2023); Co-hydrogel -5 to -7.2 C (PMC11672180).
Non-stick (superhydrophobic slip): dp -10..-30% (Chem Eng Tech 2009), >40% posts/ridges; Nu falls; up to +30% heat at equal pumping power (Rothstein Annu Rev 2010).
Water absorption (Hale & Querry 1973): 450 nm 0.00028 /cm, 1310 nm ~1.245 /cm, 1550 nm ~10.75 /cm."""
import json, math
DUCT={'round tube':(4.364,64.0),'hex duct':(4.002,60.2),'square channel':(3.608,56.9),'rect 2:1':(4.123,62.2),'rect 4:1':(5.331,72.9),'rect 8:1':(6.490,82.3),'triangle (equilateral)':(3.111,53.3),'parallel plates (slot/tunnel)':(8.235,96.0)}
MAKE={'round tube':'metal/glass tubes, cable chambers; not DRIE silicon','hex duct':'metal additive; silicon only approx','square channel':'DRIE silicon, buried as tunnel by bonding',
      'rect 2:1':'DRIE silicon','rect 4:1':'DRIE silicon (deep)','rect 8:1':'DRIE silicon (very deep, aspect-limited)','triangle (equilateral)':'KOH-etch V-groove (approx)','parallel plates (slot/tunnel)':'interlayer gap between bonded dies'}
def ducts:
    out=[]
    for k,(nu,fre) in DUCT.items:
        out.append(dict(shape=k,Nu_H1=nu,fRe_Darcy=fre,thermal_per_pump=round(nu/(fre**(1/3)),3),make=MAKE[k]))
    out.sort(key=lambda x:-x['thermal_per_pump']); return out
def gel_cube:
    cp=4.18; L=2257.0; k=(0.27,0.484,0.70)
    sizes=[1,10,100]  # cm3 (ASSUMED options)
    buf=[]
    for v in sizes:
        for dT in (10,20,30):
            E=v*cp*dT; buf.append(dict(cm3=v,dT_K=dT,J=round(E),s_at_180W_burst=round(E/180,1),s_at_1800W=round(E/1800,2)))
    # as main heat path: 10 mm gel slab over 8,147 mm2 package footprint
    A=8147e-6; d=0.01
    R=[round(d/(ki*A),2) for ki in k]; dT=[round(1800*r) for r in R]
    # hydrogel evaporative: flux limit vs needed 1-8 W/mm2
    mtb=27e3/1e6  # W/mm2
    short=[round(n/mtb) for n in (1,2,4,8)]
    water_use_g_per_h=round(1800/L*3600)
    return dict(buffer=buf,main_path_R_KW=R,main_path_dT_at_1800W=dT,hydrogel_flux_W_mm2=mtb,shortfall_x_vs_1_2_4_8_Wmm2=short,evap_water_g_per_h_at_1800W=water_use_g_per_h,
                verdict='FAILS as the main heat path; works as a burst buffer, backup evaporative sink, edge/low-power (T1) piece, and gel pads/wrap')
def nonstick:
    dp=(0.10,0.20,0.30); heat_same_pump=(0.0,0.15,0.30)   # mid ASSUMED halfway
    pump_saved=dp
    return dict(dp_cut=dp,heat_gain_same_pump=heat_same_pump,where='feed trunks / tubes / H-tree manifold branches (not hot walls, where dimples are better)',
                risk='air plastron can collapse under pressure or with gel/oils; nanograted surfaces held >1 bar (public)')
def optics_medium:
    mu={'450 nm blue LED':0.00028,'1310 nm laser':1.245,'1550 nm laser':10.75}
    out={}
    for k,m in mu.items:
        dbcm=4.343*m; out[k]=dict(abs_per_cm=m,dB_per_cm=round(dbcm,4),dB_over_1cm=round(dbcm,4),dB_over_5cm=round(dbcm*5,3))
    return dict(water_gel=out,verdict='gel/water prism medium works only with visible/blue light (Avicena-class blue microLEDs); fails for 1310/1550 nm lasers')
def integration:
    return [dict(part='cooling - main loop',use='NO gel; flowing water ( "Water is best period")',status='gel FAILS (k 0.27-0.70)'),
            dict(part='cooling - burst buffer',use='gel cube in the hex-capsule dome caps / base pocket; Syldrun times refill',status='PASS (seconds of burst; table)'),
            dict(part='cooling - backup / edge',use='hydrogel evaporative pad on edge parts and T1 edge units',status='PASS low power only (27 kW/m2 = 0.027 W/mm2)'),
            dict(part='feed tubes / H-tree trunks',use='non-stick (slip) walls',status='PASS pump power -10..-30%'),
            dict(part='prism medium',use='gel/water block only for blue-LED colour split; SiN/glass for lasers',status='PARTIAL'),
            dict(part='base (#11)',use='no gel in the structural base; gel pocket as buffer only',status='PARTIAL'),
            dict(part='flexible wrap (K2) + rack pads/feet (K1)',use='gel-filled flexible wrap and pads: damping + small thermal buffer',status='PASS mechanical (no damping figure opened - bench)'),
            dict(part='hollow core ( "hollow body maybe filled")',use='flowing coolant, not static gel',status='static gel core FAILS for heat; OK as reserve'),
            dict(part='standalone piece',use='sealed gel water cube module: buffer/backup sink that clips onto the unit or rack',status='PASS as accessory')]
def run:
    return dict(ducts=ducts,gel_cube=gel_cube,nonstick=nonstick,optics_medium=optics_medium,integration=integration)
def tests(R):
    return [('parallel plates top thermal/pump',R['ducts'][0]['shape'].startswith('parallel')),
            ('gel main path dT > 1000 K (fails)',min(R['gel_cube']['main_path_dT_at_1800W'])>1000),
            ('1550 nm water loss > 40 dB/cm',R['optics_medium']['water_gel']['1550 nm laser']['dB_per_cm']>40),
            ('blue loss < 0.01 dB/cm',R['optics_medium']['water_gel']['450 nm blue LED']['dB_per_cm']<0.01),
            ('no over-unity',all(0<=x<1 for x in R['nonstick']['dp_cut']))]
if __name__=='__main__':
    R=run; T=tests(R); R['tests']=[(a,bool(b)) for a,b in T]; json.dump(R,open('SIM-WATERCUBE-.json','w'),indent=1)
    for a,b in T: print('PASS' if b else 'FAIL',a)
    print(json.dumps(R['ducts'])); print(R['gel_cube']['main_path_dT_at_1800W'],R['gel_cube']['shortfall_x_vs_1_2_4_8_Wmm2'],R['gel_cube']['evap_water_g_per_h_at_1800W']); print([b for b in R['gel_cube']['buffer'] if b['dT_K']==20]); print(R['optics_medium'])
