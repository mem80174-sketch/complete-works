""" pass 2: restart each rebuilt serving sim from what pass 1 reached and re-run its model at: the recorded inputs, every crossover pair of every walked input,
and the last value of every walk direction. Pass 2 is unchanged for a sim when the computed result (P of every table) at the recorded inputs is the same, every crossover
re-runs to the same P on both sides, and every walk end re-runs to the same worst/mid/best. Append-only checkpoint (600); jobs already in it are skipped."""
import sys,os,json,collections,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rebuild_t4460u as RB
HERE=RB.HERE
def _same_sl(a,b):
    if set(a)!=set(b): return False
    return all(abs(a[k]-b[k])<=1e-9*max(1,abs(a[k])) for k in a)
def check_group(job):
    sids,raw=job
    (tgt,ss),=RB.build_targets(sids)
    if isinstance(tgt,RB.ScriptTarget):
        try: tgt.prep()
        except Exception: tgt.snaps=None
    out={}; _memo={}
    site_by={tgt.where(s)+'|%r'%(s[3],):s for s in tgt.sites}
    try: base=tgt.run() if isinstance(tgt,RB.ScriptTarget) else {sids[0]:tgt.run()}
    except Exception as e: return {sid:{'pass2':'base error '+type(e).__name__} for sid in sids}
    for sid in sids:
        r=raw[sid]; bad=[]; n=0
        s0={p:RB._json(v) for p,v in RB.signature(base[sid],sid).items()}
        if json.dumps(s0,sort_keys=True)!=json.dumps(r['sig0'],sort_keys=True): bad.append('computed result at the recorded inputs differs')
        _used=collections.defaultdict(set)
        for ri,row in enumerate(r['rows']):
            key=row['site']+'|%r'%(row['recorded_value'],)
            #  fix: the input order of a script can differ between processes and two literals on one line can share line+value,
            # so every input with this line+value is a candidate; the row is matched to the candidate that reproduces it (one-to-one)
            cands=[i for i,s_ in enumerate(tgt.sites) if tgt.where(s_)==row['site'] and s_[3]==row['recorded_value']]
            if not cands: bad.append('input not found again: '+row['site']); continue
            order=[i for i in cands if i not in _used[key]]+[i for i in cands if i in _used[key]]
            best=None
            for ci in order:
                site=tgt.sites[ci]; lb=[]; ln=0
                for d,x in row.get('directions',{}).items():
                    pts=[]
                    for c in x['changes']: pts.append(('cross',c['between'][1],c['to']))
                    pts.append(('end',x['last_value'],x.get('slots_at_end')))
                    for kind,val,exp in pts:
                        if val==site[3]: continue
                        _ck=(ci,repr(val))
                        try:
                            if isinstance(tgt,RB.ScriptTarget) and _ck in _memo: o=_memo[_ck]
                            else:
                                o=tgt.run(site,val) if isinstance(tgt,RB.ScriptTarget) else {sid:tgt.run(site,val)}
                                if isinstance(tgt,RB.ScriptTarget): _memo[_ck]=o   # one script run gives every sim of the script: reused for the other sims (same coverage)
                        except Exception as e:
                            if kind=='end' and x['end'].startswith(('model domain end','physical end','model run time')): continue
                            lb.append('%s %s re-run error %s'%(row['site'],val,type(e).__name__)); continue
                        ln+=1
                        if kind=='cross':
                            sg={p:RB._json(v) for p,v in RB.signature(o[sid],sid).items()}
                            for p,v in exp.items():
                                if json.dumps(sg.get(p),sort_keys=True)!=json.dumps(v,sort_keys=True): lb.append('crossover not reproduced: %s at %r'%(row['site'],val)); break
                        elif exp is not None and not _same_sl(RB.slots(o[sid]),exp): lb.append('walk end not reproduced: %s at %r'%(row['site'],val))
                if best is None or len(lb)<len(best[1]): best=(ci,lb,ln)
                if not lb: break
            _used[key].add(best[0]); bad+=best[1]; n+=best[2]
        out[sid]={'pass2':'unchanged' if not bad else 'moved','pass2_reruns':n,'pass2_differences':bad[:20]}
    return out
def _w(j): return json.dumps(sorted(j[0])),check_group(j)
if __name__=='__main__':
    tag=sys.argv[1]; raw=json.load(open(HERE+'REBUILD-RAW-%s.json'%tag))
    groups=collections.defaultdict(list)
    for sid,v in raw.items():
        if 'rows' in v: groups[RB.script_of(sid) or sid].append(sid)
    jobs=[(sids,{s:raw[s] for s in sids}) for sids in groups.values()]
    CK=HERE+'CKPT-pass2-%s.jsonl'%tag; have=set(); res={}
    if os.path.exists(CK):
        for l in open(CK):
            try: x=json.loads(l); have.add(x['job']); res.update(x['r'])
            except Exception: pass
    todo=[j for j in jobs if json.dumps(sorted(j[0])) not in have]
    print('pass2 jobs',len(jobs),'already done',len(jobs)-len(todo),flush=True)
    fd=os.open(CK,os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600)
    import multiprocessing as mp
    with mp.get_context('forkserver').Pool(int(os.environ.get('NP','6')),maxtasksperchild=8) as pool:
        for k,(jk,r) in enumerate(pool.imap_unordered(_w,todo)):
            os.write(fd,(json.dumps({'job':jk,'r':r},default=str)+'\n').encode()); os.fsync(fd); res.update(r)
            if k%20==0: print(k,'/',len(todo),flush=True)
    s=json.dumps(res,default=str,indent=0); p=HERE+'PASS2-%s.json'%tag
    fd2=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd2,s.encode()); os.close(fd2)
    print('pass2 written',collections.Counter(v['pass2'] for v in res.values()),flush=True)
