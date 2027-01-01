import re, json, glob, math, os, collections
APP={'PPA-1':'64/204,907','PPA-2':'64/204,951','PPA-3':'64/204,976','PPA-4':'64/204,991','PPA-5':'64/205,008','PPA-6':'64/205,021',
'PPA-FS-A':'64/205,038','PPA-FS-B':'64/205,050','PPA-FS-C':'64/205,061','PPA-FS-D':'64/205,065','PPA-FS-E':'64/205,075','PPA-FS-F':'64/205,084','PPA-FS-G':'64/205,090',
'PPA-14':'64/205,094','PPA-15':'64/205,101','PPA-16':'64/205,358','PPA-17':'64/206,028','PPA-18':'64/206,175',
'PPA-20C':'64/209,170','PPA-19':'64/209,179','PPA-20A':'64/209,196','PPA-20B':'64/209,206','PN-4':'64/209,213','PN-3':'64/209,221','PN-6':'64/209,228','PPA-20D':'64/209,236','PN-7':'64/209,246'}
STOP=set("""a an and or of to in on for with by from at as is are be been being it its this that these those the owner the owner her she they them their our we you your i my me
not no yes any all some each every other others another more most less least many much few very can could may might will would shall should must do does did done
into onto over under up down out off than then so such also only just like via per about across along around through between within without where when which what who whom how
row rows option options mode modes version versions tier tiers best better worse worst mid lesser c m p the her etc e g ie eg t step4 step4b registry public picked pick card cards kept keep
thing things stuff whatnot way ways use used using make made new already logged extends extend extended combo combos hybrid hybrids said typo accurately ok maybe think thinks really""".split)
def norm(w):
    w=w.lower
    for suf in ('ings','ing','ies','es','s','ed','ly'):
        if len(w)>5 and w.endswith(suf): return w[:-len(suf)]+('y' if suf=='ies' else '')
    return w
def toks(s):
    return [norm(w) for w in re.findall(r"[A-Za-z][A-Za-z\-]{2,}",s) if w.lower not in STOP]
# corpus chunks
chunks=[]
for f in sorted(glob.glob('filed-text/*.txt')):
    app=os.path.basename(f)[:-4]
    words=re.sub(r'\s+',' ',open(f).read).split(' ')
    step=60; size=120
    for i in range(0,max(1,len(words)-size+step),step):
        txt=' '.join(words[i:i+size]); chunks.append((app,txt,set(toks(txt))))
N=len(chunks)
df=collections.Counter
for _,_,ts in chunks:
    for t in ts: df[t]+=1
def idf(t): return math.log((N+1)/(df.get(t,0)+0.5))
def match(desc):
    q=list(dict.fromkeys(toks(desc)))
    q=[t for t in q if len(t)>2][:40]
    if not q: return None
    tot=sum(idf(t) for t in q)
    best=(0,None)
    for ci,(app,txt,ts) in enumerate(chunks):
        s=sum(idf(t) for t in q if t in ts)
        if s>best[0]: best=(s,ci)
    sc=best[0]/tot if tot else 0
    app,txt,ts=chunks[best[1]] if best[1] is not None else ('','',set)
    hit=[t for t in q if t in ts]; miss=[t for t in q if t not in ts]
    absent=[t for t in q if df.get(t,0)==0]
    # quote: the sentence in chunk with most hits
    sents=re.split(r'(?<=[.;:])\s+',txt)
    qs=max(sents,key=lambda s:len(set(toks(s))&set(hit))) if sents else ''
    return {'score':round(sc,3),'app':app,'appno':APP.get(app,''),'quote':qs.strip[:260],'hit':hit,'miss':miss,'absent_from_all_filed':absent}
if __name__=='__main__':
    import sys
    for d in sys.argv[1:]: print(json.dumps(match(d),indent=0)[:900])
