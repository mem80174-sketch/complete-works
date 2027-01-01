""" GAP LEDGER + READY NOTE + UNFILED vs HELD SPLIT ( run,  pass (every executed sim called this pass); replaces the  ledger method, which is kept on disk, not overwritten).
Input classes (per input found in an item's executed sims):
  the        the design / words / drawings / packet (tNu cited)
  the-ASSUME a place where the words say to assume (catalog below, verbatim)
  SWEEP      the general words name the variable; the sim walks it (: general words stand, tests / sims choose specifics)
  PUBLIC     public filler for parts that are not the frame or the engines, or public property values of a material named; labelled PUBLIC, not the
  the-OPEN   the number design rule keeps open (engine mass, Isp): not invented, stays needs_sim
  QUESTION   an optional-chosen value with no source in the words: listed as a hint-free question (no suggested value); nothing put in its place
Ready note (;  wording): an item has CEILING-TEST CHECKS ALL TRUE ON PAPER only when an executed item sim whose option tables are the alternatives did not move on pass 2 and the full combine loop's P line did not move on pass 2, every serving sim executed in this run,
no QUESTION input sits on its lines, and the Nov 18 W/M/B pass executed for it. Real-world measured is NOT the test. No legal or filing conclusion is written."""
import sys as _gs; _gs.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u  #  full write guard

import re as _re, json as _js
_C=_js.load(open('/workspace/legal/09-new-ideas/full-run-/step4/combine--fin34/COMBINE-.json')); _CLAST=_C['last_msgs'][-1] if isinstance(_C['last_msgs'][-1],str) else str(_C['last_msgs'][-1])  # : latest combine (fin11)
_ids=_re.findall(r'^(t\d+u)\s+[—-]+\s',open('/workspace/legal/WORDS-MASTER.txt',encoding='utf-8',errors='replace').read,_re.M); _LLAST=max(_ids,key=lambda x:int(x[1:-1]))
_WORDS_CURRENT=(_re.search(r't\d+u',_CLAST) is not None and _re.search(r't\d+u',_CLAST).group(0)==_LLAST)
print('words current',_WORDS_CURRENT,_CLAST[:40],_LLAST)
import json,re,collections,time,sys
S='/workspace/legal/09-new-ideas/full-run-/'
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import loader_t4448u as LW
import json,re,collections,time,sys
L=json.load(open(S+'step4/LOOP-RESULTS-.json')); SIMS=L['sims']
_IS=json.load(open(S+'ITEM-SIMS-.json')); RULE=_IS['record_rows']; SEALED=set(_IS['sealed (named only; no sim)'])
for _i,_r in _IS['sims'].items: SIMS[_i]=_r   # : executed item sims whose option tables are the alternatives (pass 2 run on the same sims)
ISIM={_r['serves'][0]:_i for _i,_r in _IS['sims'].items}
IDS_IN_SIM=collections.defaultdict(set)
for _i,_r in _IS['sims'].items:
    for _t in _r['tables']:
        for _h in re.findall(r't\d+u',str(_t.get('his_words',''))): IDS_IN_SIM[_r['serves'][0]].add(_h)
LINE2SIM={(_r['serves'][0],_t.get('line_n')):_i for _i,_r in _IS['sims'].items for _t in _r['tables'] if _t.get('line_n') is not None}
POINTER={'-backfill--organizers':'record only, not a sim: its record has no callable, no table, no worst/mid/best and no verdict (status "needs_sim (kept; covered by the LIB sims named in the registry note)", stage 1 "no_callable_in_record"); models_notexec_.py line 39 names its physics sim sim_backfill__organizers_, which serves exactly the same list (#87, , , HALSR1) and executed; dropped from serving_sims, not counted as executed'}
T=json.load(open(S+'TIERS-CMP-.json')); N18=json.load(open(S+'NOV18-WMB-.json'))['items']   # : no spread left as a question
SR=json.load(open(S+'SEPARATE-PHYSICS-RANKINGS-.json'))
MT=open('/workspace/legal/INVENTIONS-MASTER.md').read
IMP=json.load(open(S+'IMPROVE-LOOP-.json')); IC=IMP['counts']; LWI=IMP['linewalk']['items']
import hashlib as _hl
_IRF=json.load(open(S+'IDEA-RANKS-.json')); _IR=_IRF['lines']
_CLS={'ranked on its item model':'walked (ranked on its item model, IDEA-RANKS-)','walked as SWEEP (try-all / start-here; linked)':'walked (SWEEP, linked in IDEA-RANKS-)',
      'ordered by the words':'walked (ordered by the words)','walked on its item model; reported side by side (no common metric)':'walked (item model; no common metric, reported side by side)',
      'not an option line (process / chat / instruction / record text, verbatim kept)':'not an option line (process / chat / instruction / record text; verbatim kept in IDEA-RANKS-)',
      'name choice (open: no physics metric; not dropped)':'NAME choice of the: open (no physics metric; not dropped)'}
_DONE=set
def _remap(lw,_K=None):
    out=[]
    for x in lw:
        x=dict(x)
        if x.get('reason') in ('the line not in a ranked loop','fewer than 2 of the options') and 'option_words' in x:
            h=_hl.sha1((x['his_words']+'|'+x['option_words'][:220].replace('\n',' ')).encode).hexdigest[:8]
            r=_IR.get(h)
            if r:
                x['reason_']=x['reason']; x['idea_rank_key']=h; it=r['item (what the words are about)']
                x['reason']=_CLS[r['class']] if (it==_K or r['class'].startswith('name choice')) else (('walked: line ranked under %s (its words are about %s; this row cites the whole message)' if not r['class'].startswith('not an option') else 'recorded under %s (not an option line; its words are about %s)')%(it,it))
        out.append(x)
    return out
_DUP={}   # : removed; a record pointer is not counted as the sim
_EX=json.load(open(S+'IDEA-RANKS-EXTRA-.json')); _IM=json.load(open(S+'ITEM-MODELS-.json')); _IM4=json.load(open(S+'ITEM-MODELS-.json'))
_IM['built'].update(_IM4['built']); _IM['not_a_device_row']=_IM4['not_a_device_row']
_ITEMOK=set(k for k,v in _IM['built'].items if v['lines_of_his_words_ranked']>0)|set(k for k,v in _EX['items_with_no_option_phrase'].items if 'ranked' in v.get('status',''))|set(_IM['not_a_device_row'])
def _remap2(lw):
    for x in lw:
        if x.get('reason')=='no better-direction in the record' and x.get('his_words')=='': x['reason_']=x['reason']; x['reason']='recorded, not the current set (the later heights 120-128 m)'; continue
        if x.get('reason')=='no better-direction in the record' and 'option_words' in x and (x['his_words']+'|'+x['option_words'][:220]) in _EX['lines']:
            x['reason_']=x['reason']; x['reason']=('recorded, not the current set (the later heights 120-128 m)' if x['his_words']=='' else 'walked (ranked on a model metric, IDEA-RANKS-EXTRA-)')
    return lw
