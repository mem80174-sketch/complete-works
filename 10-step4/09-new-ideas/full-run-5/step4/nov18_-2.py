""" Nov 18 worst / middle / best: no spread is left as a question. Each paper value is classed from its own source context:
(a) a design quantity of this item -> walked from the value (start-here) over try-all, using PUBLIC physics named in the row; (b) not a design quantity of this item
(filing fee, inventorship / coverage statement, a value of another row or an optional packet value) -> kept as a record, not spread. Item W/M/B is then taken from the
executed item sim (ITEM-SIMS-.json): per table worst group, middle (median of the walked values) and best group. No number invented."""
import json,math,statistics
R='/workspace/legal/09-new-ideas/full-run-/'
N=json.load(open(R+'NOV18-WMB-PASS-.json'))['items']; IS=json.load(open(R+'ITEM-SIMS-.json')); S=IS['sims']; RULE=IS['rule_rows (no device sim; run as rule rows)']
L=json.load(open(R+'GAP-LEDGER-.json'))['items']
# US Standard Atmosphere 1976 (PUBLIC) base pressures, Pa
ATM=[(0,101325),(11,22632.1),(20,5474.89),(32,868.019),(47,110.906),(51,66.9389),(71,3.95642),(84.852,0.3734),(100,0.032)]
def p_atm(h):
    for (a,pa),(b,pb) in zip(ATM,ATM[1:]):
        if a<=h<=b: return math.exp(math.log(pa)+(math.log(pb)-math.log(pa))*(h-a)/(b-a))
def walk_km(v):
    rows=[{'km':h,'ambient_p_over_sea_level':round(p_atm(h)/101325,7)} for h in range(0,101)]
    return {'start_here (the value)':v,'try_all':'0..100 km, 1 km steps (101 cases)','rows':rows,'at_his_value':round(p_atm(v)/101325,7),
            'worst/middle/best (air available to the air-breathing side, higher)':{'best':'0 km: 1.0','middle':'50 km: %.2e'%(p_atm(50)/101325),'worst':'100 km: %.2e'%(p_atm(100)/101325)},
            'other metric':'back-pressure on the rocket side falls the same way (lower is better for expansion): the two sides of the hybrid pull opposite ways along the walk; no altitude locked',
            'public':'US Standard Atmosphere 1976 base pressures, log-linear between layer bases'}
