""": search the 34 filed specification PDFs (list = filed-check-, SHA file) for screens / displays / monitors / light output. Words log NOT searched here (never grepped)."""
import csv,re,subprocess,json,os,collections
B='/workspace/legal/09-new-ideas/filed-check-/'
rows=list(csv.DictReader(open(B+'FILED-CHECK-.csv')))
pdfs=[l.split(None,1)[1].strip() for l in open(B+'SHA256-FILED-PDFS-READ.txt') if 'specification' in l]
W=re.compile(r'\b(screens?|displays?|monitors?|pixels?|LED|OLED|micro-?LED|backlight|brightness|luminance|nits?|contrast ratio|refresh|panel display|holograph\w*|projector|light output|emitter|emissive)\b',re.I)
out=[]
for p in pdfs:
    try: t=subprocess.run(['pdftotext','-layout',p,'-'],capture_output=True,text=True,timeout=120).stdout
    except Exception as e: out.append(dict(pdf=p,error=str(e))); continue
    name=os.path.basename(p); fil=None
    for r in rows:
        key=r['filing'].replace('PPA-','').lower()
        if r['spec_pdf'] and os.path.basename(r['spec_pdf'])==name: fil=r
    if fil is None:
        for r in rows:
            if r['filing'] and (r['filing']+'-' in name or r['filing']+'_' in name or name.startswith(r['filing'].split()[0]+'-')): fil=r
    lines=t.split('\n'); sec='(start)'; hits=collections.defaultdict(list)
    for i,l in enumerate(lines):
        s=l.strip()
        m=re.match(r'^(\d+(\.\d+)*)\s+[A-Z][^.]{3,90}$',s) or re.match(r'^\[(\d{4})\]',s)
        if m and not s.startswith('['): sec=s[:90]
        for w in W.findall(l):
            if w.lower() in ('monitor','monitors') and re.search(r'monitor(s|ing)?\b.*(sensor|health|temperature|status|traffic)',l,re.I): k='monitor (as checking, not a screen)'
            else: k=w.lower()
            hits[k].append(dict(section=sec,line=i+1,text=s[:200]))
    out.append(dict(pdf=p,filing=fil['filing'] if fil else None,app_no=fil['app_no'] if fil else None,docket=fil['docket'] if fil else None,
        counts={k:len(v) for k,v in hits.items()},hits={k:v[:6] for k,v in hits.items()}))
fd=os.open('DISPLAY-IN-FILED-SPECS-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=1).encode()); os.close(fd)
for o in out: print(o.get('filing'),o.get('app_no'),o.get('counts'))
