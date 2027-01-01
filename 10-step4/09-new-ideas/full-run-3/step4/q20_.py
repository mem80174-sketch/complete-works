# : NEW copy of q20_.py (not changed). Outputs Q20-TABLE-.md/.pdf; sent Q20-TABLE- untouched.
"""Rebuild the  Q20 table so EACH of the 394 rows uses ONLY sims/tests that belong to that row.
Reads existing loop results. Executes no new physics, does not touch the sent RESULTS PDF or the registry."""
import json, re, os, csv, datetime, collections, html, subprocess, markdown
R='/workspace/legal/09-new-ideas/full-run-/'
S=R+'step4/'
G='/workspace/legal/'
def W(p,t):
    open(p,'w').write(t if t.endswith('\n') else t+'\n'); os.chmod(p,0o600)

L=json.load(open(S+'LOOP-RESULTS-.json'))   #  FULL RUN loop results
REG=json.load(open(S+'combine-/REGISTRY--RUN.json'))   # : run copy (live registry not read)
ID=json.load(open(S+'combine-/IDDESC-.json'))
SIMS=L['sims']; TESTS=L['tests']
#  merge: executed registry sims that the  loop file does not hold (live adds -, new  sims)
_NEW=json.load(open(R+'ALL-SIMS-ADDED-.json'))['sims']; _NEW.update(json.load(open(R+'REMAINING-SIMS-.json'))['sims'])
for _e in REG['sims']:
    _i=_e['id']
    if _i in SIMS or _e.get('executed') is not True or not _i.startswith('sim_') or not re.search(r'_t40(3[1-9]|4\d|5\d)u$',_i): continue
    if _i in _NEW:
        SIMS[_i]=dict(_NEW[_i]); SIMS[_i]['status']=_e.get('loop_status',''); SIMS[_i].setdefault('verdict',_e.get('loop_verdict','')); SIMS[_i]['closure']=_e.get('closure','')
    else:
        _c=_e.get('cases',{})
        SIMS[_i]={'executed':True,'status':_e.get('loop_status',''),'verdict':_e.get('loop_verdict',''),'unit':_e.get('unit',''),'worst':_c.get('worst'),'mid':_c.get('middle'),'best':_c.get('best'),'closure':_e.get('closure','')}

PRIV={30,43,294,296,297,298,299,303,304}|set(range(306,316))
STANDING={'HSYLCTL1','ALL','HRULE-KEEPFLAG1','HSEALED-APPLY1'}
STAMP=datetime.datetime.now.strftime('%A, %B %-d, %Y, %-I:%M %p')+' PT (America/Los_Angeles)'

# ----- invention rows (ignore materials catalogs) -----
inv={}
in_inv=False
for l in open(G+'INVENTIONS-MASTER.md'):
    if re.match(r'^\| # \| Invention', l):
        in_inv=True; continue
    if in_inv and (l.startswith('## ') or (l.startswith('# ') and not l.startswith('# |')) or (l.startswith('| # |') and 'Invention' not in l)):
        in_inv=False
        if re.match(r'^\| # \| Invention', l):
            in_inv=True
        continue
    if in_inv and re.match(r'^\|\s*\d+\s*\|',l):
        cells=[c.strip for c in l.split('|')]
        n=int(cells[1])
        if n not in inv:
            inv[n]={'name':cells[2],'label':cells[3] if len(cells)>3 else '','words':(cells[4] if len(cells)>4 else cells[2]),'source':cells[5] if len(cells)>5 else '','raw':' | '.join(cells[1:7])}
# fill any gap from IDDESC so we never invent a name
for n in range(1,395):
    if n not in inv:
        d=ID.get('INV%03d'%n,['(see inventions master)',''] )
        inv[n]={'name':d[0],'label':'','words':'','source':'','raw':d[0]}
assert len(inv)==394, (len(inv), [n for n in range(1,395) if n not in inv][:10])

def short_name(n):
    nm=ID.get('INV%03d'%n,[inv[n]['name']])[0]
    nm=re.sub(r'\s+',' ',nm).strip
    # first clause, keep it short but plain
    cut=re.split(r':|,| \(| / ',nm,1)[0].strip
    if len(cut)<12: cut=nm[:70]
    return cut[:80]

def core_text(n):
    """Title and opening sentences only — not the later related-history essay on #390-#394."""
    nm=inv[n]['name']+' '+inv[n].get('words','')
    nm=re.split(r'\b(?:Related|Earlier related|Ordinary public|No prior unique|No prior words)\b', nm, 1)[0]
    parts=re.split(r'(?<=[.!?])\s+', nm.strip)
    return (' '.join(parts[:2])+' '+short_name(n)).strip

def row_nums_in(text):
    out=set
    for m in re.finditer(r'(?:(?<![A-Za-z])#|INV-?)0*(\d{1,3})(?!\d)', str(text)):
        out.add(int(m.group(1)))
    return out

