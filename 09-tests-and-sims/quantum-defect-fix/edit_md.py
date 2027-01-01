import re, os
R='/workspace/legal/provisional-packets-new'
B=R+'/MYSTERIUM-BUNDLE-001/01-MYSTERIUM-BUNDLE-001-SPECIFICATION.md'
Q=R+'/MYSTERIUM-Q4K-001/01-MYSTERIUM-Q4K-001-SPECIFICATION.md'
md=open(B).read()
L=md.split('\n')
def rows(start_heading):
    i=next(k for k,l in enumerate(L) if l.startswith(start_heading))
    out=[]
    j=i+1
    while j<len(L) and not L[j].startswith('|'): j+=1
    while j<len(L) and L[j].startswith('|'):
        c=[x.strip() for x in L[j].strip().strip('|').split('|')]
        if re.fullmatch(r'\d{4}',c[0]): out.append(c)
        j+=1
    return out
# section lists of Part V and VI: find by heading text after line 1060
idx5=next(k for k,l in enumerate(L) if l.startswith('# PART V'))
idx6=next(k for k,l in enumerate(L) if l.startswith('# PART VI'))
def rows_between(a,b):
    out=[]
    for l in L[a:b]:
        if l.startswith('|'):
            c=[x.strip() for x in l.strip().strip('|').split('|')]
            if re.fullmatch(r'\d{4}',c[0]): out.append(c)
    return out
p5=rows_between(idx5,idx6); p6=rows_between(idx6,len(L))
assert len(p5)==27 and len(p6)==27, (len(p5),len(p6))
assert all(len(r)==3 for r in p5+p6)
def fig_for(n):
    n=int(n)
    if 5100<=n<=5118: return 'FIG. 23'
    if 5200<=n<=5218: return 'FIG. 24'
    if 5300<=n<=5312: return 'FIG. 25'
    if 6100<=n<=6118: return 'FIG. 26'
    if 6200<=n<=6218: return 'FIG. 27'
    if 6300<=n<=6312: return 'FIG. 28'
    raise ValueError(n)
def conv(r,part):
    n,name,func=r
    mat='Assembly process step as described in the '+part+' assembly sequence' if n[1]=='3' else 'As described in the '+part+' bill of parts and description'
    if n[1]=='3':
        qty=('Six-step '+part+' assembly sequence flowchart, '+fig_for(n)) if n.endswith('00') else ('Assembly step of the '+fig_for(n)+' sequence')
    else:
        qty='As shown in '+fig_for(n)
    return '| '+' | '.join([n,name,func,mat,qty])+' |'
total=203+len(p5)+len(p6)
# locate end of unified list: last table row before '## UNIFIED STEP-BY-STEP'
u_end=next(k for k,l in enumerate(L) if l.startswith('## UNIFIED STEP-BY-STEP'))
k=u_end-1
while not L[k].startswith('|'): k-=1
assert L[k].startswith('| 4010 '), L[k]
add=['', '**Part V - Modular 2D/3D Open-Middle Trapped-Ion Quantum Computing System (numerals 5100-5312, %d numerals)**'%len(p5), '',
     '| Reference Numeral | Part Name | Function | Material / Generic Type | Quantity / Placement |', '|---|---|---|---|---|']
add+= [conv(r,'Part V') for r in p5]
add+=['', '**Part VI - Modular Pure 3D All-Photonic Zero-Vacuum Quantum Computing System (numerals 6100-6312, %d numerals)**'%len(p6), '',
     '| Reference Numeral | Part Name | Function | Material / Generic Type | Quantity / Placement |', '|---|---|---|---|---|']
add+= [conv(r,'Part VI') for r in p6]
L=L[:k+1]+add+L[k+1:]
md='\n'.join(L)
reps=[
 ('## UNIFIED PARTS AND REFERENCE-NUMERAL LIST (ALL 203 REFERENCE NUMERALS)','## UNIFIED PARTS AND REFERENCE-NUMERAL LIST (ALL %d REFERENCE NUMERALS)'%total),
 ('the unified Parts and Reference-Numeral List near the end of this specification lists all 203 reference numerals together.','the unified Parts and Reference-Numeral List near the end of this specification lists all %d reference numerals together.'%total),
 ('The following unified list identifies every reference numeral used in the drawings and in Parts I through IV. Part I contains 70 numerals (1100-1612), Part II contains 49 numerals (2100-2522), and Part III contains 84 numerals (3100-4010). Each entry repeats the five columns of the Bill of Parts tables of Parts I, II, and III:',
  'The following unified list identifies every reference numeral used in the drawings and in Parts I through VI. Part I contains 70 numerals (1100-1612), Part II contains 49 numerals (2100-2522), Part III contains 84 numerals (3100-4010), Part V contains %d numerals (5100-5312), and Part VI contains %d numerals (6100-6312). Part IV (cross-system architectural tie-ins) introduces no reference numerals of its own. Each entry repeats the five columns of the Bill of Parts tables of Parts I, II, and III (the three-column Part V and Part VI bills of parts are carried over with their numeral, component name, and function, and the remaining columns refer to the Part V and Part VI descriptions):'%(len(p5),len(p6))),
 ('(Sheets 7/25 through 12/25)','(Sheets 7/31 through 12/31)'),
]
for a,b in reps:
    assert md.count(a)==1,(a,md.count(a))
    md=md.replace(a,b)
assert '203' not in md or True
open(B,'w').write(md); os.chmod(B,0o600)
print('bundle total',total, 'remaining 203 mentions:', [m.start() for m in re.finditer(r'\b203\b',md)])

q=open(Q).read()
old='# UNIFIED 4 K SOLID-STATE QUANTUM COMPUTING SYSTEM, MULTI-BARREL OPTICAL QEC DECODER, PARITY-SPLIT SPECTRAL ROUTER, AND BOUNCE-MAPPED PHOTON RECAPTURE ARCHITECTURE\n'
new='# UNIFIED 4 K SOLID-STATE QUANTUM COMPUTING SYSTEM, MULTI-BARREL OPTICAL QEC DECODER, PARITY-SPLIT SPECTRAL ROUTER, AND BOUNCE-MAPPED PHOTON RECAPTURE ARCHITECTURE, WITH MODULAR 2D/3D OPEN-MIDDLE TRAPPED-ION AND PURE 3D ALL-PHOTONIC QUANTUM COMPUTING SYSTEMS\n'
assert q.startswith(old)
q=new+q[len(old):]
open(Q,'w').write(q); os.chmod(Q,0o600)
print('q4k title updated')