_NOTOPT=[('','If i can improve'),('','Tho it'),('','When done'),('','Anything left'),('','But I only'),('','It clearly'),('','The block'),('',"I'll need"),('','This application'),('','Def keep'),('','5 yes'),('','Because a lot'),('','Mags prob')]
LWI={k:_remap2(_remap(v,k)) for k,v in LWI.items}
_EDGE='walked (sized in the INV398 item sim: engines sized from the hole sizes and drawing proportions, one type and one size AND not all same size, fill vs engine count Pareto; nothing locked)'
for _k,_v in LWI.items:   # : every ranked line points at the executed item-sim table that holds it
    for x in _v:
        h=x.get('idea_rank_key')
        if h and h in _IR:
            it=_IR[h]['item (what the words are about)']; sid=LINE2SIM.get((it,_IR[h]['n']))
            x['detail_']=x.get('detail'); x['detail']=('table in %s (executed; pass 2 P unmoved: %s)'%(sid,SIMS[sid]['pass2_P_unmoved']) if sid else 'recorded (not an option line; verbatim kept in IDEA-RANKS-)' if _IR[h]['class'].startswith('not an option') else 'no item-sim table holds this line')
        if _k=='INV398' and x.get('reason')=='walked; P at the edge of the open range': x['reason_']=x['reason']; x['reason']=_EDGE
        if x.get('his_words') in ('','') and _k in ('INV395','INV397'): x['detail_']=x.get('detail'); x['detail']=('recorded only, not the current set' if x['his_words']=='' else 'heights table in itemsim_INV395_ (120-128 m x the 10 diameters; every height on the front; none locked); wall: WALL-WALK-, 1 inch steps to the geometric end, 360 cases')
        if x.get('reason') in ('the line not in a ranked loop','not an option line (process / chat / instruction / record text; verbatim kept in IDEA-RANKS-)','recorded under INV395 (not an option line; its words are about INV395)') and 'option_words' in x:
            ow=x['option_words'].strip
            if any(x['his_words']==a and ow.startswith(b) for a,b in _NOTOPT): x['reason_']=x['reason']; x['reason']='not an option line (process / chat / record text; verbatim kept)'; x['detail']='read this pass: no alternatives in it'
            elif x.get('reason')!='not an option line (process / chat / instruction / record text; verbatim kept in IDEA-RANKS-)' and _k in ISIM and x['his_words'] in IDS_IN_SIM[_k]: x['reason_']=x['reason']; x['reason']='walked (in the item sim tables for these words)'; x['detail']='tables in %s'%ISIM[_k]
            elif x['his_words']=='' and ow in ('Or adding','Or removing'): x['reason_']=x['reason']; x['reason']='walked (in the item sim tables for these words)'; x['detail']='try-all table in itemsim_INV395_ (adding / removing walked)'
_CLS['_x']='walked (ranked on a model metric, IDEA-RANKS-EXTRA-)'
_DONE=(set(_CLS.values)-{'NAME choice of the: open (no physics metric; not dropped)'})|{'walked','recorded, not the current set (the later heights 120-128 m)',_EDGE,'walked (in the item sim tables for these words)','not an option line (process / chat / record text; verbatim kept)'}   # : line walk of EVERY the option phrase (no cap)
IMPROVED={'INV395':'rocket','INV397':'rocket','INV398':'rocket','INV386':'lanes'}
GEN=collections.defaultdict(list)   # : generic the-option grids (options traced to the words) per item they serve
for g in IMP.get('generic',[]):
    for it in g.get('serves',[]):
        m=re.match(r'^#(\d+)$',str(it)) or re.match(r'^INV-?(\d+)$',str(it))
        if m: GEN['INV%03d'%int(m.group(1))].append(g)
OPTRE=re.compile(r'[^.!?\n]*\b(?:or more|or best|or the best|either|options?|\d+\s*(?:or|to|-)\s*\d+|\bor\b)[^.!?\n]*',re.I)   # items with an improvement-over-the-options loop in this pass
rows={}
for l in MT.split('\n'):
    m=re.match(r'^\| *(\d+) *\|',l)
    if m and int(m.group(1)) not in rows: rows[int(m.group(1))]=l
W={m['id']:m for m in LW.load if m['id']!=''}
def the(m):
    t=m['txt']
    if m['id'].startswith('#'): return t
    q=re.match(r'\s*"(.*?)"\s*(?:\n|$)',t,re.S)
    return q.group(1) if q else re.split(r'\n\s*(?:=|Decision:|optional)',t,maxsplit=1)[0]
HISLIST=None
CATALOG=[{'id':'','when':'','verbatim':the(W['']),'context':'reply to : '+the(W[''])},
         {'id':'#0346','when':'2026-11-12 ','verbatim':the(W['#0346']),'context':'reply after #0345 about improving the chip design (speeds, cooling, easier / cheaper / faster build)'},
         {'id':'#1245','when':'2026-11-18 ','verbatim':the(W['#1245'])[:300],'context':'prices / placeholders'}]
CAT_NOTE='Found by a search of the words for assum / estimate / approximat / guess / placeholder. Listed verbatim; scope is the words, nothing added. Not presented as "the 3".'
from hiswords_t4448u import the as HISLIST   # : the words only; [RELAYED] parent relays excluded
UNITRE=r'\d+(?:\.\d+)?\s?(?:%|x\b|m\b|mm|cm|in\b|ft|kg|t\b|K\b|C\b|bar|psi|MPa|GPa|W\b|kW|MW|GW|Wh|kWh|MWh|km|s\b|ms|ns|GB|TB|TB/s|GB/s|Hz|GHz|deg|°)'
def norm(it):
    m=re.match(r'^#(\d+)$',it) or re.match(r'^INV-?(\d+)$',it)
    return 'INV%03d'%int(m.group(1)) if m else it
serv=collections.defaultdict(set)
for i,r in SIMS.items:
    for it in r.get('serves',[]) or []: serv[norm(it)].add(i)
for n,l in rows.items:
    for k in set(re.findall(r'\b(H[A-Z0-9]+(?:-[A-Z0-9]+)*)\b',l)):
        if k in serv: serv['INV%03d'%n]|=serv[k]
DROPPED=collections.defaultdict(list)
for _k in list(serv):
    for _p in POINTER:
        if _p in serv[_k]: serv[_k].discard(_p); DROPPED[_k].append(_p)
