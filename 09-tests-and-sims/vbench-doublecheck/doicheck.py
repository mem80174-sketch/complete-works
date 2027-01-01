import json,re,subprocess,urllib.request,concurrent.futures as cf
dois=[l.strip().rstrip('.') for l in open('/tmp/dois.txt') if l.strip()]
files=subprocess.run(['git','-C','/workspace/vbench-repo','ls-files'],capture_output=True,text=True).stdout.split()
txt={f:open('/workspace/vbench-repo/'+f,errors='ignore').read() for f in files if f.endswith(('.md','.bib','.cff'))}
def meta(d):
    import time; time.sleep(0.4)
    try:
        r=urllib.request.urlopen(urllib.request.Request('https://api.crossref.org/works/'+urllib.parse.quote(d),headers={'User-Agent':'vbench-check (mailto:none@example.com)'}),timeout=20)
        m=json.load(r)['message'];y=(m.get('issued',{}).get('date-parts') or [[None]])[0][0]
        return d,y,(m.get('container-title') or [''])[0],(m.get('title') or [''])[0]
    except Exception as e: return d,None,'ERR '+str(e)[:40],''
import urllib.parse
with cf.ThreadPoolExecutor(1) as ex: res=list(ex.map(meta,dois))
for d,y,c,t in res:
    ctx=[]
    for f,s in txt.items():
        for m in re.finditer(re.escape(d),s): ctx.append(s[max(0,m.start()-250):m.end()+60])
    if not ctx: continue
    ok=y and any(str(y) in x or str(y-1) in x or str(y+1) in x for x in ctx)
    if not ok: print('CHECK',d,y,c[:40],'|',t[:70],'\n   ctx:',ctx[0][-200:].replace('\n',' '))
