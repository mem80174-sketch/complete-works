""": inverted architecture (the words Dec 4 2026 evening): the crystal is the housing and the 'rack' is a substance inside it - fluid, gas, gel,
paste, powder, non-stick fluid, light or laser - holding, cooling, linking, converting, moving and measuring the parts that sit inside the crystal(s).
Forms: single, stacks, giant, per-part crystals. Scales: chip, PC, rack, container, wrap, full room, full building (the PPA-16 [0068] spaces and the
PPA-FS-G wall-and-floor rooms; building walked by storeys from the 10 m x 3 m room). Compared with the normal rack and the orb surround.
The reserved liquid-metal paste is a trade secret (named only): it is NOT modelled here; any combo with it goes to the sealed file only.
Inputs: the values, the walks, PUBLIC markers (marked approx). Writes CRYSTAL-HYPERLINK-INVERTED2-.json (new; supersedes INVERTED v1, which counted zero-force holds in a denser-than-silicon paste as holds). No packet."""
import json,math,os,sys,itertools,collections
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_inputs_t4460u as I
J=json.load(open(H+'CRYSTAL-HYPERLINK-.json')); ORB=json.load(open(H+'CRYSTAL-HYPERLINK-ORB-.json'))
g=9.81; EPS0=8.854e-12; C=2.998e8; RHO_SI=2330.0; HS=(3500,12500); K_W=0.6
A4=5773e-6; W4=3600.0; WID=math.sqrt(5773)   # the 4P area, power; hex-equivalent width mm
# substance: rho kg/m3, k W/mK, cp J/kgK, n, eps_r, absorption dB/mm at (850,1310,1550) (None = low, value not set here), conductivity class, aging class, service class, hold-by-yield (Pa band or None), state, source
SUB={
 'lightly gelled water (the gel)':dict(rho=1000,k=0.60,cp=4180,n=1.333,er=80,abs=(0.0187,0.63,3.5),cond=1,aging=2,serv=0,yld=(10,1000),state='gel',src='the'),
 'water flow (the plumbing flood / empty)':dict(rho=1000,k=0.60,cp=4180,n=1.333,er=80,abs=(0.0187,0.63,3.5),cond=1,aging=2,serv=2,yld=None,state='fluid',src='the'),
 'dielectric coolant (the PN-9A)':dict(rho=1500,k=0.06,cp=1100,n=1.27,er=1.9,abs=None,cond=0,aging=1,serv=2,yld=None,state='fluid',src='the'),
 'oil (the-named)':dict(rho=850,k=0.13,cp=1900,n=1.47,er=2.1,abs=None,cond=0,aging=0,serv=2,yld=None,state='fluid',src='the'),
 'non-stick fluid (perfluorinated, PUBLIC family)':dict(rho=1850,k=0.065,cp=1100,n=1.29,er=1.9,abs=None,cond=0,aging=0,serv=3,yld=None,state='fluid',src='PUBLIC approx'),
 'silicone gel (the-named)':dict(rho=980,k=0.18,cp=1500,n=1.40,er=2.7,abs=None,cond=0,aging=0,serv=0,yld=(10,1000),state='gel',src='the'),
 'thermal paste (PUBLIC family)':dict(rho=2500,k=4.0,cp=800,n=None,er=None,abs='opaque',cond=0,aging=1,serv=0,yld=(100,5000),state='paste',src='PUBLIC approx'),
 'powder (hBN, PUBLIC family)':dict(rho=600,k=0.5,cp=800,n=None,er=None,abs='opaque (scatters)',cond=0,aging=1,serv=1,yld='jams when packed',state='powder',src='PUBLIC approx'),
 'gas: air (PUBLIC)':dict(rho=1.2,k=0.026,cp=1005,n=1.0003,er=1.0,abs=(0,0,0),cond=0,aging=0,serv=3,yld=None,state='gas',src='PUBLIC'),
 'gas: helium (PUBLIC)':dict(rho=0.166,k=0.15,cp=5193,n=1.00003,er=1.0,abs=(0,0,0),cond=0,aging=1,serv=2,yld=None,state='gas',src='PUBLIC'),
 'light / laser as the rack (the light, laser, prisms, holdgate, PIN)':dict(rho=0,k=0,cp=0,n=1.0,er=1.0,abs=(0,0,0),cond=0,aging=0,serv=3,yld=None,state='light',src='the')}
