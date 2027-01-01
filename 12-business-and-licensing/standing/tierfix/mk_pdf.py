import sys,markdown,subprocess,os
css='body{font-family:DejaVu Sans,Arial;font-size:9.5px;margin:18px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #999;padding:2px 4px;vertical-align:top}'
for md in sys.argv[1:]:
    h=markdown.markdown(open(md).read(),extensions=['tables']); t=md[:-3]+'.tmp.html'; pdf=md[:-3]+'.pdf'
    open(t,'w').write(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{h}')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={pdf}','file://'+os.path.abspath(t)],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,timeout=120); os.remove(t); os.chmod(pdf,0o600); print(pdf,os.path.getsize(pdf))
