""" GAP LEDGER (same  run; written BESIDE the  outputs, nothing earlier overwritten).
For every unfiled item (and the rocket rows #395/#397/#398): each executed sim's inputs are checked for a stand-in = a number NOT taken from
the design / words / drawings / packet (ASSUMED, EXAMPLE input, guessed, stand-in, public W/M/B family kernel). Each stand-in is labelled
'not from the design', with WHERE it has to come from (the master row #N, the words messages that name the item, the packet if one exists).
If no number with a fitting unit is found in those sources, it goes on the HINT-FREE CARD list. Nothing invented. Nothing skipped. No option locked.
Maxed (/) = paper/PC only; bench / measured is NOT the test. No legal / filing conclusion is written."""
import json,re,collections,sys,time
S='/workspace/legal/09-new-ideas/full-run-/'
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import loader_t4159u as LW
L=json.load(open(S+'step4/LOOP-RESULTS-.json')); SIMS=L['sims']
T=json.load(open(S+'TIERS-CMP-.json')); PM=T['paper_maxed_']
MT=open('/workspace/legal/INVENTIONS-MASTER.md').read
rows={}
for l in MT.split('\n'):
    m=re.match(r'^\| *(\d+) *\|',l)
    if m and int(m.group(1)) not in rows: rows[int(m.group(1))]=l
W=[m for m in LW.load if m['id']!='']   #  private words never put in files
STAND=re.compile(r'\bASSUMED\b|\bassumed\b|EXAMPLE input|example input|\bguess(?:ed)?\b|stand-in|NOT the|not the number|placeholder',re.I)
UNIT=r'(?:mm|um|µm|nm|km|m|cm|in|ft|kg|g|t|tonnes?|MN|kN|N|GW|MW|kW|W|Wh|kWh|MWh|V|A|K|°C|C|%|s|ms|Hz|kHz|MHz|GHz|GB/s|TB|GB|bar|Pa|kPa|MPa|GPa|L|m3|m2)'
NUM=re.compile(r'(?<![\w.])(\d+(?:[.,]\d+)?)\s?'+UNIT+r'(?![\w])')
def norm(it):
    m=re.match(r'^#(\d+)$',it) or re.match(r'^INV-?(\d+)$',it)
    return 'INV%03d'%int(m.group(1)) if m else it
serv=collections.defaultdict(list)
for i,r in SIMS.items:
    for it in r.get('serves',[]) or []: serv[norm(it)].append(i)
# knobs named in each row text feed the row (same rule as the tiers 'via row text')
for n,l in rows.items:
    for k in set(re.findall(r'\b(H[A-Z0-9]+(?:-[A-Z0-9]+)*)\b',l)):
        if k in serv: serv['INV%03d'%n]+=serv[k]
HELD={'INV379':'PN-9C (JX-PPA-039) whole packet held for counsel (); run only, not unheld',
      'INV322':'HelioMesh relay chain: carried in HELD PN-8H (JX-PPA-036) per filings-vs-the-words-/FINDINGS.md; not unheld',
      'INV369':'ground hub on Earth: carried in HELD PN-8H (JX-PPA-036) per FINDINGS.md; not unheld'}
PACKET={'INV386':'JX-PPA-040 (#386 lanes; not filed; packet NOT edited)','INV379':'JX-PPA-039 PN-9C (held)','INV405':'PN-5 set packets'}
filed=set(T['filing_split_']['already_filed'])
targets=[k for k in PM if re.match(r'INV\d+$',k) and k not in filed]
for k in ('INV395','INV397','INV398'):
    if k not in targets: targets.append(k)
def words_for(n):
    pats=[r'#%d\b'%n]; title=re.sub(r'[^A-Za-z ]',' ',rows.get(n,'').split('|')[2] if n in rows else '').split
    key=[w for w in title if len(w)>5][:3]
    out=[m for m in W if re.search(pats[0],m['txt'])]
    if key: out+= [m for m in W if sum(w.lower in m['txt'].lower for w in key)>=2 and m not in out]
    return out[:60]
