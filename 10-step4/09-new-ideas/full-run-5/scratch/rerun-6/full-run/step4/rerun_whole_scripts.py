"""Sandbox re-run of the 11 whole-script registered sims (copies of their step4 folders under scratch/rerun2, paths redirected,
originals untouched). The 4 CPU benches (/) are not re-executed here: the  baselines were reproduced again in the Q57 bench."""
import json, os, shutil, subprocess, collections
G = '/workspace/legal/'; BASE = G + '09-new-ideas/full-run-/scratch/rerun2/'
r = json.load(open(G + '09-new-ideas/full-run-/step4/REGISTRY-RERUN-.json'))
for sid, v in r.items():
    if v['status'] not in ('no_function', 'script_error'): continue
    p = v['function'].split(':')[0]
    if '/' not in p: continue
    if '/bench/' in p: v['status'] = 'bench_reused ( CPU bench results; long bench not re-executed in sandbox)'; continue
    if '/bench-sw-cuda-' in p: v['status'] = 'bench_reused ( baselines reproduced in Q57 bench)'; continue
    run = p.split('/')[1]; src_dir = G + '09-new-ideas/' + run; dst = BASE + run
    if not os.path.exists(dst):
        shutil.copytree(src_dir + '/step4', dst + '/step4', ignore=shutil.ignore_patterns('*.tgz', '__pycache__'))
        for f in os.listdir(dst + '/step4'):
            if f.endswith('.py'):
                s = open(dst + '/step4/' + f).read().replace(src_dir, dst); open(dst + '/step4/' + f, 'w').write(s)
    try:
        cp = subprocess.run(['python3', dst + '/step4/' + os.path.basename(p)], cwd=dst + '/step4', capture_output=True, text=True, timeout=900)
        v['status'] = 'ok_script_rerun' if cp.returncode == 0 else 'script_error'; v['err'] = None if cp.returncode == 0 else cp.stderr[-300:]
    except subprocess.TimeoutExpired: v['status'] = 'timeout_900s'
    print(sid, v['status'], flush=True)
    json.dump(r, open(G + '09-new-ideas/full-run-/step4/REGISTRY-RERUN-.json', 'w'), indent=0, default=str)
print(collections.Counter(v['status'] for v in r.values()))