BREAK={'gas: air (PUBLIC)':3e6,'gas: helium (PUBLIC)':1e6,'oil (the-named)':10e6,'dielectric coolant (the PN-9A)':15e6,'non-stick fluid (perfluorinated, PUBLIC family)':15e6,'silicone gel (the-named)':15e6}   # PUBLIC approx breakdown fields V/m
FORCES=['magnetic (the magnet edges / altermagnetic hold)','ion / polarization (the gel actuator)','optical pressure / trapping (the light, laser)','flow (the flood / empty plumbing)',
        'acoustic (the acoustic / vibration pocket arrays)','thermal (convection)','mechanical: holdgate / latch / prism seat / PIN catch','substance yield / jamming / buoyancy (no active force)']
T_WALK=[WID/8,WID/4,WID/2,WID]   # part thickness from the h/w walk (cube layout = 1)
def p_req(sub,t_mm): return max(0.0,(RHO_SI-SUB[sub]['rho'])*g*t_mm/1000)
def force_cap(sub,f):
    s=SUB[sub]
    if f.startswith('magnetic'): return (1.3**2/(2*4e-7*math.pi),'B^2/2mu0 at NdFeB 1.3 T (PUBLIC) contact; falls with gap; stray field flagged near PIN / altermagnetic parts')
    if f.startswith('ion'):
        if s['state'] in ('light','powder','paste') or s['er'] is None: return (0.0,'no polar medium')
        if s['cond']>=1: V=1.23; return (s['er']*EPS0*(V/1e-6)**2/2,'eps E^2/2 at 1.23 V (electrolysis, PUBLIC) over 1 um')
        E=BREAK.get(sub); return ((s['er']*EPS0*E*E/2) if E else 0.0,'eps E^2/2 at PUBLIC approx breakdown field (upper bound)')
    if f.startswith('optical'): return (None,'P/c: needs P = F c / 2 (reflecting) - see optical_power_needed')
    if f.startswith('flow'):
        if s['state'] not in ('fluid','gas'): return (0.0,'not a flowing medium')
        v=2.0 if s['state']=='fluid' else 20.0; return (0.5*s['rho']*v*v,'dynamic pressure at %.0f m/s (PUBLIC typical upper flow)'%v)
    if f.startswith('acoustic'):
        if s['state']=='light': return (0.0,'no medium')
        if s['state'] in ('fluid','gel'): pa=1e5; c=1480 if 'water' in sub else 1000
        elif s['state']=='gas': pa=5e3; c=343 if 'air' in sub else 1007
        else: return (0.0,'damped (paste / powder)')
        return (pa*pa/(2*max(s['rho'],0.1)*c*c),'radiation pressure p^2/(2 rho c^2) at %.0f Pa amplitude (liquid: cavitation ~1 atm; gas: ~165 dB) PUBLIC'%pa)
    if f.startswith('thermal'): return (0.0,'convection moves heat and substance, not a hold')
    if f.startswith('mechanical'): return (float('inf'),'contact hold (same as a rack seat)')
    if f.startswith('substance'):
        y=s['yld']
        if isinstance(y,tuple): return (y[0],'yield stress band %s Pa (PUBLIC approx; worst end used)'%(y,))
        if isinstance(y,str): return (float('inf'),'packed powder jams (friction hold); fluidizes when flowed')
        return (0.0,'no yield; buoyancy only (already in p_req)')
