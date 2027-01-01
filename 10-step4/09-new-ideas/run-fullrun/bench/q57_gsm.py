"""Q57 GSM8K online BENCH (200 test questions, seed 0, C=192 + 32 slots), hybrid/gap policies added via select() override.
Configs: 'HYB_A_m16', 'GAP_mass_m8', ..., optional '+KV3'. Saves after each config AND partial per batch (resumable per config)."""
import sys, os, json, pickle, argparse, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import q57common as q
rc = q.rc
sys.path.insert(0, q.B3)
import bench3_gsm as g
import numpy as np
M = pickle.load(open(os.path.join(rc.DATA, 'GSM-PRED-C192.pkl'), 'rb')); GM = pickle.load(open(os.path.join(q.OUT, 'Q57-GAP-C192.pkl'), 'rb'))
_orig = g.select
def select(s, t, policy, Mx):
    if not (policy.startswith('HYB') or policy.startswith('GAP') or policy.startswith('RRF')): return _orig(s, t, policy, Mx)
    ev = np.where(~s.act[:t])[0]
    if len(ev) == 0: return set()
    F = rc.feat_core(t, 1, ev, s.rows[-1][ev], s.rows[-2][ev], np.max([r[ev] for r in s.rows[-5:]], 0), np.mean([r[ev] for r in s.rows[-17:]], 0),
                     s.AcumF_prev[ev], s.marks[ev], s.last_hi[ev], s.evicted_at, s.tc)
    lag = s.rows[-1][ev]
    if policy == 'RRF_lag_A': return q.rrf(ev, lag, rc.score(M, 'A_mass', F))
    base, m = policy.rsplit('_m', 1); m = int(m)
    fill = {'HYB_A': lambda: rc.score(M, 'A_mass', F), 'HYB_C': lambda: rc.score(M, 'C_topR', F),
            'GAP_mass': lambda: q.gscore(GM, 'GAP_mass', F), 'GAP_top16': lambda: q.gscore(GM, 'GAP_top16', F)}[base]()
    return q.hybrid(ev, lag, fill, m)
g.select = select
ap = argparse.ArgumentParser(); ap.add_argument('--configs', required=True); ap.add_argument('--n', type=int, default=200); a = ap.parse_args()
P = os.path.join(q.OUT, 'Q57-GSM-TEST-C192.json'); R = json.load(open(P)) if os.path.exists(P) else {}
idx = g.test_idx(a.n)
for c in a.configs.split(','):
    if c in R: print('skip done', c, flush=True); continue
    kv = (3, 3) if c.endswith('+KV3') else None; pol = c.replace('+KV3', '')
    r = g.run(pol, 'test', idx, 192, M=M, kv=kv, label=c); r['label'] = 'BENCH'; R[c] = r
    json.dump(R, open(P, 'w')); os.chmod(P, 0o600)
    print(c, {k: v for k, v in r.items() if k != 'per_q'}, flush=True)
