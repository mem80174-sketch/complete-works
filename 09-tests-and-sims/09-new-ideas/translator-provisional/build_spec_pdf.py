import markdown,re
s=open('PPA-14-specification.md').read()
h=markdown.markdown(s)
# paragraph numbering until Claims heading
pre,sep,post=h.partition('<h2>Claims (optional for a provisional)</h2>')
n=[0]
def num(m):
    n[0]+=1; return f'<p>[{n[0]:04d}] '
pre_h,_,pre_b=pre.partition('</h1>')
pre_b=re.sub(r'<p>(?!<strong>PROVISIONAL|Inventor and applicant)',num,pre_b)
pre=pre_h+'</h1>'+pre_b
post=post.replace('<h2>Abstract</h2>','<h2 class="np">Abstract</h2>')
h=pre+'<h2 class="np">Claims (optional for a provisional)</h2>'+post
css='''@page{size:8.5in 11in;margin:1in 0.9in 1in 1in}body{font-family:"Times New Roman",Times,serif;font-size:12pt;line-height:1.5}
h1{font-size:14pt;text-align:center}h2{font-size:12.5pt;text-transform:uppercase;margin-top:16pt}h3{font-size:12pt}
.np{page-break-before:always}li{margin-bottom:4pt}ol li{margin-bottom:8pt}p{text-align:justify}'''
open('spec.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>COMPATIBILITY-BRIDGING GPU SOFTWARE PLATFORM WITH A SEALED-ZONE INSTRUCTION TRANSLATOR, TIERED HYBRID UNLOCK, AND WHOLE-DIFFERENCE ROUNDING</title><style>{css}</style></head><body>{h}</body></html>')
print(n[0])