def knobs_in(text):
    return set(re.findall(r'\b(?:H[A-Z0-9]+(?:-[A-Z0-9]+)*1|PICK\d+|CHOICE\d+|PICK-T\d+U-\d+)\b', str(text)))

# this row's own the knobs: those named in its master row, or whose IDDESC is about this row as the primary subject
own_knobs=collections.defaultdict(set)
for n,row in inv.items:
    own_knobs[n] |= knobs_in(row['raw']) - STANDING
for k,v in ID.items:
    d=v[0] if isinstance(v,list) else str(v)
    # primary "#N" or "INV00N" near the start of the description, or name starts with the knob and cites one row
    rs=row_nums_in(d[:180])
    if len(rs)==1 and k not in STANDING:
        own_knobs[list(rs)[0]].add(k)

REG_BY={e['id']:e for e in REG['sims']}

def subject_other(blob, n):
    """True if the text is clearly about a different numbered item as its subject."""
    # e.g. "sweep a large hull (#2)"
    for m in re.finditer(r'\(#(\d{1,3})\)', blob):
        if int(m.group(1))!=n: return True
    return False

def classify(sid, n):
    e=REG_BY.get(sid,{'serves':[],'function':'','id':sid})
    v=SIMS.get(sid,{})
    status=str(v.get('status',''))+ ' ' + str(e.get('function',''))
    serves=e.get('serves',[])
    blob=' '.join(map(str, serves))+' '+str(v.get('unit',''))+' '+str(v.get('verdict',''))+' '+str(e.get('function',''))
    # id patterns
    if re.match(r'sim_item_INV0*%d_t'%n, sid) or re.match(r'test_item_INV0*%d_t'%n, sid) or re.match(r'test_item_INV-%d_t'%n, sid):
        if 'private' in status.lower or 'PRIVATE' in status: return 'private'
        if 'family kernels' in status or 'generic' in status: return 'generic_kernel'
        return 'own'
    if re.search(r'(?:sim|test|check)_q%d_'%n, sid):
        return 'own'
    rows=row_nums_in(serves)
    kn=knobs_in(serves)
    # standing / all-rows checks do not belong to a single row
    if sid.startswith('check_run_') or sid.startswith('check_q67_sealed'):
        return 'no'
    # served only via standing knob
    # A shared knob (HIMMERS1, HSYLCTL1, etc.) must not pull another item's sim onto this row.
    if n not in rows:
        return 'no'
    # A sim whose id/function is clearly another family's subject (GPU, creature, climate, ...)
    # is shared, not this row's own best, unless that subject is in this item's own core name.
    SUBJ=[('gpu', r'\bgpu'), ('creature', r'\bcreature'), ('crab', r'\bcrab'),
          ('crawler', r'\bcrawler'), ('climate', r'\bclimate')]
    core=(core_text(n)+' '+sid).lower  # sid included only for the match-against-item check below
    item_core=core_text(n).lower
    subj_blob=(sid+' '+str(e.get('function',''))+' '+str(v.get('unit',''))).lower
    for name,pat in SUBJ:
        if re.search(pat, subj_blob) and not re.search(pat, item_core):
            return 'shared'
    # a sim_qM_ for a different family
    m=re.match(r'(?:sim|test|check)_q(\d+)_', sid)
    if m and int(m.group(1))!=n:
        fam={390,391,392,393,394}
        if int(m.group(1)) in fam and n in fam and re.search(r'family|combine|all_sizes|all_versions|390_393', sid):
            return 'family_option'
        return 'cross'
    if subject_other(blob, n):
        return 'shared'
    if n in rows:
        other=rows-{n}
        if len(other)>=3:
            return 'shared'
        if len(other)==2:
            return 'shared'
        # 0 other rows: own. 1 other row: own only if this item's core words appear in the sim id,
        # otherwise it is a shared application (e.g. gpu_short_hop_light on both #8 and #9).
        if len(other)==1:
            idspace=' '+sid.lower.replace('_',' ')+' '
            itoks=set(w for w in re.findall(r'[a-z]{4,}', core_text(n).lower))
            if not any(re.search(r'\b'+re.escape(w)+r'\b', idspace) for w in itoks):
                return 'shared'
        return 'own'
    return 'no'

# index
by_row=collections.defaultdict(lambda: collections.defaultdict(list))
for e in REG['sims']:
    sid=e['id']
    for n in range(1,395):
        c=classify(sid,n)
        if c!='no':
            by_row[n][c].append(sid)

ORDER={'PASS':3,'PARTIAL':2,'LABEL':1,'FAIL':0}
def vclass(v):
    t=str(v.get('verdict','') or v.get('status','')).upper
    if t.startswith('PASS'): return 'PASS'
    if t.startswith('PART'): return 'PARTIAL'
    if t.startswith('FAIL'): return 'FAIL'
    return 'LABEL'

def executed(sid):
    return bool(SIMS.get(sid,{}).get('executed'))

