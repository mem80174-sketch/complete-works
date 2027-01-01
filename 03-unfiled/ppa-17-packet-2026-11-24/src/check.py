import subprocess,re,hashlib,sys,glob
bad=re.compile(r'syldrun|nuclear|reactor|\bsmr\b|project said|\bt\d{3,4}u\b|\.md\b|repo-path|choice [a-z0-9]|hbm|1\.875|\b2\.8\b|review|export|itar|counsel|optional|project-tooling|gleiryn|measurement tap|loss.monitor|never squeeze|internal units|official|leftover score|needs_sim|ev\(\)|card1|card2|syl-s|hstripath|hhosesnk|hchamlin|hsupcabl|hstackcup|#2\d\d|sealed-catalog|boron|aunt',re.I)
ok=True
for f in ['PPA-17-specification-and-claims.pdf','PPA-17-drawings.pdf','PPA-17-specification.pdf','PPA-17-claims.pdf']:
    t=subprocess.run(['pdftotext',f,'-'],capture_output=True,text=True).stdout
    t=re.sub(r'boron\s+arsenide','',t,flags=re.I)  # whitelisted: thermal material, not nuclear ()
    hits=sorted(set(m.group(0) for m in bad.finditer(t)))
    print(f, 'HITS:' if hits else 'clean', hits); ok&=not hits
md5={'CLAIMS-DRAFT-v9.md':'66a68b41822707b683d1d50b45e4b952','CLAIMS-DRAFT-v10.md':'1db53e092f737cdc07fc9c4b201daad5','CLAIMS-DRAFT-v11.md':'bf97ece11552815f8a1fc79c07d5f85e'}
for k,v in md5.items:
    p='repo-path/legal/09-new-ideas/fresh-sim-2026-11-16/claims/'+k; h=hashlib.md5(open(p,'rb').read).hexdigest; print(k,h,h==v); ok&=h==v
t=subprocess.run(['pdftotext','PPA-17-specification-and-claims.pdf','-'],capture_output=True,text=True).stdout
figs=set(int(x) for x in re.findall(r'FIG\. (\d+)',t)); print('figs 1-61 referenced (FIG. 56 cites incorporated 64/205,038):',set(range(1,62))<=figs, sorted(set(range(1,62))-figs))
nums=set(re.findall(r"\b([1-7]\d\d)\b",open('src/spec-body.md').read)); dn=set(re.findall(r",([1-7]\d\d)\)",open('src/make_drawings.py').read))
print('numerals in drawings not in spec:',sorted(dn-nums)); print('numerals in spec not in drawings:',sorted(n for n in nums-dn if n not in ('100',)))
ab=open('src/abstract.md').read.split('\n',1)[1]; print('abstract words',len(ab.split))
print('ALL OK' if ok else 'PROBLEMS')
p16={'PPA-16-specification-and-claims.pdf':'b77ff87f598c6f9888c1f29a7f7bb4f27ae9bad532d73520097d4bc27b434e18','PPA-16-drawings.pdf':'42335b01817dfb4b6695b27ad712fc3d4330bd8f440e7c41c367e8d2b448892b'}
for k,v in p16.items:
    h=hashlib.sha256(open('repo-path/legal/ppa-16-packet-2026-11-24/'+k,'rb').read).hexdigest; print(k,'unchanged' if h==v else 'CHANGED')
import os
print('unsafe names:',[f for f in os.listdir('.') if f.endswith('.pdf') and re.search(r'[^A-Za-z0-9._-]',f)])
