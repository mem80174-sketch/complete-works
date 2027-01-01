import json,os,re
G='/workspace/legal/11-go-to-market'; W='/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20'
ST='filed Nov 24, 2026, 64/205,358'
d=json.load(open(W+'/COUNTS--2026-11-24.json'))['results']
FINAL=("\n> **PPA-16 FINAL PACKET — STATUS UPDATE  /  (): "+ST+" (not filed until project sends the number).** "
"Upload set frozen at the  build: PPA-16-specification-and-claims.pdf 28 pp (spec pp. 1–20, claims pp. 21–27, abstract p. 28) + PPA-16-drawings.pdf 34 sheets (FIG. 1–34) = 62 sheets; $65 micro entity, no size fee. "
"59 optional claims (independents 1, 17, 25, 30, 37, 43, 49). Covers rows #258–#266: stack-cup full-volume fill and both-side per-size ports; stripped thick cable path with chambers; hose/snake sections with choice 2 both ways, by section (8.4, FIG. 33, claims 57–58); fins, linings, mag strips, heat and fills; super cable (#264); "
"superunit with wrap-around rack boards and best-fit chamber shapes (#265; 8.15, FIG. 28–31); all-space example counts, the units vs standard racks, worst/mid/best (8.15 table, FIG. 34, claim 59 — shape chosen per enclosure, no numbers; data COUNTS-, geometry from example sizes, not measurements); "
"light/radio rack-to-part links (#266; 8.16, FIG. 32, claims 51–56). SHA-256: spec+claims b77ff87f…4e18, drawings 42335b01…892b. Folder: /workspace/legal/ppa-16-packet-2026-11-24/. Trade secrets named only, never described.\n")
SAFE=("\n> **STATUS ():** 15 US provisional applications filed Nov 23 2026. A 16th provisional — an integrated cable, chamber and rack-board computing unit with shaped chambers, wrap-around boards, short light and radio links, and packing into containers, cases, rooms, walls and flood/gel enclosures — is being filed Nov 24 2026; application number pending. "
"Example space counts (below, \"Integrated unit vs standard racks\") are geometry from example sizes, not measurements.\n")
def ratio(r):
    x=r['ratio']; return 'racks do not fit' if not isinstance(x,(int,float)) else '%.1f×'%x
lab={'20ft':'20 ft container','40ft':'40 ft high-cube container','the hex':'Hexagonal case (example R 1.2 m, per m)','the round':'Round case (example R 1.2 m, per m)','open room':'Open room (example 10×3 m, per m)','wall unit':'Wall unit (example 0.6×2.7 m, per m)','flood':'Flood / gel enclosure in 40 ft HC (capsule units)','one standard':'One 42U cabinet space'}
def L(n): return next(v for k,v in lab.items if n.startswith(k))
SAFE_T="\n## Integrated unit vs standard racks — example spaces (worst / mid / best)\n\nGeometry from example sizes, not measurements: public approximate container internals (ISO 668), standard 19-inch 42U racks (EIA-310), common 600 mm-deep wall cabinets, and known packing math, with labeled worst / mid / best assumptions for aisles, channels and access. Ratio = equipment volume of the integrated unit ÷ equipment volume of standard racks in the same space. Real enclosure sizes, heat and power limits, structure and service access are OPEN.\n\n| Space | Standard racks (worst / mid / best) | Integrated unit vs racks (worst / mid / best) |\n|---|---|---|\n"
for n,r in d.items:
    SAFE_T+="| %s | %s | %s |\n"%(L(n)," / ".join('%g'%r[c]['normal_racks'] for c in ('worst','mid','best'))," / ".join(ratio(r[c]) for c in ('worst','mid','best')))
