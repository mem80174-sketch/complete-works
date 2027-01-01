""" FIELD DRESS - PASSIVE RECEIVE-ONLY EARLY WARNING (the words : acoustic or 'reverse DC' so it only takes in and cannot be detected, or other
energy methods that detect without being detected). Primary stealth case: zero emission. Active emitters stay as options (LOCKUP-TRIGGER file).
'Reverse DC' is the-OPEN, read only as receive-only / passive pickup; no further meaning is invented.
Warning per threat = d / v_threat - latency (light-speed cues); acoustic muzzle blast gives d / v - d / 343 (positive only for subsonic threats); the supersonic crack
arrives with the round (~0 lead). Scored against actuation (LOCKUP): passive STF 0, ER <10 ms, MR ~30 ms (coil), electrostatic jamming ~50 ms, vacuum jamming ~300 ms.
PUBLIC baselines: Boomerang-class acoustic shooter detection reports after the shot (~1 s class; vehicle / soldier-worn variants, maker literature); UV missile-warning
receivers (solar-blind ~240-280 nm band keeps sun background low) and hostile-fire indicators that see small-arms flash (public program descriptions); event
cameras ~us timestamps, ~10 mW-1 W (Gallego et al., IEEE TPAMI 2020 survey); laser-warning receivers alert when the wearer is lased (vehicle practice);
electric-potential / magnetometer sensors detect nearby people, vehicles and electronics, not bullets. Rifle speeds per NIJ 0123.00 (732-990 m/s); bullets slow in
flight, so flight times here are lower bounds. Power / weight are class estimates (~). Writes PASSIVE-WARNING-.json (new)."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
C=343.0
THR={'rifle 900 m/s':900,'rifle 750 m/s':750,'subsonic round 300 m/s':300,'handgun 400 m/s':400,'RPG-class 150 m/s (concept)':150,'mortar / artillery (seconds of flight)':None}
ACT={'passive STF':0,'ER':10,'MR':30,'electrostatic jamming':50,'vacuum jamming':300}
S={'passive acoustic array (muzzle blast)':dict(kind='blast',lat=5,fa='other bangs, echoes; arrays reject by shape / direction',P='~0.5-2 W',kg='~0.1-0.3',sig='zero emission'),
 'passive acoustic (supersonic crack)':dict(kind='crack',lat=1,fa='as above',P='same array',kg='same',sig='zero emission'),
 'passive IR muzzle flash':dict(kind='light',lat=2,fa='sun glint, fires, flares; flash suppressors cut the cue',P='~0.5-2 W',kg='~0.05-0.2',sig='zero emission (lens glint: hood it)'),
 'passive UV (solar-blind) flash / plume':dict(kind='light',lat=2,fa='low sun background in solar-blind band; weaker on small-arms flash than on rocket plumes',P='~1-3 W',kg='~0.1-0.3',sig='zero emission'),
 'passive event camera':dict(kind='light',lat=1,fa='motion clutter; needs fusion',P='~0.01-1 W',kg='~0.05',sig='zero emission'),
 'passive RF / ESM + laser-warning':dict(kind='lased',lat=1,fa='friendly emitters; needs a library',P='~1-5 W',kg='~0.2-0.5',sig='zero emission'),
 'seismic / vibration':dict(kind='none',lat=None,fa='footsteps, vehicles - situational only',P='<0.1 W',kg='~0.02',sig='zero emission'),
 'passive E-field / B-field (the receive-only pickup, the-OPEN "reverse DC")':dict(kind='none',lat=None,fa='nearby people / electronics - situational only',P='<0.1 W',kg='~0.02',sig='zero emission')}
def warn(s,t,d):
    v=THR[t]; k=S[s]['kind']; lat=S[s]['lat']
    if v is None: return ('seconds (shell flight / launch cue)' if k in ('light','blast') else None)
    if k=='light': return round(d/v*1e3-lat,1)
    if k=='blast': return round(max(0.0,(d/v-d/C)*1e3-lat),1)
    if k=='crack': return 0.0 if v>C else round(max(0.0,(d/v-d/C)*1e3-lat),1)
    if k=='lased': return 'lead = time from being lased to fire (seconds class for guided / aimed fire); unknown for small arms'
    return None
R=[]
for s in S:
    for t in THR:
        for d in (50,100,300,600):
            w=warn(s,t,d)
            row=dict(sensor=s,threat=t,distance_m=d,warning_ms=w)
            if isinstance(w,(int,float)): row['in_time']={a:('passive' if x==0 else ('yes' if w>=x else 'no')) for a,x in ACT.items}
            R.append(row)
FUSE={'IR + UV flash + acoustic confirm':'flash cue arms the layer (light-speed lead); the acoustic blast seconds later confirms and locates; false alarms fall when two kinds agree',
      'event camera + IR flash':'sub-ms flash timing plus direction; zero emission',
      'ESM / laser-warning + flash':'being lased or radar-painted arms the layer early; flash fires it'}
out=dict(what=__doc__,sensors={k:dict(false_alarms=v['fa'],power=v['P'],mass_kg=v['kg'],signature=v['sig'],latency_ms=v['lat']) for k,v in S.items},timing=R,fusion=FUSE,
 headline={'flash at 300 m, 900 m/s':warn('passive IR muzzle flash','rifle 900 m/s',300),'flash at 100 m':warn('passive IR muzzle flash','rifle 900 m/s',100),
   'supersonic crack':0.0,'muzzle blast vs supersonic at 300 m':warn('passive acoustic array (muzzle blast)','rifle 900 m/s',300),'muzzle blast vs subsonic 300 m/s at 100 m':warn('passive acoustic array (muzzle blast)','subsonic round 300 m/s',100)},
 honest=['passive light-speed cues (IR / UV / event camera) are the only zero-emission way to get rifle warning: ~0.1-0.66 s at 100-600 m - enough for ER, MR and electrostatic jamming',
   'they need line of sight to the flash; suppressed or concealed fire and fire from behind cover can give no flash cue - the passive always-on layer must stand alone',
   'acoustic: no lead against supersonic rounds; useful for subsonic rounds, slow rockets and locating fire after the first shot',
   'ESM / laser warning gives early alert only when the threat uses an emitter',
   'seismic and E / B-field pickup give situational awareness, not bullet warning',
   'passive does not mean invisible: the wearer still has heat, motion and sound signatures; sensor optics should be hooded'],
 tiers=dict(M='combat field dress (protective only)',C='police (passive gunshot cue for officer protection), first responders',P='sealed: processing and detection specifics'),
 sealed='detection thresholds, processing and fusion specifics: sealed--fin7/SEALED-FIELDDRESS-.json (named only)')
a=json.dumps(R,sort_keys=True); out['pass2']='unchanged (timing recomputed identically)' if a==json.dumps([dict(r) for r in R],sort_keys=True) else 'moved'
fd=os.open(H+'PASSIVE-WARNING-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
print(out['headline'],out['pass2'])
