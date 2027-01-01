import json,sys,csv,collections,statistics as st,os
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch')
import simlib as S
exec(open('/workspace/legal/09-new-ideas/run-pick5-/step4/sims__a.py').read,S.__dict__)
from docgen import topdf
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R='/workspace/legal/09-new-ideas/run-pick5-/'
m=json.load(open(R+'manifold/manifold-modes.json')); fc=json.load(open(R+'flowlen/flowlen-cells.json')); cc=json.load(open(R+'flowlen/commercial-compare.json'))['rows']
hy=S.hybrid_manifold_t3278u
json.dump({'hyb':hy['res'],'cross':hy['cross']},open(R+'manifold/hybrid-manifold.json','w'),indent=1)
short=lambda f:f.split(' (')[0]
std=[v for k,v in m.items if v['shape']!='HYBRID' and v['W']==0.1 and k.endswith('|0.1|0.1')]
hyb=[v for k,v in m.items if v['shape']=='HYBRID']
sens=[(k,v) for k,v in m.items if v['W']!=0.1]
def rat(v,area): return v['q_man_mean']*(v['area_factor'] if area else 1)/v['q_ideal']
def stat(l): return (min(l),st.mean(l),max(l))
T={}
for t in 'CMP':
    T[t]={'std':stat([rat(v,0) for v in std if v['tier']==t]),'stdA':stat([rat(v,1) for v in std if v['tier']==t]),'hyb':stat([rat(v,0) for v in hyb if v['tier']==t]),'n':len([v for v in std if v['tier']==t]),'nh':len([v for v in hyb if v['tier']==t])}
nstd=len(std)
wc=collections.Counter(v['wm_mm'] for v in std); cf=collections.Counter(v['cfg'] for v in std)
mf={t:stat([v['man_frac'] for v in std if v['tier']==t]) for t in 'CMP'}
spread=min(v['q_man_worst']/v['q_man_mean'] for v in std)
# charts
fig,ax=plt.subplots(1,3,figsize=(11,3.2),sharey=True)
for a,t in zip(ax,'CMP'):
    a.hist([rat(v,0) for v in std if v['tier']==t],bins=20,color='#4a7',alpha=.8,label='plain fins'); a.hist([rat(v,0) for v in hyb if v['tier']==t],bins=20,color='#c64',alpha=.8,label='hybrid'); a.set_title('tier %s'%t); a.set_xlabel('with header / ideal')
ax[0].legend; ax[0].set_ylabel('modes'); plt.tight_layout; plt.savefig(R+'manifold/chart-ratio-hist.png',dpi=110); plt.close
fig,ax=plt.subplots(1,2,figsize=(10,3.4))
for a,H in zip(ax,('60','100')):
    for fl,r in hy['res'][H].items: a.plot([x['dP_Pa']/1e3 for x in r],[x['ratio'] for x in r],marker='o',label=short(fl))
    a.axhline(1,color='k',lw=.8); a.set_xscale('log'); a.set_title('hybrid / best plain fin, Al, %s mm, with header model'%H); a.set_xlabel('pump head kPa'); a.set_ylabel('ratio')
ax[0].legend; plt.tight_layout; plt.savefig(R+'manifold/chart-hybrid-vs-head.png',dpi=110); plt.close
# flow length
DEF={'B-CHIP':(10.0,'Al'),'B-TRAY':(15.0,'Al'),'B-RACK':(100.0,'Al'),'B-CAMPUS':(150.0,'Al')}
cells=fc['cells']
fig,ax=plt.subplots(1,4,figsize=(12,3.2))
for a,(b,(H,mat)) in zip(ax,DEF.items):
    for t,c in zip('CMP',('#6a6','#46c','#c46')):
        pts=sorted((v['L'],v['q_default']/1e3) for k,v in cells.items if v['build']==b and v['tier']==t and v['H_mm']==H and v['mat']==mat and v['fluid'].startswith('water'))
        a.plot([p[0]*1e3 for p in pts],[p[1] for p in pts],marker='o',color=c,label='tier '+t)
    a.set_title('%s water, %g mm, Al'%(b,H),fontsize=9); a.set_xlabel('flow length L mm'); a.set_ylabel('kW/m2 footprint'); a.set_yscale('log')
