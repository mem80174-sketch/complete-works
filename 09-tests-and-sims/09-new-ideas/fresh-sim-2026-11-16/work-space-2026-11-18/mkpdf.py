import markdown,subprocess,os,sys
FS=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src=FS+"/FULL-REPORT-2026-11-18.md"; html=FS+"/FULL-REPORT-2026-11-18.html"; pdf=FS+"/FULL-REPORT-2026-11-18.pdf"
t=markdown.markdown(open(src).read(),extensions=["tables","fenced_code"])
css="body{font-family:Arial,Helvetica,sans-serif;font-size:10pt;margin:18mm;line-height:1.35}table{border-collapse:collapse;font-size:8pt;margin:6px 0}td,th{border:1px solid #999;padding:2px 5px;vertical-align:top}th{background:#e8efe9}blockquote{background:#eef5ee;border-left:4px solid #3b7a57;margin:8px 0;padding:4px 12px}img{max-width:100%}code{font-size:8.5pt}h1{font-size:17pt}h2{font-size:13pt;margin-top:16px}"
open(html,"w").write("<html><head><meta charset='utf-8'><style>"+css+"</style></head><body>"+t+"</body></html>")
subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--no-pdf-header-footer","--print-to-pdf="+pdf,"file://"+html],capture_output=True,timeout=120)
print(os.path.getsize(pdf))