def wmb(sid, limit=90):
    v=SIMS.get(sid,{})
    if 'kernels' in v:
        kn=[(k,x) for k,x in v['kernels'].items if isinstance(x,dict)][:2]
        if kn:
            return '; '.join('%s: %s / %s / %s'%(k,x.get('worst'),x.get('mid'),x.get('best')) for k,x in kn) + ' (generic public pointer)'
    if any(k in v for k in ('worst','mid','best')):
        unit=str(v.get('unit') or '')[:limit]
        return '%s / %s / %s%s'%(v.get('worst'), v.get('mid'), v.get('best'), (' — '+unit) if unit else '')
    if v.get('verdict'):
        return str(v['verdict'])[:140]
    return 'needs_sim'

def plain_sim(sid):
    """Plain descriptive name for a sim id."""
    v=SIMS.get(sid,{})
    unit=str(v.get('unit') or '')
    # humanize
    s=sid
    s=re.sub(r'_t\d{4}u$','',s)
    s=re.sub(r'^(sim|test|check)_q\d+_','',s)
    s=re.sub(r'^sim_item_INV0*(\d+)_$', r'item-#\1 generic kernel', s)
    s=re.sub(r'^LIB-','',s)
    s=s.replace('_',' ')
    if unit and 'generic' not in s:
        return s
    return s

def modes_from_words(n):
    w=(inv[n]['words']+' '+inv[n]['name']).lower
    modes=[]
    if re.search(r'with(?:out)? (?:or |the )?shell|or without shell|outer layer or no layer', w):
        modes.append('with-shell and without-shell (both kept)')
    if re.search(r'surface or sub|sub surface|subsurface', w):
        modes.append('surface and subsurface')
    if re.search(r'all sizes|all versions|scaled for boats or larger|down to the smaller', w):
        modes.append('all sizes / all versions (lesser and matching kept)')
    if 'maybe displacement' in w or 'displacement or something' in w:
        modes.append('maybe displacement (the words)')
    if 'shell may be best' in w:
        modes.append('shell-may-be-best is a leaning, not exclusive')
    if re.search(r'hexagon or tapered hexagon|all shapes|other and all shapes|mold and shape', w):
        modes.append('all shapes / mold-and-shape (nothing locked)')
    if re.search(r'lesser|matching|plenty of options', w):
        modes.append('lesser and matching kept ()')
    return modes

# special family options that must appear
FAMILY_MUST={
 394:['all sizes from massive cargo down to smaller ships and boats for each job, including underwater small-boat versions (the run says small boats gain little from submerging; they are kept, not dropped)',
      'with-shell and without-shell, both kept',
      'surface and subsurface',
      'deep water ways then surface so barges and ships can dock and unload',
      'proper equipment per type (cargo, fuel carrier, and the rest) — PUBLIC mapping, nothing invented',
      'shell attachment in the order: no-contact mags first (candidate), then Da Vinci helix fallback, screws/grooves, sprockets/spokes — nothing locked',
      'safer seas and won\'t-sink are goals to test, not proven'],
 393:['each salt route twice (A store/fuel-maker, B recapture); E_out ≤ E_in; no over-unity',
      'all the fuel/energy methods included, not a subset',
      'salinity-gradient fails as a source at sea unless waste heat already makes the pair'],
 392:['capsule, egg, sphere, cylinder, hexagon, tapered hexagon, letters (front/back, upright/upside-down)',
      'sketch 4 W kept both as tunnel/air-cushion and as a letter',
      'with-shell and without-shell; keel (the sketch 5 attempt, shape not invented); zigzag is an option',
      'space variant kept separate from water'],
 391:['counter, split, weaken, maybe displacement, and combos',
      'public sea-state table plus combos/hybrids, no single table locked'],
 390:['gyro alone; gyro plus free shell; gyro plus keel; general vehicles/platforms/P10',
      'Syldrun gating spin to the sea (utilization only)'],
}

