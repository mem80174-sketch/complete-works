import markdown,subprocess,os
css='@page{size:8.5in 11in;margin:0.8in}body{font-family:Arial,Helvetica,sans-serif;font-size:10.5pt;line-height:1.4}table{border-collapse:collapse;width:100%}td,th{border:1px solid #444;padding:3px 5px;vertical-align:top;font-size:9.5pt}h1{font-size:15pt}h2{font-size:12.5pt}'
for src,out in (('private-notes/PPA-16-COVER-SHEET-DATA.md','PPA-16-cover-sheet-SB16-data.pdf'),('private-notes/PPA-16-LAWYER-FLAGS-AND-JUDGMENT-CALLS.md','private-notes/PPA-16-LAWYER-FLAGS-AND-JUDGMENT-CALLS.pdf'),('private-notes/PPA-16-SOURCE-TRACE-AND-CHECKS.md','private-notes/PPA-16-SOURCE-TRACE-AND-CHECKS.pdf')):
    h=markdown.markdown(open(src).read(),extensions=['tables']); tmp='/tmp/p16/n.html'
    open(tmp,'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{h}</body></html>')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={os.path.abspath(out)}','file://'+tmp],stderr=subprocess.DEVNULL,timeout=120)
