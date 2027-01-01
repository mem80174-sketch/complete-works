
import re, glob, html, json
out={}
for f in sorted(glob.glob('afpm/rmc-*.html')):
    h=open(f,encoding='utf-8',errors='ignore').read()
    for m in re.finditer(r'view\?id=([A-Z0-9]+)">([^<]+)<', h):
        out[m.group(1)] = html.unescape(m.group(2)).strip()
json.dump(out, open('afpm/rmc-index.json','w'), indent=1)
print(len(out))
for k,v in sorted(out.items(), key=lambda x:x[1].lower()):
    print(k, v)
