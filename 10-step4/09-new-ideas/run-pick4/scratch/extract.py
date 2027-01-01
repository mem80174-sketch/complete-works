import re,json,sys
FT='/workspace/legal/09-new-ideas/run-pick14-/scratch/filetxt/'
STOP=set('carry carries carrying holding holds hold runs run feed feeds feeding gives give pulses corrects correct seats schedules splits split measures reads sends send joins fills maps map comes goes makes uses tests shows sets keeps keep puts put takes take lets let gets get sees see sits sit lies lie tracks track routes route records record places place named called called named refers raise raises lower lowers apply applies applied connected connects connect feeds fed carried held made placed set shown given taken done roughly example standard the a an of and by with to from in at as is are or that which each every one two three any all for on into its their this these those such than then also may can be been being has have had it they but not no only per via both either other another further first second third next same more most less when while where whose whom if so use used uses using like including include includes such'.split())
UNITS=set('mm cm m um nm km kg g w kw mw gw wh kwh mwh v kv a ma hz khz mhz ghz thz pa kpa mpa bar psi deg degrees percent percent% t k c s ms us ns gbps tbps mbps bps gb tb mb kb bits bit ppm nm years year days hours minutes seconds'.split())
def parse(name):
    t=open(FT+name+'-specification-and-claims.txt',errors='ignore').read()
    i=t.find('DETAILED DESCRIPTION'); i2=t.find('DETAILED DESCRIPTION',i+30) 
    body=t[t.find('BRIEF DESCRIPTION'):]
    ci=body.find('CLAIMS (OPTIONAL')
    if ci>0: body=body[:ci]
    flat=re.sub(r'\s+',' ',body)
    # sentence split w/ paragraph markers
    para=re.split(r'(?=\[\d{4}\])',flat)
    pairs={}
    for p in para:
        m=re.match(r'\[(\d{4})\]',p); pn=m.group(1) if m else '----'
        figs=re.findall(r'FIG\.? ?(\d+)',p)
        sents=re.split(r'(?<=[.;]) (?=[A-Z])',p)
        for s in sents:
            for mm in re.finditer(r'((?:[A-Za-z][A-Za-z\-/\']*\s+){1,5}?)(\d{2,4})(?![\d,.]*\d)(?!\s*(?:mm|cm|um|nm|km|kg|degrees|percent|%|nm|°))',s):
                words=mm.group(1).split(); num=mm.group(2)
                if words and words[-1].upper().startswith('FIG'): continue
                if words and words[-1].lower() in ('claim','claims','application','applications','paragraph','no','number','about','and','or','to','of','from','than','at','by','in','is','are','for'): continue
                nm=[]
                for w in reversed(words):
                    if w.lower() in STOP or w.lower() in UNITS: break
                    nm.append(w)
                nm=' '.join(reversed(nm)).strip(" -/'")
                if not nm: continue
                if num not in pairs: pairs[num]={'name':nm,'para':pn,'sent':s.strip()[:400],'figs':figs[:3],'n':1}
                else: pairs[num]['n']+=1
    return pairs
if __name__=='__main__':
    for n in sys.argv[1:]:
        p=parse(n); print(n,len(p)); 
        for k,v in sorted(p.items(),key=lambda x:int(x[0]))[:400]: print(k,'|',v['name'],'|',v['para'],v['figs'])
