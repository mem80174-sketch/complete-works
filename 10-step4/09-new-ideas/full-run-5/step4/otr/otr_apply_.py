""":  go: add optical time reflection (OTR) and apply it across all the items where it can serve.
PUBLIC inputs only (Segal, Segev et al., Science 2026-12-03, DOI 10.1126/science.aek6411): ~3 um indium-doped CdO film; order-unity index change (> the ~0.5 air-to-glass gap)
in under one optical cycle (~13 fs in their infrared); part of the wave time-reflects and retraces its exact path with reversed phase, the rest time-refracts forward; both are
frequency-shifted; a slower index change kills the signal exponentially; needs a femtosecond pump. Reflection efficiency and pump energy: PUBLIC-unknown -> the-OPEN (no stand-in).
Placement is ordinal, from these facts only, against the options in each item-sim table that concerns light, paths, lanes, links, converters, sensing, memory hold or traps.
Ties stay ties. Where it does not beat the options it is kept visible, ranked lower. The bare effect is PUBLIC prior art (2026-12-03); the application inside the items is the new part.
Filed items and packets are not changed: for items outside this run the application is listed only."""
import json,os,re
R='/workspace/legal/09-new-ideas/full-run-/'
I=json.load(open(R+'ITEM-SIMS-.json'))['sims']
TI=json.load(open(R+'step4/combine--otr/TIERS-ALL-ITEMS-.json'))
ID=json.load(open(R+'step4/combine--otr/IDDESC-.json'))
OTR='optical time reflection (PUBLIC effect;  application)'
FACT={'retrace':'part of the wave retraces its exact path with reversed phase (PUBLIC)','fwd':'the rest time-refracts forward, direction unchanged (PUBLIC)',
      'shift':'both parts are frequency-shifted (PUBLIC)','fast':'index change in under one optical cycle (~13 fs, PUBLIC); slower change kills it exponentially',
      'pump':'needs a femtosecond pump: an added active stage (PUBLIC)','eff':'reflection efficiency PUBLIC-unknown -> the-OPEN (no stand-in)'}
def place(model,opts,metric):
    m=(model+' '+str(metric)).lower
    if model=='optics' or 'spreading beam' in m:
        low=[o for o in opts if o in ('none',)]
        return {'placement':'ranked lower','vs':'every option of the that narrows the spread' + ('; tie-or-below "none"' if low else ''),'why':'%s; it adds no focusing, and part of the energy goes to the reflected wave (share %s)'%(FACT['fwd'],FACT['eff'])}
    if model=='link' or 'link loss' in m:
        return {'placement':'ranked lower','vs':'all link options of the','why':'not a transmission medium; as an in-line stage it adds loss (amount %s); %s'%(FACT['eff'],FACT['pump'])}
    if model=='sense' or 'path loss' in m:
        return {'placement':'serves beside the light sensing (not instead)','vs':'spectrums/light','why':'%s: an echo returned to its source along the same path; path loss in air/water unchanged; return share %s'%(FACT['retrace'],FACT['eff'])}
    if model in ('throughput','convert036','adc') or 'converter' in m or 'per sample' in m:
        return {'placement':'the-OPEN (not ranked against the converters)','vs':'the converter options','why':'%s and %s; energy per operation needs the pump energy, %s'%(FACT['shift'],FACT['fast'],FACT['eff'])}
    if model in ('media','absorb') or 'transmission' in m:
        return {'placement':'ranked lower or tie (a film added in the medium)','vs':'the medium it sits in','why':'a ~3 um film in the path adds a layer; its transmission %s'%FACT['eff']}
    if model=='layers' or 'escape' in m:
        return {'placement':'serves as one more layer (bounce back / mirrorhouse family)','vs':'bounce backs, mirrorhouses','why':'%s; catch share %s; ties with the bounce-back layers on order (no number)'%(FACT['retrace'],FACT['eff'])}
    if model in ('laser',) or 'intensity' in m:
        return {'placement':'serves beside (pulse timing)','vs':'same time / staggered','why':'%s; %s'%(FACT['fast'],FACT['eff'])}
    if model=='SWEEP':
        return {'placement':'added to the try-all as one more option','vs':'the try-all','why':': apply with all the other stuff; ranked in the linked tables above'}
    if model.startswith('ordinal') and ('beam' in m or 'fidelity' in m):
        return {'placement':'the-OPEN (no ordinal fact decides it)','vs':str(opts),'why':FACT['eff']}
    return None
out={}; listed={}
for sid,s in I.items:
    it=s['serves'][0] if isinstance(s['serves'],list) else s['serves']
    rows=[]
    for i,t in enumerate(s['tables']):
        txt=json.dumps([t.get('line'),t.get('options'),t.get('metric')]).lower
        if not re.search(r'optic|prism|light|laser|photon|memory|crystal|signal|convert|mirror|lens|beam|fiber|pinhole|lane|trap|holdgate|reverse|bounce',txt): continue
        p=place(t['model'],t.get('options',[]),t.get('metric'))
        if p: rows.append({'table':i,'model':t['model'],'his_options':t.get('options'),'metric':t.get('metric'),'P_of_his_options (unchanged)':t.get('pareto_P') or (t.get('rank_groups') or [None])[0],**p})
    if rows: out[it]={'item_sim':sid,'held':s.get('held'),'rows':rows}
# combine: which of all the items the OTR knob pairs with (best partners C/M/P), and keyword roles across all items (application listed only for items outside this run)
roles={'optical items':r'optic|photon|laser|light',"reverse-prism edges":r'prism|reverse','light-trap rooms':r'light.?trap|trap.*light|room','optical memory hold':r'memory|hold.?gate|holdgate',
       'path and lane':r'\blane|\bpath','signal converter':r'convert|signal','crystal unit':r'crystal'}
for k,(t,_) in ID.items:
    hits=[r for r,p in roles.items if re.search(p,t,re.I)]
    if hits and not k.startswith('PUB-'): listed[k]={'title':t[:120],'roles':hits,'in_this_run':k in out}
res={'run':'','rule':__doc__,'public_inputs':FACT,'combine_partners_of_the_OTR_knob (C/M/P best, combine--otr)':TI.get('HOTR-APPLY-T4455U1'),
     'items_in_this_run_with_OTR_placed':out,'all_items_where_a_role_matches (application listed; filed items not changed)':listed,
     'counts':{'items_in_run':len(out),'rows':sum(len(v['rows']) for v in out.values),'his_items_with_a_role':len(listed)}}
s=json.dumps(res,indent=1); fd=os.open(R+'OTR-APPLY-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,s.encode); os.close(fd)
# pass 2: re-run the placement from the same facts and compare
again={sid:[place(t['model'],t.get('options',[]),t.get('metric')) for t in s['tables']] for sid,s in I.items}
print(res['counts'], 'pass2 same:', all(again[v['item_sim']][r['table']]['placement']==r['placement'] for v in out.values for r in v['rows']))
print(sorted(out))
