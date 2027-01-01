import json,glob,re,sys
sys.path.insert(0,'/workspace/ocrvenv')
from rapidocr_onnxruntime import RapidOCR
ocr=RapidOCR(); out={}
for f in sorted(glob.glob('hi/*.png')):
    r,_=ocr(f); out[f]=[(b[0][0],b[0][1],b[2][0],b[2][1],t,float(c)) for b,t,c in (r or [])]
json.dump(out,open('ocr2.json','w'))
print('done',len(out))
