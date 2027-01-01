import re,json
B='/workspace/legal/09-new-ideas/filed-check-'
W=open('/workspace/legal/WORDS-MASTER.txt',errors='ignore').read.split('\n')
the='\n'.join(l for l in W if not l.lstrip.startswith('=') and 'optional note' not in l[:80].lower and 'INGEST NOTE' not in l[:40])
hisn=re.sub(r'\s+',' ',the)
UNIT=r'(?:mm|cm|km|m|nm|um|µm|kW|MW|GW|W|kWh|kJ|J|mJ|kPa|bar|°C|C|K|%|percent|GB/s|TB/s|Gb/s|ms|s|dB|hours|h|kg|g|V|A|x|mW|W/m2|W/m-K|pJ/bit)'
NUM=re.compile(r'(?<![\w.])(\d+(?:[.,]\d+)?)\s?'+UNIT+r'(?![\w/])')
names=[l.split('\t')[0] for l in open(f'{B}/work/pdfs.tsv')]
out={}
def inhis(num,unit):
    n=num.replace(',','')
    return bool(re.search(r'(?<![\d.])'+re.escape(n)+r'\s?'+re.escape(unit)+r'(?![A-Za-z])',hisn)) 
for n in names:
    t=re.sub(r'\s+',' ',open(f'{B}/work/txt/{n}.txt',errors='ignore').read)
    toks=[(m.group(1),m.group(0)[len(m.group(1)):].strip,m.start) for m in NUM.finditer(t)]
    uniq={}
    for a,u,p in toks: uniq.setdefault((a,u),p)
    found=[k for k in uniq if inhis(*k)]
    # labeled assumed windows
    lab=[]
    for m in re.finditer(r'assum',t,re.I):
        w=t[max(0,m.start-300):m.end+200]
        nums=[(a,u) for a,u,_ in [(x.group(1),x.group(0)[len(x.group(1)):].strip,0) for x in NUM.finditer(w)]]
        for a,u in nums:
            lab.append(dict(num=a+' '+u,in_his_words=inhis(a,u)))
    # dedupe
    seen=set;lab2=[]
    for d in lab:
        if d['num'] not in seen: seen.add(d['num']);lab2.append(d)
    out[n]=dict(numeric_with_unit_unique=len(uniq),found_as_string_in_his_words=len(found),found_examples=[a+' '+u for a,u in found][:15],near_assumed_label=lab2)
json.dump(out,open(f'{B}/work/numbers.json','w'),indent=1)
for n,d in out.items: print(n,d['numeric_with_unit_unique'],d['found_as_string_in_his_words'],len(d['near_assumed_label']),[x['num'] for x in d['near_assumed_label'] if x['in_his_words']][:8])
