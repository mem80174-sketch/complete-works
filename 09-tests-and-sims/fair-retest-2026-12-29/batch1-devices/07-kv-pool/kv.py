import json, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R={}
models={'qwen0.5b':dict(L=24,kvh=2,d=64,w=1.0e9),'70b':dict(L=80,kvh=8,d=128,w=140e9)}
def kvb(m): return 2*m['L']*m['kvh']*m['d']*2
R['validation_70b_bytes']=kvb(models['70b'])
HBM=3.35e12
out={}
for name,m in models.items():
  b=kvb(m)
  # 8 GPUs, 80 GB each. Baseline: all memory local. Pool: move half of KV capacity to a shared pool.
  for ctx in (2048,8192,32768):
    for prefix in (0.0,0.5,0.9):
      G=8; mem=G*80e9; wts=m['w']
      kvcap=mem-wts
      if kvcap<=0: continue
      per=ctx*b
      # local prefix caching: prefix stored once per GPU
      def nseq(cap,copies):
          fixed=copies*prefix*per
          return max(0,(cap-fixed)/((1-prefix)*per))
      n_loc=nseq(kvcap,G)
      # decode step time: read weights + KV of all sequences
      def step_local(n):
          return (wts+ n*(1-prefix)*per + G*prefix*per)/(G*HBM)
      tl=step_local(n_loc); thr_l=n_loc/tl
      for share in (0.25,0.5):
        for link in (64e9,400e9):
          # pool holds share of kvcap; prefix stored once in pool
          pool=share*kvcap; loc=kvcap-pool
          # sequences in pool and local
          fixed_p=prefix*per
          n_p=max(0,(pool-fixed_p)/((1-prefix)*per)); n_l=loc/((1-prefix)*per)
          n=n_p+n_l
          t_loc=(wts+n_l*(1-prefix)*per)/(G*HBM)
          # every decode step must read the pooled KV over the link
          t_pool=(n_p*(1-prefix)*per+G*prefix*per)/(G*link)
          t=max(t_loc,t_pool)
          out[f'{name}_ctx{ctx}_pre{prefix}_share{share}_link{int(link/1e9)}']=dict(seq_local=n_loc,seq_pool=n,thr_local=thr_l,thr_pool=n/t,ratio=(n/t)/thr_l)
R['kv']=out
# capacity-only benefit if the pool is extra memory rather than moved memory: break-even link bandwidth
R['breakeven_note']='Pool throughput matches local only when pool link bandwidth per GPU approaches HBM bandwidth.'
# 7b power admission
budget=132e3; Pmax=3600; s=0.2
def perf(n):
    p=budget/n
    if p>=Pmax: return n
    if p<=s*Pmax: return 0
    f=((p/Pmax-s)/(1-s))**(1/3)
    return n*f
adm=int(budget//Pmax)
R['admission']={'admit_full_power_units':adm,'admit_throughput':adm}
for n in (36,48,72,100,150):
    R['admission'][f'capped_{n}']=perf(n)
# if idle units still draw static power
for n in (72,866):
    idle=(n-adm)*s*Pmax
    R['admission'][f'admit_with_idle_static_{n}']=max(0,(budget-idle)/Pmax) if idle<budget else 0
json.dump(R,open('results.json','w'),indent=1)
for k,v in out.items(): print(k, round(v['seq_pool']/v['seq_local'],3), round(v['ratio'],4))
print(R['validation_70b_bytes'],R['admission'])
