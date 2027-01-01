import sys,glob,os,subprocess
from rapidocr_onnxruntime import RapidOCR
ocr=RapidOCR()
pdf=sys.argv[1]
p=os.path.basename(pdf)[:-4]
n=int(subprocess.check_output(['pdfinfo',pdf]).decode().split('Pages:')[1].split()[0])
d='ocrc/'+p
os.makedirs(d,exist_ok=True)
out=[]
pg=n
cnt=0
while pg>=1 and cnt<8:
    img=d+'/pg-%d.png'%pg
    if not os.path.exists(img):
        subprocess.run(['pdftoppm','-r','100','-gray','-png','-f',str(pg),'-l',str(pg),'-singlefile',pdf,d+'/pg-%d'%pg],check=True)
    res,_=ocr(img)
    txt='\n'.join(t for b,t,c in (res or []))
    out.append((pg,txt))
    cnt+=1
    low=txt.lower().replace(' ','')
    if 'whatisclaimed' in low:
        break
    pg-=1
with open('ocrc/'+p+'.txt','w') as w:
    for pg,txt in reversed(out):
        w.write('\n===== page %d =====\n'%pg+txt+'\n')
print(p,'pages',n,'ocr',cnt,flush=True)
