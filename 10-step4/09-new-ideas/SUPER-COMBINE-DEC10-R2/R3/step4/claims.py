import re,json
RUN='/workspace/legal/09-new-ideas/SUPER-COMBINE-DEC10-R2/R3/'; ROOT='/workspace/legal/09-new-ideas/'
P=json.load(open(RUN+'step4/packets.json')); out={}
for k,v in P.items():
    if not v.get('spec'): continue
    t=open(ROOT+v['spec']).read()
    m=re.search(r'\n#+\s*(?:\d+\.\s*)?(?:What is claimed|Claims|CLAIMS)[^\n]*\n(.*?)(?=\n#+\s*(?:\d+\.\s*)?(?:Abstract|ABSTRACT)|\Z)',t,re.S)
    cl=re.findall(r'(?m)^\s*(\d+)\.\s+(.*?)(?=^\s*\d+\.\s|\Z)',m.group(1),re.S)
    ab=re.search(r'\n#+\s*(?:\d+\.\s*)?(?:Abstract|ABSTRACT)[^\n]*\n(.*?)(?=\n#|\Z)',t,re.S)
    out[k]={'n':len(cl),'indep':[(n,' '.join(c.split())) for n,c in cl if not re.search(r'\bclaims? \d+',c)],'dep':[(n,' '.join(c.split())[:300]) for n,c in cl if re.search(r'\bclaims? \d+',c)],'abstract_words':len(ab.group(1).split()) if ab else 0}
json.dump(out,open(RUN+'scratch/claims.json','w'),indent=1)
print({k:(v['n'],[n for n,_ in v['indep']]) for k,v in out.items()})
