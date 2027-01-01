import markdown,re,subprocess,os
T="MODULAR SELF-BUILDING FACTORY SYSTEM WITH ROAD-LEGAL SPLIT SECTIONS, ADDITIVE CONSTRUCTION OF FACILITY STRUCTURES, MULTI-SIZE WORK UNITS, AERIAL CARRIER, AND COASTAL PROTECTION ARRANGEMENTS"
head=f"# {T}\n\n<p class='c'><strong>PROVISIONAL APPLICATION FOR PATENT — SPECIFICATION</strong><br>Inventor and applicant: the project. No co-inventor.<br>Docket: JX-PPA-019</p>\n\n"
body=open('spec-body.md').read(); claims=open('claims.md').read().replace('\n   ','<br>\n&emsp;'); abstract=open('abstract.md').read()
css='''@page{size:8.5in 11in;margin:1in 0.9in 1in 1in}body{font-family:"Times New Roman",Times,serif;font-size:12pt;line-height:1.5}
h1{font-size:14pt;text-align:center}h2{font-size:12.5pt;text-transform:uppercase;margin-top:16pt}h3{font-size:12pt}.c{text-align:center}
.np{page-break-before:always}li{margin-bottom:4pt}ol li{margin-bottom:8pt}p{text-align:justify}table{border-collapse:collapse;font-size:10.5pt}td,th{border:1px solid #444;padding:2px 5px}'''
def num(h):
    n=[0]
    def f(m):
        n[0]+=1; return f'<p>[{n[0]:04d}] '
    return re.sub(r'<p>(?!<strong>PROVISIONAL)',f,h),n[0]
def page(name,md,numbered=True):
    h=markdown.markdown(md,extensions=['tables'])
    cnt=0
    if numbered:
        a,b,c=h.partition('</h1>'); 
        if b: c,cnt=num(c); h=a+b+c
        else: h,cnt=num(h)
    h=h.replace('<h2>Claims (optional for a provisional)</h2>','<h2 class="np">Claims (optional for a provisional)</h2>').replace('<h2>Abstract</h2>','<h2 class="np">Abstract</h2>')
    html=f'<!doctype html><html><head><meta charset="utf-8"><title>PPA-19</title><style>{css}</style></head><body>{h}</body></html>'
    open(name+'.html','w').write(html)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf=../{name}.pdf','file://'+os.path.abspath(name+'.html')],stderr=subprocess.DEVNULL,timeout=180)
    return cnt
# upload file: spec + claims + abstract (prior packet format), paragraphs numbered in spec only
full=head+body
h=markdown.markdown(full,extensions=['tables']); a,b,c=h.partition('</h1>'); c,n=num(c); spec_html=a+b+c
cl=markdown.markdown(claims).replace('<h2>','<h2 class="np">',1); ab=markdown.markdown(abstract).replace('<h2>','<h2 class="np">',1)
for name,inner in (('PPA-19-specification-and-claims',spec_html+cl+ab),('PPA-19-specification',spec_html+ab),('PPA-19-claims',f"<p class='c'><strong>{T}</strong><br>Docket JX-PPA-019 — claims</p>"+cl.replace(' class="np"',''))):
    open(name+'.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>{name}</title><style>{css}</style></head><body>{inner}</body></html>')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf=../{name}.pdf','file://'+os.path.abspath(name+'.html')],stderr=subprocess.DEVNULL,timeout=180)
print('paragraphs',n)

# drawings PDF
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+os.path.abspath('../PPA-19-drawings.pdf'),'file://'+os.path.abspath('drawings.html')],stderr=subprocess.DEVNULL,timeout=180)
# combined upload = specification-and-claims + drawings
import shutil
# pdfunite if available
comb='../PPA-19-COMBINED-upload-set.pdf'
r=subprocess.run(['pdfunite','../PPA-19-specification-and-claims.pdf','../PPA-19-drawings.pdf',comb],capture_output=True,text=True)
if r.returncode!=0:
    # fallback python pypdf or qpdf
    print('pdfunite failed', r.stderr)
    r2=subprocess.run(['qpdf','--empty','--pages','../PPA-19-specification-and-claims.pdf','../PPA-19-drawings.pdf','--',comb],capture_output=True,text=True)
    print('qpdf', r2.returncode, r2.stderr)
print('built drawings+combined')