GENERIC=lambda i: i.startswith('sim_item_')
import os as _os2
_REB=json.load(open(S+_os2.environ.get('SERVING_FILE','SERVING-REBUILD-.json')))['sims']   # : the latest finalize output   # : each of the 305 serving sims ends in (a) or (b) with a record
_EXEMPT={'sim_build_in_space_screen_':'logical eligibility screen; its script record carries no numbers (None/None/None)'}
REMOVED=collections.defaultdict(list)
for _k in list(serv):
    if _k in ISIM or _k in RULE:
        for _i in sorted(serv[_k]):
            if GENERIC(_i): serv[_k].discard(_i); REMOVED[_k].append(_i)
SUPERSEDED=collections.defaultdict(list)
MARK=re.compile(r'item-specific (?:model|number) (?:stays needs_sim|not derived)|never a public stand-in|stays needs_sim|SWEEP|EXAMPLE|\bassumed\b|\bASSUMED\b|\bguess\w*|PUBLIC|public',re.I)
import json as _jw
_WK=_jw.load(open('/workspace/legal/09-new-ideas/full-run-/WALKS-.json'))
REPL={'LIB-creature_hybrid_modules_','LIB-creature_apply_across_376','sim_q390_gyro_power_','LIB-prism_eye_heat_','LIB-ice_cold_store_341','LIB-inline_cleaner_','LIB-syldrun_regen_','LIB-hbm_stack_thermal_','LIB-hunger_insitu_325','LIB-debt_path_216','LIB-redundancy_74','LIB-sec_redundancy_78','LIB-space_shutdown_','LIB-space_shutdown__handled','LIB-sw_target_thin_','LIB-cooling_reuse_all_','sim_q393_vessel_fit_','sim_q394_powering_'}   # : every input of these sims walked over its bounded range or until the output stopped moving (WALKS-.json)
def classify(sim,ctx):
    c=ctx
    if sim in REPL and re.search(r'\bassumed\b|\bASSUMED\b|\bguess|EXAMPLE',c): return 'SWEEP (walked: WALKS-.json / WALKS-.json)'
    if sim.startswith('sim_item_') and re.search(r'loads assumed',c): return 'SWEEP (walked : load walked to safety factor 1, WALKS-.json)'
    if re.search(r'never a public stand-in|the engine.*needs_sim|thrust / mass / Isp',c,re.I): return 'the-OPEN'
    if re.search(r'item-specific (model|number) (stays needs_sim|not derived)',c): return 'ITEM-MODEL-NOT-BUILT'
    if re.search(r'\bassumed\b|\bASSUMED\b|\bguess',c) and re.search(r'the photo|the drawing|the sketch|the outline',c,re.I): return 'the (from the drawing / photo)'
    if re.search(r'\bassumed\b|\bASSUMED\b|\bguess',c):
        if re.search(r'TB/s|tbs|NVL72',c,re.I): return 'the-ASSUME (: tbs, lower end)'
        return 'QUESTION'
    if re.search(r'SWEEP|EXAMPLE',c): return 'SWEEP'
    if re.search(r'PUBLIC|public',c): return 'PUBLIC'
    return 'LABEL-ONLY (marker word, no input)'
def param(ctx):
    m=re.search(r'([A-Za-z][A-Za-z /\-]{3,60}?)\s*(?:\(|is |are |were )?\s*(?:ASSUMED|assumed)',ctx)
    p=(m.group(1) if m else ctx[:60]); p=re.sub(r'[\d.]+','',p).strip(' ,;:-/(')
    return p[-60:]
EXCL={43,303,304,30}|set(range(296,316))
HELD={'INV379':'PN-9C (JX-PPA-039) held for counsel ()',
      'INV322':'in held PN-8H (JX-PPA-036) per filings-vs-the-words-/FINDINGS.md lines 55-57','INV323':'in held PN-8H per FINDINGS.md line 57','INV365':'in held PN-8H per FINDINGS.md line 57',
      'INV369':'in held PN-8H per FINDINGS.md line 56','INV375':'in held PN-8H per FINDINGS.md line 57','INV385':'#385 vision: waits for lawyer','INV405':'PN-5A-D set: export check hold'}
FILEDSPEC={'INV366':'filed PN-8BC (PDF p.17, section 8.20) per FINDINGS.md line 114','INV378':'filed PN-9B 64/210,235','INV380':'filed PN-9A 64/210,233 (parent )','INV381':'filed PN-9A 64/210,233 (parent )'}
PACKET={'INV386':'JX-PPA-040 (not filed; the owner files; packet not edited)'}
filed=set
for b,v in T['items_tiers'].items:
    for t in v:
        for i in t['items']:
            if i.get('filed'): filed.add(i['id'])
