""" LOW-BACKGROUND ENVIRONMENT STACK v2 (supersedes v1: v1 stored the thermal class as an amplitude ratio and then took its square root again; v2 stores every class as a noise-power / rate reduction, thermal = T ratio, so sqrt gives the amplitude gain: 20 mK -> 122x) (the words , : test with less normal matter around - space or space-like dark vacuum here; underground
and magnets help but are only part of the pie). Full multi-layer quiet stack x sites; background reduction per layer and site; residual sensitivity gain per
vortex / catch / frequency case; tie to superfluid siting (SITE2). PUBLIC sources; approximate values marked ~ (order-of-magnitude literature / facility values).
Layers: overburden (muons), Faraday / RF room (~100-120 dB), mu-metal multilayer room (~1e3-1e5 static; BMSR-2-class rooms higher) and superconducting shield (~1e6+),
low-radioactivity Pb / Cu / purified materials (~1e4-1e5 gamma), active muon veto (99-99.9 %), seismic isolation (active tables ~1e2-1e3 above a few Hz; LIGO-class
multi-stage far more), cryogenics (Johnson noise ~ sqrt(T): 300 K -> 4 K = 8.7x, -> 20 mK = 122x), UHV / XHV (1e-9 to <1e-12 Torr vs 760 Torr), darkness / optical
isolation. Sites: muon flux surface ~1 per cm2 per min (~167 /m2/s); LNGS ~3.4e-4 /m2/s (~1.2 /m2/h); SURF 4,850 ft ~5.3e-5 /m2/s; SNOLAB ~3.1e-6 /m2/s
(~0.27 /m2/day) (facility publications); MICROSCOPE eta < ~1e-15 (Touboul et al. 2022); LISA Pathfinder residual acceleration ~1.7 fm s^-2 Hz^-1/2 above 2 mHz
(Armano et al., PRL 120, 061101, 2018); space: no seismic or air, but galactic cosmic rays ~4 per cm2 per s outside the magnetosphere (far above surface muons);
lunar far side: shielded from Earth radio interference (PUBLIC radio-astronomy case); permanently shadowed craters ~25-40 K; deep space 2.7 K background, gas
~1 particle per cm3. Writes LOW-BACKGROUND-.json (new)."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
CLS=['cosmic / muon','gamma / radioactivity','magnetic','RF','seismic / vibration','thermal noise','gas / pressure','light']
LAYER={'underground overburden':{'cosmic / muon':'site'},'Faraday / RF room':{'RF':1e5},'mu-metal multilayer':{'magnetic':1e4},'superconducting shield':{'magnetic':1e6},
 'low-radioactivity Pb / Cu / purified':{'gamma / radioactivity':3e4},'active muon veto':{'cosmic / muon':300},'seismic isolation (active table)':{'seismic / vibration':300},
 'cryogenics 4 K':{'thermal noise':75},'cryogenics 20 mK':{'thermal noise':15000},'UHV 1e-10 Torr':{'gas / pressure':7.6e12},'XHV 1e-12 Torr':{'gas / pressure':7.6e14},'darkness / optical isolation':{'light':1e10}}
SITE={'Earth lab, normal':{c:1.0 for c in CLS},
 'Earth dark-vacuum lab':dict({c:1.0 for c in CLS},**{'gas / pressure':7.6e12,'light':1e10}),
 'deep underground (LNGS)':dict({c:1.0 for c in CLS},**{'cosmic / muon':167/3.4e-4,'seismic / vibration':10}),
 'deep underground (SURF)':dict({c:1.0 for c in CLS},**{'cosmic / muon':167/5.3e-5,'seismic / vibration':10}),
 'deep underground (SNOLAB)':dict({c:1.0 for c in CLS},**{'cosmic / muon':167/3.1e-6,'seismic / vibration':10}),
 'orbit (MICROSCOPE / LISA Pathfinder class)':dict({c:1.0 for c in CLS},**{'cosmic / muon':1/(4e4/167*0.25),'seismic / vibration':1e6,'gas / pressure':1e9,'RF':0.1}),
 'lunar far side / shadowed crater':dict({c:1.0 for c in CLS},**{'cosmic / muon':1/(4e4/167),'seismic / vibration':1e3,'gas / pressure':7.6e14,'RF':1e4,'thermal noise':300/30,'light':1e10}),
 'deep space':dict({c:1.0 for c in CLS},**{'cosmic / muon':1/(4e4/167),'seismic / vibration':1e7,'gas / pressure':1e17,'RF':1e3,'thermal noise':300/3,'light':1e8})}
def stack(site):
    s=dict(SITE[site])
    for L,eff in LAYER.items:
        for c,f in eff.items:
            if f=='site': continue
            if L=='cryogenics 4 K': continue   # 20 mK row supersedes
            if L=='UHV 1e-10 Torr': continue    # XHV supersedes
            if c=='gas / pressure': s[c]=max(s[c],f)
            elif c=='thermal noise': s[c]=max(s[c],f)
            else: s[c]*=f
    return s
fmt=lambda d:{k:float('%.2g'%v) for k,v in d.items}
native={k:fmt(v) for k,v in SITE.items}; full={k:fmt(stack(k)) for k,v in SITE.items}
CASE={'magnetic pickup at 5.82 / 7.83 Hz (catch, vortex spin off)':['magnetic','seismic / vibration','thermal noise'],
 'RF pickup at 5.82 MHz (lumped-element / haloscope)':['RF','thermal noise'],'acoustic / mechanical at 528 Hz':['seismic / vibration','gas / pressure','thermal noise'],
 'particle counting (dense target, uncoupled things)':['cosmic / muon','gamma / radioactivity'],'force / torsion sensing (fifth force, gravity)':['seismic / vibration','gas / pressure','thermal noise'],
 'optical / Rprism path':['light','thermal noise']}
def gain(site,classes,stacked=True):
    s=(stack(site) if stacked else SITE[site]); lim=min(s[c] for c in classes)
    return float('%.2g'%math.sqrt(lim))   # background-limited: sensitivity ~ sqrt(background reduction) of the limiting class
G={case:{site:dict(native=gain(site,cl,False),full_stack=gain(site,cl,True),limiting=min(cl,key=lambda c:stack(site)[c])) for site in SITE} for case,cl in CASE.items}
out=dict(what=__doc__,layers={k:{c:(v if v!='site' else 'set by site depth') for c,v in d.items} for k,d in LAYER.items},sites_native_reduction=native,sites_full_stack_reduction=full,
 residual_sensitivity_gain=G,vortex_note='every vortex drive is a noise source: run the drive, then stop it and listen (or record and subtract it, OVERSENSE); the spin-off quiet window is where the low-background gain applies',
 superfluid_tie='lunar shadowed craters (~25-40 K) and deep space (2.7 K) also cut cryocooler work 77-90 % (SITE2) - the same sites give the quietest thermal / seismic / gas backgrounds; space is worse for cosmic rays unless shielded',
 honest=['no single site wins every class: underground wins cosmic / muon; orbit / deep space win seismic and gas; lunar far side wins radio quiet; shielding layers matter as much as the site',
   'space has ~240x more cosmic-ray flux than the surface muon flux (outside the magnetosphere) - particle counting is better deep underground',
   'gains here are background reductions and the background-limited sensitivity gain (square root); they are not signals; nothing has been detected',
   'magnets are one layer of eight'],
 tiers=dict(C='science labs, sensors',M='none',P='sealed if harmful'),options_kept=list(LAYER)+list(SITE))
out['pass2']='unchanged (tables recomputed identically)' if json.dumps(full)==json.dumps({k:fmt(stack(k)) for k in SITE}) else 'moved'
fd=os.open(H+'LOW-BACKGROUND2-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
for c,v in G.items: print(c,{s:(x['native'],x['full_stack'],x['limiting']) for s,x in v.items})