def heat(sub,f):
    s=SUB[sub]
    if s['state']=='light': return dict(h=None,dT=None,note='light carries no heat out; it adds heat (absorbed share)')
    if s['state'] in ('fluid','gas') and (f.startswith('flow') or f.startswith('thermal')):
        hh=[x*s['k']/K_W for x in HS]; note='the hs range scaled by k / k_water (same geometry, laminar Nu - PUBLIC scaling)'
        if f.startswith('thermal'): hh=[x/10 for x in hh]; note+='; natural convection taken as 1/10 of forced (PUBLIC order)'
    else:
        hh=[s['k']/1e-3,s['k']/1e-4]; note='conduction across a 1 mm / 0.1 mm layer to the crystal wall'
    return dict(h=[round(x,1) for x in hh],dT=[round(W4/(2*A4*x),1) for x in hh],note=note)
def optical(sub):
    s=SUB[sub]
    if isinstance(s['abs'],str): return dict(path='blocked',dB_per_mm=s['abs'])
    if s['abs'] is None: return dict(path='open (low loss; value not set here)',dB_per_mm=None,fresnel_si=round(((3.48-(s['n'] or 1))/(3.48+(s['n'] or 1)))**2,4))
    return dict(path='open',dB_per_mm=dict(zip((850,1310,1550),s['abs'])),fresnel_si=round(((3.48-s['n'])/(3.48+s['n']))**2,4))
def conv_sense(sub):
    s=SUB[sub]; conv=[]; sense=['thermal']
    o=optical(sub)
    if o['path']!='blocked': conv.append('optical -> electric (the PIN catch)'); sense.append('optical (the PIN / prism)')
    if s['state'] in ('gel','fluid') and (s['er'] or 0)>10: conv.append('ion / electrokinetic (the gel actuator)')
    if s['state'] in ('fluid','gas'): conv.append('heat -> flow (convection / the plumbing)'); sense.append('flow / pressure')
    conv.append('magnetic induction (the magnet edges)')
    if s['er'] and abs(s['er']-11.7)>1: sense.append('capacitive (eps contrast vs silicon)')
    if s['state']=='light': conv=['optical -> electric (the PIN catch)','optical pressure (tiny)']; sense=['optical (the PIN / prism)']
    return conv,sense
def per_sub:
    out={}
    for sub in SUB:
        rows=[]
        for f in FORCES:
            cap,why=force_cap(sub,f)
            holds=[]
            for t in T_WALK:
                pr=p_req(sub,t)
                if cap is None:
                    P=pr*A4*C/2; holds.append(dict(t_mm=round(t,2),p_req_Pa=round(pr,1),optical_power_needed_W=round(P,1),holds=False if P>1e6 else 'the-OPEN power'))
                else: holds.append(dict(t_mm=round(t,2),p_req_Pa=round(pr,1),cap_Pa=(round(cap,2) if math.isfinite(cap) else 'contact'),holds=('buoyant: substance denser than silicon, no force needed' if pr==0 else bool(cap>=pr))))
            rows.append(dict(force=f,why=why,hold_walk=holds,heat=heat(sub,f)))
        conv,sense=conv_sense(sub); s=SUB[sub]
        out[sub]=dict(src=s['src'],state=s['state'],forces=rows,optical=optical(sub),conversion=conv,sensing=sense,aging_class=s['aging'],leak_conductivity_class=s['cond'],service_class=s['serv'])
    return out
