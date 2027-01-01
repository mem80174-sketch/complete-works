import sys,json,subprocess,re,os,glob
from rapidocr_onnxruntime import RapidOCR
ocr=RapidOCR()
out={}
for n in ['PPA-FS-A','PPA-FS-B','PPA-FS-C','PPA-FS-D','PPA-FS-E','PPA-FS-F','PPA-FS-G']:
    pdf=f'/workspace/legal/10-filing-packet/{n}/{n}-drawings.pdf'
    d=f'/tmp/ocr_{n}'; os.makedirs(d,exist_ok=True)
    subprocess.run(['pdftoppm','-r','110','-png',pdf,d+'/p'],check=True)
    pages=[]
    for f in sorted(glob.glob(d+'/p-*.png')):
        r,_=ocr(f)
        items=[(b[0][0],b[0][1],b[2][0],b[2][1],t,float(c)) for b,t,c in (r or [])]
        pages.append(items)
    out[n]=pages
    print(n,len(pages),flush=True)
    json.dump(out,open('ocr-fs.json','w'))
