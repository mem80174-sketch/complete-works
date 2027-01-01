import markdown,subprocess,os,re,shutil,glob,sys
CSS="""@page{size:1080px 1920px;margin:56px 48px}body{font-family:'DejaVu Sans';font-size:30px;line-height:1.38;color:#151515}
h1{font-size:46px;color:#fff;background:#147832;padding:18px}h2{font-size:40px;color:#fff;background:#3f8a1e;padding:14px;page-break-after:avoid}h3{font-size:34px;page-break-after:avoid}
table{border-collapse:collapse;font-size:24px;width:100%;word-break:break-word}td,th{border:1px solid #888;padding:6px;vertical-align:top}th{background:#e6efe6}
code{font-size:26px;word-break:break-all}blockquote{border-left:10px solid #147832;margin:0;padding:8px 18px;background:#eef6ee}"""
def build(md,pdf,mob):
    h=markdown.markdown(open(md).read(),extensions=['tables'])
    tmp='/tmp/phone-%d.html'%os.getpid(); open(tmp,'w').write("<html><head><meta charset='utf-8'><style>"+CSS+"</style></head><body>"+h+"</body></html>")
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+pdf,tmp],capture_output=True,timeout=600)
    shutil.rmtree(mob,ignore_errors=True); os.makedirs(mob,mode=0o700)
    subprocess.run(['pdftoppm','-png','-scale-to-x','1080','-scale-to-y','1920',pdf,mob+'/page'],check=True)
    for f in glob.glob(mob+'/page-*.png'):
        m=re.search(r'page-0*(\d+)\.png',f); os.rename(f,mob+'/page-%02d.png'%int(m.group(1)))
    for f in glob.glob(mob+'/*'): os.chmod(f,0o600)
    os.chmod(pdf,0o600)
    print(pdf, re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',pdf],capture_output=True,text=True).stdout).group(1))
G='/workspace/legal/11-go-to-market/'; K=G+'outreach-kit-/'
for md,pdf,mob in [
 (G+'ranking-/WHAT-CHANGED-.md',G+'ranking-/WHAT-CHANGED-.pdf',G+'ranking-/what-changed-mobile'),
 (G+'ranking-/RANKING-NOV23-24-VS-ALL-.md',G+'ranking-/RANKING-NOV23-24-VS-ALL-.pdf',G+'ranking-/ranking-mobile'),
 (G+'TIERS--2026-11-24.md',G+'TIERS--PHONE.pdf',G+'tiers-mobile'),
 (G+'MARKET-TIER-TREES.md',G+'MARKET-TIER-TREES-PHONE.pdf',G+'market-tier-trees-mobile'),
 (G+'MARKETING-OUTREACH-STRATEGY.md',G+'MARKETING-OUTREACH-STRATEGY-PHONE.pdf',G+'marketing-strategy-mobile'),
 (K+'teasers/TEASERS.md',K+'teasers/TEASERS--PHONE.pdf',K+'teasers/phone-'),
 (K+'nda/NDA-ONE-PAGER.md',K+'nda/NDA-ONE-PAGER.pdf',K+'nda/one-pager-mobile'),
 (K+'targets/TARGET-BUYER-PARTNER-LIST.md',K+'targets/TARGET-BUYER-PARTNER-LIST-PHONE.pdf',K+'targets/target-list-mobile'),
 (G+'website/WEBSITE-COPY-SAFE-.md',G+'website/WEBSITE-COPY-SAFE-.pdf',G+'website/copy-mobile')]:
    build(md,pdf,mob)
