import os,subprocess,glob,sys,re,tempfile
from concurrent.futures import ThreadPoolExecutor
base=[l.split(None,1)[1].strip() for l in open('/workspace/legal/09-new-ideas/filed-check-/SHA256-FILED-PDFS-READ.txt')]
jobs=[]
for p in base:
    d=os.path.dirname(p)
    cands=[c for c in sorted(glob.glob(d+'/*drawing*.pdf'))]
    name=os.path.basename(p).split('-specification')[0]
    for c in cands:
        if 'PPA-20C-drawings.pdf' in c: continue
        jobs.append((name,c))
def do(job):
    name,c=job
    n=int([x for x in subprocess.check_output(['pdfinfo',c],text=True).splitlines() if x.startswith('Pages')][0].split()[1])
    res=[]
    for i in range(1,n+1):
        t=subprocess.run(['pdftotext','-f',str(i),'-l',str(i),'-layout',c,'-'],capture_output=True,text=True).stdout
        tmp=tempfile.mkdtemp()
        subprocess.run(['pdftoppm','-r','110','-f',str(i),'-l',str(i),'-png',c,tmp+'/p'],check=True)
        png=glob.glob(tmp+'/p*.png')[0]
        o=subprocess.run(['tesseract',png,'-','--psm','11'],capture_output=True,text=True).stdout
        os.remove(png);os.rmdir(tmp)
        res.append((i,t,o))
    with open(f'drw/{name}.txt','w') as f:
        f.write(c+'\n')
        for i,t,o in res:
            f.write(f'=====PAGE {i}=====\n--TEXT--\n{t}\n--OCR--\n{o}\n')
    return name
with ThreadPoolExecutor(max_workers=4) as ex:
    for r in ex.map(do,jobs): print('done',r,flush=True)
