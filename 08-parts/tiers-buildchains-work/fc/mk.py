import markdown, sys
src, dst = sys.argv[1], sys.argv[2]
s=open(src).read()
h=markdown.markdown(s, extensions=['extra','sane_lists','nl2br'])
open(dst,'w').write('<html><head><meta charset="utf-8"><style>body{font-family:Carlito,Liberation Sans,sans-serif;font-size:11pt}</style></head><body>'+h.replace('<ul>','').replace('</ul>','').replace('<li>','<p>- ').replace('</li>','</p>')+'</body></html>')