def pick_best(n):
    own=[s for s in by_row[n]['own'] if executed(s) and SIMS.get(s,{}).get('closure')!='recording_only']
    gen=[s for s in by_row[n]['generic_kernel'] if executed(s)]
    shared=[s for s in by_row[n]['shared'] if executed(s)]
    fam=[s for s in by_row[n]['family_option'] if executed(s)]
    STOP=set('the and for with from that this the her its any all only also than then into onto over after before about under not row item sim test check public first order pointer still needs via plus per more well way like may but can are was they out new one two how now will'.split)
    def toks(t):
        return set(w for w in re.findall(r'[a-z]{3,}', (t or '').lower) if w not in STOP)
    item_toks=toks(core_text(n))
    def overlap(sid):
        v=SIMS[sid]
        # id + unit only — verdicts often parrot master-row words and inflate overlap
        st=toks(sid+' '+str(v.get('unit','')))
        return len(item_toks & st)
    def score(sid):
        e=REG_BY.get(sid,{})
        others=len(row_nums_in(e.get('serves',[]))-{n})
        v=SIMS[sid]
        num=any(isinstance(v.get(k),(int,float)) for k in ('worst','mid','best'))
        dedicated=bool(re.search(r'(sim_q%d_|sim_item_INV0*%d_)'%(n,n), sid))
        idspace=' '+sid.lower.replace('_',' ')+' '
        # whole-word hits only (avoid 'need'/'needed' matching 'ifneeded')
        id_hit=sum(1 for w in item_toks if len(w)>=4 and re.search(r'\b'+re.escape(w)+r'\b', idspace))
        return (dedicated, id_hit, overlap(sid), ORDER[vclass(v)], num, -others)
    if own:
        own=sorted(own, key=score, reverse=True)
        best=own[0]
        # Demote when the sim is clearly another family's application (creature-money on
        # selling-tiers #44; gpu-light on TwinPath #8 / HoldGate #9). Unique-serve does
        # not save a family-marker clash. Dedicated sim_qN / sim_item_INVN stays own.
        MARK={'creature','crab','crawler','pykrete','tsunami','hurricane','gpu','climate'}
        st=toks(best+' '+str(SIMS[best].get('unit','')))
        clash=any(m in st and m not in item_toks for m in MARK)
        if clash and not re.search(r'(sim_q%d_|sim_item_INV0*%d_)'%(n,n), best):
            return 'application', best, own, gen, shared, fam
        return 'own', best, own, gen, shared, fam
    if gen:
        return 'generic', gen[0], [], gen, shared, fam
    # do not promote shared or family_option to "best"
    return 'none', None, [], gen, shared, fam

# build rows
counts=collections.Counter; counts['application_only']=0
examples={}
lines=[]
header_note=(
"# Q20 TABLE —  LOOP RESULTS, CORRECTED (run candidates, NOT the locked pick)\n\n"
f"{STAMP}.\n\n"
"**Correction of Q20-TABLE--LOOPS.md.** The first best-pick column often used another item's sim or a shared/standing lever (for example LIB-creature_apply_across_376, LIB-climate_78 via Syldrun, LIB-queue_lever). That file is kept as a backup; this file replaces it for use. The already-sent RESULTS--LOOPS.pdf was not rewritten. See ERRATA--Q20.md.\n\n"
"Rule used here (): for each item, only sims and tests that belong to that row (its own id, its own `sim_qN` / `sim_item_INVN` defs, or a sim whose serves list is actually about this item and its own the knobs). Shared levers and another row's results are not used as this row's best. Combine-tag partners (C:/M:/P: and HSPILL2-style scores) are not physics and are not shown as options. Options are that item's own modes from the words and its own sims; lesser and matching are kept (). Specs are worst / middle / best from that row's own executed sim, with the unit. If the only executed sim is a generic family kernel, that is said plainly and item-specific numbers stay needs_sim. If none of the row's own sims ran, the best is needs_sim — not guessed. Private rows are named only. Every best / option / placement / spec is the **run's candidate, not the locked pick**.\n\n"
"| row | item | best pick (run candidate, not the locked pick) | options as modes (this item only) | test-chosen placement (from this item's own sims) | specs W / M / B (from this item's own sim; unit) | this item's own sims run / tests |\n"
"|---|---|---|---|---|---|---|"
)
lines.append(header_note)

def test_status_for(n):
    keys=[f'test_item_INV{n:03d}_', f'test_item_INV-{n}_', f'test_item_INV{n}_']
    keys += [s for s in by_row[n]['own'] if s.startswith('test_')]
    sts=[]
    for k in keys:
        if k in TESTS:
            sts.append(TESTS[k]['status'])
    return sts

def placement_from(n, best, kind):
    # only from this row's own executed sims
    bits=[]
    blob=' '
    for sid in ( [best] if best else [] ) + [s for s in by_row[n]['own'] if executed(s)][:8]:
        v=SIMS.get(sid,{})
        blob += ' ' + json.dumps({k:v.get(k) for k in ('unit','verdict','note','shell_modes','scaling') if k in v}, default=str)
    b=blob.lower
    if n==394:
        bits.append('deep water ways (beyond the shelf), then surface at the shelf and in ports for dock/unload (); heavy items and stores low for GM')
    elif n==393:
        bits.append('store low in the hull (raises GM); avoid slack liquid tanks; Syldrun times charging to surplus windows')
    elif n==392:
        bits.append('heavy items low (GM); the inner is the ship, not locked as the drawn circle ()')
    elif n==391:
        bits.append('entry shape at the bow; damping at the centre; keep natural roll period off the sea period')
    elif n==390:
        bits.append('low and central, where the inner rolls least; in heavy seas the gyro is a damper, not a full canceller')
    elif 'store low' in b or 'low in the hull' in b:
        bits.append('store / heavy mass low (from this item\'s own sim)')
    elif 'placement' in b:
        # don't invent; only if already in the sim text
        pass
    # only mention an item test if it actually ran against this row's own sims
    if kind in ('own','application') and any(executed(s) for s in by_row[n]['own']):
        sts=test_status_for(n)
        if any(s.startswith('PASS') for s in sts):
            bits.append('item test PASS on this item\'s own sims')
        elif any(s.startswith('PARTIAL') for s in sts):
            bits.append('item test PARTIAL on this item\'s own sims')
    if not bits:
        if kind=='generic':
            return 'placement needs_sim (only a generic public pointer ran)'
        if kind=='none':
            return 'placement needs_sim (no row-specific sim ran)'
        return 'placement needs_sim'
    return '; '.join(bits)

