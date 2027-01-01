import markdown,subprocess,os
R='/workspace/legal/09-new-ideas/water-tunnel-v2-/'
md=open(R+'RESULTS-.md').read()
md+='\n\n## Drawings\n\n![FIG1](drawings/FIG1-SYSTEM-.png)\n\n![FIG2](drawings/FIG2-CORRIDOR-ENERGY-.png)\n\n![FIG3](drawings/FIG3-V1-V2-COST-.png)\n\n'
md+='\n\n'+open(R+'INCLUSION-MATRIX-.md').read()+'\n\n'+open(R+'SIM-COVERAGE-.md').read()+'\n\n'+open(R+'SKIPPED-AND-LOW-RANKED-.md').read()+'\n\n'+open(R+'NO-MISSES-AUDIT-.md').read()
html='<html><head><meta charset="utf-8"><style>body{font-family:sans-serif;font-size:10.5px;margin:28px}table{border-collapse:collapse;margin:6px 0}td,th{border:1px solid #999;padding:3px 5px;vertical-align:top}th{background:#eee}img{max-width:100%}h1{font-size:17px}h2{font-size:14px;border-bottom:1px solid #ccc}</style></head><body>'+markdown.markdown(md,extensions=['tables'])+'</body></html>'
open(R+'t.html','w').write(html)
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={R}RESULTS-.pdf','file://'+R+'t.html'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,timeout=120); os.remove(R+'t.html')