SAFE_T+="\nReading: the integrated unit held more equipment volume in every container, case, room and flood/gel example; in a narrow wall unit and in a single rack-cabinet space it held less under the worst (and, for the cabinet, mid) assumptions.\n"
def common(s):
    s=s.replace('(filing by project now; receipt pending)','('+ST+')').replace('(receipt pending)','('+ST+')').replace('(pending receipt)','('+ST+')')
    s=s.replace('PPA-16 (#258–#266) is being filed by project now; treat as pending until on record the receipt.','PPA-16 (#258–#266): '+ST+' (final packet: 28 pp + 34 sheets, 59 claims).')
    s=s.replace('PPA-16 (rows #258–#266) is being filed by project; pending until receipt.','PPA-16 (rows #258–#266): '+ST+'.')
    s=s.replace('PPA-16 $65 micro entity (37 CFR 1.16(d), code 3005), 60 sheets, no size fee.','PPA-16 $65 micro entity (37 CFR 1.16(d), code 3005), 62 sheets (28 spec/claims/abstract + 34 drawings), no size fee.')
    s=s.replace('### A+. Filed families now 15 (Nov 23) + PPA-16 pending','### A+. Filed families now 15 (Nov 23) + PPA-16 ('+ST+')')
    return s
def put_after_status(s,block):
    if 'STATUS UPDATE ' in s or 'STATUS ()' in s: return s
    m=re.search(r'\n> \*\*STATUS UPDATE [^\n]*\n',s)
    return s[:m.end]+block+s[m.end:] if m else block+s
priv=['CATALOG-FULL-PRIVATE.md','CATALOG-BUYERS-SELLERS-PRIVATE.md','CATALOG.md','MARKET-TIER-TREES.md','TIERS--2026-11-24.md']
for f in priv:
    p=G+'/'+f; s=common(open(p).read); s=put_after_status(s,FINAL)
    if f=='MARKET-TIER-TREES.md' and 'F1b. Normal vs the' not in s:
        c=open(G+'/CATALOG.md').read; i=c.index('## F1b. Normal vs the'); j=c.index('\n',c.index('**Reading.**',i)); tbl=c[i:j]
        k=s.index('##  update — 16th tree'); k2=s.index('\n## ',k+5)
        s=s[:k2]+'\n\n'+tbl.replace('## F1b.','### F1b.')+'\n'+s[k2:]
    open(p,'w').write(s); os.chmod(p,0o600)
# work-folder TIERS copy kept identical
open(W+'/TIERS--2026-11-24.md','w').write(open(G+'/TIERS--2026-11-24.md').read); os.chmod(W+'/TIERS--2026-11-24.md',0o600)
p=G+'/CATALOG-BUYER-SAFE.md'; s=common(open(p).read); s=put_after_status(s,SAFE)
s=s.replace('A further provisional on an integrated cable, chamber and rack-board computing unit is being filed (pending).','A further provisional on an integrated cable, chamber and rack-board computing unit is being filed Nov 24 2026; application number pending.')
if '## Integrated unit vs standard racks' not in s: s=s.rstrip('\n')+'\n'+SAFE_T
open(p,'w').write(s); os.chmod(p,0o600)
p=G+'/INDEX.md'; s=open(p).read
if 'PPA-16 FINAL PACKET' not in s:
    s=s.replace("| `TIERS--2026-11-24.md` |","| PPA-16 FINAL PACKET () | /workspace/legal/ppa-16-packet-2026-11-24/ — "+ST+" (not filed until project sends the number). 28 pp spec+claims (claims pp. 21–27, abstract p. 28) + 34 drawing sheets (FIG. 1–34) = 62 sheets, $65 micro, no size fee; 59 claims; #258–#266 incl. superunit, rack links, choice 2 both ways, all-space counts (8.15 / FIG. 34 / claim 59). All catalogs above updated to this packet. |\n| `TIERS--2026-11-24.md` |",1)
    s=s.replace('PPA-16 (pending receipt)','PPA-16 ('+ST+')')
open(p,'w').write(s); os.chmod(p,0o600)
print('ok')