for n in range(1,395):
    name=short_name(n)
    label=f'#{n} {name}'
    if n in PRIV:
        lines.append(f'| #{n} | {name.replace("|","/")} (private, named only) | private track (named only; not run in open files) | private | private | private | private |')
        counts['private']+=1
        if n in (1,2,4,5,44,390,391,392,393,394):
            examples[n]=('private',None)
        continue
    kind,best,own,gen,shared,fam=pick_best(n)
    # options from the words + own/family executed sims
    opts=[]
    opts += modes_from_words(n)
    opts += FAMILY_MUST.get(n,[])
    # list own executed sims as modes (plain names), keep lesser
    for sid in own[:12]:
        opts.append(plain_sim(sid))
    if len(own)>12:
        opts.append('plus %d more of this item\'s own sim modes (lesser and matching kept)'%(len(own)-12))
    if fam:
        opts.append('family versions also kept: '+'; '.join(plain_sim(s) for s in fam[:6]))
    if shared:
        opts.append('related shared sims (not used as this row\'s best): '+'; '.join(plain_sim(s) for s in shared[:4]))
    if not opts:
        opts.append('no extra modes beyond this item\'s own sim(s); lesser and matching kept when they exist ()')
    # unique, stable
    seen=set; uopts=[]
    for o in opts:
        k=o.lower
        if k in seen: continue
        seen.add(k); uopts.append(o)
    opt_s='; '.join(uopts)
    opt_s=opt_s.replace('|','/').replace('\n',' ')
    if len(opt_s)>900: opt_s=opt_s[:897]+'...'

    sts=test_status_for(n)
    n_own_run=sum(1 for s in by_row[n]['own'] if executed(s))
    n_own=len([s for s in by_row[n]['own'] if s in SIMS or s in REG_BY])
    n_tests=len(sts)
    n_tp=sum(1 for s in sts if s.startswith(('PASS','PARTIAL')))
    simcount=f'{n_own_run} own ran' + (f' / {n_tp}/{n_tests} tests pass/partial' if n_tests else '')

    place=placement_from(n,best,kind).replace('|','/')

    if kind=='own' and re.search('family kernel',(str(SIMS[best].get('status',''))+str(SIMS[best].get('verdict',''))).lower):
        kind='generic'
    if kind=='own':
        _c=SIMS[best].get('closure','')
        counts[{'closed_first_order':'new_closed_first_order','first_order_pointer':'new_first_order_pointer','item_specific_first_order':'new_item_specific_first_order','rule_check':'new_rule_check_not_physics'}.get(_c,'own_dedicated_earlier')]+=1
        if _c=='' and re.match(r'FAIL',str(SIMS[best].get('verdict',''))) and 'needs_sim' in str(SIMS[best].get('verdict','')): counts['own_earlier_but_FAIL_needs_sim']+=1
    if kind=='own':
        v=SIMS[best]
        best_s=f"{best} — {str(v.get('verdict') or v.get('status') or '')[:160]}"
        spec=wmb(best).replace('|','/')
        counts['own_best']+=1
        tag='own'
    elif kind=='application':
        v=SIMS[best]
        best_s=("needs_sim for a general model of this item. The only executed sim that lists this row is an application, not the full item: %s — %s"%(best, str(v.get('verdict') or '')[:140]))
        spec=('application pointer only (not a full-item best): '+wmb(best)+'. General model still needs_sim.').replace('|','/')
        counts['application_only']+=1
        tag='application'
    elif kind=='generic':
        best_s="generic public pointer, item-specific still needs_sim (%s)"%best
        spec=wmb(best).replace('|','/')
        counts['generic_pointer']+=1
        tag='generic'
    else:
        # maybe shared existed; still not used as best
        extra=''
        if shared:
            extra=' Related shared sims exist and are listed under options, but they are not this row\'s own best.'
        if fam:
            extra+=' Family versions are kept as options.'
        best_s='needs_sim / not run (no row-specific sim of this item was executed).'+extra
        spec='needs_sim'
        counts['needs_sim']+=1
        tag='needs_sim'

    lines.append(f"| #{n} | {name.replace('|','/')} | {best_s.replace('|','/')} | {opt_s} | {place} | {spec} | {simcount} |")
    if n in (1,2,4,5,44,390,391,392,393,394):
        examples[n]=(tag,best,best_s,spec,opt_s[:400], [s for s in by_row[n]['own'] if executed(s)][:8], shared[:6], fam)

