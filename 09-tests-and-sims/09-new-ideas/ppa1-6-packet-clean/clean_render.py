import re,glob,subprocess,markdown,sys,os,json
norm=lambda t:re.sub(r'[^a-z0-9]+','',t.lower)
BAD_SENT=re.compile(r'nuclear|reactor|export[- ]control|export flag|export review|export-flagged|\bX = export|counsel|`|\.md\b|fresh-sim|this addendum|amend the claims|Basis D|Flag:|chip draft|chip written description|CONCEPT Section|claims draft|draft v\d|Not legal advice|for clarity only|does not add|adds no new|This draft is the source|ITAR|secrecy order|America/Los_Angeles|PM PT|AM PT',re.I)
log={}
for n in range(1,7):
    src=glob.glob(f'/workspace/legal/02-patents/PPA-{n}-*.md')[0]; md=open(src).read
    P=norm(subprocess.run(['pdftotext',f'before/PPA-{n}/PPA-{n}-specification-and-claims.pdf','-'],capture_output=True,text=True).stdout)
    # PPA-4 holdouts exactly as the packet
    if n==4:
        for a,b in [('such as gas turbines, reciprocating engines, geothermal plants and nuclear reactors.','such as gas turbines, reciprocating engines, and geothermal plants.'),
                    ('enhanced geothermal plants or small modular reactors replace the gas units','enhanced geothermal plants may replace the gas units'),
                    ('hydrogen-ready reciprocating engines, enhanced geothermal plants and small modular reactors.','hydrogen-ready reciprocating engines, and enhanced geothermal plants.'),
                    ('with enhanced geothermal plants or small modular reactors and retaining','with enhanced geothermal plants and retaining')]:
            assert a in md, a; md=md.replace(a,b)
    paras=md.split('\n\n'); title=None; out=[]; removed=[]
    for p in paras:
        s=p.strip
        if not s: continue
        if s.startswith('# ') and title is None: title=s[2:].strip; continue
        if s.startswith('**Status:') or s.startswith('**PROVISIONAL APPLICATION FOR PATENT'): removed.append(s[:90]); continue
        t=re.sub(r'[*`#>_]','',s); t=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',t)
        if norm(t)[:80] not in P: removed.append('HELD-OUT-BEFORE: '+s[:90]); continue
        if re.match(r'\*Source \(the\)',s) or s.startswith('Added after project') or s.startswith('project picked'): removed.append(s[:90]); continue
        # inline cleanups
        s=s.replace(' as already written in the chip written description and in claims draft v7','')
        s=s.replace('may use the already-described optical-memory computing package','may use an optical-memory computing package')
        s=re.sub(r'Full (?:text and sources|wording): CONCEPT Section [\d.]+(?: of the chip draft)?\.','',s)
        s=s.replace(' This draft is the source.**','**').replace(' in the chip draft','')
        s=re.sub(r'\*\*[A-Z]\d+(?:\s*/\s*[A-Z]\d+)*\.\*\*\s*','',s)
        s=re.sub(r'\*\*[A-Z]\d+(?:\s*/\s*[A-Z]\d+)*\.?\s','**',s)
        s=s.replace('project asked that each invention be described from','The invention may be embodied from').replace(' so that it can fit in anything',' so that it can fit in anything')
        s=s.replace(' in the original-6 structures',' in the structures described')
        s=re.sub(r'\s*\*Source \(the\):\*.*$','',s,flags=re.S)
        s=re.sub(r'\s\[(?:[A-Z](?:/[A-Z])*|[A-Z],\s?[A-Z])\]','',s)
        s=re.sub(r'\s*\(pick [A-Z]\d+\)','',s)
        s=re.sub(r'^(#+ )Addendum — ([^(\n]+?)\s*\([^)]*\)\s*$',lambda m:m.group(1)+'Further embodiments — '+m.group(2).replace('inventor picks','selected combinations'),s,flags=re.M)
        s=s.replace('FIELDS OF USE (already described; no new features)','FIELDS OF USE')
        s=s.replace('nuclear-plant walls','heavy protective walls')
        s=re.sub(r'\bHis adopted\b','The adopted',s); s=re.sub(r'\bhe adopted\b','described',s)
        # sentence-level removal (not in headings/claims lines)
        if not s.startswith('#'):
            lines=s.split('\n'); nl=[]
            for line in lines:
                parts=re.split(r'(?<=[.;:])\s+(?=[A-Z(\[*“"])',line); keep=[]
                for q in parts:
                    if BAD_SENT.search(q): removed.append('SENT: '+q[:120])
                    else: keep.append(q)
                nl.append(' '.join(keep))
            s='\n'.join(nl).strip
            if not s or re.fullmatch(r'[-*\s]*',s): continue
        s=s.replace('in this draft','in this disclosure').replace('of this draft','of this disclosure').replace('this draft','this disclosure')
        out.append(s)
    head=f"# {title}\n\n<p class='c'>PROVISIONAL APPLICATION FOR PATENT<br>Inventor and applicant: the project. No co-inventor.<br>Docket: JX-PPA-00{n}</p>\n\n"
    body=head+'\n\n'.join(out)
    open(f'PPA-{n}-clean.md','w').write(body)
    h=markdown.markdown(body,extensions=['tables'])
    css='''@page{size:8.5in 11in;margin:1in 0.9in 1in 1in}body{font-family:"Times New Roman",Times,serif;font-size:12pt;line-height:1.5}
h1{font-size:14pt;text-align:center}h2{font-size:12.5pt;text-transform:uppercase;margin-top:16pt}h3{font-size:12pt}.c{text-align:center}p{text-align:justify}li{margin-bottom:4pt}table{border-collapse:collapse}td,th{border:1px solid #444;padding:2px 5px}'''
    open(f'PPA-{n}-spec.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>PPA-{n}</title><style>{css}</style></head><body>{h}</body></html>')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf=PPA-{n}-specification-and-claims.pdf','file://'+os.path.abspath(f'PPA-{n}-spec.html')],stderr=subprocess.DEVNULL,timeout=120)
    log[n]=removed
json.dump(log,open('REMOVED-LOG.json','w'),indent=1)
for n in log: print(n,len(log[n]))
