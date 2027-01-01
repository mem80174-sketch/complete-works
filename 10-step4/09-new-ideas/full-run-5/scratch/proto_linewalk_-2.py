import sys,pickle;sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4');import guard_t4400u, improve_t4400u as I
R=pickle.load(open('/workspace/legal/09-new-ideas/full-run-/scratch/R-before-optionwalk-.pkl','rb'))
o=I.compute(R);print({k:v for k,v in o['counts'].items if 'linewalk' in k})
for k,v in o['linewalk']['items'].items:
    for r in v:
        if r['reason']=='walked': print(k,r['option_words'][:90],'|',str(r['walk'])[:400])
for k,v in o['linewalk']['items'].items:
    for r in v:
        if r['reason']=='no better-direction in the record': print(k,r['his_words'],r['option_words'][:120],'|',str(r['detail'])[:500])
