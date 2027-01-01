import json,collections,statistics as st,sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch'); from docgen import topdf
R='/workspace/legal/09-new-ideas/run-pick5-/manifold3/'
s=json.load(open(R+'manifold3-stats.json')); rows=json.load(open(R+'manifold3-rows.json'))
# chart 1: best width histogram, both objectives
wid=[2,2.5,3,3.5,4,4.5,5,5.5,6,7,8,9,10,20]
fig,ax=plt.subplots(figsize=(7.2,3.4)); x=range(len(wid)); bw=0.4
cm=collections.Counter(round(r['m_wm'],1) for r in rows); cw=collections.Counter(round(r['w_wm'],1) for r in rows)
ax.bar([i-bw/2 for i in x],[cm.get(w,0) for w in wid],bw,label='mean objective',color='#4c78a8'); ax.bar([i+bw/2 for i in x],[cw.get(w,0) for w in wid],bw,label='worst-channel objective',color='#f58518')
ax.set_xticks(list(x)); ax.set_xticklabels([str(w) for w in wid]); ax.set_xlabel('best flat header width, mm (40 and 80 mm never best)'); ax.set_ylabel('modes (of 792)'); ax.set_title('Best header width, model'); ax.legend; fig.tight_layout; fig.savefig(R+'chart-width.png',dpi=140); plt.close(fig)
# chart 2: gain of worst obj vs v2 by tier
fig,ax=plt.subplots(figsize=(7.2,3.4))
for t,c in zip('CMP',('#4c78a8','#f58518','#54a24b')):
    r=[(x['w_worst']/x['v2_worst']-1)*100 for x in rows if x['tier']==t and x['v2_worst']]
    ax.hist(r,bins=[i*0.5 for i in range(0,15)],alpha=.6,color=c,label='tier %s'%t)
