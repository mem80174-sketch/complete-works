""": check that the memo + snapshot runner gives the same outputs as a plain full re-run of the script, at sampled walked values (no memo, no snapshot)."""
import sys,json,time,os,random; sys.argv=['x']; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); os.environ['CALL_S']='120'
import rebuild_t4460u as RB
ids=[k for k in json.load(open('SERVING-305-LIST-.json')) if k.endswith('_')]
(t,ss),=RB.build_targets(ids); t0=time.time(); t.prep(); print('prep s',round(time.time()-t0,1))
(u,_),=RB.build_targets(ids); u.snaps=None
random.seed(4); picks=sorted(random.sample(range(len(t.sites)),10))+[i for i,x in enumerate(t.sites) if x[4] in (40,57,59,103,104,118)][:4]
bad=0; tm=[]; tu=[]
for i in picks:
    site=t.sites[i]; v=site[3]*2 if not isinstance(site[3],int) else site[3]*2
    a0=time.time(); A=t.run(site,v); tm.append(time.time()-a0)
    os.environ['MEMO']='0'; a0=time.time(); B=u.run(u.sites[i],v); tu.append(time.time()-a0); os.environ['MEMO']='1'
    same=json.dumps(A,sort_keys=True,default=str)==json.dumps(B,sort_keys=True,default=str); bad+=not same
    print('site line',site[4],'value',v,'same',same,'memo+snapshot s',round(tm[-1],2),'plain s',round(tu[-1],2))
print('mismatches',bad,'mean s memo',round(sum(tm)/len(tm),2),'plain',round(sum(tu)/len(tu),2))
