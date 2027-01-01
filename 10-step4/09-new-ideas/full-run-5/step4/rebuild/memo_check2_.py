""": memo+snapshot vs plain full re-run, 4 sampled walked values per script group (all script groups except , checked separately)."""
import sys,json,os,random,collections; sys.argv=['x']; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); os.environ['CALL_S']='120'
import rebuild_t4460u as RB
ids=json.load(open('SERVING-305-LIST-.json')); g=collections.defaultdict(list)
for i in ids:
    k=RB.script_of(i)
    if k and k!='': g[k].append(i)
random.seed(7); bad=0
for k,sids in g.items():
    (t,_),=RB.build_targets(sids); t.prep(); (u,_),=RB.build_targets(sids); u.snaps=None
    for i in random.sample(range(len(t.sites)),min(4,len(t.sites))):
        v=t.sites[i][3]*2; os.environ['MEMO']='1'
        try: A=t.run(t.sites[i],v)
        except Exception as e: A='error '+type(e).__name__
        os.environ['MEMO']='0'
        try: B=u.run(u.sites[i],v)
        except Exception as e: B='error '+type(e).__name__
        os.environ['MEMO']='1'
        same=json.dumps(A,sort_keys=True,default=str)==json.dumps(B,sort_keys=True,default=str); bad+=not same; print(k,t.where(t.sites[i]),same)
print('mismatches',bad)