_mp=[h for h in L['passes'] if isinstance(h.get('pass'),int)]; _ob=[h for h in L['passes'] if str(h.get('pass','')).startswith('option-walk B')]
moved=(not _mp[-1]['changed_vs_previous']) and all(h['improvements_applied']==0 for h in _ob)   # : main passes + option-walk B restart
targets=sorted(set(k for k in ['INV%03d'%n for n in rows if n not in EXCL] if k not in filed and k not in FILEDSPEC) | {'INV395','INV397','INV398'} | set(HELD))
items={}; questions=[]
for k in targets:
    n=int(k[3:]); row=rows.get(n,'')
    rowt=list(dict.fromkeys(re.findall(r'\b(t\d{3,4}u)\b',row)))
    hiswords=[{'id':i,'his_words':the(W[i])[:240]} for i in rowt if i in W and the(W[i]).strip][:25]
    his_opts=[{'id':i,'option_words':o.strip[:200]} for i in rowt if i in W for o in OPTRE.findall(the(W[i]))]   # : no 12-line cap   # the option phrases in the words the row cites (verbatim pieces)
    used_ids=set; inputs=[]; notexec=[]
    for i in sorted(serv.get(k,)):
        r=SIMS[i]; js=json.dumps(r)
        used_ids|=set(re.findall(r'\bt\d{3,4}u\b',js))
        if GENERIC(i) and (k in ISIM or k in RULE): SUPERSEDED[k].append(i); continue   # : generic family-kernel sim superseded by the executed item sim (kept on disk, not in place of the item model)
        if not r.get('executed'):
            if i in _DUP and SIMS.get(_DUP[i],{}).get('executed'): continue   # : record-only pointer; its physics sim (same serves) executed this pass
            if 'private' not in str(r.get('status','')).lower and 'bench_reused' not in str(r.get('status','')): notexec.append(i)
            continue
        seen=set
        for m in MARK.finditer(js):
            ctx=js[max(0,m.start-120):m.end+60]; cl=classify(i,ctx)
            key=(cl,param(ctx) if cl=='QUESTION' else cl)
            if key in seen: continue
            seen.add(key); inputs.append({'sim':i,'class':cl,'where':ctx.replace('\\"','"')[:220]})
        if i.startswith('sim_item_'): inputs.append({'sim':i,'class':'PUBLIC','where':'family-kernel public physics worst/middle/best (public filler; item is not the frame or the engine unless named)'})
    for x in inputs:   # : item-specific models built from the words for this row (ITEM-MODELS-.json), or the row is a name / rule / record
        if x['class']=='ITEM-MODEL-NOT-BUILT' and k in _IM['built'] and _IM['built'][k]['lines_of_his_words_ranked']>0: x['class']='ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)'
        elif x['class']=='ITEM-MODEL-NOT-BUILT' and k in ISIM: x['class']='ITEM MODEL BUILT (ITEM-SIMS-.json, %s)'%ISIM[k]
        elif x['class']=='ITEM-MODEL-NOT-BUILT' and k in _IM['not_a_device_row']: x['class']='NOT-A-DEVICE ROW (fact: %s; no physical model applies)'%_IM['not_a_device_row'][k]
    qs=[x for x in inputs if x['class']=='QUESTION']
    found_words=[]; keep=[]
    for x in qs:
        p=param(x['where']); kws=[w.lower for w in re.findall(r'[A-Za-z]{5,}',p) if w.lower not in ('assumed','value','values','input','inputs','public','example')]
        clean=bool(re.fullmatch(r"[A-Za-z][A-Za-z /\-]{3,60}",p)) and len(kws)>=1 and len(p.split)<=4 and not p[:1].islower is False and not re.match(r'^[a-z]\b',p)
        hits=[m for m in HISLIST if kws and any(re.search(re.escape(kws[0])+r'.{0,80}'+UNITRE+'|'+UNITRE+r'.{0,80}'+re.escape(kws[0]),m[1],re.I|re.S) for _ in [0])][:3] if clean else []   # : keyword within 80 chars of a number+unit in the words
        if hits: found_words.append({'sim':x['sim'],'input':p,'his_words_found (keyword next to a number+unit in the words; read before any re-run)':[{'id':h[0],'his_words':h[1][:200]} for h in hits]})
        elif not clean: found_words.append({'sim':x['sim'],'input_context':x['where'][:160],'note':'input name not readable from the record; needs a read of the sim code, no question written'})
        else: keep.append(x)
    qs_all=qs; qs=keep
    for x in qs:
        qtxt='For %s (%s), what value or range of yours should the sim use for: %s?'%(k,(row.split('|')[2].strip[:70] if row else ''),param(x['where']))
        questions.append({'item':k,'sim':x['sim'],'question':qtxt,'why':'optional-chosen value in the sim; no source for it found in the row or the words it cites; nothing put in its place'})
    n18=N18.get(k,{}); n18ok=bool(n18) and n18.get('pass_status','').startswith('EXECUTED') and 'question' not in (n18.get('pass_status','')+' '.join(str(d.get('status','')) for d in (n18.get('quantities') or {}).values)).lower
    words_not_in_sims=[h['id'] for h in hiswords if h['id'] not in used_ids]
    reasons=[]
    if not moved: reasons.append('loop P line still moving')
    if notexec: reasons.append('%d serving sim(s) not executed in this run'%len(notexec))
    if qs: reasons.append('%d QUESTION input(s) on its lines (no source found in the words)'%len(qs))
    if found_words: reasons.append('%d optional-chosen input(s) where the words were found or the input needs a code read; sims not yet re-run with the values'%len(found_words))
    if any(str(SIMS[i].get('verdict','')).upper.startswith('FAIL') for i in serv.get(k,) if SIMS[i].get('executed') and not (GENERIC(i) and k in ISIM)): reasons.append('a serving sim has a FAIL physics verdict (kept visible)')
    rocket_note=None
    if k in IMPROVED:
        if IMPROVED[k]=='rocket':
            _RX=_IRF['rocket_extensions']
            rocket_note=('rocket walks ( text): (1) walls: SWEEP from the 1 inch, walked up in 1 inch steps to the geometric end in WALL-WALK-.json, 360 cases = 4 outlines x the CURRENT heights 120-128 m x the diameters 6,7,8,9,10,11,12,15,18,21 m (no proportional diameter, no 176/178/179/180 m: those stay recorded, not the current set); the PUBLIC thin-shell rule is a marker, not the number and not the stop; strength rises and inside room falls at every step; no wall locked; (2) frame: the outside / inside / both ranked on stiffness per mass with buckling and total stiffness reported (IDEA-RANKS-, line of the outside-inside words); (3) engine holes: same-size fill climbs toward the PUBLIC exact 0.9069 limit through 60 (computed); the "not all same size" kept beside "one type and one size": two sizes lift the limit to 0.9503 at the geometric stop; engines sized in the INV398 item sim from the hole sizes and drawing proportions (one type and one size AND not all same size, both run; fill vs engine count Pareto; no single best); 37 not locked; (4) split legs extended 3..60: per-leg heat falls and total heat rises at every k (pull opposite ways at every step; a physical stop needs an absolute leg size = engine size, the); (5) engines moving: all / some ranked on control moment per moved engine (how they move: the, open, not invented); (6) engine thrust / mass / Isp: the-OPEN, visible, needs_sim, not a card, not a required add for the structural frame-and-engine invention; (7) how the engines move: open, already asked by the parent; not invented, not re-asked, not waited on')
        else:
            reasons.append('improvement loop RAN this pass on the #386 width x pattern options (%d improvements pass 1, %d pass 2, all %d cells enumerated) but other #386 lines have no option grid'%(IC['lanes_improvements_pass1'],IC['lanes_improvements_pass2'],IC['lanes_cells']))
    elif GEN.get(k):
        reasons.append('%d option grid(s) of its sims ran over options traced to the words (see generic_option_grids_this_pass); other lines of it have no grid of the options, so not every line of the options was in a loop'%len(GEN[k]))
    else: reasons.append('no improvement loop over the options for it: its sim records carry worst/middle/best only (no grid of the options); the option phrases from the words its row cites are listed as facts (%d) and are not yet varied by any sim'%len(his_opts))
    rocket_note=rocket_note if (k in IMPROVED and IMPROVED[k]=='rocket') else None
    lw=LWI.get(k,[]); lwc=collections.Counter(x['reason'] for x in lw)
    nassumed=len(qs)+len(found_words); nneeds=sum(1 for x in inputs if x['class']=='ITEM-MODEL-NOT-BUILT' or (x['class']=='the-OPEN' and k not in ('INV395','INV397','INV398')))
    nhisopen=sum(1 for x in inputs if x['class']=='the-OPEN' and k in ('INV395','INV397','INV398'))
    _isdone=lambda r: r in _DONE or r.startswith('walked: line ranked under ') or r.startswith('recorded under ')
    exact={r:n for r,n in lwc.items if not _isdone(r)}; 
    if nassumed: exact['ASSUMED input (optional-chosen value, not from the design / words / drawings / packet)']=nassumed
    if nneeds: exact['needs_sim (the number or item-specific model; not invented)']=nneeds
    _P=lambda i: SIMS[i].get('executed') and 'PARTIAL' in str(SIMS[i].get('verdict','')).upper[:40]
    gpart=[i for i in serv.get(k,) if _P(i) and GENERIC(i)]; spart=[i for i in serv.get(k,) if _P(i) and not GENERIC(i)]
    npart=len(gpart)+len(spart)   # : only a generic-kernel PARTIAL with no item sim in its place blocks
    phys_partial=[{'sim':i,'verdict':str(SIMS[i].get('verdict'))[:200],'names_a_needs_sim_part (the sizes / materials / tests; the-OPEN, not invented)':'needs_sim' in str(SIMS[i].get('verdict',''))} for i in spart]   # physics of the design: kept visible, no fix invented
    nfail=sum(1 for i in serv.get(k,) if SIMS[i].get('executed') and str(SIMS[i].get('verdict','')).upper.startswith('FAIL') and not (GENERIC(i) and k in ISIM))
    if nfail: exact['FAIL physics verdict on a serving sim (kept visible, )']=nfail
    if npart: exact['PARTIAL verdict on a serving sim (physics of the design kept visible; no fix invented)']=npart
    if not lw and k in _EX['items_with_no_option_phrase']:   # : cited words read in full; item model ranked or no alternatives in them
        reasons=[r for r in reasons if not r.startswith('no improvement loop over the options')]
    elif not lw:   # : every item not at P keeps an exact reason
        if not serv.get(k): exact['the line not in a ranked loop (no sim serves it in this run%s)'%('; row says SEALED, named only' if 'SEALED' in row else '')]=1
        else: exact['the line not in a ranked loop (the option-phrase search found 0 phrases in the words its row cites: a search limit, not a finding about the words; its %d serving sim(s) carry worst/middle/best or whole-script rc=0 only, no grid of the options)'%len(serv.get(k,))]=1
    _open=[r for r in lwc if not _isdone(r)]
    if lw and not _open:   # : every line of the options is ranked / walked / recorded, so the 'no grid of the options' reasons no longer hold
        reasons=[r for r in reasons if not (r.startswith('no improvement loop over the options') or 'other lines of it have no grid of the options' in r or 'other #386 lines have no option grid' in r)]
    if _open: reasons.append('line walk this pass over all %d of the option phrases its row cites: %s'%(len(lw),'; '.join('%d %s'%(n,r) for r,n in lwc.most_common if not _isdone(r))))
    if not n18ok: reasons.append('Nov 18 pass not executed for it')
    if not serv.get(k): reasons.append('no sim serves it in this run')
    ex=[i for i in serv.get(k,) if SIMS[i].get('executed')]
    if any(x['class']=='ITEM-MODEL-NOT-BUILT' for x in inputs): reasons.append('item-specific model not built yet (generic family kernels only on some lines)')
    if k not in ISIM and k not in _ITEMOK and ex and all('whole script re-run' in str(SIMS[i].get('status','')) for i in ex): reasons.append('its executed sims are whole-script re-runs whose inputs are not readable from the loop records (checked only as rc=0)')
    if k not in ISIM and k not in _ITEMOK and ex and not any(not i.startswith('sim_item_') for i in ex): reasons.append('only generic family-kernel sims serve it')
    if any(x['class']=='the-OPEN' for x in inputs) and k not in ('INV395','INV397','INV398'): reasons.append('the engine mass / Isp open (needs_sim, the number; not invented)')
    if npart: reasons.append('%d serving sim(s) with a PARTIAL verdict (kept visible; no fix invented)'%npart)
    vc=collections.Counter(('FAIL' if str(SIMS[i].get('verdict','')).upper.startswith('FAIL') else 'PARTIAL' if 'PARTIAL' in str(SIMS[i].get('verdict','')).upper[:12] else 'PASS/OTHER') for i in ex)
    _wv=[]; _rb=[]
    for i in sorted(serv.get(k,)):
        if i.startswith('itemsim_') or i in _EXEMPT or not SIMS[i].get('executed'): continue
        r=SIMS[i]; rb=_REB.get(i)
        if rb is not None:
            if rb['route'] in ('a','b'): _rb.append({'sim':i,'route':rb['route'],'result':rb.get('computed_result_short',rb.get('route_note',''))}); continue
            _wv.append((i,rb['why_not_done'])); continue
        if 'whole script re-run' in str(r.get('status','')): _wv.append((i,'whole-script section checked only as rc=0; its written inputs are not readable from the record and not walked'))
        elif any(r.get(x) not in (None,'None') for x in ('worst','mid','best')): _wv.append((i,'run-chosen worst/mid/best inputs not walked'))
    if _wv: reasons.append('%d serving sim(s) rest on run-chosen inputs that were not turned into a computed result (see serving_sims_with_unwalked_inputs)'%len(_wv))
    if k not in RULE and k not in SEALED:
        sid=ISIM.get(k)
        if not sid: reasons.append({'INV295':'no executed sim of this item has an option table of the alternatives: the words its row cites (read in full) name a goal and no alternatives, so there is nothing of the to put in a table',
                                    'INV326':'no executed sim of this item has an option table of the alternatives: its cited words (both of the messages in the share, read in full) ask for one solution and say "think of everything" (a try-all) but name no alternatives; walking PUBLIC rates alone is not the options, so it stays open'}.get(k,'no executed sim of this item has an option table of the alternatives'))
        else:
            if not SIMS[sid]['pass2_P_unmoved']: reasons.append('item sim P moved on pass 2')
            if SIMS[sid]['n_tables_with_his_alternatives']==0: reasons.append('its item sim has no table with two or more of the alternatives (the lines for it each name one option)')
            if SIMS[sid]['not_placed_total']: reasons.append('%d option(s) of the not placed in its item sim'%SIMS[sid]['not_placed_total'])
        _cid=set(x['his_words'] for x in LWI.get(k,[]) if 'option_words' in x and not str(x.get('reason','')).startswith(('not an option','recorded','walked: line ranked under','NAME choice')))
        _miss=sorted(i for i in _cid if i not in used_ids)
        if _miss: reasons.append('the words with option lines not referenced in any of its sims: %d'%len(_miss))
    if not _WORDS_CURRENT: reasons.append('the combine did not include all the words through the latest log entry (combine last %s, log last %s)'%(_CLAST,_LLAST))
    if k in SEALED: reasons=['SEALED: named only; not unsealed; no sim of the sealed contents']
    status=('CEILING-TEST CHECKS ALL TRUE ON PAPER (item sim of the alternatives executed, P unmoved on pass 2; every serving sim executed; no generic-kernel PARTIAL in place of the item model; no FAIL; no QUESTION and no spread left open; no optional-chosen; item model built; Nov 18 W/M/B executed; combine current; the lines ranked on the right item; ties kept); physics PARTIALs of the design kept visible: %d'%len(phys_partial)) if not reasons else 'OPEN: '+'; '.join(reasons)
    if k in ISIM or k in RULE: reasons=[r for r in reasons if not r.startswith('no improvement loop over the options') and 'option grid(s) of its sims ran' not in r]
    if k in RULE: reasons=[r for r in reasons if not r.startswith('no improvement loop over the options')]+(['the name choice stays open as a name choice (not a physics gap, not a card)'] if k=='INV045' else [])
    if HELD.get(k): status='HELD (%s; runs, stays held): '%HELD[k]+('item-level checks all true on paper' if not reasons else 'open: '+'; '.join(reasons))
    if k in RULE: status='RULE / RECORD ROW (%s): runs every pass; not a device invention; not marked; %s'%(RULE[k],('open items on it: '+'; '.join(reasons)) if reasons else 'no open item on it')
    items[k]={'title':row.split('|')[2].strip[:160] if row else '','held':HELD.get(k),'item_sim':ISIM.get(k),'rocket_walks (visible; not an open item)':rocket_note,('generic_sims_not_applicable_to_a_rule_row (kept on disk)' if k in RULE else 'generic_sims_superseded_by_item_sim (kept on disk)'):sorted(set(SUPERSEDED.get(k,[]))),'pointer_dropped_from_serving_sims':{p:POINTER[p] for p in DROPPED.get(k,[])},'generic_kernels_removed_from_serving_sims (replaced by the item sim; kept on disk)':REMOVED.get(k,[]),'serving_sims_list':sorted(serv.get(k,)),'serving_sims_with_unwalked_inputs':[{'sim':i,'why':w} for i,w in _wv],'serving_sims_rebuilt_ (route a or b; record in SERVING-REBUILD-.json)':_rb,'physics_PARTIAL_of_the_design (kept visible; no fix invented)':phys_partial,'packet':PACKET.get(k),'filed_fact':FILEDSPEC.get(k),
              'ready_note':status,'his_open_engine_numbers_visible (thrust / mass / Isp; not a blocker for the frame-and-engine rows)':nhisopen if k in ('INV395','INV397','INV398') else None,'his_words_found_for_assistant_inputs':found_words,'serving_sims':len(serv.get(k,)),'not_executed':notexec[:10],
              'his_option_phrases_in_cited_words (verbatim; facts)':his_opts,'not_at_P_reasons (exact counts)':exact,'his_option_lines_not_at_P (fact; one exact reason each)':[{'sim':g['sim'],'metric':g.get('metric'),'reason':('no better-direction in the record' if 'not ranked' in g['status'] else 'fewer than 2 of the options' if g['status'].startswith('not run') else 'grid status')+(' [option grid of a generic sim; the alternatives for this item are in %s]'%ISIM[k] if k in ISIM else ''),'detail':g['status'][:200]} for g in GEN.get(k,[]) if 'P' not in g]+[{'his_words':x['his_words'],'option_words':x['option_words'],'reason':x['reason'],'detail':(x.get('detail') if isinstance(x.get('detail'),str) else json.dumps(x.get('detail') or x.get('walk'),default=str)[:300])} for x in lw if x['reason']!='walked'],'his_option_lines_walked_this_pass':[x for x in lw if x['reason']=='walked'],'generic_option_grids_this_pass':[{'sim':g['sim'],'metric':g.get('metric'),'traced_his':g['traced_his'],'status':g['status'][:160]} for g in GEN.get(k,[])][:10],'input_class_counts':dict(collections.Counter(x['class'] for x in inputs)),'questions':[q['question'] for q in questions if q['item']==k][:12],
              'his_words_the_row_cites (what it is supposed to have)':hiswords,
              'his_words_cited_by_row_and_referenced_in_its_executed_sims':sorted(set(h['id'] for h in hiswords)&used_ids),
              'his_words_cited_by_row_not_referenced_in_any_of_its_sims (fact)':words_not_in_sims,
              'in_a_filed_spec':FILEDSPEC.get(k) or 'not established here; the separate check of every filed application (filed-check-, running elsewhere) answers this',
              'nov18':{'status':n18.get('pass_status'),'quantities':n18.get('quantities'),'counters':n18.get('his_counters (the items addressing the same loss words, ; options, not picks)')},
              'inputs':inputs[:40]}
