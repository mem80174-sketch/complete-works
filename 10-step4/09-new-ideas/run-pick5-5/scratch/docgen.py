import markdown,subprocess,os
CSS="body{font-family:Arimo,Arial,sans-serif;font-size:10px;line-height:1.33;margin:16px}table{border-collapse:collapse;width:100%;margin:6px 0}td,th{border:1px solid #888;padding:3px 4px;vertical-align:top;font-size:8.2px;word-break:break-word}th{background:#e8e8e8}td:first-child{white-space:nowrap}h1{font-size:15px}h2{font-size:12.5px}h3{font-size:11px}img{max-width:100%}"
def topdf(mdpath,landscape=False,css_extra=''):
    D=os.path.dirname(mdpath)+'/'; base=os.path.splitext(mdpath)[0]
    txt=open(mdpath,encoding='utf-8').read()
    h=base+'.html'
    open(h,'w',encoding='utf-8').write("<html><head><meta charset='utf-8'><base href='file://"+D+"'><style>"+CSS+("@page{size:landscape}" if landscape else "")+css_extra+"</style></head><body>"+markdown.markdown(txt,extensions=['tables'])+"</body></html>")
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+base+'.pdf','file://'+h],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=240)
    os.chmod(h,0o600); os.chmod(base+'.pdf',0o600)
