import fitz,re,subprocess
B='/workspace/legal/unfiled-sealed-nonsecret-2026-12-20'
for d in ['UNF-001','UNF-002','MIL-001','NUC-PRIVATE-001']:
    P=f'{B}/MYSTERIUM-{d}'
    a=fitz.open(f'{P}/backup-before-sunday-choices-20261220-164440/02-MYSTERIUM-{d}-DRAWINGS.pdf')
    b=fitz.open(f'{P}/02-MYSTERIUM-{d}-DRAWINGS.pdf')
    diffs=[]
    for i in range(len(a)):
        pa=a[i].get_pixmap(dpi=60); pb=b[i].get_pixmap(dpi=60)
        w=pa.width;n=pa.n;band=int(60*60/72)
        sa=pa.samples[band*w*n:]; sb=pb.samples[band*w*n:]; diffs.append(0 if sa==sb else sum(x!=y for x,y in zip(sa,sb)))
    md=open(f'{P}/01-MYSTERIUM-{d}-SPECIFICATION.md').read
    lst=set(re.findall(r'^- (\d{3,4}):',md,re.M))
    dt=subprocess.run(['pdftotext',f'{P}/02-MYSTERIUM-{d}-DRAWINGS.pdf','-'],capture_output=True,text=True).stdout
    drw=set(re.findall(r'\b(\d{3,4})\b',dt))
    st=subprocess.run(['pdftotext',f'{P}/01-MYSTERIUM-{d}-SPECIFICATION.pdf','-'],capture_output=True,text=True).stdout
    heads=[]
    for i in range(len(b)):
        t=subprocess.run(['pdftotext','-f',str(i+1),'-l',str(i+1),f'{P}/02-MYSTERIUM-{d}-DRAWINGS.pdf','-'],capture_output=True,text=True).stdout
        heads.append(','.join(re.findall(r'\b\d+/\d+\b',t)))
    print(d,'old pages identical below header:',all(x==0 for x in diffs),diffs)
    print('  list',len(lst),'drawn',len(drw),'listed-not-drawn',sorted(lst-drw),'drawn-not-listed',sorted(drw-lst))
    print('  new numerals in spec pdf:',{x:(x in st) for x in ['122','124','310','312','444','446','448','1310','1312','1410','1412','2112','2114'] if x in lst})
    print('  headers:',heads)
    for f in [f'{P}/01-MYSTERIUM-{d}-SPECIFICATION.md',f'{P}/01-MYSTERIUM-{d}-SPECIFICATION.pdf',f'{P}/02-MYSTERIUM-{d}-DRAWINGS.pdf']:
        t=open(f,encoding='utf-8').read if f.endswith('.md') else subprocess.run(['pdftotext',f,'-'],capture_output=True,text=True).stdout
        print('   ',f.split('/')[-1],'em',t.count('\u2014'),'en',t.count('\u2013'),'optional',t.lower.count('optional'))
