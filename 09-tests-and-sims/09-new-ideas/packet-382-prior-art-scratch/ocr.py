import sys, subprocess, glob, os
from rapidocr_onnxruntime import RapidOCR
ocr = RapidOCR()
n = sys.argv[1]
subprocess.run(['pdftoppm','-r','110','-png',n+'.pdf',n+'-pg'],check=True)
out=[]
for f in sorted(glob.glob(n+'-pg-*.png')):
    res,_ = ocr(f)
    out.append('\n'.join(r[1] for r in (res or [])))
    os.remove(f)
open(n+'.txt','w').write('\n\n=====PAGE=====\n'.join(out))
print(n,'done')