def walk_depth(v):
    rows=[]
    for z in range(int(v),401,10):
        rows.append({'depth_m':z,'gauge_pressure_bar (1025 kg/m3, g 9.81)':round(1025*9.81*z/1e5,2),**{'wave_motion_left_L%dm'%L_:round(math.exp(-2*math.pi*z/L_),5) for L_ in (100,200,400)}})
    stop=next((r['depth_m'] for r in rows if r['wave_motion_left_L400m']<=0.01),None)
    return {'start_here (the value)':'%g m minimum at the top of the vessel; "as deep as sizes require"'%v,'try_all':'%g..400 m, 10 m steps'%v,'rows':rows,
            'worst/middle/best':{'shallowest (the minimum)':rows[0],'middle':rows[len(rows)//2],'deepest walked':rows[-1]},
            'walk_stop (PUBLIC deep-water linear wave decay exp(-2 pi z / L); L = 400 m is a long 16 s swell)':'wave motion left falls under 1%% of the surface value from %s m for the longest swell walked; deeper adds pressure (cost) with less than 1%% more calm'%stop,
            'note':'two metrics opposite: deeper is calmer and costs pressure; no depth locked'}
def walk_heights:
    t=[x for x in S['itemsim_INV395_']['tables'] if x.get('model','').startswith('rocket height')][0]
    return {'start_here (the values)':'124, 121, 127, up or down by one (120-128 m)','try_all':'120..128 m x the diameters 6,7,8,9,10,11,12,15,18,21 m (from the item sim)','worst/middle/best (inside volume per D^2)':{'best':'128 m','middle':'124 m','worst':'120 m'},
            'other metric':'H/D (stiffness) runs the other way','recorded, not the current set':'176 / 178 / 179 / 180 m'}
def kind(k,q,d):
    ctx=str(d.get('context') or ''); src=str(d.get('paper_src') or ''); p=d.get('paper')
    if q=='$' and p==65.0: return ('record','filing fee (fee code / fee paid / cost per filing), not a design quantity of this item')
    if q=='$' and p and p>=1e8: return ('record','a revenue figure stated for another idea, not a design quantity of this item')
    if q=='%' and re.search(r'100% (?:legally )?the|Inventorship 100%|100% covered|100% project|stays human and 100%',ctx): return ('record','inventorship / coverage statement, not a design quantity')
    if q=='%' and 'super combine' in ctx: return ('record','instruction about the run (a full combine), not a design quantity')
    if q=='%' and 'best in slot' in ctx: return ('record','statement of the goal (no room for improvement), not a design quantity')
    if q=='%' and '99% sure' in ctx: return ('record','statement of how sure the owner is, not a design quantity')
    if q=='%' and 'killswitch' in ctx.replace('kill switch','killswitch'):
        return (('bound','the requirement (a kill switch that always works): a bound the design is checked against, not a spread of options') if re.search(r'kill|stop|switch',L.get(k,{}).get('title',''),re.I) else ('record','a requirement of another row (kill switch), not a design quantity of this item'))
    if 'PN-7-filing-spec' in src or 'PPA-020C' in src: return ('record','a value from another filing packet (optional-written spec), not the paper value for this item')
    if q=='km' and p==61.0: return (('walk','the altitude for the hybrid version') if k in ('INV058','INV318') else ('record','the 61 km is for the hybrid engine version of another row, not a design quantity of this item'))
    if q=='ft' and p==40.0 and k!='INV215': return ('record','the 40 ft (or 45, state-compliant versions) is a length for another row, not a design quantity of this item')
    if q=='m' and p==200.0: return ('walk','the minimum depth at the top of the vessel')
    if q=='m' and p in (176.0,178.0,179.0,180.0): return ('record','height recorded, not the current set (current 120-128 m walked)')
    return ('walk','the value')
import re
out={}
for k,v in sorted(L.items):
    o=N.get(k,{}); qs={}
    for q,d in (o.get('quantities') or {}).items:
        if 'EXECUTED' in str(d.get('status','')): qs[q]=d; continue
        c,why=kind(k,q,d); dd={x:d.get(x) for x in ('paper','paper_src','context')}
        if c=='record': dd['status']='record (not spread): '+why
        elif c=='bound': dd['status']='bound: '+why
        else:
            dd['status']='W/M/B walked from the value (start-here and try-all): '+why
            dd['walk']=walk_km(d['paper']) if q=='km' else walk_depth(d['paper']) if q=='m' else None
            if dd['walk'] is None: dd['status']='the value kept; the item sim tables walk the options around it'
        qs[q]=dd
    sim=S.get('itemsim_%s_'%k); wmb=[]
    if sim:
        for t in sim['tables']:
            vals=t.get('values') or {}; g=t.get('rank_groups') or []
            if vals and g and t.get('better') in ('higher','lower'):
                wmb.append({'line':str(t.get('line'))[:100],'metric':t['metric'],'best':g[0],'middle (median value)':statistics.median(vals.values),'worst':g[-1],'ties kept':[x for x in g if len(x)>1]})
    extra={}
    if k=='INV395': extra['heights walk']=walk_heights
    if k=='INV398':
        es=[t for t in sim['tables'] if 'sizing' in t][0]['sizing']; extra['engine sizing walk']={'one type and one size: fewest engines meeting the counts, per diameter':es['one_size_first_meeting_his_counts'],'pareto':'in ITEM-SIMS-.json (fill vs count)'}
    if k in RULE: st='EXECUTED: rule / record row (%s); paper values classed as records; no device quantity to spread'%RULE[k]
    elif k=='INV294': st='SEALED: named only; not opened, not spread'
    elif wmb or extra: st='EXECUTED: W/M/B walked from the options in the item sim (%d table(s))%s'%(len(wmb),'; '+', '.join(extra) if extra else '')
    elif k=='INV326': st='EXECUTED: the solver is walked over PUBLIC historical rates (WALKS-.json); its words name one solver, so there are no options of the to spread'
    elif k=='INV295': st='EXECUTED: its words (read in full) carry no quantity and no alternatives; nothing to spread'
    elif sim: st='EXECUTED: item sim tables of the options walked side by side (no common numeric metric to spread)'
    else: st='EXECUTED: no quantity of this item in the sources read'
    out[k]={'title':v['title'][:120],'pass_status':st,'quantities':qs,'item_wmb_from_item_sim':wmb,**extra}
bad=[k for k,v in out.items if 'question' in (v['pass_status']+' '.join(d['status'] for d in v['quantities'].values)).lower]
json.dump({'run':'','rule':__doc__,'items':out,'items_with_the_word_question':bad},open(R+'NOV18-WMB-.json','w'),indent=1,default=str)
print(len(out),'items; with "question":',bad)
import collections; print(collections.Counter(d['status'].split(':')[0] for v in out.values for d in v['quantities'].values))
