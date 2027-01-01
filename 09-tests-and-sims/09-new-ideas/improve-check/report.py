import markdown,subprocess,os
R='/workspace/legal/09-new-ideas/improve-check-/'
md=open(R+'RESULTS-.md').read()
for f in ('INCLUSION-MATRIX','SIM-COVERAGE','SKIPPED-AND-LOW-RANKED','NO-MISSES-AUDIT'): md+='\n\n'+open(R+f+'-.md').read()
html='<html><head><meta charset="utf-8"><style>body{font-family:sans-serif;font-size:10.5px;margin:28px}table{border-collapse:collapse;margin:6px 0}td,th{border:1px solid #999;padding:3px 5px;vertical-align:top}th{background:#eee}h1{font-size:17px}h2{font-size:14px;border-bottom:1px solid #ccc}</style></head><body>'+markdown.markdown(md,extensions=['tables'])+'</body></html>'
open(R+'t.html','w').write(html)
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={R}RESULTS-.pdf','file://'+R+'t.html'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,timeout=120); os.remove(R+'t.html')