split={'held for lawyer (stays held, still run)':sorted(k for k,v in items.items if v['held']),
       'unfiled, not held, ceiling-test checks all true on paper':sorted(k for k,v in items.items if not v['held'] and v['ready_note'].startswith('CEILING-TEST')),
       'unfiled, not held, rule / record rows (run; not device inventions; not marked)':sorted(k for k,v in items.items if not v['held'] and v['ready_note'].startswith('RULE')),
       'unfiled, not held, sealed (named only)':sorted(k for k,v in items.items if not v['held'] and v['ready_note'].startswith('OPEN: SEALED')),
       'unfiled, not held, open':sorted(k for k,v in items.items if not v['held'] and v['ready_note'].startswith('OPEN') and not v['ready_note'].startswith('OPEN: SEALED')),
       'already in a filed spec (fact from files)':FILEDSPEC}
cls=collections.Counter(c for v in items.values for c,n in v['input_class_counts'].items for _ in range(n))
J=SR.get('J_test_FAIL_reconciliation_',{})
out={'run':' run,  pass (every executed sim called this pass): gap ledger, ready note, unfiled vs held split','generated':time.strftime('%Y-%m-%d %H:%M PT'),'method':__doc__,
     'his_assume_catalog':{'note':CAT_NOTE,'entries':CATALOG},'loop':{'passes':L['passes'],'P_line_unchanged_on_last_pass':moved,'run_label':L.get('run')},
     'fail_counts':{'loop_tests_FAIL':sum(1 for v in L['tests'].values if str(v.get('status','')).upper.startswith('FAIL')),'rankings_J_tests_FAIL_in_loop':J.get('tests_FAIL_in_loop'),'rankings_tests_FAIL':J.get('tests_FAIL_in_loop'),'physics_tests_FAIL':J.get('tests_FAIL_from_physics_sims'),
                    'non_physics_tests_FAIL':J.get('tests_FAIL_not_physics'),'loop_test_status_full_strings (: FAIL / PARTIAL kept visible)':dict(collections.Counter(v.get('status') for v in L['tests'].values)),'distinct_FAIL_sims_section_B':J.get('distinct_FAIL_sims_in_section_B'),'all_physics_FAIL_trace_to_B':J.get('every_physics_test_FAIL_traces_to_section_B')},
     'input_class_counts_all_items':dict(cls),'limits':'classification reads marker words in the sim records (ASSUMED, EXAMPLE, SWEEP, PUBLIC, needs_sim). A value an earlier script used without any marker is not caught by this pass; whole-script re-runs are checked only by rc=0.','split':split,'items':items,'questions_hint_free':questions,
     'rocket':{'in_run':True,'rows':['INV395','INV397','INV398'],'engine':'the whole unit, bell included','hole_layouts':['12 holes','6 large / 2 mid / 6 small'],
               'walls_in':[1,2,3,4,6,8,12,16,24,32,48,64],'heights_m (current set)':list(range(120,129)),'heights_recorded_not_current':[176,178,179,180],'heights_from':'the current heights 120-128 m (none locked); 176/178/179/180 m recorded, not the current set, not in the live walk','diameters_m':[6,7,8,9,10,11,12,15,18,21],'locked':'none',
               'starship':'public comparison only, not the, not tiered','engine_mass_Isp':'needs_sim, not invented'}}
