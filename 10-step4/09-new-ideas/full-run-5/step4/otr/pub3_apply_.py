""": the three PUBLIC posts of  applied as PUBLIC load case / comparison points only (no value beyond the posts).
KV swap (SemiAnalysis): load case = KV cache residency and swap-back between turns (no number). NIM: up to 2x output-token throughput per GPU from auto-tuned configs vs default,
same model and hardware, latency targets met (37 open models). EMIB-T: bridges instead of a full interposer, TSVs in the bridge, 120x120 mm (9x reticle) with 20+ bridges validated,
240x240 mm (40x reticle) with 200+ bridges in development, warpage solved at 14x reticle, HBM passed with three makers. Markers only: no stop, no stand-in, P of the options unchanged
unless a table's own metric is changed by a stated fact. Filed items and packets are not changed; for items outside this run the application is listed only."""
import json,os,re
R='/workspace/legal/09-new-ideas/full-run-/'
I=json.load(open(R+'ITEM-SIMS-.json'))['sims']
TI=json.load(open(R+'step4/combine--pub3/TIERS-ALL-ITEMS-.json'))
ID=json.load(open(R+'step4/combine--pub3/IDDESC-.json'))
KEYS=['SEMIANALYSIS-KV-SWAP-2026-12-04','NVIDIA-NIM-AUTOTUNE-2026-12-04','INTEL-EMIB-T-ZDNETKR-2026-12-04']
def place(it,model,opts,metric):
    m=(model+' '+str(metric)).lower; out=[]
    if model in ('link','throughput','queue','convert036') or re.search(r'link loss|per-bit|wait|per sample',m):
        out.append({'post':KEYS[0],'use':'load case: the cache swap-back crosses this path every turn while the agent waits on a tool','placement':'P of the options unchanged: the table metric already orders them for a per-turn transfer (no number in the post)'})
    if it=='INV109':
        out.append({'post':KEYS[1],'use':'PUBLIC comparison: auto-tuned configs give up to 2x output-token throughput per GPU vs default, same model and hardware','placement':'marker only; the pure / compatible / both all can carry config tuning; P unchanged (both)'})
    return out
rows={}
for sid,s in I.items:
    it=s['serves'][0] if isinstance(s['serves'],list) else s['serves']
    r=[]
    for i,t in enumerate(s['tables']):
        for p in place(it,t['model'],t.get('options',[]),t.get('metric')): r.append({'table':i,'model':t['model'],'his_options':t.get('options'),**p})
    if r: rows[it]={'item_sim':sid,'held':s.get('held'),'rows':r}
roles={KEYS[0]:r'memory|cache|HBM|stick|on.?package|tower|memory.?cool',KEYS[1]:r'GPU|CUDA|software|compatib|Syldrun',KEYS[2]:r'bridge|interposer|TSV|package|stack|tower|reticle'}
listed={k:{} for k in KEYS}
for k,(t,_) in ID.items:
    if k.startswith('PUB-'): continue
    for pk,p in roles.items:
        if re.search(p,t,re.I): listed[pk][k]={'title':t[:120],'in_this_run':k in rows}
res={'run':'','rule':__doc__,'combine_partners (C/M/P best, combine--pub3)':{k:TI.get('PUB-'+k) for k in KEYS},
     'items_in_this_run':rows,'all_items_where_it_fits (listed; filed items not changed)':{k:v for k,v in listed.items},
     'counts':{'items_in_run':len(rows),'listed':{k:len(v) for k,v in listed.items}}}
s=json.dumps(res,indent=1); fd=os.open(R+'PUB3-APPLY-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,s.encode); os.close(fd)
print(res['counts'],sorted(rows)); print({k:(v or {}).get('best') for k,v in res['combine_partners (C/M/P best, combine--pub3)'].items})
