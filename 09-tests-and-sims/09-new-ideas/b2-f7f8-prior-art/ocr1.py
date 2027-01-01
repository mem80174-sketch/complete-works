import sys, subprocess, glob, os
from rapidocr_onnxruntime import RapidOCR
ocr = RapidOCR()
for n in sys.argv[1:]:
    if os.path.exists(n+'.p1.txt'): continue
    subprocess.run(['pdftoppm','-r','110','-png','-f','1','-l','1',n+'.pdf',n+'-pg'],check=True)
    out=[]
    for f in sorted(glob.glob(n+'-pg-*.png')):
        res,_ = ocr(f); out.append('\n'.join(r[1] for r in (res or []))); os.remove(f)
    open(n+'.p1.txt','w').write('\n'.join(out))
    print(n,'done',flush=True)
