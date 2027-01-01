import json, csv, re, os, collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W=json.load(open('private/words_raw.json'))
M={
'':('golden ratio in designs','timing.py'),'':('golden ratio and pi','timing.py'),'':('golden ratio','timing.py'),'':('golden ratio typo fix','timing.py'),
'':('360 degree pin-periscope probe','probe.py v4_pullup tomography; v1_tracer angles'),
'':('ionizing core, noise-weakening material, heat conversion','partners.py 021, 088'),
'':('radio waves','probe.py v7_entangle focus_spot'),'':('capsule dots','probe.py v6_tags'),
'':('offset electron tracer with software back-tracing','probe.py v1_tracer'),
'':('trace back from larger probes, shoot back, third hit','probe.py v1_tracer'),
'':('shoot back, amplifier capsule, echo and after-image','probe.py v1_tracer; v2_echo; v4_pullup'),
'':('echo, prism split, light knot, enclosing crystals, fluid computer, charge-flip dots, pencil repeat','probe.py v2_echo; v3_hyperid; v6_tags'),
'':('fluid computer triggers at small scale','probe.py v3_hyperid in_medium_scale'),
'':('measuring inside the fluid','probe.py v3_hyperid'),'':('fluid computer as trigger and measurer','probe.py v3_hyperid'),
'':('fluid computer needs only power','probe.py v3_hyperid'),'':('fluid all-in-one with earlier held work','partners.py 014, 015'),
'':('hybrid eye tongue nose ear','probe.py v3_hyperid fusion'),'':('single cells and photosynthesis','probe.py v3_hyperid bio'),
'':('tongue sensor built into the fluid','probe.py v3_hyperid fusion'),'':('micro microscope recorder, record every way','probe.py v3_hyperid; v4_pullup'),
'':('pull signal up to picometers','probe.py v4_pullup'),'':('retrace mirror shifts into a plot','probe.py v4_pullup tomo'),
'':('staged cone bridge','probe.py v5_cone'),'':('sideways fan-out at the tip','probe.py v5_cone fanout'),
'':('max ceiling loops','system.py search'),'':('finish all tests','run_all.sh'),
'':('noise, heat and cooling items','system.py features; partners.py 020, 088, 095'),
'':('trapping to cut heat','system.py trap; partners.py 042'),'':('HoldGate and LightGate','partners.py 001, 018; probe.py v5_cone'),
'':('magnifying layers on the taper','probe.py v5_cone demag'),'':('LightGate is the light HoldGate','partners.py 018'),
'':('LightGate catch and refire','probe.py v5_cone lightgate'),'':('try it all','system.py search'),
'':('glowing or reflective tags with echo and radar','probe.py v6_tags'),'':('echo back to electron level','probe.py v6_tags; v2_echo'),
'':('stack smalls and measure the difference','probe.py v6_tags stack'),'':('braille-like raised stack','probe.py v6_tags stack'),
'':('1.6 atto wobble','probe.py validation energy_for_1.6am'),
'':('quantum chain link','partners.py N4'),'':('quantum chain link to measure attos','partners.py N4; probe.py v7_entangle'),
'':('entanglement and reverse entanglement readout','probe.py v7_entangle'),'':('entanglement with echo and tip spread','system.py search; probe.py v7_entangle'),
'':('strange metal and after-image','probe.py v7_entangle strange_metal; v2_echo averaging'),
'':('breakable insert detector','probe.py v7_entangle insert_grain'),
'':('3D golden-ratio timing of place, size, rate, formation, shape','timing.py routes, place3d, spacetime, sized_overlap'),
'':('set energy and momentum','probe.py v1_tracer'),'':('read one and entangle the other','probe.py v7_entangle epr'),
'':('measure momentum first','probe.py v7_entangle qnd'),'':('measurement that does not interfere','probe.py v7_entangle qnd; timing.py tap'),
'':('long and short split path','timing.py split'),
'':('waves help atto','probe.py v7_entangle focus_spot'),'':('make the things work together','system.py search'),
'':('invisible-ink coated ceramic with timings','probe.py v8_ceramic'),'':('projector or old TV under ceramic','probe.py v8_ceramic; partners.py 145'),
'':('stacking and shifting image layers','probe.py v8_ceramic shifted_stack'),
'':('all recent additions for attos','system.py search'),'':('projection, TV, stacked twisted images together','probe.py v8_ceramic; system.py structure'),
'':('thin ceramic chip, light below, heat and cold','probe.py v8_ceramic; system.py structure_T'),
'':('find and measure attos','system.py'),'':('without colliders','probe.py v1_tracer accelerator_length'),
'':('map more than a dot','system.py structure; probe.py v4_pullup tomo'),'':('map the atto level','system.py structure'),
'':('measure mass, density, surroundings, other waves','probe.py v3_hyperid fusion; v7_entangle; private model'),
'':('uses of the wave split path','timing.py split'),'':('accepted split-path uses','timing.py split'),
'':('counter waves and tsunamis','timing.py rows; partners.py 089, 096'),
'':('chaos and golden ratio checks','timing.py predictable'),'':('golden chaos fib','timing.py'),
'':('chaos golden fib in noise walls','partners.py 084; timing.py cancel'),'':('chaos golden fib','timing.py'),
'':('golden chaos fib mobius','timing.py'),'':('chaos golden fib mobius together','timing.py'),
'':('include fib golden mobius chaos','timing.py'),'':('include them','timing.py'),
'':('prism bounce or long short split for timing','timing.py split'),'':('prism angles to hit correct sensors','probe.py v2_echo colors'),
'':('gate timing with varied speeds, sizes, shapes','timing.py sized_overlap'),'':('timing so spreads do not overlap, HoldGate store','timing.py routes; partners.py 001'),
'':('fading capsule timing','partners.py 142'),'':('golden or Fibonacci loop sizes','timing.py branch_ident'),
'':('golden vs Fibonacci loop combos','timing.py growing'),'':('better than golden','timing.py growing'),
'':('3+ eyes with echo, radio, prism, old TV','partners.py 026'),'':('cone and many-sided sensing shell','partners.py 026; probe.py v5_cone'),
'':('stacked diamond eyes with split path and timing','partners.py 026; timing.py split'),
'':('chaos golden fib in overhaul','timing.py'),'':('chaos golden fib on layers','timing.py'),'':('chaos golden fib for amplifier','timing.py predictable'),
'':('pattern coating where light leaks','partners.py 045'),'':('fading capsule dots timed','partners.py 142'),
'':('split path, prism, 3D photonic','partners.py 037; timing.py split'),'':('golden chaos fib mobius braid','owed: rebar braid is a structural use'),
'':('golden mobius chaos fib prime packing','partners.py 029'),'':('fan timing','partners.py 039'),
'':('golden and Fibonacci curves to measure gaps','timing.py coverage'),'':('echo chambers for all waves','probe.py v2_echo'),
'':('golden ratio as a tuner','timing.py'),'':('Syldrun does timing','partners.py 006, 046'),
'':('ceramic material matters','probe.py v8_ceramic'),'':('heat excites, cold calms','probe.py v8_ceramic atom_vibration'),
'':('GEM','partners.py 016'),'':('cheap gel carrier','partners.py 016'),
}
rules=[
 (r'attorney|golden triangle|timing out|i.m golden|you.re golden|echoing|echoed|cosmic entanglement','not modeled: unrelated use of the word'),
 (r'golden|fibonacci|\bfib\b|mobius|möbius','timing.py'),
 (r'\batto|\bpico|femto|quark|collider','probe.py v1_tracer'),
 (r'entangle','probe.py v7_entangle'),
 (r'knot','probe.py v2_echo knot_loops'),
 (r'prism','probe.py v2_echo colors'),
 (r'split path|long short','timing.py split'),
 (r'echo','probe.py v2_echo'),
 (r'ceramic','probe.py v8_ceramic'),
 (r'projector','probe.py v8_ceramic'),
 (r'microscope|\bprobe|interferom|periscope','probe.py v5_cone'),
 (r'timing','timing.py'),
 (r'electron','probe.py v1_tracer'),
]
out=[];cnt=collections.Counter
for o in W:
    t=o['text']; i=o['id']
    if i in M: idea,where=M[i]
    else:
        idea=None
        for pat,wh in rules:
            m=re.search(pat,t,re.I)
            if m:
                idea=m.group(0).lower+' mention'; where=wh; break
        if idea is None:
            body=re.sub(r'https?://\S+','',t).strip
            if not body: idea,where='link only','not modeled: link with no stated design'
            elif o['cat'] in ('invention idea','design change/fix'): idea,where='nearby design for '+o['inv'][:40],'screened through combination-screen.csv'
            else: idea,where='process or chat','not modeled: process, status or chat'
        elif where.startswith(('timing','probe')) and o['why']=='keyword' and o['cat'] not in ('invention idea','design change/fix','instruction'):
            pass
    if i not in M and o['kind']!='message': idea,where='card or attachment','not modeled: card or attachment about other work'
    elif i not in M and o['why']=='keyword' and where.startswith('probe.py v1') and idea.startswith('electron'):
        where='not modeled: electrons in another device'
    elif i not in M and o['why']=='keyword' and idea.startswith('prism') and o['inv'].startswith('1 '):
        where='partners.py 001, 008 (prism light paths)'
    elif i not in M and o['why']=='keyword' and idea.startswith('ceramic'):
        where='partners.py 122 (ceramic material)'
    elif i not in M and o['why']=='keyword' and idea.startswith('projector'):
        where='partners.py 040, 128 (projector timing)'
    elif i not in M and o['why']=='keyword' and idea.startswith('timing'):
        where='timing.py (timing in another device, same scheduler test)'
    if '183' in o['inv'] and i not in M: idea='private science note'
    cnt[where.split(':')[0].split(' ')[0]]+=1
    out.append(dict(id=i,idea=idea,where_modeled_or_why_not=where,source=o['why'],time_pt=o['time']))
with open('WORDS-USED.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader; w.writerows(out)
print(len(out),cnt)