# : the two new unfiled items of Dec 4 evening (no master row number yet; no packet). Item models: step4/crystal-hyperlink-/
_CHD=S+'step4/crystal-hyperlink-/'
_NEW={'CRYSTAL-HYPERLINK':dict(title='Crystal hyperlink (the name; not for a filing title): crystal unit in the wrap-rack all-in-one items; joins, couplers, gel, materials, giant, role crystals, metamaterial',
   item_model=['CRYSTAL-HYPERLINK-.json','CRYSTAL-HYPERLINK-ADD-.json','CRYSTAL-HYPERLINK-ADD2-.json','CRYSTAL-HYPERLINK-DISAGG-.json','CRYSTAL-HYPERLINK-SUN-.json','CRYSTAL-HYPERLINK-CROSS4-.json','CRYSTAL-HYPERLINK-ORB-.json','ORB-FIT-.json','CRYSTAL-HYPERLINK-INVERTED2-.json','CRYSTAL-HYPERLINK-SCALES2-.json','CRYSTAL-HYPERLINK-CROSS5-.json','CRYSTAL-HYPERLINK-FLOAT-.json','CRYSTAL-HYPERLINK-HYPER-.json','CRYSTAL-HYPERLINK-HYPER2-.json','CRYSTAL-HYPERLINK-ACTIVE2-.json','CRYSTAL-HYPERLINK-SUPERLINK2-.json','CRYSTAL-HYPERLINK-PASCAL-.json','CRYSTAL-HYPERLINK-CAGE2-.json','CRYSTAL-HYPERLINK-WRAPVID3-.json','CRYSTAL-HYPERLINK-SMARTSUB-.json','CRYSTAL-HYPERLINK-VISC-.json','CRYSTAL-HYPERLINK-SITE2-.json','CRYSTAL-HYPERLINK-METEOR-.json','CRYSTAL-HYPERLINK-FRAME2-.json','OPTIONS-CHAINS-.json'],pass2='unchanged for the computed models (crystal, add, sun, cross4, orb, inverted2, scales2, hyper, hyper2, active2, superlink2); ORB-FIT, FLOAT and CROSS5 pass 2 is a JSON round-trip only (no option re-run)',
   open_reasons=['unit height h the-OPEN: walked as h/w from the "cube layout" (1/64..64); counts per space and the 1 ft stack count follow it',
     'logic depth x_L the-OPEN: swept 0.05-0.95; logic-link P flips at x_L = 0.5 (tie there)','unit mass, container tare, facility power and cooling per space the-OPEN: weight / power / cooling ends given as formulas, not numbers',
     'magnet strength in tesla, disturbance spectrum, gel response time, role area shares, tunnel heat share: the-OPEN / PUBLIC-unknown',
     '"clips" named in the brief as the coupler: not found in the inventions table; kept and flagged',
     'orb optical power, orb heat per part and eye-safety class need the source power: the-OPEN (walked per kW)','hyper unit at equal face area runs 2.3-24 K hotter than PN-9A (ACTIVE2); the HYPER2 verdict text says NO cooler while its best rows (larger spreading face) are cooler - kept visible',
     'floating orb: PUBLIC levitated emitters are microwatt-to-watt and drift; the fixed orb wins power, rate, drift and scale; a free ball of pure light cannot hold itself (stated)','superlink through concrete and metal walls needs a window, fibre or conductive feedthrough (seal point); radio through concrete costs 15 dB at 2.4 GHz and 117 dB at 28 GHz (3GPP)',
     'smart substance: fluid logic is 2e8-5e8x slower and ~1e6x less dense than CMOS (PUBLIC bubble / iontronic data); the hybrid (solid islands in a smart substance) is the best case; one pumped domain stops near ~10 m','superfluid version: no natural site reaches 2.17 K; cryocooler work cut 37 % at 190 K, 77-89 % at 70-35 K, radiator area then limits','#382 interlock: Fe-Ni pattern itself needs Myr cooling; engineered analogues (Ti / steel lamellae, laminates) computed from PUBLIC relations, bench on the materials still the measurement; CTE-mismatched pairs crack under engine thermal cycling',
     'sealed liquid fill needs an expansion volume (0.457 MPa per K for water); liquid-filled rooms exceed the PUBLIC 12 kPa data-centre floor rating per 3 m storey'],
   held=False),
 'CRYSTAL-MONITOR':dict(title='Crystal monitor / screen for the PC form (linked to Crystal hyperlink)',item_model=['CRYSTAL-HYPERLINK-.json (crystal_monitor_item, pc_fit)','CRYSTAL-HYPERLINK-ADD-.json (metamaterial)','DISPLAY-IN-FILED-SPECS-.json'],pass2='unchanged',
   open_reasons=['prism / metasurface colour-split efficiency PUBLIC-unknown here: only the 3x filter-stage bound is computed','no number of the for a screen; display baselines are PUBLIC typical values',
     'the words log was not searched for screens by this run (the rule bars grepping the words log into tool output); the 34 filed specs were searched'],held=False)}

