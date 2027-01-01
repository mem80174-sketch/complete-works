import markdown,glob
css=open('../../packet-JX-PPA-038-PN-9B/src/PN-9B-specification.html').read().split('<style>')[1].split('</style>')[0]
md=open('PPA-386-spec.md').read()
import re
md=re.sub(r'([^\n-][^\n]*)\n(- )',r'\1\n\n\2',md)
body=markdown.markdown(md,extensions=['tables'])
open('PPA-386-specification.html','w').write(f'<html><head><meta charset="utf-8"><title>JX-PPA-040 specification</title><style>{css}</style></head><body>{body}</body></html>')
d='<html><head><style>@page{size:8.5in 11in;margin:0}body{margin:0}div{page-break-after:always;width:8.5in;height:11in}</style></head><body>'
for f in sorted(glob.glob('FIG-*.svg')): d+='<div>'+open(f).read()+'</div>'
open('PPA-386-drawings.html','w').write(d+'</body></html>')
