import numpy as np, sys, json, time
from repb_common import *
from repb_lib import *
names = series_names(); d, c = blocks()
out = {}
for tag, b in [('disc', d), ('conf', c)]:
    mask = mask_for(b); st = []; info = []
    Xs = []
    for n in names:
        x = norm(load_series(n)[block_slice(b)])
        o = block_stats(x, mask)
        st.append([o[m] for m in METHODS]); info.append({k: (v if not isinstance(v, (tuple, np.ndarray)) else [float(t) for t in v]) for k, v in o.items()})
        Xs.append(welch_X(x))
    pm, pmean = pair_stats(Xs)
    out[tag] = dict(stats=np.array(st), info=info, pair_max=pm, pair_mean=pmean)
np.savez(WORK+'/real_blocks.npz', names=names, d=d, c=c,
         disc_stats=out['disc']['stats'], conf_stats=out['conf']['stats'],
         disc_pmax=out['disc']['pair_max'], disc_pmean=out['disc']['pair_mean'],
         conf_pmax=out['conf']['pair_max'], conf_pmean=out['conf']['pair_mean'])
json.dump({'disc': out['disc']['info'], 'conf': out['conf']['info'], 'names': names}, open(WORK+'/real_blocks_info.json', 'w'), default=float)
print('done')
