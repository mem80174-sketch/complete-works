import subprocess,re,hashlib,sys,glob
bad=re.compile(r'syldrun|nuclear|reactor|\bsmr\b|project said|\bt\d{3,4}u\b|\.md\b|repo-path|choice [a-z0-9]|hbm|1\.875|\b2\.8\b|review|export|itar|counsel|optional|project-tooling|gleiryn|measurement tap|loss.monitor|never squeeze|internal units|official|leftover score|needs_sim|ev\(\)|card1|card2|syl-s|hstripath|hhosesnk|hchamlin|hsupcabl|hstackcup|#2\d\d|sealed-catalog|boron|aunt',re.I)
ok=True
for f in ['PPA-16-specification-and-claims.pdf','PPA-16-drawings.pdf','PPA-16-specification.pdf','PPA-16-claims.pdf']:
    t=subprocess.run(['pdftotext',f,'-'],capture_output=True,text=True).stdout
    hits=sorted(set(m.group(0) for m in bad.finditer(t)))
    print(f, 'HITS:' if hits else 'clean', hits); ok&=not hits
md5={'CLAIMS-DRAFT-v9.md':'66a68b41822707b683d1d50b45e4b952','CLAIMS-DRAFT-v10.md':'1db53e092f737cdc07fc9c4b201daad5','CLAIMS-DRAFT-v11.md':'bf97ece11552815f8a1fc79c07d5f85e'}
for k,v in md5.items:
    p='repo-path/legal/09-new-ideas/fresh-sim-2026-11-16/claims/'+k; h=hashlib.md5(open(p,'rb').read).hexdigest; print(k,h,h==v); ok&=h==v
t=subprocess.run(['pdftotext','PPA-16-specification-and-claims.pdf','-'],capture_output=True,text=True).stdout
figs=set(int(x) for x in re.findall(r'FIG\. (\d+)',t)); print('figs referenced in spec:',sorted(figs)==list(range(1,35)), sorted(set(range(1,35))-figs))
nums=set(re.findall(r"\b([12]\d\d)\b",open('src/spec-body.md').read)); dn=set(re.findall(r",([12]\d\d)\)",open('src/make_drawings.py').read))
print('numerals in drawings not in spec:',sorted(dn-nums)); print('numerals in spec not in drawings:',sorted(n for n in nums-dn if n not in ('100',)))
ab=open('src/abstract.md').read.split('\n',1)[1]; print('abstract words',len(ab.split))
print('ALL OK' if ok else 'PROBLEMS')
