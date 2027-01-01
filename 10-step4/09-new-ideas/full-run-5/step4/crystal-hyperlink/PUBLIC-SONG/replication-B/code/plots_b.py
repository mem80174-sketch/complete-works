import numpy as np, json, glob
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from repb_common import *
T = json.load(open(WORK+'/tierB_final.json')); names = series_names()
# fig3: QQ of local empirical p across all tests (primary null)
D = json.load(open(WORK+'/tierB_discovery.json'))
fig, ax = plt.subplots(1, 3, figsize=(15, 4.3))
for nn, c in [('iaaft', '#4477aa'), ('pr', '#ee7733'), ('bg', '#228833')]:
    p = np.sort([d['local_p'][nn] for d in D['tests'] if d['local_p'][nn] == d['local_p'][nn]])
    e = (np.arange(len(p))+0.5)/len(p)
    ax[0].loglog(e, p, '.', ms=2, label=nn, color=c)
ax[0].plot([1e-3, 1], [1e-3, 1], 'k--'); ax[0].set_xlabel('expected p (uniform)'); ax[0].set_ylabel('observed local p'); ax[0].legend(); ax[0].set_title('Tier B: QQ of all 2107 local p-values\n(excess at small p = real structure)')
# fig3b: z-scores of sampen per series
sz = [(d['series'].replace('NOTE-', ''), d['z']['iaaft']) for d in T['cells'] if d['method'] == 'sampen' and d['z']['iaaft'] is not None]
ax[1].barh(range(len(sz)), [z for _, z in sz], color='#4477aa'); ax[1].set_yticks(range(len(sz))); ax[1].set_yticklabels([n for n, _ in sz], fontsize=5); ax[1].set_xlabel('z vs IAAFT null (sample entropy)'); ax[1].set_title('Sample entropy: real residual vs 1000 IAAFT surrogates')
# fig5: coherence heatmap (mean coherence, discovery block)
R = np.load(WORK+'/real_blocks.npz', allow_pickle=True)
M = R['disc_pmean'].copy(); np.fill_diagonal(M, np.nan)
im = ax[2].imshow(M, cmap='viridis', vmax=0.06); ax[2].set_title('Cross-coherence (broadband mean), discovery block\nbright = HIS9/HIS18 and the decay_* trio'); plt.colorbar(im, ax=ax[2])
plt.tight_layout(); plt.savefig(RB+'/png/REP-B-fig3-null-comparison-coherence.png', dpi=130); plt.close()
# fig4: injection recovery
I = json.load(open(WORK+'/inject_results.json'))
fig, ax = plt.subplots(1, 4, figsize=(17, 3.8), sharey=True)
panels = [('sine', ['mt_F|bg', 'ls|bg', 'hht|iaaft']), ('coupled', ['bic|iaaft', 'mt_F|bg']), ('motif', ['mp|iaaft']), ('chaos', ['sampen|iaaft', 'hfd|iaaft'])]
for a, (kind, ms) in zip(ax, panels):
    for m in ms:
        L = I['levels'][1:]
        y = np.mean([[ [r for r in I['results'] if r['series'] == s and r['kind'] == kind and r['A'] == A][0]['recovery'][m] for A in L] for s in I['chosen']], axis=0)
        a.semilogx(L, y, 'o-', label=m)
    a.set_title(f'injected: {kind}'); a.set_xlabel('A / sigma'); a.axhline(0.95, color='k', ls=':'); a.legend(fontsize=7)
ax[0].set_ylabel('recovery fraction (mean of 4 series)')
plt.tight_layout(); plt.savefig(RB+'/png/REP-B-fig4-injection-recovery.png', dpi=130); plt.close()
print('ok')
