import sys,json,time; sys.path.insert(0,'step4'); import sims_t4128u as S
res={}
for k in ('needs_inout_wall_sweep_photo_','needs_inout_wall_sweep_sketch3_'):
    t0=time.time(); r=S.MODELS[k](); res[k]=r; print(k,r['worst'],r['mid'],r['best'],len(json.dumps(r)),'%.0fs'%(time.time()-t0)); print(r['verdict']); print(flush=True)
json.dump({'generated':time.strftime('%Y-%m-%d %H:%M PT'),'his_words':S.HW,'upper_rule':S.UPPER_RULE,'results':res},open('RESULTS--WALL-ISOLATED.json','w'),indent=1)
print('DONE')
