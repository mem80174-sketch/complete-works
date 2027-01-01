
import re, glob
for f in sorted(glob.glob('afpm/rmc-*.html')):
    h=open(f,encoding='utf-8',errors='ignore').read()
    ids=set(re.findall(r'view\?id=([A-Z0-9]+)', h))
    print(f, len(h), len(ids))
h=open('afpm/rmc-B.html',encoding='utf-8',errors='ignore').read()
i=h.find('view?id=')
print(h[i-300:i+300])
