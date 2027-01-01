import markdown,re,sys
css=open('../../packet-JX-PPA-038-PN-9B/src/PN-9B-specification.html').read().split('<style>')[1].split('</style>')[0]
src,dst=sys.argv[1],sys.argv[2]
md=open(src).read()
md=re.sub(r'([^\n-][^\n]*)\n(- )',r'\1\n\n\2',md)
body=markdown.markdown(md,extensions=['tables'])
open(dst,'w').write(f'<html><head><meta charset="utf-8"><title>JX-PPA-040 specification</title><style>{css}</style></head><body>{body}</body></html>')
