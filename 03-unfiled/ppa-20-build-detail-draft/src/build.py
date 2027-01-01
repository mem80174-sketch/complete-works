import markdown,re,subprocess,os
T="BUILD DETAIL, PARTS LISTS AND ASSEMBLY ORDER FOR SERVICE AND CARE VEHICLES, FLOATING MODULES AND HULLS, POWER AND COMPUTE CAMPUSES, ORBITAL COMPUTE BLOCKS AND MULTI-FAB PARKS, AND OPTICAL MEMORY COMPUTING PACKAGES"
D="JX-PPA-020A"
head=f"# {T}\n\n<p class='c'><strong>PROVISIONAL APPLICATION FOR PATENT — SPECIFICATION</strong><br>Inventor and applicant: the project. No co-inventor.<br>Docket: {D}</p>\n\n"
body=open('spec-body.md').read().replace('**Inventor:** the project\n','')
claims=open('claims.md').read(); abstract=open('abstract.md').read()
css='''@page{size:8.5in 11in;margin:1in 0.9in 1in 1in}body{font-family:"Times New Roman",Times,serif;font-size:12pt;line-height:1.5}
h1{font-size:14pt;text-align:center}h2{font-size:12.5pt;text-transform:uppercase;margin-top:16pt}h3{font-size:12pt}.c{text-align:center}
.np{page-break-before:always}li{margin-bottom:4pt}p{text-align:justify}table{border-collapse:collapse;font-size:9.5pt;line-height:1.25;width:100%}td,th{border:1px solid #444;padding:2px 4px;vertical-align:top}'''
def num(h):
    n=[0]
    def f(m):
        n[0]+=1; return f'<p>[{n[0]:04d}] '
    return re.sub(r'<p>(?!<strong>PROVISIONAL)',f,h),n[0]
h=markdown.markdown(head+body,extensions=['tables']); a,b,c=h.partition('</h1>'); c,n=num(c); spec_html=a+b+c
cl=markdown.markdown(claims).replace('<h2>','<h2 class="np">',1); ab=markdown.markdown(abstract).replace('<h2>','<h2 class="np">',1)
def pdf(name,inner):
    open(name+'.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>{name}</title><style>{css}</style></head><body>{inner}</body></html>')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf=../{name}.pdf','file://'+os.path.abspath(name+'.html')],stderr=subprocess.DEVNULL,timeout=180)
pdf('PPA-20A-specification-and-claims',spec_html+cl+ab)
pdf('PPA-20A-specification',spec_html+ab)
pdf('PPA-20A-claims',f"<p class='c'><strong>{T}</strong><br>Docket {D} — claims</p>"+cl.replace(' class="np"',''))
print('paragraphs',n)