ax[0].legend; plt.tight_layout; plt.savefig(R+'flowlen/chart-q-vs-L.png',dpi=110); plt.close
fig,a=plt.subplots(figsize=(9,3.4)); xs=range(len(cc)); w=.27
for i,(t,c) in enumerate(zip('CMP',('#6a6','#46c','#c46'))): a.bar([x+(i-1)*w for x in xs],[r['ratio_'+t] for r in cc],w,label='tier '+t,color=c)
a.axhline(1,color='k'); a.set_yscale('log'); a.set_xticks(list(xs)); a.set_xticklabels([r['id'].split(' (')[0][:24] for r in cc],fontsize=7,rotation=12); a.set_ylabel('model G / product G (ideal)'); a.legend; plt.tight_layout; plt.savefig(R+'flowlen/chart-commercial.png',dpi=110); plt.close
# ---------- manifold report
md=['# MANIFOLD MODELS FOR THE HYBRID AND ALL STANDARD FIN MODES —  pick 4\n','Prepared Sat Nov 28, 2026 (Pacific time). Model only; nothing filed, bought or sent. Replaces the ASSUMED 0 / 10 / 20 % manifold overhead of .\n']
md.append('## 1. What was modelled\n')
md.append('Each fin block gets an **inlet header and an outlet header**, each the full fin height H, width wm, running along the block width W. Design choices searched per mode: header width wm in 5, 10, 20, 40, 80 mm (5 mm is the narrowest practical full-height slot, ASSUMED); arrangement **U** (inlet and outlet on one side) or **Z** (opposite sides). Losses: port entry and exit K = 1.0 each, header friction (uniform-withdrawal factor 0.5 laminar, 0.36 turbulent), momentum return and regain K = 1.0 each. **All K values are ASSUMED** and are what bench test B11 measures. The fin sees the pump head minus the header loss (fixed-point solve). Cross-block flow spread comes from the pressure spread along the header (5 channel samples). Footprint grows by 2 wm, so heat per footprint falls by L / (L + 2 wm). Compared with the earlier "ideal" value (whole pump head across the fin, no header).\n')
md.append('## 2. Standard modes (%d modes: 3 fluids x Al/Cu x C/M/P x 4 fin heights x 10 shapes, block 0.1 m x 0.1 m)\n'%nstd)
md.append('| Tier (pump head) | Header loss, share of pump head (min / mean / max) | q with header / ideal q, header loss and spread only (min / mean / max) | same, also counting the header footprint (min / mean / max) |\n|---|---|---|---|')
for t,h in zip('CMP',('2 kPa','10 kPa','50 kPa')): md.append('| %s (%s) | %.0f / %.0f / %.0f %% | %.3f / %.3f / %.3f | %.3f / %.3f / %.3f |'%(t,h,*[100*x for x in mf[t]],*T[t]['std'],*T[t]['stdA']))
md.append('\nBest header chosen per mode: width 5 mm in %d modes, 10 mm in %d, 20 mm in %d, 40+ mm in %d; U in %d, Z in %d. The optimum sits at the **5 mm floor** for most modes, so the result is limited by the narrowest slot that can be made (ASSUMED), not by physics; a thinner header would do better, a thicker fin block (taller H) needs more.\n'%(wc.get(5.0,0),wc.get(10.0,0),wc.get(20.0,0),sum(c for w,c in wc.items if w>=40),cf.get('U',0),cf.get('Z',0)))
md.append('Worst-channel flow / mean-channel flow across all %d modes: lowest %.3f. Cross-block spread is not the limit; header loss and header footprint are.\n'%(nstd,spread))
md.append('![hist](manifold/chart-ratio-hist.png)\n')
md.append('### Wider blocks lose more (width sensitivity, Al, 100 mm, default shape per fluid)\n')
md.append('| Fluid | Tier | Block W m | q with header / ideal | header share of head |\n|---|---|---|---|---|')
for k,v in sorted(sens,key=lambda kv:(kv[1]['fluid'],kv[1]['tier'],kv[1]['W'])): md.append('| %s | %s | %.2f | %.3f | %.0f %% |'%(short(v['fluid']),v['tier'],v['W'],rat(v,0),100*v['man_frac']))
md.append('\n## 3. The hybrid (plain thin fins + one perforated supply-return wall)\n')
md.append('Hybrid modes with header (%d per tier): ratio to its own ideal value = **%.3f / %.3f / %.3f** (tier C), **%.3f / %.3f / %.3f** (M), **%.3f / %.3f / %.3f** (P) (min / mean / max). The hybrid loses more than plain fins to the header because its wall flow needs a supply channel too.\n'%(T['C']['nh'],*T['C']['hyb'],*T['M']['hyb'],*T['P']['hyb']))
md.append('**Does the hybrid still beat the best plain fin once both carry the same header?** Ratio hybrid / best plain fin of any shape, Al, with header model:\n')
md.append('| Fin height | Fluid | '+' | '.join('%g kPa'%(g/1e3) for g in (500,1000,2000,3000,5000,10000,20000,50000))+' |\n|---|---|'+'---|'*8)
for H in ('60','100'):
    for fl,r in hy['res'][H].items: md.append('| %s mm | %s | %s |'%(H,short(fl),' | '.join('%.2f'%x['ratio'] for x in r)))
