import re,gen
L=gen.L
EXCL={41,44,89,119,129,133,134,142,186,193,195,255,290,295,327,320}
rows=[e['row'] for e in L if e['kind']=='ROW' and e['status']=='GENERAL' and e['row'] not in EXCL]
for n in rows:
    if n not in gen.E:
        t=gen.short_title(gen.rows[str(n)]['name'])
        t=re.split(r'[:;,(—-]',t)[0].strip()
        gen.E[n]=' '.join(t.split()[:7]).lower()
gen.BUN['D']=dict(code='PN-8D',docket='JX-PPA-033',base=7000,
 title='Chain strengthening: specific versions of features named only in general terms in the earlier applications — site cooling placements, reverse heating, magnetic shielding and field storage, cross-feed loops, coolant media, gate and lane geometry, reflective coatings, diffraction, analog front ends, diode and dimple linings, springs, pendulum and drivetrain mechanisms, battery densification, shock damping, two-way cables, and field and space builds',
 field='The invention relates to specific versions of path, cooling, power, signal, mechanical, battery and field-build features of the incorporated applications that those applications name only in general terms.',
 keys=[],rows=rows,refs=[])
gen.CLAIMS['D']=[]
gen.IMPL['D']='For each section: build the C mode from ordinary catalog parts; build the M mode with the materials and cooling of the incorporated applications; build the P mode with the best filed parts; size by tests.'
gen.ABS['D']='Specific versions of features that earlier applications of the same inventor name only in general terms, each with words and date, a primary element, a C/M/P mode selector and a control-layer link, usable alone or with any apparatus of the incorporated applications.'
gen.VAR['D']=[]
