# PPA-20B checks: forbidden terms (internal, sealed, nuclear, trade-secret aliases + real names read at runtime from the private redaction map), page/sheet count.
import subprocess,re,glob,os
bad=re.compile(r'switchoff|syldrun|nuclear|reactor|\bsmr\b|cuda|project said|\bt\d{3,4}u\b|\.md\b|repo-path|choice [a-z0-9]|hbm|export control|\bitar\b|counsel|optional suggestion|project-tooling|gleiryn|needs_sim|official|sealed (?:line|lane|item|file|catalog|choice|card)|boron|aunt|time travel|over-unity|perpetual|antigravity|anti-gravity|recipe|keying|thinning|\bTS-M\d|\bN(?:10|[1-9])\b|redacted|trade.?secret|weapon|warhead|munition|targeting',re.I)
secret=[]
m='repo-path/legal/trade-secrets-private/OPEN-FILE-REDACTION-MAP-2026-11-20.md'
if os.path.exists(m):
    for a,b in re.findall(r'^\| ?`?([^|`]+?)`? ?\| ?([^|]+?) ?\|$',open(m).read,re.M):
        for w in re.split(r'\s*/\s*',b):
            w=w.strip
            if len(w)>=5 and not w.lower.startswith(('real','alias','-')): secret.append(w.lower)
ok=True
for f in sorted(glob.glob('PPA-20B-*.pdf')):
    if 'cover' in f: continue
    t=subprocess.run(['pdftotext',f,'-'],capture_output=True,text=True).stdout
    hits=sorted(set(x.group(0) for x in bad.finditer(t)))+[f'[secret-term #{i}]' for i,w in enumerate(secret) if w in t.lower]
    pages=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',f],capture_output=True,text=True).stdout).group(1))
    print(f,pages,'pp','HITS' if hits else 'clean',hits); ok&=not hits
print('secret terms screened:',len(secret)); print('ALL CLEAN' if ok else 'FIX HITS')