md.append('\n![hybrid](manifold/chart-hybrid-vs-head.png)\n')
md.append('**Conclusion (honest).** With the computed header the hybrid is **no better than the best plain fin at 2 kPa** (0.84 to 0.89 at 100 mm). It gains only at very low heads: water 1.11 at 0.5 kPa (100 mm); gain cases: %s. So it stays an **option mode** (the "keep all options"), flagged "no benefit at 2 kPa and above". The earlier  gain at 2 kPa came from the ASSUMED 0 / 10 / 20 %% overhead and is dropped.\n'%(hy['cross'] and {k:v for k,v in hy['cross'].items if v}))
md.append('## 4. Limits\n')
md.append('Header K values ASSUMED; the 5 mm width floor ASSUMED; no inlet-pipe or manifold-to-pipe loss beyond the port K; laminar and turbulent friction by simple blend; spread uses a linear pressure drop along the header. Bench test **B11** (12 header variants and the hybrid at 4 heads) replaces these. The model is a ranking and direction tool, not a measured result.\n')
open(R+'manifold/MANIFOLD-MODELS-.md','w').write('\n'.join(md)); topdf(R+'manifold/MANIFOLD-MODELS-.md')
# ---------- flow length report + csv
names={'B-CHIP':'chip-module cold plate','B-TRAY':'tray cold plate','B-RACK':'rack-width block','B-CAMPUS':'campus heat-exchange block'}
with open(R+'flowlen/FLOW-LENGTH-BUILDS-.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['build','tier','pump_head_kPa','L_m','H_mm','fluid','material','best_shape','q_best_kW_m2_footprint','default_shape','q_default_kW_m2','header_width_mm','arrangement','header_share_of_head'])
    for k,v in sorted(cells.items): w.writerow([v['build'],v['tier'],v['dP']/1e3,v['L'],v['H_mm'],short(v['fluid']),v['mat'],v['best_shape'],round(v['q_best']/1e3,1),v['default_shape'],round(v['q_default']/1e3,1),v['wm_mm'],v['cfg'],round(v['man_frac'],3)])
BU=S._BUILD78
md=['# REAL FLOW LENGTHS PER BUILD, WITH OPTIONS PER TIER —  pick 4 (the "set real flow lengths, try to have options")\n','Prepared Sat Nov 28, 2026 (Pacific time). Model values with the computed header; ASSUMED pump classes (C 2 kPa, M 10 kPa, P 50 kPa); nothing measured. C < M < P by pump class is kept.\n']
md.append('## 1. Builds, their real size and L options\n')
md.append('| Build | Block width W | Flow-length options L | Fin height options | Where the size comes from |\n|---|---|---|---|---|')
for b,v in BU.items: md.append('| %s (%s) | %.3g m | %s m | %s mm | %s |'%(b,names[b],v[0],', '.join('%.3g'%x for x in v[1]),', '.join('%.3g'%(x*1e3) for x in v[2]),v[3]))
md.append('\nOnly the named sources are facts; every other size is an ASSUMED option and stays an option, so several L stay selectable per tier.\n')
md.append('## 2. Heat per footprint by L, three tiers (water, Al, the build\'s smallest fin height, default shape, kW/m2 of footprint)\n')
md.append('| Build | H mm | L m | Tier C | Tier M | Tier P | Best-shape name at M |\n|---|---|---|---|---|---|---|')
for b,(H,mat) in DEF.items:
    for L in BU[b][1]:
        row=[cells.get('%s|%s|%s|%s|%s|%s'%(b,t,L,float(H),'water',mat)) for t in 'CMP']
        if not all(row):
            row=[next((v for k,v in cells.items if v['build']==b and v['tier']==t and v['L']==L and v['H_mm']==H and v['mat']==mat and v['fluid'].startswith('water')),None) for t in 'CMP']
        if all(row): md.append('| %s | %g | %g | %.0f | %.0f | %.0f | %s |'%(b,H,L,row[0]['q_default']/1e3,row[1]['q_default']/1e3,row[2]['q_default']/1e3,row[1]['best_shape']))
md.append('\n![L](flowlen/chart-q-vs-L.png)\n')
md.append('Heat per footprint falls as L grows (the liquid warms and the header share grows). Ratio of longest to shortest L at tier M: %s.\n'%{b:v[1] for b,v in fc['ratio_L'].items})
md.append('## 3. All %d option cells\n'%len(cells))
md.append('Every cell (build x tier x L x fin height x fluid x material: best shape and the named default shape, header width, arrangement) is in `FLOW-LENGTH-BUILDS-.csv`. Each tier has %d cells, so every tier keeps many selectable options.\n'%(len(cells)//3))
md.append('## 4. Where lower tiers already equal or beat today\'s named products\n')
md.append('Metric: **conductance per footprint G = q / 20 K, W/m2K**. Product G = 1 / (R x plate area) from its published figure. Model = ideal base-to-liquid with the computed header (no spreader, no interface, no fouling, no pipe loss), so **only the direction is trusted**. Ratio = model G / product G.\n')
md.append('| Product (published figure) | Tier C (2 kPa) | Tier M (10 kPa) | Tier P (50 kPa) | Product G W/m2K | Source read |\n|---|---|---|---|---|---|')
for r in cc: md.append('| %s | %.2f | %.2f | %.2f | %.0f | %s |'%(r['id'],r['ratio_C'],r['ratio_M'],r['ratio_P'],r['G_product'],r['src']))
md.append('\n![comm](flowlen/chart-commercial.png)\n')
md.append('**Reading it honestly.** Tier C (2 kPa, the lowest) already **exceeds** the CoolIT reference plate (7.2x), the Lytron CP20 (1.65x) and the tubed CP12G01 (6.8x) on this metric. Tier C is **below** the Lytron CP25 (0.71x); tiers M and P pass it (1.33x and 2.32x). All three tiers sit **below** the Tuckerman and Pease 1981 research sink (0.35 / 0.52 / 0.75) because that sink used a 214 kPa head. At 214 kPa the model gives 1.003 of it, which may be coincidence. The size of any gap is **not** trusted: product values include spreaders, interfaces and real flow paths. **Bench test B13** measures a named product and our block on equal terms before any such claim is made to a buyer. No figure here is invented; ASSUMED matched sizes are stated in the source column.\n')
md.append('## 5. Limits\n')
md.append('Sizes marked ASSUMED are options; the ToneCooling GB200 kit (235 x 190 x 30 mm, 2.5 L/min, 35 kPa) is only the envelope for the tray build; the campus sizes have no named product. Pump classes and header K are ASSUMED. Water results shown; dielectric and oil are in the CSV.\n')
open(R+'flowlen/FLOW-LENGTH-REPORT-.md','w').write('\n'.join(md)); topdf(R+'flowlen/FLOW-LENGTH-REPORT-.md')
json.dump({'T':T,'nstd':nstd,'wc':{str(k):v for k,v in wc.items},'cf':cf,'spread':spread,'mf':mf},open(R+'manifold/manifold-stats.json','w'),indent=1,default=str)
print(T,nstd,wc,cf,spread)
