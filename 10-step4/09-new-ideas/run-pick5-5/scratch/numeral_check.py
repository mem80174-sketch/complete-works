import re,json,collections
exec(open('filed18_scan.py').read().split('def pdir')[0])
res={}
for k in APPS:
    t=open(FT+k+'.txt').read()
    t=re.sub(r'\s+',' ',t)
    names=collections.defaultdict(collections.Counter)
    for m in re.finditer(r'\b([A-Za-z][A-Za-z\-]+(?: [A-Za-z\-]+)?) \(?(\d{3,4})\)?(?![\d,./%°])',t):
        n=m.group(2)
        if int(n)>=1900 and int(n)<=2100: continue
        nm=m.group(1).lower().split()[-1]
        if nm in ('fig','figs','claim','claims','page','pages','from','about','than','and','of','to','in','at','for','by','is','are','up','sheets','section','paragraph','paragraphs','and','or','the','a','tier','item','items','class','cm','mm','nm','um','mhz','ghz','khz','kw','mw','kg','volts','hours','days','minutes','seconds','steps','times','units','cells','lanes','cores','bits','levels','dpi','nodes','percent','micrometers','degrees','ppa','fs','mpa','kpa','gpa','amp','amps','watts','ma','w','v','a','c','k','hz','days','ms','kb','mb','gb','tb'): continue
        names[n][nm]+=1
    cand=[(n,dict(c)) for n,c in names.items() if len(c)>=2 and sum(c.values())>=3 and n.isdigit() and 100<=int(n)<=999]
    res[k]={'numerals_seen':len(names),'multi_name_candidates':[(n,c) for n,c in cand][:15],'n_cand':len(cand)}
    print(k,len(names),len(cand))
json.dump(res,open(R+'filed18/numeral-check.json','w'),indent=1)
