import re, csv, json, collections, os
B='/workspace/legal/09-new-ideas/filed-check-'
L='/workspace/legal'
pdfs=[l.rstrip('\n').split('\t') for l in open(f'{B}/work/pdfs.tsv')]
names=[p[0] for p in pdfs]
txt={n:open(f'{B}/work/txt/{n}.txt',errors='ignore').read for n in names}
flat={n:re.sub(r'\s+',' ',t) for n,t in txt.items}
order_dates={  # PT filing order
'PPA-1':'2026-11-23 12:53','PPA-2':'2026-11-23 13:26','PPA-3':'2026-11-23 13:40','PPA-4':'2026-11-23 (time not on disk)','PPA-5':'2026-11-23 14:11','PPA-6':'2026-11-23 14:23',
'PPA-FS-A':'2026-11-23 14:38','PPA-FS-B':'2026-11-23 14:46','PPA-FS-C':'2026-11-23 14:54','PPA-FS-D':'2026-11-23 15:00','PPA-FS-E':'2026-11-23 15:07','PPA-FS-F':'2026-11-23 15:13','PPA-FS-G':'2026-11-23 15:20','PPA-14':'2026-11-23 15:26','PPA-15':'2026-11-23 15:34',
'PPA-16':'2026-11-24 03:59','PPA-17':'2026-11-24 16:51','PPA-18':'2026-11-24 21:18','PPA-20C':'2026-11-30 16:27','PPA-19':'2026-11-30 16:36','PPA-20A':'2026-11-30 16:52','PPA-20B':'2026-11-30 17:01','PN-4':'2026-11-30 17:09','PN-3':'2026-11-30 17:17','PN-6':'2026-11-30 17:24','PPA-20D':'2026-11-30 17:30','PN-7':'2026-11-30 17:37',
'PN-8A':'2026-11-30 21:06','PN-8BC':'2026-11-30 21:11','PN-8D':'2026-11-30 21:17','PN-8E1':'2026-11-30 21:22','PN-8E2':'2026-11-30 21:27','PN-9A':'2026-12-01 20:07','PN-9B':'2026-12-01 20:12'}
appno={p[0]:p[1] for p in pdfs}
STOP=set('the and with for from into that this their them other plus all any each more less same also using used uses use only best like over under between within without about via one two three the her its new type types kind version versions parts part system systems apparatus method methods unit units item items option options mode modes used being make made making does into onto per both '.split)
def kw(name):
    w=[x.lower for x in re.findall(r'[A-Za-z][A-Za-z-]{4,}',name)]
    w=[x for x in w if x not in STOP]
    seen=[];[seen.append(x) for x in w if x not in seen]
    return seen[:3]
def present(n,words):
    f=flat[n].lower
    hits=[w for w in words if w[:6] in f]
    need=min(2,len(words))
    return len(hits)>=need, hits
# items: ledger rows assigned to filing
led=[x for x in csv.DictReader(open(f'{L}/09-new-ideas/chain-coverage-/CHAIN-LEDGER-.csv')) if x['kind']=='ROW']
items=collections.defaultdict(list)
for x in led:
    fa=x['filed_app'].strip
    if fa in names:
        items[fa].append(dict(src='CHAIN-LEDGER- (row assigned to this filing; '+x['review'][:40]+')',row=x['row'],name=x['plain_name'],words=x['his_words'][:220],cite=x['words_source_date'][:90]))
for l in open(f'{L}/09-new-ideas/chain-coverage-/GAP-LIST-.md'):
    m=re.match(r'\|\s*(\d+)\s+(.*?)\|\s*(\w[\w-]*)\s*\|\s*(PN-8(?:A|BC|D))',l)
    if m:
        r=m.group(1); nm=m.group(2).strip; dest=m.group(4)
        lx=[x for x in led if x['row']==r]
        items[dest].append(dict(src='GAP-LIST- (row sent to this packet before filing)',row=r,name=nm,words=(lx[0]['his_words'][:220] if lx else ''),cite=(lx[0]['words_source_date'][:90] if lx else '')))
res={}
for n in names:
    out=[]
    for it in items[n]:
        k=kw(it['name']); ok,h=present(n,k)
        elsewhere=[]
        if not ok:
            for m in names:
                if m!=n and present(m,k)[0]: elsewhere.append(m)
        out.append(dict(it,keywords=k,found=ok,hits=h,elsewhere=elsewhere))
    res[n]=out
json.dump(res,open(f'{B}/work/items-auto.json','w'),indent=1)
for n in names:
    o=res[n]; print(n,len(o),sum(1 for x in o if x['found']))
