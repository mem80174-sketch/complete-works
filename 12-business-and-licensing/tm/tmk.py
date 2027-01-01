import re,html,sys,subprocess,json,time
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
def fetch(q,page=1):
    url=f"https://www.trademarkia.com/search/trademarks?query={q}&page={page}"
    s=subprocess.run(["curl","-s","-m","25","-A",UA,url],capture_output=True,text=True).stdout
    t=re.sub(r'<script.*?</script>','',s,flags=re.S); t=re.sub(r'<[^>]+>',' | ',t); t=re.sub(r'(\s*\|\s*)+',' | ',html.unescape(t))
    m=re.search(r'([\d,]+) Trademark Results found',t); total=int(m.group(1).replace(',','')) if m else None
    i=t.find('Mark | Details | Status | Class/Description'); body=t[i:]
    j=body.find('| View |'); 
    # first listing block until duplicated mobile list
    recs=[]
    pat=re.compile(r'\| ([^|]+?) \| ([^|]+?) \| (\d{8}) \| (\d\d \w{3} \d{4}) \| ([^|]+?) \| (.*?)(?=\| [^|]+? \| [^|]+? \| \d{8} \| \d\d \w{3} \d{4} \||$)')
    seen=set
    for m in pat.finditer(body):
        mark,owner,serial,filed,status,rest=m.groups
        if serial in seen: continue
        if 'View' in rest[:5]: continue
        seen.add(serial)
        classes=re.findall(r'Class \| (\d{3})',rest)
        desc=re.sub(r'\| (on|Class|\d{3}|\d\d \w{3} \d{4}|\.\.\.) ','',rest)[:160]
        recs.append(dict(mark=mark.strip,owner=owner.strip,serial=serial,filed=filed,status=status.strip,classes=classes,desc=desc.strip(' |')))
    return total,recs
if __name__=="__main__":
    q=sys.argv[1]; pages=int(sys.argv[2]) if len(sys.argv)>2 else 1
    allr=[];tot=None
    for p in range(1,pages+1):
        tot,r=fetch(q,p); 
        new=[x for x in r if x['serial'] not in {y['serial'] for y in allr}]
        if not new: break
        allr+=new; time.sleep(1)
    json.dump(dict(query=q,total=tot,records=allr),open(f"{q}.json","w"),indent=1)
    print(q,tot,len(allr))