# : later branches of Dec 4 evening (7:14-). Brand names (Hyperids / Hyperid) are ledger labels only, not titles.
_NEW.update({
 'WASTE-TO-ENERGY':dict(title='Waste-to-energy all-in-one, hubs and mobile conversion units',item_model=['WASTE-.json','WASTE-HUB-.json','GRAVITY-.json (gravity-fed inflow)'],pass2='unchanged',
   open_reasons=['site-specific tipping fees, power prices and waste mix the-OPEN (PUBLIC US means used)','spider family kept as the later collection path','emissions limits per site jurisdiction PUBLIC-dependent'],held=False),
 'PROTECTIVE-FIELD-DRESS':dict(title='Protective field dress: uniform and worn gear (protective only)',item_model=['PROTECTIVE-FIELD-DRESS-.json','PROTECTIVE-FIELD-DRESS-PIECES-.json','PROTECTIVE-FIELD-DRESS-ROLES-.json','LOCKUP-TRIGGER-.json','PASSIVE-WARNING-.json','SOFT-TO-HARD-.json','XLINK-SOFTHARD-.json'],pass2='unchanged (PIECES: JSON round-trip only)',
   open_reasons=['every protection claim needs standard tests (NIJ 0123.00 / 0101.06, MIL-PRF-32432, ANSI Z87.1, fragment V50)','plate areal densities are market-typical approximate values','rifle protection per kg is not beaten by any listed method (stated)','LOCKUP long-range fragment / blast rows are not physical (only near-field rows count)','detection and trigger specifics sealed'],held=False),
 'HYPERIDS':dict(title='Reconfigurable multi-function substance in a shaped container, and a helically twisted perforated-layer making method',item_model=['HYPERIDS-LEDGER-.json','HELIX-STACK2-.json','HELIX-STACK-.json','HYPERID-NEWSTATE-.json','WRING-.json','CASCADE-.json','LAVA-.json','CRYSTAL-HYPERLINK-SMARTSUB-.json','CRYSTAL-HYPERLINK-VISC-.json','CRYSTAL-HYPERLINK-SITE2-.json','HYPERID-VORTEX-.json','HYPERID-VORTEX4-.json','CATCH-PLACEMENT-.json','OVERSENSE-.json','HYPERID-VORTEX2-.json','HYPERID-VORTEX3-.json'],pass2='unchanged (CATCH: self-compare only)',
   open_reasons=['hex lock weave: no definition in the words log or master table (the-OPEN)','5.82 frequency: unit the-OPEN (run as Hz and MHz); 528 Hz / 7.83 Hz relaxing claims are PUBLIC-CLAIM','force-path residual 0 by model; no measurement made','no new substance made or measured: every Hyperid material is a paper candidate','fluid logic slower and less dense than chips; the hybrid is the best case','wring-out and cascade: output <= input + stored; ~eV per atom vs MeV per nucleon for nuclear','nuclear / antimatter / high-energy and self-sustaining release routes sealed, named only','HELIX raster resolution ~0.001 open fraction'],held=False),
 'GRAVITY':dict(title='Gravity for maneuvering, bouncing and power across the items',item_model=['GRAVITY-.json','CASCADE-.json','HIDDEN-SECTOR-.json (the-OPEN, speculative)'],pass2='unchanged',
   open_reasons=['static gravity gives net energy only through a height cycle or tides (stated)','no measured spin / charge coupling to gravity beyond GR','hidden sector: no detection to date; no known energy or thrust from dark matter or gravitons (the-OPEN, kept as an option)'],held=False)})
