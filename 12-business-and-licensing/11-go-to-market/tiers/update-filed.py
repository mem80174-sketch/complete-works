import os,re,glob
F='filed Nov 24, 2026, 64/205,358'
REC='receipt 11/24/2026 6:59:51 AM ET (), confirmation #3012, Patent Center #85143791, docket JX-PPA-016, micro entity, $65 fee paid (payment receipt shown)'
G='/workspace/legal/11-go-to-market'; P='/workspace/legal/ppa-16-packet-2026-11-24'
W='/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/TIERS--2026-11-24.md'
priv=[G+'/'+f for f in ('CATALOG-FULL-PRIVATE.md','CATALOG-BUYERS-SELLERS-PRIVATE.md','CATALOG.md','MARKET-TIER-TREES.md','TIERS--2026-11-24.md','INDEX.md')]+[W,P+'/README.md',P+'/private-notes/PPA-16-COVER-SHEET-DATA.md']+[G+'/tiers-/'+f for f in ('build_tiers_.py','write_docs.py','update_.py','cards_pdf.py','TIERS--ROWS.json')]
R=[ # (old,new) applied in order
 ('filing Nov 24, app number pending (not filed until project sends the number)',F+' ('+REC+')'),
 ('Status: filing Nov 24 2026 by project, app number pending (not filed until the owner sends the number).','Status: '+F+' ('+REC+').'),
 ('PPA-16 FINAL PACKET — STATUS UPDATE  ():','PPA-16 FINAL PACKET — STATUS UPDATE  /  ():'),
 ('(final packet: 28 pp + 34 sheets, 59 claims; not filed until project sends the number)','(final packet: 28 pp + 34 sheets, 59 claims)'),
 ('PPA-16 rows #258–#266: patent pending only once project\'s filing receipt exists.','PPA-16 rows #258–#266: patent pending — '+F+'.'),
 ("PPA-16: filing Nov 24, app number pending (final: 28 pp + 34 sheets, 59 claims).","PPA-16: "+F+" (28 pp + 34 sheets, 59 claims)."),
 ('filing Nov 24, app number pending',F),
 ("ST='filing Nov 24, app number pending'","ST='"+F+"'"),
]
SAFE=G+'/CATALOG-BUYER-SAFE.md'
RS=[('PPA-16 (rows #258–#266): filing Nov 24, app number pending.','PPA-16 (rows #258–#266) FILED Nov 24 2026 (64/205,358) — 16 provisionals filed.'),
 ('15 US provisional applications filed Nov 23 2026. A 16th provisional — an integrated cable, chamber and rack-board computing unit with shaped chambers, wrap-around boards, short light and radio links, and packing into containers, cases, rooms, walls and flood/gel enclosures — is being filed Nov 24 2026; application number pending.','16 US provisional applications filed (15 on Nov 23 2026; the 16th, an integrated cable, chamber and rack-board computing unit with shaped chambers, wrap-around boards, short light and radio links, and packing into containers, cases, rooms, walls and flood/gel enclosures, on Nov 24 2026).'),
 ('Patent pending: 15 US provisional applications filed Nov 23 2026. A further provisional on an integrated cable, chamber and rack-board computing unit is being filed Nov 24 2026; application number pending.','Patent pending: 16 US provisional applications filed (15 on Nov 23 2026; one on an integrated cable, chamber and rack-board computing unit on Nov 24 2026).')]
tot=0
def apply(p,rules):
    global tot
    s=open(p).read(); n0=0
    for o,nw in rules:
        c=s.count(o); 
        if c: s=s.replace(o,nw); n0+=c
    # ledger lines listing the 15 apps: add PPA-16 if missing
    if p!=SAFE and '64/205,101)' in s and '64/205,358' not in s.split('\n',8)[0:8].__str__():
        s=s.replace('64/205,094; 64/205,101).','64/205,094; 64/205,101). PPA-16 64/205,358 FILED Nov 24 2026.',1); n0+=1
    open(p,'w').write(s); os.chmod(p,0o600); tot+=n0; print(n0,os.path.basename(p))
for p in priv: apply(p,R)
# update_ SAFE text template too
apply(SAFE,RS)
print('TOTAL',tot)
