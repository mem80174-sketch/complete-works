import re,gen
B,C=gen.BUN['B'],gen.BUN['C']
gen.BUN['BC']=dict(code='PN-8BC',docket='JX-PPA-031',base=5000,
  title='Energy, building, vehicle, materials and field-platform chain completions (combined filing of PN-8B and PN-8C): '+B['title'].split(': ',1)[1]+'; '+C['title'].split(': ',1)[1],
  field=B['field'][:-1]+'; and '+C['field'][0].lower()+C['field'][1:],keys=[],rows=B['rows']+C['rows'],refs=B['refs']+C['refs'])
nb=len(gen.CLAIMS['B'])
gen.CLAIMS['BC']=gen.CLAIMS['B']+[(re.sub(r'claim (\d+)',lambda m:f'claim {int(m.group(1))+nb}',c),t) for c,t in gen.CLAIMS['C']]
gen.IMPL['BC']=gen.IMPL['B']+' '+gen.IMPL['C']
gen.ABS['BC']=(gen.ABS['B'].rstrip('.')+'; and '+gen.ABS['C'][0].lower()+gen.ABS['C'][1:])
gen.VAR['BC']=gen.VAR['B']+gen.VAR['C']
