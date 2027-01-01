import os,subprocess,json,re,html,shutil
import gen,draw,merge,bundle_d
H=html.escape
OUT=gen.OUT
os.makedirs(OUT,exist_ok=True); os.chmod(OUT,0o700)
def pdf(htmlpath,pdfpath):
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={pdfpath}',htmlpath],check=True,capture_output=True,timeout=180)
def pages(p): return int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',p],capture_output=True,text=True).stdout).group(1))
summary={}
for b in ['A','BC','D']:
    B=gen.BUN[b]; code=B['code']; D=B['docket']
    d=os.path.join(OUT,f"{D}-{code}"); os.makedirs(d,exist_ok=True); os.chmod(d,0o700)
    src=os.path.join(d,'src'); os.makedirs(src,exist_ok=True); os.chmod(src,0o700)
    h,figs,parts,review,own,adopted=gen.spec(b)
    sp=os.path.join(src,f'{code}-spec.html'); open(sp,'w').write(h)
    pdf(sp,os.path.join(d,f'{code}-specification.pdf'))
    # drawings
    pg=[]
    for i,key,title,pl in figs:
        f=draw.SPECIAL.get(key)
        pg.append(draw.group(i,pl) if key=='GRP' else (f(i,pl) if f else draw.generic(i,title,pl)))
    pg.append(draw.assembly(len(figs)+1))
    per=2 if b=='D' else 1
    sheets=[pg[i:i+per] for i in range(0,len(pg),per)]
    dh='<!doctype html><html><head><meta charset="utf-8"><style>@page{size:letter;margin:1in 0.75in 0.6in 1in}body{margin:0}.p{page-break-after:always;text-align:center}.p:last-child{page-break-after:auto}svg{width:7.2in;height:9.3in}</style></head><body>'+''.join('<div class="p">'+''.join(x.replace('width="700" height="900"','width="700" height="900" style="height:%sin;width:%sin"'%((4.3,3.3) if per==2 else (9.2,6.7))) for x in sh)+'</div>' for sh in sheets)+'</body></html>'
    dp=os.path.join(src,f'{code}-drawings.html'); open(dp,'w').write(dh)
    for i,s in enumerate(pg): open(os.path.join(src,f'FIG-{i+1:02d}.svg'),'w').write(s)
    pdf(dp,os.path.join(d,f'{code}-drawings.pdf'))
    ns,nd=pages(os.path.join(d,f'{code}-specification.pdf')),pages(os.path.join(d,f'{code}-drawings.pdf'))
    summary[b]=dict(code=code,docket=D,spec=ns,draw=nd,total=ns+nd,figs=len(pg),parts=len(parts),own=len(own),adopted=len(adopted),rows=B['rows'],keys=B['keys'],claims=len(gen.CLAIMS[b]),review=review,dir=d)
json.dump(summary,open('summary.json','w'),indent=1,default=str)
for b,s in summary.items(): print(b,s['code'],s['spec'],s['draw'],s['total'],s['own'],s['adopted'])
