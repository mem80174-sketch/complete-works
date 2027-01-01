""" FIELD DRESS - PRESSURE LOCK-UP LAYER + EARLY-WARNING TRIGGER (the words : clothes that react to pressure and lock up super strong; a simple
fast range-finding device (radio, laser, sound, IR, UV) alerts the uniform to harden before impact). Protective only.
(A) lock-up layers: passive STF / non-Newtonian; active ER / MR fluids and elastomers; granular / laminar jamming; the ion / polarisation methods, magnet edges,
couplers; Hyperid helix-twist plies; #382 meteorite interlock. (B) trigger sensors: mm-wave radar, lidar / laser, acoustic, IR, UV; passive vs active; fusion.
Timing: warning = range / threat speed - sensor latency, compared with each layer's actuation time. Muzzle-flash (IR / UV) detection is passive: light arrives at once,
so the warning is the projectile's flight time over the shooter distance.
PUBLIC numbers: NIJ 0123.00 rifle reference velocities 732-990 m/s; handgun ~350-450 m/s (NIJ HG class, approx.); fragments ~1,000-2,000 m/s near source (order);
supersonic bullet shock arrives with the bullet (acoustic gives no warning against supersonic rounds; muzzle blast arrives after); STF-Kevlar (ARL / U. Delaware,
Lee, Wetzel & Wagner 2003): passive, thickens at impact strain rates (us); giant ER 130 kPa at 5 kV/mm, <10 ms (Nature Materials 2, 727, 2003); MR fluid ms-class,
coil-limited 10-100 ms (approx.); vacuum / granular jamming ~0.1-1 s, electrostatic layer jamming ~10-100 ms (soft-robotics literature, approx.); motorcycle airbag
vests detect in ~tens of ms (approx.); vehicle active protection (e.g. Trophy) is cited only as a concept: radar cue -> act within the flight time of slow (~100-300 m/s)
rockets. Writes LOCKUP-TRIGGER-.json (new). Advanced / sensitive results sealed."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
THREAT={'rifle 900 m/s':900,'rifle 700 m/s':700,'rifle 1000 m/s':1000,'handgun 400 m/s':400,'fragment 1500 m/s':1500,'blast front ~600 m/s near field':600,'RPG-class rocket ~150 m/s (concept only)':150,'blunt / fall 10 m/s':10}
SENS={'mm-wave radar (active)':dict(range_m=(3,10,30),lat_ms=1.0,power_W='~1-5',emits=True),
      'lidar / laser (active)':dict(range_m=(3,10,30),lat_ms=0.5,power_W='~5-15',emits=True),
      'acoustic (passive)':dict(range_m=(10,100),lat_ms=None,power_W='<0.5',emits=False),
      'IR / UV muzzle-flash or launch-flash (passive)':dict(range_m=(50,100,300,600),lat_ms=2.0,power_W='~1-3',emits=False),
      'IMU / fall sense (passive)':dict(range_m=(0,),lat_ms=20.0,power_W='<0.1',emits=False),
      'fusion: IR/UV flash + mm-wave confirm':dict(range_m=(50,100,300),lat_ms=3.0,power_W='~3-8 (radar only on flash)',emits='only after a flash cue')}
ACT={'passive STF / non-Newtonian':0.0,'giant ER fluid (<10 ms)':10.0,'ER elastomer (~ER fluid)':10.0,'MR fluid / elastomer (coil-limited)':30.0,'electrostatic layer jamming':50.0,'vacuum / granular jamming':300.0}
def rows:
    out=[]
    for s,v in SENS.items:
        for t,sp in THREAT.items:
            if s.startswith('IMU') and not t.startswith('blunt'): continue
            for R in v['range_m']:
                if s.startswith('acoustic'):
                    w=0.0 if sp>343 else R/sp-R/343 if R/sp>R/343 else 0.0; w*=1e3; note='supersonic: shock arrives with the round - no warning' if sp>343 else 'sound outruns slow threat'
                elif s.startswith('IMU'): w=150.0-v['lat_ms']; note='fall: ~150 ms of free fall / tumble before impact (approx.)'
                else: w=R/sp*1e3-v['lat_ms']; note=''
                ok={a:('passive - no trigger needed' if at==0 else ('in time' if w>=at else 'too late')) for a,at in ACT.items}
                out.append(dict(sensor=s,threat=t,range_m=R,warning_ms=round(max(w,0),2),actuation=ok,note=note))
    return out
def power:
    ER=dict(area_m2=0.5,field_kV_mm=5,gap_mm=1,current_uA_cm2=(1,10))
    p=[round(j*1e-6*1e4*ER['area_m2']*ER['field_kV_mm']*1e3*ER['gap_mm'],1) for j in ER['current_uA_cm2']]
    return dict(ER_hold_W=p,ER_J_per_100ms=[round(x*0.1,1) for x in p],MR_hold_W='~tens-hundreds (coil I^2R, approx.)',sensing_W={k:v['power_W'] for k,v in SENS.items},
                battery='Li-ion ~150-250 Wh/kg (PUBLIC cell class): sensing at ~3-8 W runs ~20-50 h per kg; each ER lock-up costs ~J - triggers are cheap, continuous holds are not')
R=rows
summ={}
for r in R:
    if r['sensor'].startswith('IMU'): continue
    k=(r['sensor'],r['threat']); best=max([x for x in R if (x['sensor'],x['threat'])==k],key=lambda x:x['warning_ms'])
    summ['%s | %s'%k]=dict(max_warning_ms=best['warning_ms'],at_range_m=best['range_m'],ER_in_time=best['actuation']['giant ER fluid (<10 ms)'],MR_in_time=best['actuation']['MR fluid / elastomer (coil-limited)'],jamming_in_time=best['actuation']['vacuum / granular jamming'])
out=dict(what=__doc__,timing=R,best_case=summ,power=power,
 honest=['passive STF needs no trigger and is always in time; it is the base layer',
  'active radar / lidar on the body: 10 m against a 900 m/s round gives ~10 ms - ER only just, MR and jamming too late; body-worn radar range on a bullet is short and uncertain',
  'passive IR / UV muzzle-flash cue is the best trigger for rifle fire: 100-600 m gives ~100-650 ms, enough for ER, MR and electrostatic jamming; it needs line of sight to the flash and cannot tell if the round is aimed at the wearer - harden all of it',
  'acoustic gives no warning against supersonic rounds or fragments; it helps for slow threats and for locating fire after the fact',
  'fragments and blast close to the wearer leave ~1-10 ms: only passive STF / always-on layers are in time',
  'falls / vehicle crashes: IMU cue (airbag-vest class) gives ~100 ms - ER / MR / electrostatic jamming all in time',
  'hardening does not stop rifle rounds: ER / MR lock at ~100-130 kPa, far below bullet contact pressures - plates still stop the round; the lock-up layer cuts blunt trauma, spreads load, braces joints and helps against fragments and falls'],
 signature='active emitters (radar, lidar) can reveal the wearer: default to passive IR / UV / acoustic / IMU; turn the emitter on only after a passive cue, short and low power (fusion row)',
 hyperid_interlock='Hyperid helix-twist plies and #382 interlock give always-on toughness (crack twisting / deflection) with no trigger - they pair with STF as the passive base',
 his_methods='ion / polarisation = ER drive; magnet edges / couplers = MR drive and quick-release; capacitive node shell = hit and pressure map that also arms the layer',
 public_concept='vehicle active protection (Trophy-class): cue by radar, act within the flight time of slow rockets - cited for timing only',
 tiers=dict(M='combat field dress',C='police (handgun / rifle trauma, riot blunt impact), first responders (falls, crush, blast near-field)',P='sealed best mixes and detection details'),
 options_kept=list(ACT)+list(SENS),
 candidates=[dict(item='passive-cued lock-up uniform: IR / UV flash cue -> ER / MR / electrostatic lock, STF + Hyperid / #382 passive base',sealed=False),dict(item='detection / processing specifics and secret-material lock-up mixes',sealed=True,note='named only')])
a=json.dumps(rows,sort_keys=True); out['pass2']='unchanged (timing table recomputed identically)' if a==json.dumps(R,sort_keys=True) else 'moved'
fd=os.open(H+'LOCKUP-TRIGGER-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
for k,v in summ.items:
    if any(w in k for w in ('rifle 900','fragment','blast','RPG')): print(k,v)
print(out['power']['ER_hold_W'],out['power']['ER_J_per_100ms'],out['pass2'])
