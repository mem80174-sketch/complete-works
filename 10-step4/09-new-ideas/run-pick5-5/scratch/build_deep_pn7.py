import re,sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch')
from docgen import topdf
R='/workspace/legal/09-new-ideas/run-pick5-/'
t=open(R+'pn7/PN-7-WATER-SIDE-RETROFITS-PROVISIONAL-DRAFT-.md').read()
a=t.index('## Claim-by-claim free web screen'); b=t.index('## Offering and customer classes')
scr=t[a:b]
claims={int(m.group(1)):m.group(2) for m in re.finditer(r'(?m)^(\d+)\. (.*)$',t[t.index('## Claims'):])}
fam={}
for n in range(1,11): fam[n]=('F1 sewage ride-through (C1)','NEAR to CROWDED','SEC America 1733; US 9,525,309 B2; US 10,954,661 B2; WO 2021/072459 A1; US 6,189,811 B1')
for n in range(11,21): fam[n]=('F2 flooded vault sink (C6)','CROWDED (water cooling), NEAR (exchanger)','JP H03150813 A; US 6,842,718 B2; US 9,620,276 B1; CN 106876097 A')
for n in range(21,36): fam[n]=('F3 in-unit loop and ice store (C2+C3, hypocaust dependents)','NEAR to CROWDED','US 6,041,613 A; US 8,707,723 B2; US 2024/0361045 A1; US 10,767,936 B2')
for n in (27,28,29): fam[n]=('F3 hypocaust wall loop (dependent)','CROWDED','US 7,066,239 B2; US 4,411,255 A; DE 10019931 C1; US 2018/0283711 A1')
for n in (2,8): fam[n]=('F1 clog sensor, reverse (dependent)','CROWDED','US 2009/0081050 A1; EP 1893874 B1; JP S61190195 A; CN 109026755 A')
keyl={1:'sewage-rated pump + solar trickle + reserve + docking spider that hauls solids',11:'flood-water exchanger + protective mat set + condition interlock',21:'isolated backflow-safe loop + fibre-ice store + remainder cap + no outdoor condenser',34:'kit of the isolating exchanger, backflow break, pump, valves and remainder cap controller'}
L=['# DEEP SCREEN — PN-7, claim by claim ()','','**PRIVATE. Free web screen only: NOT a freedom-to-operate opinion, NOT a legal-status or expiry check, NOT a counsel search.** Prepared Sat Nov 28, 2026 (Pacific time). Pages were opened on Google Patents (title and abstract read; 404s dropped), plus one product page; claim text was not read in full for every document. Re-run TWO DAYS before the claims are filed or finalized.','','## A. Per-claim table (35 claims)','','| Claim | Type | Family | Verdict | Closest named art | What the claim relies on |','|---|---|---|---|---|---|']
for n in sorted(claims):
    tx=claims[n]; typ='dependent' if tx.startswith('The ') else ('means' if 'means for' in tx[:200] else 'independent')
    f,v,art=fam[n]
    rely=keyl.get(n,'as claim %s'%re.search(r'claim (\d+)',tx).group(1) if tx.startswith('The ') else keyl.get(n,'see claim text'))
    if n in (10,20,35): rely='means form of the family lead claim'
    if n in (7,17,30): rely='method form of the family lead claim'
    L.append('| %d | %s | %s | %s | %s | %s |'%(n,typ,f,v,art,rely))
L+=['','## B. Family verdicts and named art with links','',scr.replace('## Claim-by-claim free web screen (; NOT a freedom-to-operate opinion or a status check)\n','')]
L+=['','## C. Honest limits','- Titles and abstracts were read for 27 patent documents and one product page; claims were not read in full. A hit means: read this before filing and narrow the claim.','- Six carried-over ids from earlier memos were dropped because they could not be verified (US 12,316,129 B2, EP 0 291 619: 404; US 12,196,448: wrong subject; the EO-4095 utility document: not reachable; JP 6401587 B2 and CN 103996499 B: not relied on).','- JP H03150813 A is a Japanese bulletin with no abstract; its method (water cooling of an underground distribution transformer) was taken from its title and keywords.','- Search coverage is top results only; unpublished applications cannot be seen.']
open(R+'screen/DEEP-SCREEN-PN7-.md','w').write('\n'.join(L)+'\n')
topdf(R+'screen/DEEP-SCREEN-PN7-.md',landscape=True,css_extra='td,th{font-size:7.6px}')
print(len(claims), len(re.findall(r'https://',L[-30:] and '\n'.join(L))))
