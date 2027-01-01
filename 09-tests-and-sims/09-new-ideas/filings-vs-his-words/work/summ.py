import re,sys,json
rows=[l.rstrip('\n').split('\t') for l in open('map.tsv')]
out={}
for k,a,p in rows:
    t=open(f'txt/{k}.txt').read()
    n=re.sub(r'\s+',' ',t)
    # title: first non-empty lines before PROVISIONAL or the PN title line
    lines=[l.strip() for l in t.splitlines() if l.strip()]
    title=' '.join(lines[:4])[:300]
    m=re.search(r'(?:What is claimed is:|CLAIMS|Optional claims)(.*?)(?:\s2\.\s)',n,re.S)
    c1=None
    mm=re.search(r'\s1\.\s+((?:A|An)\s.{0,600}?)(?=\s2\.\s)',n[n.rfind('laim'):] if False else n)
    # find claims section start: last occurrence of 'What is claimed' or 'Optional claims' or '\nCLAIMS'
    idx=max(n.rfind('What is claimed'),n.rfind('Optional claims'),n.rfind(' CLAIMS '))
    seg=n[idx:] if idx>0 else n
    mm=re.search(r'\s1\.\s+(.{0,700}?)(?=\s2\.\s)',seg)
    c1=mm.group(1) if mm else None
    ia=n.rfind('ABSTRACT'); 
    if ia<0: ia=n.rfind('Abstract')
    ab=n[ia:ia+600] if ia>0 else None
    ncl=len(re.findall(r'(?:(?<=\s)|^)(\d{1,3})\.\s+(?:The|A|An)\s',seg))
    out[k]=dict(app=a,pdf=p,title=title,claim1=c1,abstract=ab,claims_found=ncl)
json.dump(out,open('summ.json','w'),indent=1)
for k,v in out.items():
    print('=====',k,v['app']);print('T:',v['title']);print('C1:',(v['claim1'] or '')[:450]);print('AB:',(v['abstract'] or '')[:350]);print()
