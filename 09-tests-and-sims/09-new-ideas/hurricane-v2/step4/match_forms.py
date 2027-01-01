# Match ALL the items (rows, words, picks #1-#94) to each storm energy form, with source tags. Keyword triage + listing; matrix checked by hand in RESULTS.
import re,json,sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/hurricane-/step4'); from loader import load
G='/workspace/legal/'
rows={}
for l in open(G+'INVENTIONS-MASTER.md'):
    m=re.match(r'^\| *(\d+) *\|([^|]*)\|',l)
    if m and int(m.group(1)) not in rows: rows[int(m.group(1))]=m.group(2).strip
picks={}
for l in open(G+'09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):
    m=re.match(r'^(\d+)\. (.*)',l)
    if m and int(m.group(1))<=94: picks[int(m.group(1))]=m.group(2)
M=load
SEAL={43,303,304,30,296,297,298,299}|set(range(306,316))
F={'latent heat / moisture supply':r'evapor|moistur|humid|vapou?r|latent|condens|dehumid|water.?vapor',
 'sea-surface heat / cool':r'\bcool|cold|chill|refreez|ice\b|pykrete|heat.?pump|upwell|thermal|heat sink|freez',
 'warm core / pressure gradient':r'pressur|vacuum|suction|low.?pressure|compress|inflat|bubble',
 'shear / outflow':r'outflow|shear|exhaust|vent|chimney|disperse in any direction|up into the air',
 'electric charge / lightning':r'electr(?!onic)|charge|lightning|static|ioni[sz]|\bions?\b|plasma|capacit|spark',
 'magnetic fields':r'magnet|superconduct|\bfield|coil|degauss|flux',
 'polarity / reversal':r'polar|revers|counter|opposite|flip|invert|bounce.?back|reflect',
 'wind kinetic energy':r'\bwind|fan|turbine|kite|blow|air.?flow|harvest|drag',
 'surge / waves':r'tsunami|surge|wave|breaker|gate|pile|seawall|wall\b|flood|levee',
 'rotation / angular momentum':r'vortex|vortic|spin|rotat|swirl|gyro|counter.?spin|twist|spiral|tornado',
 'space kinetic / solid drops':r'space|orbit|kinetic|drop|launch|satellit|cluster|solid|mass'}
out={}
for f,rx in F.items:
    R=[n for n,t in rows.items if n not in SEAL and re.search(rx,t,re.I)]
    P=[n for n,t in picks.items if n>4 and re.search(rx,t,re.I)]
    W=[m['id'] for m in M if re.search(rx,m['txt'],re.I)]
    out[f]={'rows':R,'picks':P,'words':W,'n_rows':len(R),'n_picks':len(P),'n_words':len(W),'sealed_pointers':sorted(n for n in SEAL if re.search(rx,rows.get(n,''),re.I))}
json.dump(out,open('FORM-MATCH-.json','w'),indent=0)
for f,v in out.items: print(f,'| rows',v['n_rows'],'picks',v['n_picks'],'words',v['n_words'])
# key the items for magnets/ions/polar/reverse with first ids
for kw in ['magnet','ioniz','polar','revers','counter','vortex','lightning','cool','evapor','suction','pressure']:
    W=[m for m in M if re.search(kw,m['txt'],re.I)]
    print(kw, len(W), [ (m['id'],m['date'][:12]) for m in W[:3]], [m['id'] for m in W[-3:]])
