import os,subprocess,html,sys
sys.path.insert(0,'.'); from addenda import FAM,HEAD,NOTE
CH='google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer'.split()
css='''@page{size:8.5in 11in;margin:1in 0.9in 1in 1in}body{font-family:"Times New Roman",Times,serif;font-size:12pt;line-height:1.5}
h2{font-size:12.5pt;text-transform:uppercase;margin-top:14pt}p{text-align:justify}li{margin-bottom:8pt}.np{page-break-before:always}'''
os.makedirs('out',exist_ok=True)
ONLY=sys.argv[1:] or list(FAM)
for k,f in FAM.items():
    if k not in ONLY: continue
    b=[f'<h2>{HEAD}</h2>',f'<p>{html.escape(NOTE)}</p>','<h2>Brief description of the further drawings</h2>']
    for n,d in sorted(f['figs']): b.append(f'<p>FIG. {n} shows {html.escape(d)}.</p>')
    b.append('<h2>Further detailed description</h2>')
    for i,p in enumerate(f['paras'],1): b.append(f'<p>[S{i:02d}] {html.escape(p)}</p>')
    b.append('<h2>Additional optional claims</h2><p>The following further optional claims continue the numbering of the claims above. As with those claims, they are optional for this provisional application.</p>')
    for i,c in enumerate(f['claims'],f['last']+1): b.append(f'<p>{i}. {html.escape(c)}</p>')
    h=f'<!doctype html><html><head><meta charset="utf-8"><title>Supplement</title><style>{css}</style></head><body>{"".join(b)}</body></html>'
    hp=os.path.abspath(f'out/FS-{k}-supplement.html'); open(hp,'w').write(h)
    subprocess.run(CH+[f'--print-to-pdf=out/FS-{k}-supplement.pdf','file://'+hp],stderr=subprocess.DEVNULL,timeout=90)
    # drawings
    figs=sorted(n for n,_ in f['figs'])
    dh='<!doctype html><html><head><style>@page{size:8.5in 11in;margin:0}body{margin:0}img{width:8.5in;height:11in;display:block;page-break-after:always}</style></head><body>'+''.join(f'<img src="../svg/FIG-{n}.svg">' for n in figs)+'</body></html>'
    dp=os.path.abspath(f'out/FS-{k}-supp-drawings.html'); open(dp,'w').write(dh)
    subprocess.run(CH+[f'--print-to-pdf=out/FS-{k}-supp-drawings.pdf','file://'+dp],stderr=subprocess.DEVNULL,timeout=90)
    print(k,'ok')
