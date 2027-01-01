import os,glob,subprocess,re,tempfile,json,sys
from concurrent.futures import ThreadPoolExecutor
base=[l.split(None,1)[1].strip() for l in open('/workspace/legal/09-new-ideas/filed-check-/SHA256-FILED-PDFS-READ.txt')]
res={}
ocrjobs=[]
for p in base:
    d=os.path.dirname(p); name=os.path.basename(p).split('-specification')[0]
    for c in sorted(glob.glob(d+'/*drawing*.pdf')):
        if 'PPA-20C-drawings.pdf' in c: continue
        n=int([x for x in subprocess.check_output(['pdfinfo',c],text=True).splitlines() if x.startswith('Pages')][0].split()[1])
        res[name]={'file':c,'pages':{}}
        for i in range(1,n+1):
            t=subprocess.run(['pdftotext','-f',str(i),'-l',str(i),'-layout',c,'-'],capture_output=True,text=True).stdout
            if t.strip():
                res[name]['pages'][i]={'src':'text','text':re.sub(r'[ \t]+',' ',t)}
            else:
                ocrjobs.append((name,c,i))
json.dump(res,open('drw/text-pass.json','w'))
print('text pass done; ocr jobs',len(ocrjobs),flush=True)
def ocr(job):
    name,c,i=job
    tmp=tempfile.mkdtemp()
    subprocess.run(['pdftoppm','-r','100','-f',str(i),'-l',str(i),'-png',c,tmp+'/p'],check=True)
    png=glob.glob(tmp+'/p*.png')[0]
    from PIL import Image
    im=Image.open(png); w,h=im.size
    out=''
    for nm,box in (('top',(0,0,w,int(h*0.12))),('bottom',(0,int(h*0.86),w,h))):
        crop=im.crop(box); cp=tmp+f'/{nm}.png'; crop.save(cp)
        o=subprocess.run(['tesseract',cp,'-','--psm','6'],capture_output=True,text=True).stdout
        out+=f'[{nm}] '+o.replace('\n',' | ')+'\n'
    for f in glob.glob(tmp+'/*'): os.remove(f)
    os.rmdir(tmp)
    return name,i,out
with ThreadPoolExecutor(max_workers=3) as ex:
    for name,i,out in ex.map(ocr,ocrjobs):
        res[name]['pages'][i]={'src':'ocr','text':out}
json.dump(res,open('drw/drawings-pass.json','w'))
print('ocr done',flush=True)