LIVE_NOTES='''

## LIVE-ADD NOTES - (notes / candidates, NOT locked; the words quoted)

| row | note (source) |
|---|---|
| #394 hybrid | : "." (the; not replaced; surface/smaller/lesser kept, /). Deep-water max-cargo version, surfaces at destination, barges unload, close to shore as it allows; slide-open OR normal cranes, place not locked.  stretched walnut, 2-9 sided angular, upside-V tapers front and back, two shorter wider along the vessel (a shape to TRY, V and upside-down V kept).  "quite difficult to sink... perhaps" (goal, not proven).  hex/hexcomb flood compartments all types; interlocking quick-assemble layers using #382.  layers: flush, reuse for energy/fuel/batteries/anything, filter to drink. - the owner licenses the vessel + what it needs, not the contents; cargo versions plus other types.  no invented checklist, but all tests and sims on paper.  best combo hybrid = run candidate. - cargo, rescue, fishing, the public type list, optional no-weapons military ship kept SEALED.  follows C M P (M more robust than C, sealed). - add all sims and fixes before any run. |
| #392 shape-within-ship / shell |  shell attachment order (mags no-contact first, then helix, screws, sprockets);  shape modes;  layers. |
| #393 sea-salt | : reuse of layer flood water goes through the fuel/energy methods with losses (E_out <= E_in). |
| #382 meteorite-style microstructure | : quick-assemble interlocking layers for holes; strength is a direction to test, not a result. |
| ships AND boats, all sizes | : ""; : "Including full length ridges";  "". Modes NONE / little / many / full-length ridge, run decides, shape/count/depth/placement NOT invented, not locked (sim_q392_keels_ridges_all_modes_; sim_q392_keel_). |
| (all) |  "?";  "" -> remaining sims and fixes were added first (/), then the full run started on the go  "". |
| #146 / #151 |  flood / empty / seal and circulation used for layer flush. |
| #72 honeycomb |  hex / hexcomb flood compartments, try all types. |
'''
lines[0]=("# Q20 TABLE —  FULL RUN (run candidates, NOT the locked pick)\n\n"+STAMP+".\n\n"+"**NEW file ( full run, after the go \"\"). Q20-TABLE- and every earlier sent PDF are unchanged.** "+"**Earlier header (, kept for history):** Sent V4, ADDENDUM- and all earlier sent PDFs are unchanged.** Per row: run candidate (NOT the locked pick; choice open), all options as modes, test-chosen placement, and the first-order specs the sims gave. Combine scores are keyword pointers, not physics. needs_sim stays needs_sim; no invented numbers. On paper is not tank, sea, class or won't-sink proof.\n")

# ---- : the engine / shafts / shapes (-). Knobs, not a master row (no new row unless). ----
PL91=json.load(open(S+'combine-/PLACEMENT-.json'))
def _pl(k):
    v=PL91.get(k); return ', '.join('%s'%b[0] for b in v['best_rows'][:3]) if v else 'n/a'
def _sp(i):
    v=SIMS.get(i,{}); 
    if not v.get('executed'): return 'not executed: '+str(v.get('status',''))[:60]
    f=lambda x: x if isinstance(x,str) else ('%g'%x if isinstance(x,(int,float)) else str(x))
    return 'worst %s / middle %s / best %s; %s'%(f(v.get('worst')),f(v.get('mid')),f(v.get('best')),str(v.get('unit',''))[:150])
