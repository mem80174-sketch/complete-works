import csv,json,re
R=list(csv.DictReader(open('/workspace/legal/every-invention-audit-2026-12-29/EVIDENCE.csv')))
F=list(csv.DictReader(open('/workspace/legal/filings-rigor-review-2026-12-28/FILINGS.csv')))
app={f['Application']:int(f['#']) for f in F}
mine={7,8,9,10,11,12,13,14,16,17,18,24,33,34,37,42,43,46,47,48,60}
tested={'1','8','9','10','11','12','13','14','18','24','26','27','39','47','48'}
partial={
'1':'Optical memory tower itself and the light-source gating hardware were not modeled.',
'8':'Converters and heat recovery were not tested.',
'9':'Shared spare capacity, coolant and data sharing, and crystal test cores were not tested.',
'10':'The chambered cable itself (power and data in one cable) was not tested.',
'11':" idea were not tested.",
'12':'The expansion-link version needs a controller power figure.',
'13':'Wavy, pin, hex lattice and gyroid fins and the header were not modeled.',
'14':'Density sorting under spin and the helically twisted stack were not tested.',
'18':'Irrational loop steps and per-color pattern walls were not tested.',
'24':'Switching between storage, compute and mixed modes was not tested.',
'26':'Multi-eye shell and a real perception model were not tested.',
'27':'',
'39':'Controllers, cartridges, dock, handheld and holsters were not tested.',
'47':'The sealed translator and tiered unlock were not tested.',
'48':'Tiered unlock and tamper module were not tested.'}
filed=[];unf=[];sec=[]
for r in R:
  rows=sorted({app[a.strip()] for a in r['application_numbers'].split(';') if a.strip() in app})
  e=dict(id=r['id'],name=r['invention'],rows=rows)
  if r['status']=='Filed' and set(rows)&mine:
    if r['id'] in tested: e['state']='partly tested'; e['left']=partial[r['id']]
    elif r['id']=='94': e['state']='being tested by the other stream'
    else: e['state']='not yet tested'
    filed.append(e)
  elif r['status']=='Unfiled': unf.append(e)
  elif r['status']=='Trade secret': sec.append(e)
json.dump(dict(filed=filed,unfiled=unf,secret=sec),open('REMAINING.json','w'),indent=1)
print(len(filed),sum(e['state']=='not yet tested' for e in filed),len(unf),len(sec))
