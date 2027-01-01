import json,collections,statistics as st,sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch'); from docgen import topdf
R='/workspace/legal/09-new-ideas/run-pick5-/manifold2/'
s=json.load(open(R+'manifold2-stats.json')); m2=json.load(open(R+'manifold2-modes.json')); m1=json.load(open('/workspace/legal/09-new-ideas/run-pick5-/manifold/manifold-modes.json')); sw=json.load(open(R+'tree-sweep.json'))
# chart 1: v2(floor1)/v1 by tier
fig,ax=plt.subplots(figsize=(7,3.6)); 
for t,c in zip('CMP',('#4c78a8','#f58518','#54a24b')):
    r=[m2[k]['1']['all']['q_foot_mean']/m1[k]['q_man_mean'] for k in m2 if k.split('|')[2]==t and k in m1 and m2[k]['1']['all']]
    ax.hist(r,bins=[1+i*0.004 for i in range(0,14)],alpha=.6,label='tier %s (%d modes)'%(t,len(r)),color=c)
ax.set_xlabel('v2 (header widths 1 to 80 mm + tree) / v1 (5 mm floor), same mode'); ax.set_ylabel('modes'); ax.set_title('Effect of allowing headers thinner than 5 mm (model, 792 modes)'); ax.legend(); fig.tight_layout(); fig.savefig(R+'chart-v2-vs-v1.png',dpi=130); plt.close()
# chart 2: best width counts
wc=s['best_wm_floor1']; fig,ax=plt.subplots(figsize=(6,3.4)); ks=sorted(int(k) for k in wc); ax.bar([str(k) for k in ks],[wc[str(k)] for k in ks],color='#4c78a8'); ax.set_xlabel('best flat header width, mm (floor 1 mm)'); ax.set_ylabel('modes'); ax.set_title('Which header width wins (792 modes)'); fig.tight_layout(); fig.savefig(R+'chart-best-width.png',dpi=130); plt.close()
# chart 3: tree/flat vs W
byW=collections.defaultdict(list)
for k,v in sw.items():
    p=k.split('|'); f=v['5']['flat']; t=v['5']['tree']
    if f and t: byW[float(p[6])].append(t['q_foot_mean']/f['q_foot_mean'])
fig,ax=plt.subplots(figsize=(6,3.4)); Ws=sorted(byW); ax.boxplot([byW[w] for w in Ws],tick_labels=['%.2f'%w for w in Ws]); ax.axhline(1,color='k',lw=.8,ls='--'); ax.set_xlabel('block width W, m'); ax.set_ylabel('best tree / best flat (mean heat flux per footprint)'); ax.set_title('Tree manifold vs flat header (2,160 sweep cases)'); fig.tight_layout(); fig.savefig(R+'chart-tree-vs-flat.png',dpi=130); plt.close()
# chart 4: hybrid ratio vs head
hy=s['hyb_rows']; fig,ax=plt.subplots(figsize=(7,3.6))
for fl,c in zip(('oil','dielectric','water'),('#4c78a8','#f58518','#54a24b')):
    for H,ls in (('0.06','-'),('0.1','--')):
        pts=sorted((r['dP'],r['ratio']) for r in hy if r['floor']=='1' and r['fluid'].startswith(fl) and r['H']==H and r['ratio'])
        ax.plot([p[0]/1000 for p in pts],[p[1] for p in pts],ls,color=c,label='%s H %s'%(fl,'60' if H=='0.06' else '100'),marker='o',ms=3)
ax.axhline(1,color='k',lw=.8); ax.set_xscale('log'); ax.set_xlabel('pump head, kPa'); ax.set_ylabel('hybrid / best plain fin'); ax.set_title('Hybrid fin re-tested to 50 kPa (manifold v2 model)'); ax.legend(fontsize=6,ncol=2); fig.tight_layout(); fig.savefig(R+'chart-hybrid-v2.png',dpi=130); plt.close()
# tables
fr='| Floor (min makeable width) | Modes where v2 beats v1 | Lowest | Median | Highest gain | Mean |\n|---|---|---|---|---|---|\n'
for f in ('1','2','3','5'):
    r=s['ratio_f'+f]; fr+='| %s mm | %d / 792 | %.3f | %.3f | %.3f | %.4f |\n'%(f,s['wins_f'+f],r[0],r[1],r[2],r[3])
tr='| Block width W (m) | Cases | Tree wins (mean flux) | Median tree / flat | Best tree / flat | Lowest tree / flat |\n|---|---|---|---|---|---|\n'
for w in sorted(byW): r=byW[w]; tr+='| %.2f | %d | %d | %.3f | %.3f | %.3f |\n'%(w,len(r),sum(1 for x in r if x>1.0),st.median(r),max(r),min(r))
ht='| Fluid | H mm | Head kPa | Hybrid / best plain (floor 1 mm) | Hybrid / best plain (floor 5 mm) |\n|---|---|---|---|---|\n'
D={}
for r in hy: D[(r['fluid'].split(' (')[0],r['H'],r['dP'],r['floor'])]=r['ratio']
for fl in ('oil','dielectric','water'):
    for H in ('0.06','0.1'):
        for dP in (500,1000,2000,3000,5000,10000,20000,50000):
            a=D.get((fl,H,dP,'1')); b=D.get((fl,H,dP,'5'))
            ht+='| %s | %s | %.1f | %s | %s |\n'%(fl,'60' if H=='0.06' else '100',dP/1000,'%.3f'%a if a else '-','%.3f'%b if b else '-')
