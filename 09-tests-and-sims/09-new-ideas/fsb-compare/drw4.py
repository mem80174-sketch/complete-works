import os,glob,subprocess,json,tempfile,hashlib
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
T=json.load(open('drw/text-pass.json'))
H=json.load(open('drw/image-hashes.json'))
jobs={}  # hash -> (name,file,page)
for name,v in T.items():
    for pg in range(1,100):
        pass
for name,hs in H.items():
    c=T[name]['file']
    for pg,l in hs.items():
        if str(pg) in T[name]['pages']: continue
        h=l[0]
        jobs.setdefault(h,(name,c,int(pg)))
print('unique ocr jobs',len(jobs),flush=True)
done={}
if os.path.exists('drw/ocr.jsonl'):
    for l in open('drw/ocr.jsonl'): r=json.loads(l); done[r['h']]=r
def ocr(item):
    h,(name,c,i)=item
    if h in done: return None
    tmp=tempfile.mkdtemp()
    subprocess.run(['pdftoppm','-r','100','-f',str(i),'-l',str(i),'-png',c,tmp+'/p'],check=True)
    png=glob.glob(tmp+'/p*.png')[0]
    im=Image.open(png); w,hh=im.size; out=''
    for nm,box in (('top',(0,0,w,int(hh*0.12))),('bottom',(0,int(hh*0.86),w,hh))):
        cp=tmp+f'/{nm}.png'; im.crop(box).save(cp)
        o=subprocess.run(['tesseract',cp,'-','--psm','6'],capture_output=True,text=True).stdout
        out+=f'[{nm}] '+o.replace('\n',' | ')+'\n'
    for f in glob.glob(tmp+'/*'): os.remove(f)
    os.rmdir(tmp)
    return {'h':h,'name':name,'page':i,'text':out}
with ThreadPoolExecutor(max_workers=2) as ex, open('drw/ocr.jsonl','a') as fo:
    for r in ex.map(ocr,list(jobs.items())[::-1]):
        if r: fo.write(json.dumps(r)+'\n'); fo.flush()
print('ocr done',flush=True)
