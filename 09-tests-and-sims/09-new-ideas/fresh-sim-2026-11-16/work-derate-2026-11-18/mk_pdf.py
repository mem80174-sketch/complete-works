import markdown,subprocess,os,re,sys
from pathlib import Path
FS=Path(__file__).resolve().parent.parent
css="body{font-family:Arial,Helvetica,sans-serif;font-size:10pt;margin:14mm;line-height:1.35}table{border-collapse:collapse;font-size:7.4pt;margin:6px 0;width:100%}td,th{border:1px solid #999;padding:2px 4px;vertical-align:top}th{background:#eee}img{max-width:100%}blockquote{background:#f3f7f3;border-left:4px solid #3a7d5c;margin:8px 0;padding:4px 10px}h1{font-size:16pt}h2{font-size:13pt;border-bottom:1px solid #ccc}h3{font-size:11pt}code{font-size:8pt}"
def fix(t):
    L=t.split("\n"); o=[]; fence=False
    for i,l in enumerate(L):
        if l.strip().startswith("```"): fence=not fence
        p=o[-1] if o else ""
        isl=bool(re.match(r"^(\s*[-*] |\s*\d+\. )",l)); ist=l.startswith("|")
        isq=bool(re.match(r"^\*\*\d+\. ",l))
        if not fence and p.strip()!="" and (isq or (ist and not p.startswith("|")) or (isl and not re.match(r"^(\s*[-*] |\s*\d+\. |\s+\S)",p) and not p.startswith("|") and not p.startswith(">"))):
            o.append("")
        o.append(l)
    return "\n".join(o)
def build(name,write_md=False):
    src=FS/f"{name}.md"; raw=open(src,encoding="utf-8").read(); fx=fix(raw)
    if write_md and fx!=raw: open(src,"w",encoding="utf-8").write(fx)
    html=FS/f"{name}.html"; pdf=FS/f"{name}.pdf"
    t=markdown.markdown(fx,extensions=["tables","fenced_code"])
    open(html,"w",encoding="utf-8").write("<html><head><meta charset='utf-8'><style>"+css+"</style></head><body>"+t+"</body></html>")
    subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--no-pdf-header-footer","--print-to-pdf="+str(pdf),"file://"+str(html)],capture_output=True,timeout=240)
    print(name,os.path.getsize(pdf))
if __name__=="__main__":
    for n in sys.argv[1:]: build(n,write_md=True)
