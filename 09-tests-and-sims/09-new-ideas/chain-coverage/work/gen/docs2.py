import json,re,os,subprocess,markdown
import gen,merge,bundle_d,entries as EN
ROOT='repo-path/legal/09-new-ideas/chain-coverage-'
TODAY='Monday, November 30, 2026, America/Los_Angeles'
FEEURL='https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule'
APPROVAL=('""',', ')
CSS='@page{size:letter;margin:0.85in 0.85in 0.85in 1.05in}body{font-family:"Times New Roman",serif;font-size:11pt;line-height:1.4}table{border-collapse:collapse;width:100%;font-size:9.5pt}td,th{border:1px solid #444;padding:3px 5px;vertical-align:top}th{background:#eee}h1{font-size:16pt}h2{font-size:13pt;margin-top:18px}'
def md2pdf(p):
    h='<!doctype html><html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body>'+markdown.markdown(open(p).read,extensions=['tables'])+'</body></html>'
    hp=p[:-3]+'.tmp.html'; open(hp,'w').write(h)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={p[:-3]}.pdf',hp],check=True,capture_output=True,timeout=180); os.remove(hp)
S=json.load(open('summary2.json')); BN=json.load(open('bun2.json'))
BYID={x['v']['id']:x for b in ('A','BC') for x in EN.ENT[b]}
def fee(n): ex=0 if n<=100 else -(-(n-100)//50); return 65+90*ex,ex
def words_for(tag):
    out=[]
    if tag.startswith('#66-'):
        for n in (66,68,69,70): q,w=gen.quote(n); out.append((f'#{n}',q,w)); return out
    for t in re.split(r'/',tag.replace(' ','')):
        if t.startswith('K'): e=gen.byid[t]; out.append((t,e['words'],e['words_src']))
        else: n=int(t.lstrip('#')); q,w=gen.quote(n); out.append((f'#{n} {gen.short_title(gen.rows[str(n)]["name"])[:80]}',q,w))
    return out
HELIO={322,323,365,369,375}
def flags(k):
    rows=gen.BUN[k]['rows'] if k in gen.BUN else []
    ids=[i for _,i in S[k].get('ids',[])]
    nums={i:n for n,i in S[k].get('ids',[])}
    f=[]
    hr=[n for n in rows if n in HELIO]
    if hr: f.append(f"**Export check before filing — HelioMesh / space power:** item rows {', '.join('#'+str(n) for n in hr)}.")
    if 341 in rows: f.append('**Export check before filing — trapped-ion quantum:** item row #341.')
    ex=[nums[i] for i in ids if re.search(EN.EXPORT_RX,EN.gen.vtext(BYID[i]['v'])+' '+BYID[i]['v']['name'],re.I)]
    if ex: f.append(f"**Export check before filing — space / qubit versions in section 9:** {len(ex)} entries, numerals {', '.join(map(str,ex[:60]))}{' …' if len(ex)>60 else ''}.")
    if 321 in rows: f.append('**URGENT — #321 water tunnel network:** v1 was public on X (Project-tooling share) Sep 29, 2026. US bar date **Sep 29, 2027**; file well before then. Foreign rights to v1 likely lost.')
    wt=[nums[i] for i in ids if re.match(r'HWT',i)]
    if wt: f.append(f"**URGENT — water-plan v1 versions (same Sep 29, 2027 US bar date):** numerals {', '.join(map(str,wt))}.")
    tr=[nums[i] for i in ids if i=='HTRAILSPLIT1']
    if tr: f.append(f"**Public — SPLITBAY trailer page public by Nov 7, 2026:** numeral {tr[0]}; US bar date Nov 7, 2027 for what that page showed.")
    f.append('#320 hurricane stoppers and its storm-family versions stay on HOLD (not in this packet). Sealed, military and nuclear items and PN-5 are not in this packet.')
    return f
def refs_for(k):
    out=list(gen.BUN[k]['refs']) if k in gen.BUN else []
    fams={}
    for n,i in S[k].get('ids',[]):
        x=BYID[i]; fams.setdefault(EN.fam(gen.trimw(gen.vtext(x['v']),170)+' '+x['v']['name']),[]).append(n)
    for f,ns in fams.items:
        for r in EN.PA.get(f,[]): out.append((r[0],r[1]+f' [family: {f}, {len(ns)} entries]',r[2]))
    seen=set; return [r for r in out if not (r[0] in seen or seen.add(r[0]))]
def packet(k):
    s=S[k]; code,D=s['code'],s['docket']; d=s['dir']; title=BN[k]['title']
    total=s['total']; f,ex=fee(total)
    claims=gen.CLAIMS.get(k,[])
    card=f'''# Patent Center filing card — {D} ({code})

{TODAY}. **Draft packet only. Nothing has been filed, sent, or paid.**

## Totals
- Specification PDF: **{s['spec']} pages**
- Drawings PDF: **{s['draw']} sheets** ({s['figs']} figures)
- Size-fee count (specification + drawings): **{total} sheets** — {"not more than 100, so no size fee" if ex==0 else f"{ex} size-fee block(s)"}
- Fee if you certify micro: **${f:.2f}** (filing fee code 3005, $65.00{"" if ex==0 else f"; size fee code 3085, {ex} × $90.00"})

## What to type in each box (Patent Center, new provisional)

| Box | Type this |
|---|---|
| Application type | Provisional application for patent (35 U.S.C. 111(b)) |
| Title of invention | {code} — {title} |
| Attorney docket number | {D} |
| Inventor name | the project |
| Inventor residence | California |
| Applicant | the project (inventor-applicant) |
| Entity status | Micro — only if you certify on form PTO/SB/15A |
| Correspondence address | Your home address (until counsel's office or a PO box is set up) |
| Benefit / priority | None (incorporates the 27 filed provisionals by reference; takes its own filing date) |
| Fees | Code 3005 $65.00 micro{"" if ex==0 else f"; code 3085 {ex} × $90.00 micro"} |

## Uploads
1. **{code}-specification.pdf** — document description **Specification**.
2. **{code}-drawings.pdf** — **Drawings-only black and white line drawings** (letter size; margins top 1 in, left 1 in, right 0.75 in, bottom 0.6 in).
3. **PTO/SB/15A** if you certify micro (you sign it).
Do not upload the claim-review sheet, prior-art check, README or this card.

## Fees (checked live Nov 30, 2026)
{FEEURL} — effective Jan 19, 2025, last revised Nov 1, 2026: 3005 provisional filing fee **$65.00 micro** (37 CFR 1.16(d)); 3085 provisional size fee **$90.00 micro** per additional 50 sheets over 100 (37 CFR 1.16(s)). Confirm on that page when filing.
'''
    open(f'{d}/{code}-filing-card.md','w').write(card); md2pdf(f'{d}/{code}-filing-card.md')
    cr=[f'# Claim-review sheet — {code} ({D})\n\n{TODAY}.\n\n**Approval is taken in chat, not by ticking boxes.** project approved every claim of PN-8A, PN-8BC and PN-8D in chat: {APPROVAL[0]} ({APPROVAL[1]}). Any later change or drop is also given in chat and recorded here.\n']
    if claims:
        for i,(c,tag) in enumerate(claims,1):
            cr.append(f'## Claim {i}  [{tag}]\n\n> {c}\n\n**Your words:**\n')
            for lab,q,w in words_for(tag): cr.append(f'- {lab}: {q} — *({w})*')
            cr.append(f'\n**Status: APPROVED (via chat)** — {APPROVAL[0]} ({APPROVAL[1]})\n')
    else:
        cr.append('This packet has **no optional claims**; every section is described matter. project\'s chat approval above covers the packet as described. If claims are wanted, say so in chat.\n')
    cr.append(f'\n## Implementation options (section 11 of the specification)\nLabelled optional design choices, not your words. Kept unless you say "strike" in chat.\n')
    open(f'{d}/{code}-claim-review.md','w').write('\n'.join(cr)); md2pdf(f'{d}/{code}-claim-review.md')
    rs=refs_for(k)
    pa=[f'# Prior-art check — {code} ({D})\n\n{TODAY}. Real references only, found and read by web search today using general technical terms (no claim text searched). Not a legal opinion.\n','| Reference | What it shows | Link |','|---|---|---|']
    for p,t,u in rs: pa.append(f'| {p} | {t.replace("|","/")} | {u} |')
    if not rs: pa.append('| (none new) | Each feature here is named in general terms in a filed application (named under each section). | |')
    pa.append('\nEach reference shows its feature standing alone; none shows the version fitted to the host feature of apparatus with its C/M/P modes and control-layer link as described. Families with no family-specific reference rely on the section-level references above.')
    open(f'{d}/{code}-prior-art-check.md','w').write('\n'.join(pa)); md2pdf(f'{d}/{code}-prior-art-check.md')
    for old in ('adopted-picks-held.md',):
        p=f'{d}/{code}-{old}'
        if os.path.exists(p): os.remove(p)
    ids=S[k].get('ids',[])
    rd=f'''# {code} packet ({D})

{TODAY}. Draft packet for project. **Nothing filed, sent, or paid.**

## Flags before filing
''' + '\n'.join('- '+x for x in flags(k)) + f'''

## Contents
- {code}-specification.pdf — {s['spec']} pages
- {code}-drawings.pdf — {s['draw']} sheets, {s['figs']} figures (black line, numerals, letter size, USPTO margins); SVG sources in src/
- Size-fee count: **{total} sheets → ${f} micro**
- {code}-filing-card.md/.pdf · {code}-claim-review.md/.pdf · {code}-prior-art-check.md/.pdf
- Items: {', '.join((gen.BUN[k]['keys'] if k in gen.BUN else [])+['#'+str(n) for n in (gen.BUN[k]['rows'] if k in gen.BUN else [])]) or '—'}
- Section 9 chain versions and adopted picks: {len(ids)}{(' (numerals '+str(min(n for n,_ in ids))+'–'+str(max(n for n,_ in ids))+')') if ids else ''}

## Claims
{len(claims)} optional claims. **All APPROVED via chat** — {APPROVAL[0]} ({APPROVAL[1]}). Approval is taken in chat, not by ticking boxes.
'''
    if not claims: rd=rd.replace(f'{len(claims)} optional claims. **All APPROVED via chat**','No claims in this packet (described matter). Chat approval recorded')
    open(f'{d}/README.md','w').write(rd)
    return dict(code=code,docket=D,spec=s['spec'],draw=s['draw'],total=total,fee=f,n=len(ids),claims=len(claims),dir=d)
if __name__=='__main__':
    res={k:packet(k) for k in S}
    json.dump(res,open('final_packets.json','w'),indent=1)
    for k,v in res.items: print(k,v)
