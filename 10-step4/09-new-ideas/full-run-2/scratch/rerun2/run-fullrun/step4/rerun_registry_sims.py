"""Re-run every registered sim in STEP4-SIM-LIBRARY/REGISTRY.json (pull-in rule). Records worst/mid/best/verdict; timeouts and
errors are reported, never dropped. Writes REGISTRY-RERUN-.json (partial-saved every 50)."""
import json, signal, sys, time, io, contextlib
sys.path.insert(0, '/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import simlib as S
REG = json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
OUT = '/workspace/legal/09-new-ideas/full-run-/scratch/rerun2/run-fullrun-/step4/REGISTRY-RERUN-.json'
class TO(Exception): pass
def h(*a): raise TO()
signal.signal(signal.SIGALRM, h)
res = {}; t0 = time.time()
for i, e in enumerate(REG['sims']):
    sid = e.get('id'); fn = e.get('function'); f = getattr(S, fn, None) if fn else None
    if f is None: res[sid] = {'status': 'no_function', 'function': fn, 'serves': e.get('serves')}; continue
    signal.alarm(60)
    try:
        with contextlib.redirect_stdout(io.StringIO()): r = f()
        signal.alarm(0)
        r = r if isinstance(r, dict) else {'value': r}
        res[sid] = {'status': 'ok', 'function': fn, 'serves': e.get('serves'), 'worst': r.get('worst'), 'mid': r.get('mid'), 'best': r.get('best'),
                    'verdict': str(r.get('verdict', ''))[:160], 'unit': str(r.get('unit', ''))[:80]}
    except TO: res[sid] = {'status': 'timeout_60s', 'function': fn, 'serves': e.get('serves')}
    except Exception as ex:
        signal.alarm(0); res[sid] = {'status': 'error', 'function': fn, 'serves': e.get('serves'), 'err': repr(ex)[:160]}
    if i % 50 == 0: json.dump(res, open(OUT, 'w'), default=str)
json.dump(res, open(OUT, 'w'), default=str, indent=0)
import collections
print(len(res), collections.Counter(v['status'] for v in res.values()), round(time.time() - t0, 1))
print(collections.Counter(v.get('verdict', '')[:4] for v in res.values() if v['status'] == 'ok').most_common(8))
