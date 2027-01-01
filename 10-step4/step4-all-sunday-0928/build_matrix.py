import json,numpy as np,csv,re,collections
M=json.load(open('catalog-meta-PRIVATE.json')); R=json.load(open('message-map-PRIVATE.json'))
A=np.load('step4-arrays.npz'); TR=json.load(open('tracks-PRIVATE.json'))['tracks']
ids=M['ids']; desc=M['desc']; org=M['origin']; kind=M['new_kind']; nb=M['n_base']
S=A['S']; Sf=A['Sf']; top=A['top']; n=len(ids)
idx={k:i for i,k in enumerate(ids)}
SEAL=set(M['SEALROWS']); TS=set(M['TSROWS'])
def asc(s): 
    for c in '\u2014\u2013\u2212\u2010\u2011': s=s.replace(c,'-')
    return re.sub(r'\s+',' ',s).strip
def cats(i):
    k=ids[i]; d=desc[i]; o=org[i]; dd=(d+' '+o)
    c=[]
    mm=re.fullmatch(r'INV(\d{3})',k)
    if mm: c.append('inventions-master row')
    if kind[i]=='words-log message knob': c.append('words-log idea (message knob)')
    if k.startswith(('MS-','MAT','EN-MAT','EN-M_')) or re.search(r'\bmaterials?\b|\bmats\b',dd,re.I): c.append('material')
    if k.startswith(('EN-APP','HFILED','HPPA','FILED-APP-')) or re.search(r'\bfiled (provisional|application)|FILED APPLICATION|\bPPA-\d',d[:60]): c.append('filed')
    if k.startswith('UNFILED-PACKET-') or re.search(r'unfiled',dd,re.I) or k.startswith(('SUN-HM-V2','SUN-Q-','SUN-AI','SUN-HOLO','SUN-ROCKET')): c.append('unfiled')
    if TR[i] in ('sealed','nuclear','trade secret'): c.append('sealed/secret/nuclear pointer')
    if kind[i].startswith('sunday') or k.startswith('SUN-'): c.append('Sunday Dec 20 the item')
    if kind[i].startswith('civilian'): c.append('civilian conversion from the inventions')
    if k.startswith('PICK'): c.append('the pick')
    if k.startswith('CHOICE'): c.append('optional choice')
    if k.startswith('PUB'): c.append('public baseline, not the')
    if not c: c.append('catalog idea/concept knob')
    return c
rows=[]; cnt=collections.defaultdict(lambda:[0,0])
for i in range(n):
    c=cats(i); priv=TR[i]!='open'
    partners=[ids[j] for j in top[i]]
    pp=[ (ids[j] if TR[j]=='open' else '[private pointer]') for j in top[i]]
    direct=float(np.nanmax(S[i])) if np.isfinite(S[i]).any else 0
    fin=float(np.nanmax(Sf[i])) if np.isfinite(Sf[i]).any else 0
    status='in the combine (two-way scored against every other item)'
    if A['neg'][i]: status='in the combine but penalized (negative physics / over-unity wording)'
    for x in c: cnt[x][0]+=1; cnt[x][1]+=1
    rows.append(dict(item_id=ids[i],categories='; '.join(c),track=TR[i],
        verbatim_or_description=('[private: full text in private file]' if priv else asc(desc[i])[:400]),
        origin=asc(org[i])[:120], included_in_combine='yes', combine_status=status,
        best_direct_two_way_score=round(direct,4), best_final_loop_score=round(fin,4),
        top_partners_after_loops=', '.join(pp)))
    rows[-1]['_priv_text']=asc(desc[i])[:1500]
# message rows
mrows=[]
mcnt=collections.Counter
for r in R:
    its=r['items']
    if r['how']=='added as its own message knob' or r['how'].startswith('added'):
        where=ids[its[0]] if its else ''
        if r.get('content_match'): where+='; also content-matched to '+', '.join(ids[j] for j in r['content_match'])
    elif r['cls'].startswith('chat'):
        where='chat or question-only; cited items: '+(', '.join(ids[j] for j in its) if its else 'none')
    else:
        where=', '.join(ids[j] for j in its)
    inc = 'yes' if (its or not r['cls'].startswith('chat')) else 'no (chat or question-only, not an idea)'
    if r['cls'].startswith('chat') and not its: inc='no (chat or question-only, not an idea)'
    mcnt[(r['cls'], 'in' if its else 'not')]+=1
    card = r['message_id'].startswith('CARD')
    mrows.append(dict(seq=r['seq'],message_id=r['message_id'],date=r['date'],message_class=r['cls']+(' (card answer)' if card else ''),
        mapping=r['how'],included_in_combine=inc,where_in_combine=where,
        verbatim=('[private: full text in private file]' if r['private'] else asc(r['txt'])[:400]),_priv=asc(r['txt'])[:2000],card=card))
def w(path,rs,fields):
    with open(path,'w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore'); wr.writeheader; wr.writerows(rs)
F=['item_id','categories','track','verbatim_or_description','origin','included_in_combine','combine_status','best_direct_two_way_score','best_final_loop_score','top_partners_after_loops']
w('private/INCLUSION-MATRIX-ALL-ITEMS-PRIVATE.csv',[dict(r,verbatim_or_description=r['_priv_text']) for r in rows],F)
w('open/INCLUSION-MATRIX-ALL-ITEMS-OPEN.csv',rows,F)
MF=['seq','message_id','date','message_class','mapping','included_in_combine','where_in_combine','verbatim']
w('private/WORDS-LOG-MESSAGE-MAP-PRIVATE.csv',[dict(r,verbatim=r['_priv']) for r in mrows],MF)
w('open/WORDS-LOG-MESSAGE-MAP-OPEN.csv',mrows,MF)
# counts
idea=[r for r in mrows if not r['message_class'].startswith('chat')]
summary=dict(catalog_items=n, base_catalog=nb, categories={k:v for k,v in sorted(cnt.items)},
  messages_total=len(mrows), messages_idea=len(idea), messages_chat=len(mrows)-len(idea),
  idea_messages_cited=sum(1 for r in idea if r['mapping'].startswith('cited')),
  idea_messages_own_knob=sum(1 for r in idea if r['mapping'].startswith('added')),
  idea_messages_own_knob_and_content_matched=sum(1 for r in idea if 'content-matched' in r['mapping']),
  idea_messages_in_combine=sum(1 for r in idea if r['included_in_combine']=='yes'),
  card_answers=sum(1 for r in mrows if r['card']), card_answers_in_combine=sum(1 for r in mrows if r['card'] and r['included_in_combine']=='yes'),
  tracks=dict(collections.Counter(TR)),
  zero_tag_items=int((np.load('catalog-arrays.npz')['X'].sum(1)==0).sum),
  zero_tag_by_kind=dict(collections.Counter(kind[i] for i in range(n) if np.load('catalog-arrays.npz')['X'][i].sum==0)))
inv=[i for i in range(n) if re.fullmatch(r'INV\d{3}',ids[i])]
summary['inv_rows']=len(inv); summary['inv_rows_in_combine']=len(inv)
json.dump(summary,open('COUNTS-BY-SOURCE.json','w'),indent=1)
print(json.dumps(summary,indent=1))