t=s['hyb_best_ratio']['1']
md='''# MANIFOLD v2 — tree manifold, headers below 5 mm, hybrid fin re-tested ( pick 5)

**PRIVATE. Model only. Nothing is filed or sent.** Prepared Sat Nov 28, 2026 (Pacific time). All loss coefficients are **ASSUMED** and need bench test B11; the results are the direction of the effect, not a performance claim.

## What v2 adds to the  manifold model
- **Header widths below the old 5 mm floor**: 1, 2, 3 and 4 mm are now options (the 5 mm floor was an assumed manufacturing limit, not a physics limit). Floor-sensitivity cases: 1, 2, 3 and 5 mm.
- **Tree (branched) manifold**: a trunk (2, 3, 5, 10 or 20 mm wide) feeds k = 2, 4 or 8 branch headers (1 to 20 mm wide), each serving 1/k of the block width. Loss = trunk ports + trunk friction + tee losses (K 0.5 per split level, ASSUMED) + branch friction; trunk adds footprint.
- **Same 792 modes** as before (720 plain modes plus 72 hybrid modes: fluid x material x tier C/M/P x fin height x shape). All modes, tiers and licence kinds are kept.
- **Hybrid fin re-tested** from 0.5 to 50 kPa for 60 and 100 mm fins in oil, dielectric and water, with the best plain fin of any shape given the same manifold options.

## Result 1 — headers thinner than 5 mm help a little in some modes
%s
Best flat width over the 792 modes (floor 1 mm): %s. Modes where a header under 5 mm is best: **%d of 792** (in 375 of them the gain is more than 0.05 %%, the rest are ties). 1 mm is never best (friction and port loss rise faster than the footprint saving). Largest gain **+%.1f %%** (tier P); median gain about zero; mean +%.2f %%. At a 5 mm floor v2 reproduces v1 exactly (0 wins), which checks the code.

![v2 vs v1](chart-v2-vs-v1.png)
![best width](chart-best-width.png)

## Result 2 — the tree manifold does not beat a flat header in this model
Across all 792 modes (W = 0.10 m) the tree is **never** the best design (tree wins: %s). A wider sweep over rack-scale and campus-scale blocks (W 0.19, 0.30, 0.45, 1.00 m; L 0.10 and 0.30 m; 3 fluids; tiers C, M, P; fin heights 60, 100, 300 mm; 10 fin shapes; Al; 2,160 cases) is below.

%s
The tree wins **1 of 2,160** cases (+1.3 %% at W = 1.0 m, tier P). Reason in the model: header friction is small beside the fin loss, so the trunk's extra footprint costs more than the branches save. Maldistribution (worst / mean heat flux) is a little better with a tree (0.996 to 0.999 against 0.989 to 0.997 for flat) but the gain is under 1 %%. **The tree stays in the drafts as an alternative embodiment, with no performance claim**; it may matter for very wide blocks, for flow-balance rather than heat, or where a thin manifold layer is needed.

![tree vs flat](chart-tree-vs-flat.png)

## Result 3 — hybrid fin re-tested to 50 kPa
At 2 kPa the hybrid / best plain ratio is 0.84 to 0.98 (loses) with either floor. It beats the best plain fin only in **%d of 48** (fluid x height x head) cases, all at or below 1 kPa (best +%.1f %% at %s, %.0f mm fin, %.1f kPa). Allowing thinner headers does not change this: the hybrid's best header stays at or above 5 mm. This confirms the  conclusion: keep the hybrid as an option mode only for very low pump head.

![hybrid v2](chart-hybrid-v2.png)

%s
## What this means for the filing
- Thinner header (down to 2 to 4 mm): claim as a range/option in the fin-block provisional (PN-3), with the model gain stated as illustrative only (up to a few percent, ASSUMED K).
- Tree manifold (k = 2, 4, 8 branches, trunk): claim as a dependent claim and an alternative embodiment; no gain claimed.
- Hybrid: keep as option at low head; no claim of superiority above about 1 kPa.
- Bench test B11 is still the gate for every manifold number.
'''%(fr,', '.join('%s mm: %d'%(k,wc[str(k)]) for k in sorted(int(k) for k in wc)),s['sub5_best_floor1'],(s['ratio_f1'][2]-1)*100,(s['ratio_f1'][3]-1)*100,'0 of 792',tr,s['hyb_gain_n']['1'],(t[0]-1)*100,t[1],float(t[2])*1000,t[3]/1000,'### Hybrid grid\n'+ht)
open(R+'MANIFOLD-V2-.md','w').write(md); topdf(R+'MANIFOLD-V2-.md')
print('ok')
