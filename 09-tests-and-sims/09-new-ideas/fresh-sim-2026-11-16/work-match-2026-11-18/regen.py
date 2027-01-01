import markdown,subprocess,os
from pathlib import Path
FS=Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16")
css="@page{size:A4 landscape;margin:10mm}body{font-family:Arial,Helvetica,sans-serif;font-size:9.5pt;line-height:1.3}table{border-collapse:collapse;font-size:7pt;margin:6px 0;width:100%}td,th{border:1px solid #999;padding:2px 4px;vertical-align:top}th{background:#eee}blockquote{background:#f3f7ee;border-left:4px solid #3a7d5c;margin:8px 0;padding:4px 10px}h1{font-size:16pt}h2{font-size:13pt;margin-top:14px}"
for n in ("SOFTWARE-DESIGN-BRIEF-2026-11-18","CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18","STUBS-VS-the-IDEAS-2026-11-18","ALL-INVENTIONS-PASS-2026-11-18"):
    src=FS/(n+".md"); html=FS/(n+".html"); pdf=FS/(n+".pdf")
    t=markdown.markdown(open(src,encoding='utf-8').read,extensions=["tables","fenced_code"])
    open(html,"w",encoding='utf-8').write("<html><head><meta charset='utf-8'><style>"+css+"</style></head><body>"+t+"</body></html>")
    subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--no-pdf-header-footer","--print-to-pdf="+str(pdf),"file://"+str(html)],capture_output=True,timeout=240)
    print(n,os.path.getsize(pdf))
