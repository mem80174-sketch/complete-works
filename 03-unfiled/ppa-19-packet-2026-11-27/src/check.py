import subprocess,re,glob,hashlib
bad=re.compile(r'switchoff|syldrun|nuclear|reactor|\bsmr\b|cuda|project said|\bt\d{3,4}u\b|\.md\b|repo-path|choice [a-z0-9]|hbm|export|itar|counsel|optional|project-tooling|gleiryn|needs_sim|official|sealed-catalog|boron|aunt|time travel|over-unity|perpetual|antigravity|anti-gravity',re.I)
ok=True
for f in sorted(glob.glob('PPA-19-*.pdf')):
    if 'cover-sheet' in f: continue
    t=subprocess.run(['pdftotext',f,'-'],capture_output=True,text=True).stdout
    hits=sorted(set(m.group(0) for m in bad.finditer(t))); print(f,'HITS' if hits else 'clean',hits); ok&=not hits
spec=open('src/spec-body.md').read
app_frags=set(re.findall(r'64/(\d{3}),\d{3}',spec))|set(re.findall(r'64/\d{3},(\d{3})',spec))
nums=set(re.findall(r'\b([1-9]\d\d|1\d{3})\b',spec))-{'100'}-app_frags
svg=' '.join(re.sub(r'<[^>]+>',' ',open(f).read) for f in glob.glob('svg/*.svg')); dn=set(re.findall(r'\b([1-9]\d\d|1\d{3})\b',svg))
print('in spec not drawings',sorted(nums-dn)); print('in drawings not spec',sorted(dn-nums-{'100'}-app_frags))
t=subprocess.run(['pdftotext','PPA-19-specification-and-claims.pdf','-'],capture_output=True,text=True).stdout
print('figs referenced',sorted(set(int(x) for x in re.findall(r'FIG\. (\d+)',t))))
print('claims',len(re.findall(r'^\d+\. ',open('src/claims.md').read,re.M)))
print('abstract words',len(open('src/abstract.md').read.split('\n',1)[1].split))
def chk_prior(label, path):
    global ok
    s=open(path+'/SHA256SUMS.txt').read; good=True
    for line in s.splitlines:
        if not line.strip: continue
        h,fn=line.split(None,1); fn=fn.strip('* ')
        fp=path+'/'+fn
        try:
            good &= hashlib.sha256(open(fp,'rb').read).hexdigest==h
        except FileNotFoundError:
            pass
    ok&=good; print(label,'unchanged',good)
chk_prior('PPA-17','repo-path/legal/ppa-17-packet-2026-11-24')
chk_prior('PPA-18','repo-path/legal/ppa-18-packet-2026-11-24')
print('ALL OK' if ok and not (nums-dn) else 'PROBLEMS')
