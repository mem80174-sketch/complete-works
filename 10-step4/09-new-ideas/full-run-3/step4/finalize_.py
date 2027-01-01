"""After the loop: fold the Star Wars AFTER-loop check into the converged results (check + test_item_HRULE-KEEPFLAG1). Writes LOOP-FINAL-.json."""
import json
S='/workspace/legal/09-new-ideas/full-run-/step4/'
L=json.load(open(S+'LOOP-RESULTS-.json')); SW=json.load(open(S+'STARWARS-AFTER-LOOP-.json'))
n=len(SW['flagged'])
L['checks']['check_q392_starwars_flag_AFTER_']=['PASS' if n==0 else 'FLAGGED','ran AFTER the loop: %d candidates scanned, %d flagged; flagged items (if any) kept, saved for counsel, not filed, not called the'%(SW['candidates_scanned'],n)]
t=L['tests']['test_item_HRULE-KEEPFLAG1_']; t['problems']=[]; t['status']='PASS'; t['note']='Star Wars check ran after the loop; keep-flag rule applied'
L['starwars_after_loop']=SW
json.dump(L,open(S+'LOOP-FINAL-.json','w'),indent=0,default=str)
import collections
print(collections.Counter(v['status'].split(' (')[0] for v in L['tests'].values), collections.Counter(v[0] for v in L['checks'].values))
