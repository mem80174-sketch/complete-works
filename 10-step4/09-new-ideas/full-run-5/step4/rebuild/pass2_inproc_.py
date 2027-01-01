""": pass 2 for one rebuild tag, run in process (the forkserver pool in pass2_.py failed to bind its socket at 20:10 PT for tag tl2).
Same checker (pass2_._w), append-only checkpoint CKPT-pass2-<tag>.jsonl (mode 600), writes PASS2-<tag>.json (O_EXCL)."""
import sys,os,json,collections,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
tag=sys.argv[1]; sys.argv=[sys.argv[0]]
import pass2_t4460u as P2
RB=P2.RB; H=RB.HERE; raw=json.load(open(H+'REBUILD-RAW-%s.json'%tag))
groups=collections.defaultdict(list)
for sid,v in raw.items():
    if 'rows' in v: groups[RB.script_of(sid) or sid].append(sid)
jobs=[(sids,{s:raw[s] for s in sids}) for sids in groups.values()]
CK=H+'CKPT-pass2-%s.jsonl'%tag; have=set(); res={}
if os.path.exists(CK):
    for l in open(CK): x=json.loads(l); have.add(x['job']); res.update(x['r'])
todo=[j for j in jobs if json.dumps(sorted(j[0])) not in have]
print('groups',len(jobs),'to run',len(todo),flush=True)
for j in todo:
    t0=time.time(); jk,r=P2._w(j)
    fd=os.open(CK,os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600); os.write(fd,(json.dumps({'job':jk,'r':r},default=str)+'\n').encode()); os.fsync(fd); os.close(fd); res.update(r)
    print('done',j[0][:2],round(time.time()-t0,1),collections.Counter(v['pass2'] for v in r.values()),flush=True)
fd2=os.open(H+'PASS2-%s.json'%tag,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd2,json.dumps(res,default=str,indent=0).encode()); os.close(fd2)
print('written',collections.Counter(v['pass2'] for v in res.values()),flush=True)
