import sys,glob,os
from rapidocr_onnxruntime import RapidOCR
ocr=RapidOCR()
d,out=sys.argv[1],sys.argv[2]
with open(out,'w') as w:
    for f in sorted(glob.glob(d+'/pg-*.png')):
        res,_=ocr(f)
        w.write('\n===== '+os.path.basename(f)+'\n')
        if res:
            for box,txt,conf in res: w.write(txt+'\n')