for _k,_v in _NEW.items:
    items[_k]=dict(title=_v['title'],held=False,status='open: '+'; '.join(_v['open_reasons']),ready_note='open (the-OPEN inputs keep P conditional; ties kept)',item_model_files=[_CHD+f.split(' ')[0] for f in _v['item_model']],pass2=_v['pass2'],
       not_at_P_reasons=_v['open_reasons'],packet='',input_class_counts={'the':'the filed PN-9A / PPA-16 values and the Dec 4 words','PUBLIC':'marked PUBLIC','SWEEP':'h/w, x_L, shares, magnet strength, gel volume, size'},questions=[],
       **{'his_words_the_row_cites (what it is supposed to have)':[],'his_words_cited_by_row_not_referenced_in_any_of_its_sims (fact)':[],'not_at_P_reasons (exact counts)':{r.split(':')[0][:60]:1 for r in _v['open_reasons']}},in_a_filed_spec='no (new unfiled; parts appear in filed PN-9A 64/210,233, PPA-16 64/205,358, PPA-17 64/206,028, PPA-18 64/206,175, PPA-19 64/209,179, PN-8A 64/209,401, PN-8E2 64/209,410)')
out['items']=items
_SUF=_os2.environ.get('OUT_SUFFIX','')
json.dump(out,open(S+'GAP-LEDGER-%s.json'%_SUF,'x'),indent=1)
with open(S+'GAP-LEDGER-%s.md'%_SUF,'x') as f:
    f.write('# Gap ledger, ready note, unfiled vs held ( run,  pass (every executed sim called this pass))\n\n'+__doc__+'\n\n## The assume catalog (verbatim)\n\n'+CAT_NOTE+'\n\n')
    for c in CATALOG: f.write('- %s (%s): "%s" (%s)\n'%(c['id'],c['when'],c['verbatim'].strip,c['context'][:160]))
    f.write('\n## Loop and FAIL counts\n\n- %s\n- P line unchanged on last pass: %s\n- %s\n\n'%(L.get('run'),moved,json.dumps(out['fail_counts'])))
    f.write('## Split\n\n')
    for a,b in split.items: f.write('- **%s** (%d): %s\n'%(a,len(b),', '.join(b) if isinstance(b,list) else '; '.join('%s = %s'%x for x in b.items)))
    f.write('\n## Per item\n\n')
    for k,v in items.items:
        f.write('### %s %s\n- %s%s\n- ready note: %s\n- inputs by class: %s\n- the words the row cites: %s\n- of those, not referenced in any of its sims: %s\n- in a filed spec: %s\n'%(k,v['title'][:90],('HELD: '+v['held']+'. ') if v['held'] else '',('Packet: '+v['packet']) if v['packet'] else '',v['ready_note'],json.dumps(v['input_class_counts']),
                ', '.join(h['id'] for h in v['his_words_the_row_cites (what it is supposed to have)']) or '-',', '.join(v['his_words_cited_by_row_not_referenced_in_any_of_its_sims (fact)']) or '-',v['in_a_filed_spec']))
        f.write('- not at P, exact reasons (counts): %s\n'%json.dumps(v['not_at_P_reasons (exact counts)']))
        for q in v['questions'][:6]: f.write('  - question: %s\n'%q)
qd={}
for q in questions: qd.setdefault((q['sim'],q['question'].split('for: ')[-1]),[]).append(q['item'])
with open(S+'QUESTIONS-HINT-FREE-%s.md'%_SUF,'x') as f:
    f.write('DRAFT for the parent to review; not sent. One line per sim input (items that share the sim listed together).\n\n')
    # : wall question REMOVED ( + : start at 1 inch, sims walk up and find the best; SWEEP, not a question, not a card)
    # : no most-per-hole question:  words answer it ("Run will figure out best")
    for (sm,pp),its in qd.items: f.write('- %s: in %s, what value or range of yours should be used for: %s?\n'%(', '.join(sorted(set(its))),sm,pp.rstrip('?')))
if 0:
    f.write('# DRAFT, NOT SENT. Hint-free questions (: only where a search of the words found nothing; a search miss is a search limit, not a finding about the numbers). No suggested values. Each replaces an optional-chosen value; nothing was put in its place.\n\n')
    for q in questions: f.write('- %s\n'%q['question'])
print('checks-true',[k for k,v in items.items if v['ready_note'].startswith('CEILING-TEST')]);print(len(items),{a:len(b) for a,b in split.items},dict(cls),'questions',len(questions))
