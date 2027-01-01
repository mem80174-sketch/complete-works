import markdown,subprocess,os
from pathlib import Path
FS=Path(__file__).resolve().parent.parent
css="body{font-family:Arial,Helvetica,sans-serif;font-size:10pt;margin:14mm;line-height:1.35}table{border-collapse:collapse;font-size:7.2pt;margin:6px 0;width:100%}td,th{border:1px solid #999;padding:2px 4px;vertical-align:top}th{background:#eee}img{max-width:100%}blockquote{background:#f3f7f3;border-left:4px solid #3a7d5c;margin:8px 0;padding:4px 10px}h1{font-size:16pt}h2{font-size:13pt;border-bottom:1px solid #ccc}h3{font-size:11pt}code{font-size:8pt}"
for name in ("FULL-REPORT-POOL-2026-11-18","BIOMIMETIC-LIBRARIES-2026-11-18"):
    src=FS/f"{name}.md"; html=FS/f"{name}.html"; pdf=FS/f"{name}.pdf"
    t=markdown.markdown(open(src,encoding="utf-8").read(),extensions=["tables","fenced_code"])
    open(html,"w",encoding="utf-8").write("<html><head><meta charset='utf-8'><style>"+css+"</style></head><body>"+t+"</body></html>")
    subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--no-pdf-header-footer","--print-to-pdf="+str(pdf),"file://"+str(html)],capture_output=True,timeout=240)
    print(name,os.path.getsize(pdf))
