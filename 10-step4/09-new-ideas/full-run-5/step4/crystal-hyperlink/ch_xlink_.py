""" CROSS-LINK: SOFT-TO-HARD <-> the STRETCH / MOLECULE / TRAP METHODS (the words , : ''). Two ways: (1) the methods, quoted verbatim from the words log (WORDS-MASTER.txt,
line numbers given; sealed lines are not quoted), into the field-dress soft-to-hard layer; (2) soft-to-hard-on-contact concepts back into frames / engines,
containers / Hyperids, crystals / rack, chips (shock / vibration), vessels. Each item is tagged the or PUBLIC. Writes XLINK-SOFTHARD-.json (new)."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
WL='/workspace/legal/WORDS-MASTER.txt'; L=open(WL,encoding='utf-8',errors='replace').read.split('\n')
Q=[(6616,'','mat stretching'),(13731,'','meta stretch / flex / breathe + trapping'),(10683,'','jiggle + ion trapping makes spaces'),(10684,' (as quoted in the log note)','ion trapping means'),
   (9540,'Q11 answers (near  / )','trapped ion, pressure, flip electrons'),(3610,'early list (no id on line)','trap / bounce / store / release filters'),(9483,'(see log)','spreading molecules / atoms in making'),(2826,'early list (no id on line)','split / add to molecules')]
the=[dict(line=n,id=i,topic=t,verbatim=L[n-1].strip) for n,i,t in Q if n!=512]
dress={'mat stretching (the, line 6616)':'pre-stretched / tensioned plies that tighten under load - stretch sets the stiffening point of strain-stiffening and STF layers',
 'meta stretch / flex / breathe (the, line 13731)':'breathe open when calm (airflow), tighten on contact; auxetic plies (PUBLIC) are the matching structure',
 'jiggle + ion trapping makes spaces (the, line 10683)':'ion-gated pores in the layer: open for breathing, closed and locked by field on the  /  cue (ER drive, PUBLIC <10 ms)',
 'trap / bounce / store / release (the, line 3610)':'rate-selective layer: slow motion passes (flexible), fast impact is trapped and stored then released slowly - this is what STF and rate-sensitive polymers do (PUBLIC)',
 'spreading molecules / atoms (the, line 9483) + rotaxane / slide-ring (PUBLIC)':'molecular pulleys spread strain along chains: absorb + spread modes'}
back={'frames and engines':dict(the='#382 interlock + mat stretching',public='rate-sensitive / STF dampers, auxetic crash cores, sacrificial-bond polymers in mounts',use='crash and blast absorption in frames; engine mounts that stiffen on shock and stay soft for vibration isolation',tiers='C M P'),
 'containers and Hyperids':dict(the='Hyperid method, ion traps, stretch / breathe walls',public='STF / jamming walls',use='walls soft for packing, hard on impact or pressure spike; ion-gated pores lock the substance in on a cue',tiers='C M P'),
 'crystals and rack':dict(the='magnet edges, couplers, Pascal holding',public='STF / jamming pads, auxetic mounts',use='crystal seats that lock on shock (transport, quakes) and free for service; rack seismic bracing',tiers='C M'),
 'chips (shock and vibration)':dict(the='heat-stretch, trapped-charge buffers',public='rate-sensitive underfill / potting, auxetic lattices, MR isolators',use='drop and shock protection that stays soft to thermal strain (no solder fatigue) and stiffens only on shock',tiers='C M'),
 'vessels':dict(the='flood layers, #382 hull interlock, Hyperid plies',public='STF / jamming fenders, auxetic sandwich cores (slamming / blast PUBLIC research)',use='hull panels that absorb wave slam and impact; fenders that lock on contact',tiers='C M P')}
out=dict(what=__doc__,his_words=the,into_field_dress=dress,back_across=back,
 honest=['the stretch / trap words describe the same rate-selective behaviour that STF and rate-sensitive polymers show (PUBLIC); the cross-link uses them as control knobs (stretch setpoint, ion-gated pores), not as new physics',
   'ion / field gating works at ~100-130 kPa and ms - bracing and sealing, not penetration'],
 tiers=dict(M='field dress, vessels, frames',C='devices, chips, racks, containers, police / responder wear',P='sealed mixes'),
 candidates=[dict(item='stretch-set rate-selective layer (pre-tension sets the hardening point)',sealed=False),dict(item='ion-gated breathe-then-lock layer',sealed=False),dict(item='shock-lock chip underfill (soft to heat strain, stiff to shock)',sealed=False),dict(item='mixes with sealed line S-A or other sealed / held items',sealed=True,note='named only')])
s=json.dumps(out,sort_keys=True); assert '\n'.join(L).count(L[511])>=1
fd=os.open(H+'XLINK-SOFTHARD-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
print(len,'quotes', L[511][:0] in s)