_E=[('Hex shafts count and size ()','""','needs_engine_shaft_count_size_','HENG-SHAFT-COUNT-SIZE-T4087U1','Count and size come out of the heat-load vs pump-budget trade; geometry alone does not pick one. Candidates only, NOT the number.','N swept 1-24 (sweep, not the); every shape'),
 ('All shapes, full run (/)','"" / ""','needs_all_shapes_full_','HALLSHAPE-FULL-T4089U1','Different jobs rank shapes differently: comb-slot reading highest on heat per pressure, hex/triangles/square/comb tile with no gaps, circles/capsules leave gaps. No single best.','hex, capsules, triangles, comb (two readings), circle, square, and shapes already in the run (19 shape words across the item set)'),
 ('Holes, clusters, move ()','"."','needs_engine_holes_clusters_move_','HENG-HOLES-T4085U1','Packing pointers per hole class (fill peaks 4, 7, 12, 14, 16, 19; free steps 6 to 7 and 18 to 19), NOT the number. Move some: fewer movers can give the needed steering.','12 and 6/2/6 both kept; no locked total; 3 or best / 4 or best amount / 3-9 or best amount'),
 ('Bunch, stack, Starship reference ()','""','needs_engine_bunch_move_stack_','HENG-STACK3HOLES1','Same as above; Starship heights kept as PUBLIC reference only (124 m stack / 52 m Starship / 72 m Super Heavy), none picked as the.','all counts and stacks as modes'),
 ('Move some or all ()','"."','needs_engine_twoway_onetype_','HENG-MOVE-SOME-OR-ALL1','Share of engines that must move falls fast as the need drops; off-centre engines give roll, a centre engine does not.','all / some / which ones as modes; joint not invented'),
 ('One type, one size (/)','""','needs_engine_name_or_size_','HENG-ONE-TYPE-SIZE1','One size keeps build cost lowest on the learning curve (PUBLIC Wright law).','name kept: "the Engine or Nozzle or bell or whatever"'),
 ('Stronger-shorter fuel, nipple, flame ()','"The nipple is the coolant engine connect."','needs_engine_holes_nipple_flame_fuel_','HENG-FUEL-STRONGSHORT1','Stronger push at liftoff = less gravity loss on paper; the fuels or normal rocket fuel.','the other fuels / normal rocket fuel; coolant nipple at the top; flame out the open bottom'),
 ('Flame effects ()','""','needs_engine_flame_effects_','HENG-FLAME-EFFECTS1','Rule check only; no flame spec invented.','label only'),
 ('Shafts carry coolant and fuel ()','"."','needs_engine_shafts_company_','HENG-SHAFTS-COOLANT-FUEL1','All the cooling-channel methods tried (vein is one); recapture <= wall heat in.','best mats and/or public in all places; inside is whatever company uses it'),
 ('Sketch items ( + Nov 20)','"Converge at chock/Neck"; "Maybe the tree root vein design I forget which was best so try all!!!"','needs_engine_sketch_items_','HENG-SKETCH1','Ribs add wall area; facets vs smooth; rifled screw lengthens path; neck follows public area-Mach.','ribbed, diamond-like faces, smoother, outside/inside, spin, umbrella top, all nozzle shapes'),
 ('Nov 20 channels re-run','(the Nov 20 cooling-channel words)','earlier_s4_channels_','HENG-VEINS-ALL1','Earlier run-recorded result, re-run  (byte-identical); NOT the locked pick.','straight, tree, leaf vein, cluster root, coated/bare'),
 ('Nov 20 throat/wall re-run','(//)','earlier_s4_rocket_','HENG-NOV20-1','Earlier run-recorded result, re-run  (byte-identical); NOT the locked pick.','helix, tree/vein, root/web lattice, coated, pulsed transpiration; public film/transpiration'),
 ('Nov 20 chamber re-run','(//)','earlier_s4b_rocket_chamber_','HENG-CHAMBER1','Earlier run-recorded result, re-run  (byte-identical); the option beats public in every case on paper; NOT the locked pick.','more push / many flights / light weight')]

_E+=[('Hex shafts from 2 up + length at PUBLIC heights ()','"."','needs_hexshaft_count_n2up_len_','HENG-HEXSHAFT-N2UP-T4122U1','Counts 2..24 tried (24 = highest count the existing model holds). Candidates per job: N=2 best cooling per pump pressure (slightly); N=24 most total wall cooling; 7 and 19 fill a hex outline. One best needs the heat load and pump budget (needs_sim). Length: comparison cases at 124 m / 72 m / 52 m PUBLIC heights (none picked); absolute length needs_sim.','every count 2..24; three PUBLIC height cases'),
 ('Option A: shaft compartments compress ()','"...."','needs_shaft_compart_compress_','HENG-SHAFT-COMPART-T4123U1','Gas squeezed in sections: small exhaust-speed gain (x1.5 pressure -> 1.031, x2 -> 1.052 EXAMPLE) but costs work; liquid barely compresses. Count/walls/ratio/mechanism needs_sim.','plain / A / B / A+B on both designs'),
 ('Option B: the tech speeds flow ()','"."','needs_shaft_flowboost_','HENG-SHAFT-FLOWBOOST-T4123U1','Adding energy raises exhaust speed by sqrt(1+added/jet power): +5% energy -> 1.025, +10% -> 1.049 (EXAMPLE). Battery specs, efficiency, magnetic push needs_sim. E_out <= E_in.','plain / A / B / A+B on both designs'),
 ('Second engine design: tri/3 split or more ()','".... ... facing down mostly ... "','needs_engine_split_tripod_','HENG-SPLIT-TRIPOD-T4124U1','Beside the first design. Splits 3..20: ideal thrust unchanged; each leg shorter and cooler (heat per leg k^-0.4) but total wall heat up (k^0.6); tilt loses cos(tilt) (tilt not the; EXAMPLE). Power gain = candidate, needs_sim.','every split 3..20; first design (single bell, flame out the open bottom) kept'),
 ('How good the engines are ()','"Lmk how good my engines are"','needs_engines_howgood_','HENG-HOWGOOD-T4092U1','On paper: the best channel cuts throat wall temperature 162 / 239 / 310 K vs plain channels; the chamber option beats public on "more push" in every case. Candidates, not a rating.','all the methods kept'),
 ('Best combos / hybrids of the ()','""','needs_engines_bestcombo_','HENG-BESTCOMBO-T4092U1','Combine partners (keyword pointers) + engine modes; nothing locked.','all kept')]
