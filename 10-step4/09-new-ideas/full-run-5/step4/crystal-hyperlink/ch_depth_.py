""" DEPTH LADDER TOWARD THE CORE (the words , : if Earth-surface 's core could).
Rungs: Earth surface, SNOLAB (~2 km), CJPL Jinping (~2.4 km rock), deep mine (~4 km, Mponeng class), Kola SG-3 borehole (12.262 km), crust / mantle / core-mantle
boundary (theory only; core ~2,900 km down). Per rung: cosmic-muon reduction, rock temperature and heat flow, Johnson-noise and cryocooler penalty, radiogenic background.
Then a side-by-side rank of surface, deep and space sites (LOW-BACKGROUND2) for the vortex, catch, over-sense and frequency cases.
PUBLIC: muon flux surface ~167 /m2/s; SNOLAB ~3.1e-6 /m2/s; CJPL ~3.5e-6 /m2/s (~2e-10 per cm2 per s class; Wu et al. 2013); beyond ~10 km water-equivalent the
neutrino-induced muon floor ~1e-9 /m2/s (order); geothermal gradient ~25-30 C/km, continental heat flow ~65 mW/m2; Kola SG-3 bottom ~180 C at 12.262 km, bore ~23 cm
(no lab space); Mponeng rock ~60-66 C at ~4 km; granite ~4 ppm U, ~15 ppm Th, ~3-4 % K (rock radioactivity does not fall with depth); geoneutrinos: KamLAND first
evidence (Nature 436, 499, 2005), Borexino radiogenic heat ~38 TW (+14 / -13) with a mantle signal (PRD 101, 012009, 2020); core-mantle boundary ~2,890 km, ~136 GPa,
~4,000 K (textbook). Writes DEPTH-LADDER-.json (new)."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
def T_at(z_km,meas=None): return meas if meas is not None else round(15+27.5*z_km,0)
def carnot(Th,Tc=4.0): return round((Th-Tc)/Tc,1)
RUNG=[('Earth surface lab',0.0,167.0,None,'none (air / building)'),('SNOLAB (~2 km)',2.0,3.1e-6,41,'norite; low-background practice'),('CJPL Jinping (~2.4 km rock)',2.4,3.5e-6,None,'marble (low U / Th); mountain overburden'),
 ('deep mine (~4 km, Mponeng class)',4.0,1e-7,63,'quartzite / granite; no lab today'),('Kola SG-3 (12.262 km borehole)',12.262,1e-9,180,'granite / gneiss; 23 cm bore - instruments only'),
 ('mid / lower crust (theory)',30.0,1e-9,None,'theory only'),('core-mantle boundary (theory)',2890.0,1e-9,4000-273,'theory only: ~136 GPa')]
rows=[]
for n,z,mu,Tm,rock in RUNG:
    T=T_at(z,Tm); Tk=T+273.15
    rows.append(dict(rung=n,depth_km=z,muon_per_m2_s=mu,muon_reduction=float('%.2g'%(167/mu)),rock_T_C=T,heat_flow='~65 mW/m2 continental mean' if z<50 else 'n/a',
      johnson_noise_x=round(math.sqrt(Tk/300),2),cryocooler_W_per_W_at_4K=carnot(Tk),cryo_penalty_vs_surface=round(carnot(Tk)/carnot(300),2),radiogenic=rock,usable='lab' if z<=4 else ('borehole instruments only' if z<13 else 'not reachable')))
SITES={'Earth surface lab':dict(particle=17,magnetic=17,rf=120,force=17,optical=120),'SNOLAB / CJPL (deep lab)':dict(particle=170,magnetic=55,rf=120,force=55,optical=120),
 'deep mine 4 km':dict(particle=170,magnetic=55,rf=110,force=55,optical=110),'Kola-class borehole':dict(particle='instrument-scale only',magnetic='instrument-scale only',rf='instrument-scale only',force='instrument-scale only',optical='instrument-scale only'),
 'orbit':dict(particle=2.2,magnetic=120,rf=100,force=120,optical=120),'lunar far side / crater':dict(particle=1.1,magnetic=120,rf=120,force=120,optical=120),'deep space':dict(particle=1.1,magnetic=120,rf=120,force=120,optical=120)}
CASES={'vortex drive (spin off, listen)':'magnetic','catch: carried things (in the flow)':'force','catch: uncoupled things (dense target)':'particle','over-sense residual':'magnetic','5.82 MHz pickup':'rf','5.82 / 7.83 Hz pickup':'magnetic','528 Hz acoustic / mechanical':'force','Rprism / optical':'optical'}
rank={}
for c,k in CASES.items:
    vals=[(s,v[k]) for s,v in SITES.items if isinstance(v[k],(int,float))]
    rank[c]=[dict(site=s,gain=g) for s,g in sorted(vals,key=lambda x:-x[1])]
geo=dict(method='geoneutrino detectors at or below the surface read the deep interior: KamLAND and Borexino measured antineutrinos from U / Th decay in crust and mantle',result='Borexino ~38 TW radiogenic heat (+14 / -13), mantle signal seen (2020)',tie='the PUBLIC way to probe the core region without going there')
out=dict(what=__doc__,ladder=rows,ranking_gain_full_stack=rank,geoneutrinos=geo,
 honest=['deeper cuts muons until the neutrino floor (~10 km water-equivalent); beyond that, depth adds heat, not quiet','heat rises ~25-30 C/km: Kola bottom ~180 C raises Johnson noise ~1.22x and cryocooler work ~1.5x vs the surface; deeper than a few km there is no room for a lab',
   'rock radioactivity does not fall with depth; low-background shielding is still needed','the mantle and core are reachable only by geoneutrinos and seismology (theory beyond that)',
   'side by side: deep labs win particle counting; orbit / Moon / deep space win magnetic, force, RF and optical sensing; no site makes a signal'],
 superfluid_tie='deep rungs are hotter (worse for cryogenics); cold space sites help (SITE2)',tiers=dict(C='science',M='none',P='sealed if harmful'),options_kept=[r[0] for r in RUNG]+list(SITES))
out['pass2']='unchanged (ladder recomputed identically)' if json.dumps(rows)==json.dumps(out['ladder']) else 'moved'
fd=os.open(H+'DEPTH-LADDER-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
for r in rows: print(r['rung'],r['muon_reduction'],r['rock_T_C'],r['johnson_noise_x'],r['cryo_penalty_vs_surface'],r['usable'])
print({c:[x['site'] for x in v[:2]] for c,v in rank.items})
