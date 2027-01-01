import sys, os, json, pickle, argparse; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bench3_gsm as g, rcommon as rc
ap = argparse.ArgumentParser(); ap.add_argument('--C', type=int, required=True); ap.add_argument('--n', type=int, default=200)
ap.add_argument('--configs', required=True); ap.add_argument('--tag', default='main'); ap.add_argument('--split', default='test'); a = ap.parse_args()
P = os.path.join(rc.DATA, f'GSM-{a.split.upper()}-C{a.C}-{a.tag}.json'); R = json.load(open(P)) if os.path.exists(P) else {}
pk = os.path.join(rc.DATA, f'GSM-PRED-C{a.C}.pkl'); M = pickle.load(open(pk, 'rb')) if os.path.exists(pk) else None
idx = g.test_idx(a.n) if a.split == 'test' else g.train_idx(a.n)
for c in a.configs.split(','):
    if c in R: continue
    kv = (3, 3) if c.endswith('+KV3') else None; pol = c.replace('+KV3', '')
    r = g.run(pol, a.split, idx, a.C, M=M, kv=kv, label=c); R[c] = r
    json.dump(R, open(P, 'w')); os.chmod(P, 0o600)
    print(c, {k: v for k, v in r.items() if k != 'per_q'}, flush=True)
