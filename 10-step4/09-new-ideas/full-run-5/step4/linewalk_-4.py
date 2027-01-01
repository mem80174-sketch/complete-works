""" LINE WALK ( run,  pass). For every item row of INVENTIONS-MASTER.md that the ledger covers, EVERY option phrase in the words the row cites
(no 12-line cap) is split into the alternatives (in the listed order). Each line is walked when at least 2 of the alternatives appear as options of a table in an
EXECUTED sim that serves the item, and the record's own unit text names the metric (strict tied of improve_). Walk A starts at the first listed alternative;
walk B restarts from the reached P. Nothing is invented: no option, number, depth, size or mechanism is added. A line that cannot be walked gets ONE exact reason:
  needs_sim                     the line is about ENGINE thrust / mass / Isp (stays needs_sim, the number, not invented)
  the line not in a ranked loop no executed sim of this item has a table whose options are the alternatives
  fewer than 2 of the options   only 0-1 of the alternatives found as options in a sim table of this item
  no better-direction in the record  2+ of the alternatives are options, but the record does not state which way is better for any metric
ASSUMED inputs are marked per item by the ledger (an ASSUMED input is a gap even when a line walks)."""
import re,collections,json
STOP=set('that this with have from they their them then than what when will would could should into your also just like make made more most some such were been being does done only over very much many best good same other others thing things stuff each every where which while about above below there these those because maybe want need know think ones said says idea ideas mine also even well'.split)
OPTRE=re.compile(r'[^.!?\n]*\b(?:or more|or best|or the best|either|options?|\d+\s*(?:or|to|-)\s*\d+|\bor\b)[^.!?\n]*',re.I)
NEEDSIM=re.compile(r'\b(thrust|isp|specific impulse|engine mass)\b',re.I)
def alts(phrase):
    parts=[p.strip(' ,;:"\'') for p in re.split(r'\s*(?:\band/or\b|\bor\b|,|/|\beither\b|\bvs\.?\b)\s*',phrase,flags=re.I)]
    out=[]
    for p in parts:
        kw=[w.lower for w in re.findall(r'[A-Za-z]{4,}',p) if w.lower not in STOP]
        nums=re.findall(r'(?<![\d.])\d+(?:\.\d+)?(?![\d.])',p)
        if kw or nums: out.append({'text':p[:80],'kw':kw[-3:],'nums':nums})
    return out
def keywords(s): return set(w.lower for w in re.findall(r'[A-Za-z]{4,}',s))
def amatch(a,key):
    kk=keywords(key); kn=set(re.findall(r'(?<![\d.])\d+(?:\.\d+)?(?![\d.])',key))
    if a['nums'] and not a['kw']: return bool(set(a['nums'])&kn) and len(a['nums'])==1
    return any(w in kk or (w+'s') in kk or (w.endswith('s') and w[:-1] in kk) for w in a['kw'])   # : whole word (or plural) only; no prefix hits (electricity != electrolysis)
NOTOPT={'serves','guard','his_words','kernels','families','report','routes','inputs','derived','closure','checks','counts','note','notes','sources','refs'}   # : fields that list kernel / report / route NAMES, not the design options (a word hit there is not the alternative as an option)
ROCKET={'INV395','INV397','INV398'}
HISH={120,121,122,123,124,125,126,127,128,176,178,179,180}; HISD={6,7,8,9,10,11,12,15,18,21}; HISW={1,2,3,4,6,8,12,16,24,32,48,64}
def rocket_line(k,ph,A,OWC):
    """lines of the rocket rows whose numbers are the heights / diameters / walls, the legs or the engines-per-hole: these lines ARE walked in sections B / C / D of improve_"""
    if k not in ROCKET: return None
    nums=[float(n) for a in A for n in a['nums']]
    if nums and any(n>=100 for n in nums) and all((n in HISH) or n<100 for n in nums):
        return ('no better-direction in the record','walked in the rocket option walk: all 13 of the heights (120-128, 176/178/179/180 m) x the 10 diameters incl. exact 9 + proportional x all 12 the walls (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64 in), CFRP; the words give no better-direction across heights or for walls ("highest logical", , no number), so no P; none locked')
    if re.search(r'split|legs?\b|\btri',ph,re.I):
        return ('walked; P at the edge of the open range','ENGINE split legs (whole unit, bell included) walked: %s improvements walk A / %s walk B; per-leg heat P on the last model option (the "or more" has no upper number), total throat heat goes the other way'%(OWC.get('legsA'),OWC.get('legsB')))
    if re.search(r'small|mids?\b|large|holes?\b|engines?\b|best amount|3-9|or more|or best|best not',ph,re.I) and nums and all(n<=21 for n in nums):
        return ('walked; P at the edge of the open range','engine holes, both the layouts walked: %s improvements walk A / %s walk B; P at the packing-table edge (the "or more" has no upper number; packing metric PUBLIC)'%(OWC.get('holesA'),OWC.get('holesB')))
    return None
