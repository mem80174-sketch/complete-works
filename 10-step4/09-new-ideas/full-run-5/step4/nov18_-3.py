""" Nov 18 worst / middle / best: no spread is left as a question. Each paper value is classed from its own source context:
(a) a design quantity of this item -> walked from the value (start-here) over try-all, using PUBLIC physics named in the row; (b) not a design quantity of this item
(filing fee, inventorship / coverage statement, a value of another row or an optional packet value) -> kept as a record, not spread. Item W/M/B is then taken from the
executed item sim (ITEM-SIMS-.json): per table worst group, middle (median of the walked values) and best group. No number invented."""
import json,math,statistics
R='/workspace/legal/09-new-ideas/full-run-/'
N=json.load(open(R+'NOV18-WMB-PASS-.json'))['items']; IS=json.load(open(R+'ITEM-SIMS-.json')); S=IS['sims']; RULE=IS['record_rows']
_SIDS={r['serves'][0]:i for i,r in S.items}
def _sid(k): return _SIDS.get(k)
L=json.load(open(R+'GAP-LEDGER-.json'))['items']
# US Standard Atmosphere 1976 (PUBLIC) base pressures, Pa
ATM=[(0,101325),(11,22632.1),(20,5474.89),(32,868.019),(47,110.906),(51,66.9389),(71,3.95642),(84.852,0.3734),(100,0.032)]
def p_atm(h):
    for (a,pa),(b,pb) in zip(ATM,ATM[1:]):
        if a<=h<=b: return math.exp(math.log(pa)+(math.log(pb)-math.log(pa))*(h-a)/(b-a))
def _tab(k,prefix):
    for t in S[_sid(k)]['tables']:
        if str(t.get('model','')).startswith(prefix): return {x:t[x] for x in t if x not in ('rows',)}
def walk_km(v,k): return _tab(k,'altitude walk')
def walk_depth(v,k): return _tab(k,'depth walk')
def walk_heights: return _tab('INV395','rocket height')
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
            dd['walk']=walk_km(d['paper'],k) if q=='km' else walk_depth(d['paper'],k) if q=='m' else None
            if dd['walk'] is None: dd['status']='the value kept; the item sim tables walk the options around it'
        qs[q]=dd
    sim=S.get(_sid(k) or ''); wmb=[]
    if sim:
        for t in sim['tables']:
            vals=t.get('values') or {}; g=t.get('rank_groups') or []
            if vals and g and t.get('better') in ('higher','lower'):
                wmb.append({'line':str(t.get('line'))[:100],'metric':t['metric'],'best':g[0],'middle (median value)':statistics.median(vals.values),'worst':g[-1],'ties kept':[x for x in g if len(x)>1]})
    extra={}
    if k=='INV395': extra['heights walk']=walk_heights
    if k=='INV398':
        es=[t for t in sim['tables'] if 'sizing' in t][0]['sizing']; extra['engine sizing walk']={'summary per diameter and drawn end':es['summary'],'front':'fill vs engine count per case, in ITEM-SIMS-.json; nothing locked'}
    if k in RULE and not wmb: st='EXECUTED: rule / record row (%s); paper values classed as records; no device quantity to spread'%RULE[k]
    elif k=='INV294': st='SEALED: named only; not opened, not spread'
    elif wmb or extra: st='EXECUTED: W/M/B walked from the options in the item sim (%d table(s))%s'%(len(wmb),'; '+', '.join(extra) if extra else '')
    elif k=='INV326': st='EXECUTED: its words carry no quantity of the; nothing of the to spread (its open status is in the ledger)'
    elif k=='INV295': st='EXECUTED: its words (read in full) carry no quantity and no alternatives; nothing to spread'
    elif sim: st='EXECUTED: item sim tables of the options walked side by side (no common numeric metric to spread)'
    else: st='EXECUTED: no quantity of this item in the sources read'
    out[k]={'title':v['title'][:120],'pass_status':st,'quantities':qs,'item_wmb_from_item_sim':wmb,**extra}
bad=[k for k,v in out.items if 'question' in (v['pass_status']+' '.join(d['status'] for d in v['quantities'].values)).lower]
json.dump({'run':'','rule':__doc__,'items':out,'items_with_the_word_question':bad},open(R+'NOV18-WMB-.json','w'),indent=1,default=str)
print(len(out),'items; with "question":',bad)
import collections; print(collections.Counter(d['status'].split(':')[0] for v in out.values for d in v['quantities'].values))
