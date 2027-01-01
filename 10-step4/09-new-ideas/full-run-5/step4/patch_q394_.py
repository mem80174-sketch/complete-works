""": execute the serving sims of #390-#394 that did not run in the loop.
- sim_q394_types_*_: the  code is not on disk; the records name 'the same first-order paper math as the / model', which IS on disk
  (full-run-/step4/model__.py). Its functions are called here (main() is NOT called: it writes the shared registry).
- recording records ( /  / ): 'executed' = a check that every t-id they cite is in the words log and that the record's quoted words are found there.
Writes only this pass's LOOP-RESULTS-.json (a backup of it is kept in scratch first)."""
import sys,json,re,shutil
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u as G
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import model_t4040u_t4041u as M
R='/workspace/legal/09-new-ideas/full-run-/'
P=R+'step4/LOOP-RESULTS-.json'; shutil.copy(P,R+'scratch/LOOP-RESULTS-.before-q394-patch.json')
L=json.load(open(P)); S=L['sims']
W=open('/workspace/legal/WORDS-MASTER.txt',encoding='utf-8',errors='replace').read()
phys={n:getattr(M,n)() for n in ('paper_buoyancy_reserve','paper_stability_gm','paper_wave_and_depth','paper_run_resistance','paper_energy','paper_shell','paper_flood_layers','paper_versions_types')}
done=[]
for k in ('sim_q394_types_all_versions_','sim_q394_types_military_option_','sim_q394_types_onpaper_all_'):
    r=S.get(k)
    if not r or r.get('executed'): continue
    use=phys if 'onpaper' in k else {'paper_versions_types':phys['paper_versions_types']}
    r.update({'executed':True,'status':'executed this pass : the / paper model the record names was called (%s); the  code itself is not on disk and was not fabricated'%', '.join(use),
              'verdict':'PARTIAL (paper model; '+'; '.join('%s: %s'%(n,str(v.get('verdict',''))[:60]) for n,v in use.items())+')','executed_in':'','outputs_':use})
    done.append(k)
for k in ('sim_q394_include_all_civilian_uses_','sim_q394_military_sealed_named_only_','sim_q394_follows_cmp_','needs_cmp_buyers_'):
    r=S.get(k)
    if not r or r.get('executed'): continue
    ids=sorted(set(x for x in r.get('serves',[]) if re.match(r't\d+u$',str(x))))
    missing=[i for i in ids if not re.search(r'(^|\[|=== |===== )'+i+r'(\b|\])',W,re.M)]
    quotes=re.findall(r'"([^"]{12,80})"',json.dumps(r.get('cases',{}),ensure_ascii=False))
    qmiss=[q for q in quotes if q.replace('\\"','"') not in W]
    r.update({'executed':True,'status':'executed this pass  as a recording check (not physics): cited ids found in the words log %d/%d; quoted strings found %d/%d'%(len(ids)-len(missing),len(ids),len(quotes)-len(qmiss),len(quotes)),
              'verdict':('PASS' if not missing and not qmiss else 'PARTIAL')+' (recording check)','recording_check_':{'ids_missing':missing,'quotes_not_found':qmiss[:10]},'executed_in':''})
    done.append(k)
json.dump(L,open(P,'w'),indent=1,default=str)
print('patched',done,G.report())