# ---------------- scales (the spaces; building walked by storeys from the room)
SCALES={'chip (one crystal cavity)':dict(V=(A4*WID/1000),h=WID/1000,src='the 4P area x cube height'),
 'PC (desktop)':dict(V=0.05,h=0.45,src='PUBLIC desktop tower ~50 L marker; PC circuit 1,440 W PUBLIC'),
 'rack (one 42U cabinet space, the)':dict(V=I.SPACES['one 42U rack cabinet space'][1],h=2.0,src='the PPA-16 [0068] mid'),
 'container (40-ft HC, the)':dict(V=I.SPACES['40-ft high-cube container'][1],h=2.39,src='the PPA-16 [0068] mid; 2.39 m PUBLIC HC inside height'),
 'wrap (round case r 1.2 m, per m, the)':dict(V=I.SPACES['rack wrap: round case r=1.2 m, ring sectors, per m'][1],h=2.4,src='the'),
 'full room (10 m x 3 m, per m, the PPA-FS-G / PPA-16)':dict(V=I.SPACES['open room 10x3 m, per m'][1],h=3.0,src='the'),
}
FLOOR={'office live load (IBC 50 psf, PUBLIC)':2.4e3,'data-centre floor (150-250 psf, PUBLIC)':(7.2e3,12.0e3)}
def scale_rows:
    out=[]
    for sub,s in SUB.items:
        for sc,v in SCALES.items:
            m=s['rho']*v['V']; load=s['rho']*g*v['h']
            out.append(dict(substance=sub,scale=sc,fill_mass_kg=round(m,3),floor_load_kPa=round(load/1e3,2),over_dc_floor=load>12e3,over_office=load>2.4e3,
                            heat_capacity_MJ_per_K=round(s['rho']*s['cp']*v['V']/1e6,4)))
        # building: storeys of the room stacked, walked x2; loads accumulate on the ground slab / columns
        n=1
        while n<=64:
            load=n*s['rho']*g*3.0
            out.append(dict(substance=sub,scale='full building: %d storeys of the 10 m x 3 m room'%n,floor_load_each_storey_kPa=round(s['rho']*g*3.0/1e3,2),column_load_per_m2_kPa=round(load/1e3,1),
                            over_dc_floor=s['rho']*g*3.0>12e3))
            if s['rho']*g*3.0>12e3 and n>=2: out[-1]['end']='structural: each filled storey already exceeds the PUBLIC data-centre floor rating; upper storeys need tank-grade structure (the-OPEN)'; break
            n*=2
    return out
def compare:
    of=ORB['best_full_surround']
    return {'normal rack (parts and crystals in a rack, the PN-9A cooling)':dict(hold='contact seat (holds every part)',heat='the hs 3,500-12,500 W/m2K at the faces',optical='the in-crystal optics',service='swap per unit',containment='rack doors'),
            'orb surround (the orb)':dict(hold='contact seats on the shell',heat='the hs at the parts; orb waste heat at the centre',optical='rack-level delivery %.4f (capsule room, a=1)'%of['with_his_reflectors']['capsule room']['1.0'],service='swap per part on the shell',containment='full 4 pi closed'),
            'inverted (crystal houses, substance is the rack)':dict(hold='see forces: only contact, magnetic, packed powder and paste/gel yield (worst end varies) hold a silicon part against gravity; optical, acoustic, ion and flow fall short for macroscopic parts',heat='per substance (flowing liquid best, gas and light worst)',optical='open in gases, oils, non-stick fluid, silicone gel; water absorbs strongly at 1310/1550 nm',service='per substance class',containment='the crystal is the enclosure (light/laser rack is closed by construction)')}
