import sys, json
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import simlib as S
g=dict(vars(S))
exec(compile(open('sims_.py').read(),'sims_.py','exec'),g)
names=[n for n in g if n.endswith('_') and not n.startswith('_') and callable(g[n])]
for n in names:
    try:
        r=g[n](); print('OK',n,r['worst'],r['mid'],r['best'])
    except Exception as e:
        import traceback; print('ERR',n); traceback.print_exc()
