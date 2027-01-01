import markdown, subprocess, os, re, shutil, glob
G='/workspace/legal/11-go-to-market'
COLS=['#147832','#3f8a1e','#7a9a10','#a89400','#c27a00','#c85a10','#b83020']
CSS="""@page{size:1080px 1920px;margin:56px 48px}body{font-family:'DejaVu Sans';font-size:30px;line-height:1.38;color:#151515}
h1{font-size:46px;color:#fff;background:#147832;padding:18px}h2{font-size:40px;color:#fff;padding:14px;page-break-after:avoid}h3{font-size:34px;page-break-after:avoid}
table{border-collapse:collapse;font-size:28px;width:100%;word-break:break-word}td,th{border:1px solid #888;padding:6px;vertical-align:top}th{background:#e6efe6}
code{font-size:28px}blockquote{border-left:10px solid #147832;margin:0;padding:8px 18px;background:#eef6ee}"""
def build(md,pdf,mob):
    s=open(G+'/'+md).read()
    h=markdown.markdown(s,extensions=['tables'])
    n=len(re.findall('<h2',h)); i=[0]
    def col(m):
        c=COLS[min(len(COLS)-1,int(i[0]*len(COLS)/max(n,1)))]; i[0]+=1
        return '<h2 style="background:%s"'%c
    h=re.sub('<h2',col,h)
    open('/tmp/cat.html','w').write("<html><head><meta charset='utf-8'><style>"+CSS+"</style></head><body>"+h+"</body></html>")
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+G+'/'+pdf,'/tmp/cat.html'],capture_output=True,timeout=600)
    d=G+'/'+mob; shutil.rmtree(d,ignore_errors=True); os.makedirs(d,mode=0o700)
    subprocess.run(['pdftoppm','-png','-scale-to-x','1080','-scale-to-y','1920',G+'/'+pdf,d+'/page'],check=True)
    for f in glob.glob(d+'/page-*.png'):
        m=re.search(r'page-0*(\d+)\.png',f); os.rename(f,d+'/page-%02d.png'%int(m.group(1)))
    for f in glob.glob(d+'/*'): os.chmod(f,0o600)
    os.chmod(G+'/'+pdf,0o600); os.chmod(d,0o700)
    pages=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',G+'/'+pdf],capture_output=True,text=True).stdout).group(1))
    print(pdf,pages,len(os.listdir(d)))
for md,pdf,mob in [('CATALOG-BUYER-SAFE.md','CATALOG-BUYER-SAFE.pdf','catalog-buyer-safe-mobile'),('CATALOG-BUYERS-SELLERS-PRIVATE.md','CATALOG-BUYERS-SELLERS-PRIVATE.pdf','catalog-buyers-sellers-private-mobile'),('CATALOG-FULL-PRIVATE.md','CATALOG-FULL-PRIVATE.pdf','catalog-full-private-mobile')]:
    build(md,pdf,mob)