def main:
    P=per_sub; S=scale_rows
    # rank per substance (best force that holds the cube part, its heat, optical, service) - exact ties kept
    rank=[]
    for sub,v in P.items:
        hold_full=[r['force'] for r in v['forces'] if r['hold_walk'][-1]['holds'] is True]
        hold_thin=[r['force'] for r in v['forces'] if r['hold_walk'][0]['holds'] is True]
        best_dT=min([min(r['heat']['dT']) for r in v['forces'] if r['heat'].get('dT')] or [None]) if any(r['heat'].get('dT') for r in v['forces']) else None
        rank.append(dict(substance=sub,forces_holding_cube_part=hold_full,forces_holding_thin_part=hold_thin,best_dT_K_4P=best_dT,optical=v['optical']['path'],conversion_n=len(v['conversion']),sensing_n=len(v['sensing']),aging=v['aging_class'],leak=v['leak_conductivity_class'],service=v['service_class']))
    def vec(r): return (len([f for f in r['forces_holding_cube_part'] if not f.startswith('mechanical')]),-(r['best_dT_K_4P'] if r['best_dT_K_4P'] is not None else 1e9),1 if r['optical']!='blocked' else 0,r['conversion_n'],r['sensing_n'],-r['aging'],-r['leak'],r['service'])
    front=[];pr={}
    for a in rank:
        dom=[b['substance'] for b in rank if b is not a and all(x>=y for x,y in zip(vec(b),vec(a))) and any(x>y for x,y in zip(vec(b),vec(a)))]
        if dom: pr[a['substance']]='dominated on (non-contact holds, dT, optical path, conversion, sensing, aging, leak, service) by '+', '.join(dom)
        else: front.append(a['substance'])
    forms={'single':'parts sit in one crystal cavity filled with the substance; the crystal wall is the enclosure',
           'stacks':'each crystal of the stack its own filled cavity; substance links across joints (fluids/gas/light pass through ports; gel/paste/powder do not flow across)',
           'giant':'one cavity; monolithic giant stops at the yield walk (mid 0.0039 at 231 mm) so room-scale housings are built from joined, pre-tested crystal tiles',
           'per-part crystals':'each role crystal houses its parts in its own substance (HBM in an insulating fluid, GPU in flowing liquid, optics in a clear gas / light) - roles can use different substances'}
    out={'what':'inverted architecture: crystal housing, substance rack','substances':P,'ranking_rows':rank,'front':front,'pruned':pr,'forms':forms,'scales':S,'compare':compare,
      'verdicts':{'hold':'against gravity only contact seats, magnets (hundreds of kPa at contact), packed powder, and paste / gel yield (upper end) hold a silicon part; optical pressure needs megawatt-to-gigawatt power for a cube part (physical end), acoustic and ion pressures are tens to hundreds of Pa, flow pressure holds thin parts only in dense fast liquids',
        'heat':'flowing water ties the normal rack (same the hs); dielectric / oil / non-stick fluids lose by their k ratio; gas loses by ~20x; paste conduction is strong only across thin layers; light adds heat',
        'optical':'oils, silicone gel, non-stick fluid and gases keep the light path open; water absorbs ~3.5 dB/mm at 1550 nm (PUBLIC) so water-filled crystals need 850 nm-class light or guided paths',
        'scale':'liquid, gel, paste or powder filling a 3 m room exceeds the PUBLIC data-centre floor rating per storey -> on-grade only or tank-grade structure (the-OPEN); gas and light have no fill load and scale to a building; the walk stops at power / cooling (the-OPEN) for every substance',
        'vs normal rack and orb':'the inverted form wins on enclosure (crystal is the case), optical sealing (light rack) and per-role substances; it loses on hold for non-contact forces and on service for gel/paste; it ties the rack on heat only with flowing water'}}
    return out
if __name__=='__main__':
    o=main; o2=main
    o['pass2']={'result':'unchanged' if json.dumps(o,sort_keys=True,default=str)==json.dumps(o2,sort_keys=True,default=str) else 'moved','what':'full re-run of every substance x force x thickness walk, scale and building walk'}
    fd=os.open(H+'CRYSTAL-HYPERLINK-INVERTED2-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(o,indent=0,default=str).encode); os.close(fd)
    print(o['pass2']['result']); print('front',o['front']); print(json.dumps(o['pruned'])[:900])
    for r in o['ranking_rows']: print(r['substance'][:30],r['forces_holding_cube_part'],r['best_dT_K_4P'])
    print([ (r['substance'][:12],r['scale'][:22],r.get('column_load_per_m2_kPa'),r.get('end','')[:20]) for r in o['scales'] if 'building' in r['scale'] and 'water flow' in r['substance']])