def walk_lines(item_lines,serv,SIMS,tied,isnum,walk,OWC=None):
    OWC=OWC or {}
    """item_lines: {item:[{'id':tNu,'option_words':...}]}; serv: {item:set(sim ids)}"""
    res={}; cnt=collections.Counter; impA=impB=0
    for k,lines in item_lines.items:
        out=[]
        tabs=[]
        for sid in sorted(serv.get(k,)):
            v=SIMS.get(sid,{})
            if not v.get('executed'): continue
            for tk,t in v.items:   # : every dict-valued field of the record (not only table / cases), and one nested level, is checked for the alternatives as options
                if tk in NOTOPT or tk.startswith('P_his_options') or not isinstance(t,dict) or len(t)<2: continue
                tabs.append((sid,tk,t,str(v.get('unit','')).lower,v.get('better')))
                for k2,t2 in t.items:
                    if isinstance(t2,dict) and len(t2)>=2 and any(isinstance(x,(dict,int,float)) for x in t2.values): tabs.append((sid,tk+' / '+str(k2),t2,str(v.get('unit','')).lower,v.get('better')))
        for ln in lines:
            ph=ln['option_words']; A=alts(ph)
            rec={'his_words':ln['id'],'option_words':ph,'his_alternatives':[a['text'] for a in A]}
            if NEEDSIM.search(ph): rec.update({'reason':'needs_sim','detail':'ENGINE thrust / mass / Isp stays needs_sim (the number; not invented)'}); out.append(rec); cnt['needs_sim']+=1; continue
            rl=rocket_line(k,ph,A,OWC)
            if rl: rec.update({'reason':rl[0],'detail':rl[1]}); out.append(rec); cnt[rl[0]]+=1; continue
            best=None
            for sid,tk,t,unit,better in tabs:
                used=[]; seen=set
                for a in A:
                    hit=[str(o) for o in t if str(o) not in seen and amatch(a,str(o))]
                    if len(hit)==1: used.append((a['text'],hit[0])); seen.add(hit[0])
                if len(used)>=2:
                    cells={}
                    for alt,o in used:
                        ov=t.get(o) if o in t else t.get(int(o)) if o.isdigit else None
                        if isnum(ov): cells[o]={'__v':ov}
                        elif isinstance(ov,dict): cells[o]={x:y for x,y in ov.items if isnum(y)}
                    common=set.intersection(*[set(c) for c in cells.values]) if len(cells)>=2 else set
                    ranked=[]
                    for mk in sorted(common):
                        d=tied(mk,unit,better,len(common))
                        if not d: continue
                        order=[o for _,o in used]; val={o:cells[o].get(mk) for o in order}
                        P,i1,i2,path=walk(order,val,d)
                        ranked.append({'metric':mk,'better (from the record)':d,'paper_start':order[0],'P':P,'P_value':val[P],'walk_A_improvements':i1,'walk_B_improvements':i2,'P_on_his_last_listed_alternative':P==order[-1] and i1>0})
                    cand={'sim':sid,'grid':tk,'alternatives_found_as_options':used,'ranked':ranked}
                    if ranked: best=cand; break
                    if best is None: best=cand
                elif best is None and used: best={'sim':sid,'grid':tk,'alternatives_found_as_options':used,'ranked':None}
            if best and best.get('ranked'):
                rec.update({'reason':'walked','walk':best}); cnt['walked']+=1
                impA+=sum(r['walk_A_improvements'] for r in best['ranked']); impB+=sum(r['walk_B_improvements'] for r in best['ranked'])
            elif best and best['ranked'] is not None:
                rec.update({'reason':'no better-direction in the record','detail':best}); cnt['no better-direction in the record']+=1
            elif best:
                rec.update({'reason':'fewer than 2 of the options','detail':'only %d of the alternatives found as options (%s in %s)'%(len(best['alternatives_found_as_options']),best['grid'],best['sim'])}); cnt['fewer than 2 of the options']+=1
            else:
                rec.update({'reason':'the line not in a ranked loop','detail':'no executed sim of this item has a table whose options are the alternatives (%d tables checked)'%len(tabs)}); cnt['the line not in a ranked loop']+=1
            out.append(rec)
        res[k]=out
    return {'items':res,'counts':dict(cnt),'lines':sum(cnt.values),'walk_A_improvements':impA,'walk_B_improvements':impB}
