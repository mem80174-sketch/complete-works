""": run the jobs still missing from a checkpoint in this process (no fork pool: a timeout inside a forked worker left two workers deadlocked on a lock),
each with its own per-call limit; a job that errors is recorded in JOB-ERRORS-<tag>.jsonl and NOT marked done. Done jobs are appended to CKPT-<tag>.jsonl (same format)."""
import sys,os,json,time,collections,ast
sys.argv=[sys.argv[0]]+sys.argv[1:]; tag=sys.argv[1]
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rebuild_t4460u as RB
H=RB.HERE; ids=json.load(open(H+'SERVING-305-LIST-.json'))
BASE_S={}
for l in open(H+'size.log'):
    if l.startswith('('):
        t=ast.literal_eval(l.strip()); BASE_S[t[0]]=t[3]
groups=collections.defaultdict(list)
for sid in ids: groups[RB.script_of(sid) or sid].append(sid)
jobs=[]
for gk,sids in groups.items():
    (tgt,ss),=RB.build_targets(sids); n=len(tgt.sites) if tgt else 0; bs=BASE_S.get(gk if len(sids)>1 or gk not in BASE_S else sids[0],BASE_S.get(sids[0],0.01))
    per=max(1,int(60/max(bs*30,1e-3))) if n else 1
    if n==0: jobs.append((sids,None))
    else:
        for i in range(0,n,per): jobs.append((sids,list(range(i,min(n,i+per)))))
have={json.loads(l)['job'] for l in open(H+'CKPT-%s.jsonl'%tag)}
todo=[j for j in jobs if json.dumps(j) not in have]
print('to run',len(todo),[j[0] for j in todo],flush=True)
for j in todo:
    t0=time.time()
    try: r,n=RB.one_chunk(j); err=None
    except BaseException as e: RB.signal.alarm(0); err='%s: %s'%(type(e).__name__,str(e)[:200])
    secs=round(time.time()-t0,1)
    if err:
        fe=os.open(H+'JOB-ERRORS-%s.jsonl'%tag,os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600); os.write(fe,(json.dumps({'job':json.dumps(j),'error':err,'secs':secs})+'\n').encode()); os.close(fe)
        print('ERROR',j[0],err,flush=True); continue
    fd=os.open(H+'CKPT-%s.jsonl'%tag,os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600)
    os.write(fd,(json.dumps({'job':json.dumps(j),'r':r,'n':n,'secs':secs,'done_at':time.strftime('%H:%M:%S')},default=str)+'\n').encode()); os.fsync(fd); os.close(fd)
    print('done',j[0],secs,flush=True)