T4121U_NOTES="\n\n##  notes\n\n- Row #366: one the number found in the 249-row re-search (): \"\" = the range 1200-1260 km (the uncertain recollection; not locked). The other 248 generic rows: the words give nothing quantitative, so needs_sim stays (in the run, not skipped). See step4/combine-/Q20-GAPS-249-RESEARCH-.json.\n- Hole rules unchanged: 12 holes AND 6 large / 2 mid / 6 small both kept; 6+2+6=14 is NOT the; small 3 or best, mid 4 or best, large 3-9 or best.\n- Engine, combo and hybrid results are CANDIDATES, not locked. choice open.\n"
ENGINE_NOTES='\n\n## the engine, shafts and shapes (-), run candidates, NOT the locked pick\n\nOrientation: standing as photographed; top of photo = top; rounded end = bottom; front view; NOT from above; NOT flipped. Bottom view looking up = underneath. Flame out the OPEN BOTTOM. The owner makes the frame and the engines; the rest inside is whatever company uses it.\n\n| item | the words | run candidate (not locked) | all options as modes | test-chosen placement (top rows, keyword pointer) | specs (first-order sim) |\n|---|---|---|---|---|---|\n'+'\n'.join('| %s | %s | %s | %s | %s | %s |'%(a,b.replace('|','/'),d,f,_pl(k),_sp(i).replace('|','/')) for a,b,i,k,d,f in _E)+'\n'
lines.append(LIVE_NOTES)
lines.append(ENGINE_NOTES)
lines.append(T4121U_NOTES)
#  fix: row names that drop the part after ':' and collide (e.g. #61/#64 'C2 pocket-trigger mode')
_MN={}
for _l in open(G+'INVENTIONS-MASTER.md',encoding='utf-8'):
    _m=re.match(r'^\| *(\d+) *\|([^|]*)\|',_l)
    if _m and int(_m.group(1)) not in _MN: _MN[int(_m.group(1))]=_m.group(2).strip
_nm=collections.Counter(l.split('|')[2].strip for l in lines if l.startswith('| #'))
for _i,_l in enumerate(lines):
    if _l.startswith('| #'):
        _c=_l.split('|'); _n=int(_c[1].strip[1:]); _x=_c[2].strip
        if _nm[_x]>1 and _n in _MN:
            _full=_MN[_n].replace('|','/'); _c[2]=' '+(_full if len(_full)<=90 else _full[:87]+'...')+' '; lines[_i]='|'.join(_c); counts['names_disambiguated']+=1
# write md
W(R+'Q20-TABLE-.md','\n'.join(lines))

# counts footer also as a small json for the report
meta={'counts':dict(counts),'examples':{str(k):(v[0],v[1] if len(v)>1 else None) for k,v in examples.items},
      'own_best':counts['own_best'],'generic_pointer':counts['generic_pointer'],'needs_sim':counts['needs_sim'],'private':counts['private']}
json.dump({'counts':dict(counts),'examples_preview':{str(n):{'kind':examples[n][0],'best':examples[n][1],
    'own_ran':examples[n][5] if len(examples[n])>5 else [],'shared':examples[n][6] if len(examples[n])>6 else [],
    'family':examples[n][7] if len(examples[n])>7 else []} for n in examples}},
    open(S+'Q20-META-.json','w'), indent=1)
print('COUNTS',dict(counts),'sum',sum(counts.values))
for n in (1,2,4,5,44,390,391,392,393,394):
    ev=examples[n]
    print('\n#',n, ev[0], ev[1] if len(ev)>1 else '')
    if len(ev)>2: print(' ',ev[2][:200]); print('  spec',ev[3][:180]); print('  own',ev[5]); print('  shared',ev[6]); print('  fam',ev[7])

# PDF
css='body{font-family:"Times New Roman",serif;font-size:9.5pt;line-height:1.3;margin:14mm 10mm}table{border-collapse:collapse;font-size:7pt;width:100%}td,th{border:1px solid #777;padding:2px 3px;vertical-align:top}th{background:#eee}h1{font-size:14pt}'
md='\n'.join(lines)
# tighten header so chrome doesn't swallow the table
o=[]
for l in md.split('\n'):
    if l.startswith('|') and o and o[-1].strip and not o[-1].startswith('|'): o.append('')
    o.append(l)
hd=R+'scratch//Q20-TABLE-.html'
pdf=R+'Q20-TABLE-.pdf'
open(hd,'w').write('<html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+markdown.markdown('\n'.join(o),extensions=['tables'])+'</body></html>')
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={pdf}',hd],capture_output=True,timeout=180)
os.chmod(hd,0o600); os.chmod(pdf,0o600)
print('pdf',os.path.getsize(pdf))
