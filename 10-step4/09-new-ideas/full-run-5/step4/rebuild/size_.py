import sys,json,time,os; sys.argv=['x']; sys.path.insert(0,'.'); os.environ['CALL_S']='400'
import rebuild_t4460u as RB
ids=json.load(open('SERVING-305-LIST-.json'))
rows=[]
for tgt,sids in RB.build_targets(ids):
    t0=time.time()
    try: o=tgt.run(); e=''
    except Exception as ex: e=type(ex).__name__+str(ex)[:80]; o={}
    dt=time.time()-t0
    sig=RB.signature(o if not isinstance(tgt,RB.ScriptTarget) else o[sids[0]],sids[0]) if not e else {}
    rows.append((sids[0] if len(sids)==1 else tgt.key,len(sids),len(tgt.sites),round(dt,3),len(sig),e))
    print(rows[-1],flush=True)
rows.sort(key=lambda r:-r[2]*r[3])
tot=sum(r[2]*r[3]*(80 if r[4]==0 else 30) for r in rows)
print('est serial secs',round(tot))
for r in rows[:30]: print('TOP',r)
print('no-table sims',sum(1 for r in rows if r[4]==0),'table sims',sum(1 for r in rows if r[4]>0),'errors',[r for r in rows if r[5]])