ledger={}; cards=[]
for k in sorted(targets):
    n=int(k[3:]); row=rows.get(n,''); ws=words_for(n)
    srcnums=[(f'master row #{n}',x.group(0)) for x in NUM.finditer(row)]+[(m['id'],x.group(0)) for m in ws for x in NUM.finditer(m['txt'])]
    gaps=[]
    for i in sorted(set(serv.get(k,[]))):
        r=SIMS[i]; js=json.dumps(r)
        if not r.get('executed'):
            gaps.append({'sim':i,'kind':'NOT EXECUTED in this run','status':str(r.get('status'))[:120]}); continue
        hits=[js[max(0,m.start-90):m.end+40] for m in STAND.finditer(js)]
        if i.startswith('sim_item_'): hits=['public family-kernel worst/middle/best inputs (public W/M/B, not the numbers)']+hits
        miss=[js[max(0,m.start-110):m.end+30] for m in re.finditer(r'needs_sim|not derived from the design',js)]
        if miss and not hits:
            gaps.append({'sim':i,'kind':'MISSING NUMBER (needs_sim): not given in the text; not invented','where_in_record':list(dict.fromkeys(miss))[:3],
                         'has_to_come_from':[f'the master row #{n}']+[m['id'] for m in ws][:12]+([PACKET[k]] if k in PACKET else []),
                         'his_numbers_found_in_those_sources (candidates only; not yet matched to this input)':srcnums[:10]}); continue
        if not hits: continue
        gaps.append({'sim':i,'kind':'STAND-IN input(s), NOT FROM DESIGN','where_in_record':list(dict.fromkeys(hits))[:4],
                     'has_to_come_from':[f'the master row #{n}']+[m['id'] for m in ws][:12]+([PACKET[k]] if k in PACKET else []),
                     'his_numbers_found_in_those_sources (candidates only; not yet matched to this input)':srcnums[:10]})
    status=('MAXED ON PAPER (no stand-in input, every serving sim executed here)' if not gaps and serv.get(k) else
            'NOT RUN ON PAPER YET' if not serv.get(k) else 'NOT MAXED: paper gap(s) listed, not invented, not skipped')
    if gaps and not srcnums:
        cards.append({'item':k,'title':(row.split('|')[2].strip[:140] if row else ''),'why':'no number with a fitting unit in the row or the words that name this item, so the stand-in cannot be replaced from the text',
                      'inputs_needed':sorted({g['sim'] for g in gaps})[:10]})
    ledger[k]={'paper_status_':status,'held':HELD.get(k),'packet':PACKET.get(k),'serving_sims':len(set(serv.get(k,[]))),'gaps':gaps}
split={'paper_maxed_unfiled_not_held (ready on paper only; NOT a go to file, NOT legal clearance)':[k for k,v in ledger.items if v['paper_status_'].startswith('MAXED') and not v['held']],
       'held_for_lawyer (stays held, still run)':[k for k,v in ledger.items if v['held']],
       'unfiled, paper gaps open (stand-ins to replace from the words, or hint-free card)':[k for k,v in ledger.items if not v['held'] and not v['paper_status_'].startswith('MAXED')]}
out={'run':' run,  gap ledger pass (same run; corrected outputs beside earlier ones)','generated':time.strftime('%Y-%m-%d %H:%M PT'),
     'rule':__doc__,'loop_passes':L['passes'],'items':ledger,'split':split,'hint_free_cards':cards,
     'counts':{'items':len(ledger),'maxed_on_paper':len(split[list(split)[0]]),'held':len(split[list(split)[1]]),'gaps_open':len(split[list(split)[2]]),
               'stand_in_entries':sum(len(v['gaps']) for v in ledger.values),'hint_free_cards':len(cards)}}
json.dump(out,open(S+'GAP-LEDGER-.json','w'),indent=1)
with open(S+'GAP-LEDGER-.md','w') as f:
    f.write('# Gap ledger,  pass of the  run\n\nStand-in = a number not from the design, words, drawings or packet. Labelled, not invented, not skipped. Bench / measured is not the test. Not a go to file; no legal conclusion.\n\n')
    for a,b in split.items: f.write(f'## {a} ({len(b)})\n\n'+(', '.join(b) or 'none this pass')+'\n\n')
    f.write('## Per item\n\n')
    for k,v in ledger.items:
        f.write(f"- **{k}** {('[HELD: '+v['held']+'] ') if v['held'] else ''}{v['paper_status_']}; stand-in/not-executed sims {len(v['gaps'])} of {v['serving_sims']}\n")
with open(S+'HINT-FREE-CARDS-.md','w') as f:
    f.write('# Hint-free card list (): the text has no number for these stand-ins. ask without suggesting a value.\n\n')
    for c in cards: f.write(f"- {c['item']} {c['title']}: inputs in {', '.join(c['inputs_needed'][:5])}\n")
print(out['counts'])
