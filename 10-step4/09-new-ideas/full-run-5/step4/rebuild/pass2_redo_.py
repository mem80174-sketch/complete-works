""": pass 2 re-done for the sims whose first pass-2 check was 'moved' or 'base error', with the fixed site matching (rows matched to inputs by position:
two literals on one line with the same value were matched to the same input before) and a 600 s per-call limit. In process, checkpointed (CKPT-pass2-<tag>redo.jsonl);
writes PASS2-<tag>redo.json (O_EXCL). finalize reads it after PASS2-<tag>.json, so these results replace the first check for these sims."""
import sys,os,json,collections,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
tag=sys.argv[1]; sys.argv=[sys.argv[0]]
import pass2_t4460u as P2
RB=P2.RB; H=RB.HERE; raw=json.load(open(H+'REBUILD-RAW-%s.json'%tag)); first=json.load(open(H+'PASS2-%s.json'%tag))
redo={k for k,v in first.items() if v['pass2']!='unchanged'}
groups=collections.defaultdict(list)
for sid,v in raw.items():
    if 'rows' in v: groups[RB.script_of(sid) or sid].append(sid)
jobs=[(sids,{s:raw[s] for s in sids}) for sids in groups.values() if any(s in redo for s in sids)]
CK=H+'CKPT-pass2-%sredo.jsonl'%tag; have=set(); res={}
if os.path.exists(CK):
    for l in open(CK): x=json.loads(l); have.add(x['job']); res.update(x['r'])
todo=[j for j in jobs if json.dumps(sorted(j[0])) not in have]
print('redo groups',len(jobs),'to run',len(todo),flush=True)
for j in todo:
    t0=time.time(); jk,r=P2._w(j)
    fd=os.open(CK,os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600); os.write(fd,(json.dumps({'job':jk,'r':r},default=str)+'\n').encode()); os.fsync(fd); os.close(fd); res.update(r)
    print('done',j[0][:2],round(time.time()-t0,1),collections.Counter(v['pass2'] for v in r.values()),flush=True)
res={k:v for k,v in res.items() if k in redo}
fd2=os.open(H+'PASS2-%sredo.json'%tag,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd2,json.dumps(res,default=str,indent=0).encode()); os.close(fd2)
print('redo written',collections.Counter(v['pass2'] for v in res.values()),flush=True)
