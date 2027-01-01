import re,json,subprocess,sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick4-/scratch')
from drlabels import labels
FT='/workspace/legal/09-new-ideas/run-pick14-/scratch/filetxt/'
P='/workspace/legal/10-filing-packet/%s/%s-drawings.pdf'
PDF={n:P%(n,n) for n in ['PPA-1','PPA-2','PPA-3','PPA-4','PPA-5','PPA-6','PPA-FS-A','PPA-FS-B','PPA-FS-C','PPA-FS-D','PPA-FS-E','PPA-FS-F','PPA-FS-G','PPA-14','PPA-15']}
PDF['PPA-16']='/workspace/legal/ppa-16-packet-2026-11-24/PPA-16-drawings.pdf'
PDF['PPA-17']='/workspace/legal/ppa-17-packet-2026-11-24/PPA-17-drawings.pdf'
PDF['PPA-18']='/workspace/legal/ppa-18-packet-2026-11-24/PPA-18-drawings.pdf'
APP={'PPA-1':'64/204,907','PPA-2':'64/204,951','PPA-3':'64/204,976','PPA-4':'64/204,991','PPA-5':'64/205,008','PPA-6':'64/205,021','PPA-FS-A':'64/205,038','PPA-FS-B':'64/205,050','PPA-FS-C':'64/205,061','PPA-FS-D':'64/205,065','PPA-FS-E':'64/205,075','PPA-FS-F':'64/205,084','PPA-FS-G':'64/205,090','PPA-14':'64/205,094','PPA-15':'64/205,101','PPA-16':'64/205,358','PPA-17':'64/206,028','PPA-18':'64/206,175'}
def spec_text(n):
    t=open(FT+n+'-specification-and-claims.txt',errors='ignore').read()
    return re.sub(r'\s+',' ',t)
def spec_split(t):
    m=re.search(r'CLAIMS',t[len(t)//5:]); 
    ci=len(t)//5+m.start() if m else len(t)
    return t[:ci],t[ci:]
UNIT=r'(?:mm|cm|um|nm|km|kg|g|W|kW|MW|GW|Wh|kWh|MWh|V|kV|A|mA|Hz|kHz|MHz|GHz|THz|Pa|kPa|MPa|bar|psi|deg|degrees|percent|%|ms|us|ns|Gbps|Tbps|GB|TB|MB|bits?|ppm|years?|days?|hours?|minutes?|seconds?|K|C|m|s|kN|N|J|kJ|MJ|L|mL|rpm|x|times|pins?|lanes?|nodes?|units?|racks?|trays?|layers?|steps?|claims?|items?|percent)'
def spec_nums(n):
    t=spec_text(n); body,cl=spec_split(t)
    body=re.sub(r'\[\d{4}\]','',body); body=re.sub(r'64/\d{3},\d{3}','',body); body=re.sub(r'37 CFR [\d.()a-z]+','',body)
    s=set()
    for m in re.finditer(r'(?<![\w$/\-:])(?<!\d[.,])(\d{2,4})(?![\w%/\-]|[.,]\d|\s*'+UNIT+r'\b)',body):
        v=int(m.group(1))
        if 1900<=v<=2100: continue
        pre=body[max(0,m.start()-14):m.start()].lower()
        if re.search(r'(claim|claims|paragraph|section|fig\.?|figure|figs\.?|about|than|over|under|ratio)\s*$',pre): continue
        s.add(m.group(1))
    return s
def figs_spec(n):
    t=spec_text(n); body,_=spec_split(t); return set(re.findall(r'FIG\.? ?(\d+)',body))
def dr(n):
    L=labels(PDF[n]); nums={}
    for l in L:
        if int(l['num'])<10: continue
        nums.setdefault(l['num'],set()).add(l['fig'])
    txt=subprocess.run(['pdftotext',PDF[n],'-'],capture_output=True,text=True).stdout
    figs=set(re.findall(r'FIG\.?\s*(\d+)',txt))
    pages=len(re.findall(r'\f',txt))
    return nums,figs,pages
def sec20(name,secs):
    # return dict app -> set(numerals rows) and crossrefs
    t=re.sub(r'\s+',' ',open(name).read())
    out={}
    pos=[(m.start(),m.group(3)) for m in re.finditer(r'(\d{1,2})\. ([A-Z][^()]{5,100}?) \(application (64/\d{3},\d{3})\)',t)]
    for k,(p,app) in enumerate(pos):
        e=pos[k+1][0] if k+1<len(pos) else len(t)
        seg=t[p:e]
        rows={m.group(1) for m in re.finditer(r'(?:(?<=\s)|^)(\d{2,4})(?= (?!FIG|MW|GW|MWh|GWh|MHz|GHz|THz|TB|GB|MB|MPa|GPa|W\b|K\b|C\b|V\b|A\b)[A-Za-z\-—(])',seg) if int(m.group(1))>=10 and not (1900<=int(m.group(1))<=2100)}
        refs=re.findall(r'\b(\d{3}):\s*(\d{3})',seg)
        out[app]={'rows':rows,'refs':refs,'text':seg}
    return out
if __name__=='__main__':
    res={}
    for n in PDF:
        nums,figs,pages=dr(n); sn=spec_nums(n); fs=figs_spec(n)
        res[n]={'app':APP[n],'pages':pages,'fig_drawn':sorted(figs,key=int),'fig_spec':sorted(fs,key=int),'dr_nums':{k:sorted(v-{None},key=lambda x:int(x)) for k,v in nums.items()},'spec_nums':sorted(sn,key=int)}
        print(n,'pages',pages,'figDr',len(figs),'figSp',len(fs),'drN',len(nums),'spN',len(sn),'both',len(set(nums)&sn))
    json.dump(res,open('crosscheck-raw.json','w'))