ax.set_yscale('log'); ax.set_xlabel('gain in worst-channel heat flux over the v2 optimum, %'); ax.set_ylabel('modes (log)'); ax.set_title('v3 worst-channel optimum vs v2 (model, 792 modes)'); ax.legend; fig.tight_layout; fig.savefig(R+'chart-gain.png',dpi=140); plt.close(fig)
# chart 3: best width by tier boxplot
fig,ax=plt.subplots(figsize=(5.2,3.2)); ax.boxplot([[x['w_wm'] for x in rows if x['tier']==t and x['w_wm']<=20] for t in 'CMP'],tick_labels=['C 2 kPa','M 10 kPa','P 50 kPa']); ax.set_ylabel('best header width, mm (worst-channel)'); ax.set_title('Best width by pump tier'); fig.tight_layout; fig.savefig(R+'chart-tier.png',dpi=140); plt.close(fig)
L=[]; w=L.append
w('# MANIFOLD v3 — finer header grid and worst-channel objective ()\n')
w('**PRIVATE. Model result, ASSUMED inputs (pump classes C 2 / M 10 / P 50 kPa, loss coefficients, header geometry). Not measured. Bench test B11 decides.** Sat Nov 28, 2026 (Pacific time). Chosen: pick 5 yes ().\n')
w('## What was run\n')
w('- Same 792 modes as v2 (3 liquids x 2 base metals x 3 tiers x 4 fin heights x 11 fin shapes, plus the perforated-wall hybrid). Block 0.10 m x 0.10 m, 20 K difference.')
w('- **Finer header grid:** flat header widths 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 7, 8, 9, 10, 20, 40, 80 mm (v2 had 1, 2, 3, 4, 5, 10, 20, 40, 80). Tree branch widths 2 to 6 mm in 0.5 mm steps; trunk 2, 3, 4, 5, 6, 10 mm; 2, 4 or 8 branches; U and Z arrangements.')
w('- **Two objectives:** (a) mean heat flux across the five sampled channel positions (as v2); (b) **worst-channel heat flux** (the minimum across the five positions), so the design is picked on its weakest channel.')
w('- Widths below 2 mm were not re-run (the nearest art, US 7,353,859, covers 0.5 to 2 mm).\n')
w('## Results (model)\n')
w('| Item | Value |\n|---|---|')
w('| Modes | %d |'%s['n'])
w('| Mean objective: v3 vs v2 optimum (at least 2 mm headers) | ratio min %.3f, median %.4f, max %.3f; %d modes improve by more than 0.1 %% |'%(s['mean_obj_vs_v2_ratio'][0],s['mean_obj_vs_v2_ratio'][1],s['mean_obj_vs_v2_ratio'][2],s['mean_obj_improves_gt_0p1pct']))
w('| Worst-channel objective: worst-channel flux vs v2 optimum | median ratio %.4f, max %.3f (best gain about %.1f %%) |'%(s['worstobj_vs_v2_worst'][1],s['worstobj_vs_v2_worst'][2],(s['worstobj_vs_v2_worst'][2]-1)*100))
w('| Worst-channel pick vs mean pick (worst-channel flux) | changes the best header in %d of 792 modes, max gain about %.1f %% |'%(s['worst_obj_improves_gt_0p1pct'],(s['worstobj_vs meanobj_worst_ratio'][2]-1)*100))
w('| Cost of the worst-channel pick in mean flux | at most about %.1f %% |'%((1-s['worstobj_mean_cost_ratio'][0])*100))
w('| Channel spread (worst / mean) | median %.4f (mean pick) and %.4f (worst pick): under 1 %% |'%(s['uniformity_mean_obj_median'],s['uniformity_worst_obj_median']))
w('| Best width wider than 2 mm and up to 6 mm (worst objective) | %.0f %% of modes; up to 10 mm %.0f %%; 2 mm to under 5 mm %.0f %% |'%(s['frac_in_2_6_worst']*100,s['frac_in_2_10_worst']*100,s['frac_in_2_5_worst']*100))
w('| Median best width by tier (worst objective) | C %.1f, M %.1f, P %.1f mm |'%(s['tier_worst_wm_median']['C'],s['tier_worst_wm_median']['M'],s['tier_worst_wm_median']['P']))
w('| Tree manifold wins | %d of 792 (flat always best at 0.10 m block width) |'%round(s['frac_tree_worst']*792))
w('| Best header 20 mm or wider | %d modes (all perforated-wall hybrid modes) |\n'%sum(1 for r in rows if r['w_wm']>=20))
w('## Honest reading\n')
w('1. The finer grid finds a slightly better header than v2 in about 40 % of modes, but the gain is small (median about 0.04 %, best about 6.9 %). The big v2 finding stands: headers thinner than 5 mm are best in about half of the modes.')
w('2. The worst-channel objective rarely changes the answer (about 11 % of modes, best about 2 %), because channel spread is under 1 % in the model. It is a safe choice and costs almost nothing.')
w('3. The tree manifold did not win at the 0.10 m block. The v2 wider-block tree sweep (up to 1.0 m) is not repeated here; it is unchanged.')
w('4. Effect on PN-3: the thin-header claim is widened from "wider than 2 mm and under 5 mm" to **"wider than 2 mm and not wider than 6 mm"** (dependent: about 3 mm to about 5 mm), covering about 80 % of best designs instead of about 50 %. It stays clear of US 7,353,859 (0.5 to 2 mm). optional; needs the OK (decision list item 3).')
w('5. All of this is model output on ASSUMED inputs; no bench measurement exists. B11 on the bench checklist is the test.\n')
w('![width](chart-width.png)\n\n![gain](chart-gain.png)\n\n![tier](chart-tier.png)\n')
w('Files: manifold3-modes.json (per-mode best designs), manifold3-rows.json, manifold3-stats.json.')
open(R+'MANIFOLD-V3-.md','w').write('\n'.join(L))
topdf(R+'MANIFOLD-V3-.md')
